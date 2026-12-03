#!/usr/bin/env python3
"""Etapa 4 (consolidação): funde duplicidades, registra marcas absorvidas como aliases,
recalcula discovery_sources e cria registros `unverified` mínimos para pistas sem arquivo.

Idempotente: pode ser rodado de novo sem duplicar. Opera sobre research/records/*.json.
Uso: python3 research/consolidate.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REC = ROOT / "research" / "records"
TODAY = sys.argv[1] if len(sys.argv) > 1 else None

# pistas que NÃO devem virar registro (identidade não verificável) ou que são marca/entidade já coberta
SKIP_LEADS = {"vistocar", "fontedata", "experian", "equifax"}

# fusões: origem -> (destino, nota)
MERGES = {
    "datafour": ("unit4-intouch", "DataFour é produto da Unitfour Tecnologia da Informação Ltda., segundo o aviso de privacidade da própria empresa; o site datafour.com.br não pôde ser ligado à entidade e segue como pendência."),
    "clearsale": ("serasa-experian", "A Clear Sale S.A. (CNPJ baixado por incorporação em 2026-04-01 no registro público) foi adquirida pela Serasa Experian (comunicado da Serasa, 2025). A marca ClearSale passa a constar como alias; a atividade antifraude da ClearSale não foi avaliada neste registro."),
    "allowme": ("serasa-experian", "AllowMe Tecnologias Ltda. teve o CNPJ baixado por incorporação em 2024-04-30 e consta no comunicado da Serasa Experian sobre incorporações; marca registrada como alias."),
    "brscan": ("serasa-experian", "BrScan Processamento de Dados e Tecnologia Ltda. teve o CNPJ baixado por incorporação em 2021-08-31; brscan.com.br redireciona para a página de antifraude da Serasa Experian; marca registrada como alias."),
    "konduto": ("equifax-boa-vista", "A Konduto passou à Boa Vista (hoje Equifax Boa Vista); konduto.com redireciona para equifax.com.br e o produto Konduto Valida é publicado no site da Equifax Boa Vista, com rodapé da Boa Vista Serviços S.A. Marca registrada como alias; o canal do encarregado da Equifax Boa Vista não foi estendido à Konduto por inferência."),
}
ALIASES = {
    "datafour": ["DataFour"],
    "clearsale": ["ClearSale", "Clear Sale"],
    "allowme": ["AllowMe"],
    "brscan": ["BrScan"],
    "konduto": ["Konduto"],
}
# evidências a copiar da origem para o destino (ids da origem), com supports ajustados
COPY_EVIDENCE = {
    "clearsale": {"ev5": ["notes"], "ev6": ["notes"]},
    "allowme": {"ev1": ["notes"]},
    "brscan": {"ev1": ["notes"], "ev4": ["notes"]},
    "konduto": {"ev4": ["products", "external_sources", "third_party_delivery", "brazil_operations", "categories"], "ev5": ["notes"], "ev7": ["notes"]},
}
FRONT_TO_SOURCE = {
    "initial_list": "initial_list", "reference_project": "reference_project", "official_registry": "official_registry",
    "international_registry": "international_registry", "research_press": "research_press", "market": "market",
    "privacy_policy_trail": "privacy_policy_trail", "search_engine": "search_engine", "investigation_lead": "investigation_lead",
}


def load(i: str) -> dict:
    return json.loads((REC / f"{i}.json").read_text(encoding="utf-8"))


def save(r: dict) -> None:
    (REC / f"{r['id']}.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def next_ev(r: dict) -> str:
    n = max([int(e["id"][2:]) for e in r["evidence"]] or [0]) + 1
    return f"ev{n}"


def add_note(r: dict, text: str) -> None:
    r["notes"] = (r["notes"] + " " if r.get("notes") else "") + text


def merge(src_id: str, dst_id: str, note: str) -> None:
    path = REC / f"{src_id}.json"
    if not path.exists():
        return
    src, dst = load(src_id), load(dst_id)
    for a in ALIASES.get(src_id, []):
        if a not in dst["aliases"] and a != dst["name"]:
            dst["aliases"].append(a)
    existing = {(e["url"], e["excerpt"]) for e in dst["evidence"]}
    for eid, supports in COPY_EVIDENCE.get(src_id, {}).items():
        ev = next((e for e in src["evidence"] if e["id"] == eid), None)
        if not ev or (ev["url"], ev["excerpt"]) in existing:
            continue
        new = dict(ev)
        new["id"] = next_ev(dst)
        new["supports"] = supports
        new.pop("verification", None)
        dst["evidence"].append(new)
        existing.add((ev["url"], ev["excerpt"]))
        if src_id == "konduto" and eid == "ev4":
            kprod = next((p for p in src["products"] if p["name"] == "Konduto Valida"), None)
            if kprod and not any(p["name"] == "Konduto Valida" for p in dst["products"]):
                dst["products"].append({"name": "Konduto Valida", "description": kprod["description"], "evidence_ids": [new["id"]]})
    add_note(dst, note)
    for d in src.get("discovery_sources", []):
        if d not in dst["discovery_sources"]:
            dst["discovery_sources"].append(d)
    save(dst)
    path.unlink()
    print(f"fundido: {src_id} -> {dst_id}")


def minimal(cid: str, name: str, website: str | None, hint: str, sources: list[str]) -> dict:
    return {
        "id": cid, "name": name, "legal_name": None, "cnpj": None, "parent_company": None, "aliases": [],
        "country": "BR", "operates_in_brazil": None, "website": website, "operational_status": "unknown",
        "description": None, "products": [], "categories": [], "personal_data_types": [], "primary_identifiers": [],
        "data_sources": [], "delivery_modes": [], "classification": "unverified", "rationale": None,
        "pending_checks": ["Identificação da entidade (razão social e CNPJ), atuação no Brasil, oferta a pessoas físicas, fontes e entrega a terceiros: ainda não investigados com fonte primária."],
        "next_action": f"Investigar a partir da pista de descoberta: {hint}" if hint else "Investigar a partir da pista de descoberta.",
        "privacy": {"policy_url": None, "policy_evidence_id": None, "contact_status": "pending", "channels": [],
                    "identity_verification_requirements": None, "notes": "Canal de titulares ainda não pesquisado."},
        "evidence": [], "discovery_sources": sources, "first_verified_at": None, "last_verified_at": None,
        "notes": "Registro mínimo criado na consolidação a partir de pista de descoberta; sem evidência. O país 'BR' é valor padrão do campo, não informação verificada.",
    }


def main() -> int:
    for s, (d, n) in MERGES.items():
        merge(s, d, n)

    rows = [json.loads(l) for l in (ROOT / "research" / "discovery.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    by_id: dict[str, list[dict]] = {}
    for d in rows:
        by_id.setdefault(d["candidate_id"], []).append(d)

    # discovery_sources dos registros existentes
    for f in sorted(REC.glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        fronts = {FRONT_TO_SOURCE[d["front"]] for d in by_id.get(r["id"], [])}
        srcs = list(dict.fromkeys(list(r.get("discovery_sources", [])) + sorted(fronts)))
        if srcs != r.get("discovery_sources"):
            r["discovery_sources"] = srcs
            save(r)

    # registros mínimos para pistas sem arquivo
    existing = {f.stem for f in REC.glob("*.json")}
    merged_ids = set(MERGES)
    created = []
    for cid, items in by_id.items():
        if cid in existing or cid in SKIP_LEADS or cid in merged_ids:
            continue
        first = items[0]
        site = next((d["website"] for d in items if d.get("website")), None)
        hints = "; ".join(dict.fromkeys(d.get("hint", "") for d in items if d.get("hint")))[:300]
        srcs = sorted({FRONT_TO_SOURCE[d["front"]] for d in items})
        save(minimal(cid, first["name"], site, hints, srcs))
        created.append(cid)
    print("registros mínimos criados:", len(created), " ".join(created))
    return 0


if __name__ == "__main__":
    sys.exit(main())
