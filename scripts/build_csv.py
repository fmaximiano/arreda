#!/usr/bin/env python3
"""Gera data/brokers.csv a partir de data/brokers.json.

O JSON é a fonte completa; o CSV é uma projeção tabular, uma linha por ID, com
listas unidas por "; " e objetos achatados. Nunca edite o CSV à mão.

Uso:
    python3 scripts/build_csv.py            # grava data/brokers.csv
    python3 scripts/build_csv.py --stdout   # imprime sem gravar
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "data" / "brokers.json"
CSV_PATH = ROOT / "data" / "brokers.csv"

LIST_SEP = "; "
FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")

COLUMNS = [
    "id", "name", "legal_name", "cnpj", "parent_company", "aliases", "country", "operates_in_brazil",
    "website", "operational_status", "description", "products", "categories", "personal_data_types",
    "primary_identifiers", "data_sources", "delivery_modes", "classification", "rationale",
    "privacy_policy_url", "privacy_contact_status", "privacy_emails", "privacy_forms", "privacy_portals",
    "privacy_other_channels", "privacy_preferred_channel", "privacy_identity_verification_requirements",
    "privacy_notes", "evidence_count", "evidence_urls", "discovery_sources", "pending_checks",
    "first_verified_at", "last_verified_at", "notes",
]


def safe(value: str) -> str:
    """Protege contra injeção de fórmulas em planilhas (CSV injection)."""
    if value and value.startswith(FORMULA_PREFIXES):
        return "'" + value
    return value


def cell(value) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, list):
        return LIST_SEP.join(str(v) for v in value)
    return str(value)


def flatten(rec: dict) -> dict:
    privacy = rec.get("privacy") or {}
    channels = privacy.get("channels") or []

    def by_type(t: str) -> list[str]:
        return [c["value"] for c in channels if c.get("type") == t]

    preferred = [c["value"] for c in channels if c.get("preferred")]
    row = {
        "id": rec["id"],
        "name": rec["name"],
        "legal_name": rec.get("legal_name"),
        "cnpj": rec.get("cnpj"),
        "parent_company": rec.get("parent_company"),
        "aliases": rec.get("aliases", []),
        "country": rec.get("country"),
        "operates_in_brazil": rec.get("operates_in_brazil"),
        "website": rec.get("website"),
        "operational_status": rec.get("operational_status"),
        "description": rec.get("description"),
        "products": [p["name"] for p in rec.get("products", [])],
        "categories": rec.get("categories", []),
        "personal_data_types": rec.get("personal_data_types", []),
        "primary_identifiers": rec.get("primary_identifiers", []),
        "data_sources": rec.get("data_sources", []),
        "delivery_modes": rec.get("delivery_modes", []),
        "classification": rec.get("classification"),
        "rationale": rec.get("rationale"),
        "privacy_policy_url": privacy.get("policy_url"),
        "privacy_contact_status": privacy.get("contact_status"),
        "privacy_emails": by_type("email"),
        "privacy_forms": by_type("form"),
        "privacy_portals": by_type("portal"),
        "privacy_other_channels": by_type("other"),
        "privacy_preferred_channel": preferred,
        "privacy_identity_verification_requirements": privacy.get("identity_verification_requirements"),
        "privacy_notes": privacy.get("notes"),
        "evidence_count": len(rec.get("evidence", [])),
        "evidence_urls": list(dict.fromkeys(e["url"] for e in rec.get("evidence", []))),
        "discovery_sources": rec.get("discovery_sources", []),
        "pending_checks": rec.get("pending_checks", []),
        "first_verified_at": rec.get("first_verified_at"),
        "last_verified_at": rec.get("last_verified_at"),
        "notes": rec.get("notes"),
    }
    return {k: safe(cell(row[k])) for k in COLUMNS}


def render(records: list[dict]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    writer.writeheader()
    for rec in sorted(records, key=lambda r: r["id"]):
        writer.writerow(flatten(rec))
    return buf.getvalue()


def load(path: Path = JSON_PATH) -> list[dict]:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def write(records: list[dict], path: Path = CSV_PATH) -> None:
    path.write_text(render(records), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stdout", action="store_true")
    ap.add_argument("--input", type=Path, default=JSON_PATH)
    ap.add_argument("--output", type=Path, default=CSV_PATH)
    args = ap.parse_args()
    records = load(args.input)
    if args.stdout:
        sys.stdout.write(render(records))
    else:
        write(records, args.output)
        print(f"{args.output}: {len(records)} registros")
    return 0


if __name__ == "__main__":
    sys.exit(main())
