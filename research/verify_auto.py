#!/usr/bin/env python3
"""Etapa 5 (parte automática): reabre cada URL de evidência dos registros `confirmed` e confere o trecho literal.

Gera research/verification_auto.json: {record_id: {evidence_id: {status, method, note}}}.
status: passed (trecho encontrado), failed (página lida, trecho ausente), inconclusive (não foi possível ler,
PDF/JSON sem conversão ou página sem texto). Não escreve nos registros; a aplicação é feita por apply_verification.py.
Uso: python3 research/verify_auto.py [--only id1,id2]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fetch_text as ft  # noqa: E402

REC = ROOT / "research" / "records"
OUT = ROOT / "research" / "verification_auto.json"
_last: dict[str, float] = {}
_lock = threading.Lock()


def polite(host: str, gap: float = 1.5) -> None:
    with _lock:
        now = time.time()
        wait = _last.get(host, 0) + gap - now
        _last[host] = max(now, _last.get(host, 0) + gap)
    if wait > 0:
        time.sleep(wait)


def page_text(url: str) -> tuple[str, str, str]:
    """Retorna (texto, método, nota). texto vazio = não lido."""
    polite(urlparse(url).netloc)
    try:
        status, ctype, body, _ = ft.fetch(url, 40)
    except Exception as exc:  # noqa: BLE001
        return "", "raw_text_match", f"erro de rede: {type(exc).__name__}"
    if status >= 400:
        return "", "raw_text_match", f"HTTP {status}"
    if "pdf" in ctype or url.lower().split("?")[0].endswith(".pdf") or body[:4] == b"%PDF":
        with tempfile.NamedTemporaryFile(suffix=".pdf") as t:
            t.write(body)
            t.flush()
            p = subprocess.run(["pdftotext", "-layout", t.name, "-"], capture_output=True, text=True)
        return p.stdout, "raw_text_match", "PDF convertido com pdftotext"
    if "json" in ctype:
        return ft.decode(body, ctype), "raw_text_match", "JSON bruto"
    markup = ft.decode(body, ctype)
    if "<html" in markup[:3000].lower() or "html" in ctype:
        text, _ = ft.html_to_text(markup)
        # também tenta o HTML bruto sem tags, para texto que o extrator descarta (head/template)
        return text + "\n" + markup, "raw_text_match", ""
    return markup, "raw_text_match", ""


def check_url(url: str, items: list[tuple[str, str, str]]) -> list[tuple[str, str, dict]]:
    text, method, note = page_text(url)
    out = []
    for rid, eid, excerpt in items:
        if not text:
            out.append((rid, eid, {"status": "inconclusive", "method": method, "note": note or "sem texto"}))
        elif ft.contains(text, excerpt):
            out.append((rid, eid, {"status": "passed", "method": method, "note": note}))
        else:
            out.append((rid, eid, {"status": "failed", "method": method, "note": "trecho não encontrado no texto da página" + (f" ({note})" if note else "")}))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    args = ap.parse_args()
    only = set(args.only.split(",")) if args.only else None
    by_url: dict[str, list[tuple[str, str, str]]] = {}
    for f in sorted(REC.glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        if r["classification"] != "confirmed" or (only and r["id"] not in only):
            continue
        for e in r["evidence"]:
            by_url.setdefault(e["url"], []).append((r["id"], e["id"], e["excerpt"]))
    print(f"{len(by_url)} URLs, {sum(len(v) for v in by_url.values())} evidências", flush=True)
    results: dict = json.loads(OUT.read_text()) if OUT.exists() and only else {}
    with ThreadPoolExecutor(max_workers=12) as ex:
        for i, res in enumerate(ex.map(lambda kv: check_url(*kv), by_url.items()), 1):
            for rid, eid, v in res:
                results.setdefault(rid, {})[eid] = v
            if i % 25 == 0:
                print(i, flush=True)
                OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(Counter(v["status"] for d in results.values() for v in d.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
