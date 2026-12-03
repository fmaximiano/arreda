#!/usr/bin/env python3
"""Valida o catálogo de data brokers do arreda.

Uso:
    python3 scripts/validate_catalog.py                    # valida data/*.json e data/brokers.csv (offline)
    python3 scripts/validate_catalog.py --records DIR      # valida registros avulsos (research/records)
    python3 scripts/validate_catalog.py --export-csv       # regenera brokers.csv e depois valida
    python3 scripts/validate_catalog.py --check-urls       # também testa as URLs e os trechos (lento)

Retorna 0 sem erros, 1 com erros. Avisos não alteram o código de saída.
Dependências: biblioteca padrão e jsonschema (ver requirements.txt).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.parse
from collections import defaultdict
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    sys.exit("jsonschema não instalado: pip install -r requirements.txt")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_csv  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "broker.schema.json"
DATA = ROOT / "data"
FILES = {
    "brokers.json": {"confirmed"},
    "candidates.json": {"probable", "unverified"},
    "excluded.json": {"excluded"},
}
PRIMARY_SOURCES = {"official_website", "api_docs", "privacy_policy", "terms_of_use", "government", "court", "registry"}
CHANNEL_SOURCES = {"official_website", "privacy_policy", "terms_of_use"}
CONFIRMATION_CRITERIA = ["identity", "brazil_operations", "natural_persons", "external_sources", "third_party_delivery"]
ACTIVITY_CRITERIA = ["external_sources", "third_party_delivery"]


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"ERRO  [{where}] {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"AVISO [{where}] {msg}")


# ---------------------------------------------------------------- utilidades

def cnpj_is_valid(cnpj: str) -> bool:
    """Dígitos verificadores do CNPJ, inclusive alfanumérico (valor = ord(c) - 48)."""
    if len(cnpj) != 14 or len(set(cnpj)) == 1:
        return False
    vals = [ord(c) - 48 for c in cnpj]
    for n in (12, 13):
        weights = list(range(n - 7, 1, -1)) + list(range(9, 1, -1))
        total = sum(v * w for v, w in zip(vals[:n], weights))
        dv = 0 if total % 11 < 2 else 11 - total % 11
        if vals[n] != dv:
            return False
    return True


def parse_date(value: str | None) -> dt.date | None:
    if value is None:
        return None
    return dt.date.fromisoformat(value)


def url_ok(url: str) -> bool:
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return False
    return parts.scheme in {"http", "https"} and "." in parts.netloc and " " not in url


OBFUSCATIONS = [
    (re.compile(r"\s*[\(\[\{]\s*(arroba|at)\s*[\)\]\}]\s*", re.I), "@"),
    (re.compile(r"\s*[\(\[\{]\s*(ponto|dot)\s*[\)\]\}]\s*", re.I), "."),
]


def deobfuscate(text: str) -> str:
    """Desfaz ofuscações óbvias de e-mail publicadas pela própria empresa, como
    "dpo(arroba)empresa.com.br" ou "dpo [at] empresa [dot] com". Não deduz endereços."""
    for rx, rep in OBFUSCATIONS:
        text = rx.sub(rep, text)
    return text


def domain(url: str | None) -> str | None:
    if not url:
        return None
    host = urllib.parse.urlsplit(url).netloc.lower().split(":")[0]
    return host[4:] if host.startswith("www.") else host


def iter_urls(rec: dict):
    for ev in rec.get("evidence", []):
        yield ("evidence " + ev.get("id", "?"), ev.get("url"), ev.get("excerpt"))
    privacy = rec.get("privacy") or {}
    if privacy.get("policy_url"):
        yield ("privacy.policy_url", privacy["policy_url"], None)
    for ch in privacy.get("channels", []):
        if ch.get("type") in {"form", "portal"}:
            yield ("privacy.channel", ch["value"], None)


# ---------------------------------------------------------------- regras por registro

def check_record(rec: dict, where: str, rep: Report, validator: Draft202012Validator, today: dt.date,
                 require_verification: bool = True) -> None:
    schema_errors = sorted(validator.iter_errors(rec), key=lambda e: list(e.absolute_path))
    for err in schema_errors:
        path = "/".join(str(p) for p in err.absolute_path) or "(raiz)"
        rep.error(where, f"schema: {path}: {err.message[:300]}")
    if schema_errors:
        return  # regras cruzadas pressupõem a estrutura correta

    cls = rec["classification"]
    evidence = rec["evidence"]
    ev_by_id: dict[str, dict] = {}
    for ev in evidence:
        if ev["id"] in ev_by_id:
            rep.error(where, f"evidência com id repetido: {ev['id']}")
        ev_by_id[ev["id"]] = ev

    # CNPJ
    if rec["cnpj"] and not cnpj_is_valid(rec["cnpj"]):
        rep.error(where, f"CNPJ com dígito verificador inválido: {rec['cnpj']}")

    # URLs
    for label, url, _ in iter_urls(rec):
        if url and not url_ok(url):
            rep.error(where, f"URL malformada em {label}: {url}")
    if rec["website"] and not url_ok(rec["website"]):
        rep.error(where, f"website malformado: {rec['website']}")

    # Datas
    try:
        first = parse_date(rec["first_verified_at"])
        last = parse_date(rec["last_verified_at"])
    except ValueError as exc:
        rep.error(where, f"data inválida: {exc}")
        return
    if first and last and first > last:
        rep.error(where, "first_verified_at posterior a last_verified_at")
    for label, d in (("first_verified_at", first), ("last_verified_at", last)):
        if d and d > today:
            rep.error(where, f"{label} no futuro: {d}")
    if bool(first) != bool(last):
        rep.error(where, "first_verified_at e last_verified_at devem ser ambos preenchidos ou ambos nulos")
    for ev in evidence:
        try:
            acc = parse_date(ev["accessed_at"])
        except ValueError:
            rep.error(where, f"{ev['id']}: accessed_at inválida")
            continue
        if acc > today:
            rep.error(where, f"{ev['id']}: accessed_at no futuro")
        if last and acc > last:
            rep.error(where, f"{ev['id']}: accessed_at ({acc}) posterior a last_verified_at ({last})")
        ver = ev.get("verification")
        if ver:
            try:
                chk = parse_date(ver["checked_at"])
            except ValueError:
                rep.error(where, f"{ev['id']}: verification.checked_at inválida")
                continue
            if chk < acc or chk > today:
                rep.error(where, f"{ev['id']}: verification.checked_at fora do intervalo [accessed_at, hoje]")

    # Referências a evidências
    for prod in rec["products"]:
        for eid in prod["evidence_ids"]:
            if eid not in ev_by_id:
                rep.error(where, f"produto '{prod['name']}' cita evidência inexistente {eid}")
    privacy = rec["privacy"]
    pid = privacy["policy_evidence_id"]
    if privacy["policy_url"] and not pid:
        rep.error(where, "privacy.policy_url sem policy_evidence_id")
    if pid:
        ev = ev_by_id.get(pid)
        if not ev:
            rep.error(where, f"privacy.policy_evidence_id cita evidência inexistente {pid}")
        else:
            if "privacy_policy" not in ev["supports"]:
                rep.error(where, f"{pid} é a evidência da política, mas não declara supports=privacy_policy")
            if privacy["policy_url"] and ev["url"] != privacy["policy_url"]:
                rep.error(where, f"policy_url difere da URL da evidência {pid}")
            if ev["source_type"] not in CHANNEL_SOURCES:
                rep.error(where, f"política de privacidade sustentada por fonte não oficial ({ev['source_type']})")

    # Canais
    preferred = 0
    seen_channels = set()
    for ch in privacy["channels"]:
        key = (ch["type"], ch["value"].lower())
        if key in seen_channels:
            rep.error(where, f"canal repetido: {ch['value']}")
        seen_channels.add(key)
        ev = ev_by_id.get(ch["evidence_id"])
        if not ev:
            rep.error(where, f"canal {ch['value']} sem fonte: evidência {ch['evidence_id']} inexistente")
            continue
        if ev["source_type"] not in CHANNEL_SOURCES:
            rep.error(where, f"canal {ch['value']} sustentado por fonte não oficial ({ev['source_type']})")
        if "privacy_channel" not in ev["supports"]:
            rep.error(where, f"evidência {ev['id']} do canal {ch['value']} não declara supports=privacy_channel")
        if ch["type"] == "email" and ch["value"].lower() not in deobfuscate(ev["excerpt"]).lower():
            rep.error(where, f"e-mail {ch['value']} não aparece literalmente no excerpt de {ev['id']}")
        if ch["preferred"]:
            preferred += 1
    if preferred > 1:
        rep.error(where, "mais de um canal marcado como preferred")

    # Campos "other" exigem explicação
    for field in ("categories", "personal_data_types", "primary_identifiers", "data_sources", "delivery_modes"):
        if "other" in rec[field] and not rec["notes"]:
            rep.error(where, f"{field} contém 'other' sem explicação em notes")

    # Exigências por classificação
    if cls == "confirmed":
        covered = defaultdict(list)
        for ev in evidence:
            for s in ev["supports"]:
                covered[s].append(ev)
        for crit in CONFIRMATION_CRITERIA:
            if not covered[crit]:
                rep.error(where, f"confirmed sem evidência para o critério '{crit}'")
        for crit in ACTIVITY_CRITERIA:
            if covered[crit] and not any(ev["source_type"] in PRIMARY_SOURCES for ev in covered[crit]):
                rep.error(where, f"confirmed sem fonte primária para o critério '{crit}'")
        if not any(ev["source_type"] in PRIMARY_SOURCES for ev in evidence):
            rep.error(where, "confirmed sem nenhuma evidência primária")
        for ev in evidence if require_verification else []:
            ver = ev.get("verification")
            if not ver:
                rep.error(where, f"{ev['id']}: confirmed sem verificação independente registrada")
            elif ver["status"] != "passed":
                rep.error(where, f"{ev['id']}: verificação independente com status '{ver['status']}'")
        for prod in rec["products"]:
            if not prod["evidence_ids"]:
                rep.error(where, f"produto '{prod['name']}' sem evidência")
    if cls == "excluded":
        if not any("exclusion" in ev["supports"] for ev in evidence):
            rep.error(where, "excluded sem evidência marcada com supports=exclusion")


# ---------------------------------------------------------------- regras do catálogo

def load_json_array(path: Path, rep: Report) -> list[dict] | None:
    if not path.exists():
        rep.error(path.name, "arquivo ausente")
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        rep.error(path.name, f"JSON inválido: {exc}")
        return None
    if not isinstance(data, list):
        rep.error(path.name, "o arquivo deve conter um array de registros")
        return None
    return data


def validate_catalog(data_dir: Path, rep: Report, validator, today: dt.date) -> dict[str, list[dict]]:
    loaded: dict[str, list[dict]] = {}
    ids: dict[str, str] = {}
    cnpjs: dict[str, str] = {}
    domains: dict[str, list[str]] = defaultdict(list)
    for fname, allowed in FILES.items():
        records = load_json_array(data_dir / fname, rep)
        if records is None:
            continue
        loaded[fname] = records
        for i, rec in enumerate(records):
            rid = rec.get("id", f"#{i}") if isinstance(rec, dict) else f"#{i}"
            where = f"{fname}:{rid}"
            if not isinstance(rec, dict):
                rep.error(where, "registro não é um objeto")
                continue
            check_record(rec, where, rep, validator, today)
            if rec.get("classification") not in allowed:
                rep.error(where, f"classificação '{rec.get('classification')}' no arquivo errado (esperado: {sorted(allowed)})")
            if rid in ids:
                rep.error(where, f"id repetido (também em {ids[rid]})")
            ids[rid] = fname
            cnpj = rec.get("cnpj")
            if cnpj:
                if cnpj in cnpjs:
                    rep.error(where, f"CNPJ repetido (também em {cnpjs[cnpj]}): consolide a entidade")
                cnpjs[cnpj] = where
            d = domain(rec.get("website"))
            if d:
                domains[d].append(where)
    for d, wheres in domains.items():
        if len(wheres) > 1:
            rep.warn("catálogo", f"domínio {d} repetido em {', '.join(wheres)}: revisar se são entidades distintas")

    # CSV
    csv_path = data_dir / "brokers.csv"
    if "brokers.json" in loaded:
        if not csv_path.exists():
            rep.error("brokers.csv", "arquivo ausente (gere com scripts/build_csv.py)")
        else:
            expected = build_csv.render(loaded["brokers.json"])
            actual = csv_path.read_text(encoding="utf-8")
            if actual != expected:
                rep.error("brokers.csv", "diverge de brokers.json (regenere com scripts/build_csv.py; nunca edite à mão)")
    return loaded


def check_urls(records: list[tuple[str, dict]], rep: Report, delay: float) -> None:
    import fetch_text  # noqa: E402 - só necessário nesta opção

    cache: dict[str, dict | Exception] = {}
    for where, rec in records:
        for label, url, excerpt in iter_urls(rec):
            if url not in cache:
                try:
                    cache[url] = fetch_text.get_text(url)
                except Exception as exc:  # noqa: BLE001
                    cache[url] = exc
                time.sleep(delay)
            res = cache[url]
            if isinstance(res, Exception):
                rep.error(where, f"{label}: falha ao acessar {url}: {res}")
                continue
            if res["status"] >= 400:
                rep.error(where, f"{label}: HTTP {res['status']} em {url}")
                continue
            if excerpt:
                if not res["text"]:
                    rep.warn(where, f"{label}: página sem texto extraível (JS/PDF); conferir o trecho manualmente")
                elif not fetch_text.contains(res["text"], excerpt):
                    rep.warn(where, f"{label}: trecho não encontrado no texto bruto de {url}; conferir na página renderizada")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", type=Path, default=DATA)
    ap.add_argument("--records", type=Path, help="valida arquivos <id>.json avulsos (sem regras de arquivo/CSV)")
    ap.add_argument("--export-csv", action="store_true", help="regenera brokers.csv antes de validar")
    ap.add_argument("--check-urls", action="store_true", help="testa as URLs (rede) e procura os trechos nas páginas")
    ap.add_argument("--delay", type=float, default=1.5, help="intervalo entre requisições com --check-urls (s)")
    ap.add_argument("--pre-verification", action="store_true",
                    help="com --records: não exige a verificação independente (registros em investigação)")
    ap.add_argument("--quiet", action="store_true", help="omite avisos")
    args = ap.parse_args()

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    today = dt.date.today()
    rep = Report()
    to_check: list[tuple[str, dict]] = []

    if args.records:
        files = sorted(args.records.glob("*.json"))
        seen_ids: dict[str, str] = {}
        for f in files:
            try:
                rec = json.loads(f.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                rep.error(f.name, f"JSON inválido: {exc}")
                continue
            where = f.name
            check_record(rec, where, rep, validator, today, require_verification=not args.pre_verification)
            if isinstance(rec, dict):
                if f.stem != rec.get("id"):
                    rep.error(where, f"nome do arquivo difere do id '{rec.get('id')}'")
                if rec.get("id") in seen_ids:
                    rep.error(where, f"id repetido (também em {seen_ids[rec['id']]})")
                seen_ids[rec.get("id")] = where
                to_check.append((where, rec))
        print(f"{len(files)} registros avulsos verificados em {args.records}")
    else:
        if args.export_csv:
            records = build_csv.load(args.data_dir / "brokers.json")
            build_csv.write(records, args.data_dir / "brokers.csv")
            print(f"brokers.csv regenerado ({len(records)} registros)")
        loaded = validate_catalog(args.data_dir, rep, validator, today)
        counts = ", ".join(f"{k}: {len(v)}" for k, v in loaded.items())
        print(f"Registros: {counts}")
        to_check = [(f"{k}:{r.get('id')}", r) for k, v in loaded.items() for r in v if isinstance(r, dict)]

    if args.check_urls:
        check_urls(to_check, rep, args.delay)

    if not args.quiet:
        for w in rep.warnings:
            print(w)
    for e in rep.errors:
        print(e)
    print(f"{len(rep.errors)} erro(s), {len(rep.warnings)} aviso(s)")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
