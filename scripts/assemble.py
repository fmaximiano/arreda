#!/usr/bin/env python3
"""Monta data/*.json a partir de research/records/: confirmed -> brokers.json, probable/unverified -> candidates.json,
excluded -> excluded.json. Exige que todo `confirmed` tenha toda evidência com verification.status = passed."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
recs = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "research" / "records").glob("*.json"))]
out = {"brokers": [], "candidates": [], "excluded": []}
for r in recs:
    c = r["classification"]
    if c == "confirmed":
        if any(e.get("verification", {}).get("status") != "passed" for e in r["evidence"]):
            print("confirmed sem verificação completa:", r["id"], file=sys.stderr); sys.exit(1)
        out["brokers"].append(r)
    elif c == "excluded":
        out["excluded"].append(r)
    else:
        out["candidates"].append(r)
for k, v in out.items():
    v.sort(key=lambda r: r["id"])
    (ROOT / "data" / f"{k}.json").write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(k, len(v))
