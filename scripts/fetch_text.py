#!/usr/bin/env python3
"""Baixa uma página pública e imprime o texto visível, para copiar trechos literais.

Uso:
    python3 scripts/fetch_text.py URL                 # imprime o texto da página
    python3 scripts/fetch_text.py URL --grep REGEX    # só linhas que casam, com contexto
    python3 scripts/fetch_text.py URL --find "trecho" # verifica se o trecho está na página

Usa apenas a biblioteca padrão. Não executa JavaScript: páginas renderizadas no
navegador podem vir vazias, e isso deve ser registrado como pendência, não
contornado. Também é importado por validate_catalog.py (--check-urls).
"""
from __future__ import annotations

import argparse
import gzip
import html
import re
import sys
import unicodedata
import urllib.error
import urllib.request
import zlib
from html.parser import HTMLParser

USER_AGENT = "Mozilla/5.0 (compatible; arreda-catalog-research/1.0; +https://github.com/fmaximiano/arreda)"
SKIP_TAGS = {"script", "style", "noscript", "template", "svg", "head"}
BLOCK_TAGS = {
    "p", "div", "br", "li", "ul", "ol", "tr", "td", "th", "table", "section", "article",
    "header", "footer", "nav", "h1", "h2", "h3", "h4", "h5", "h6", "main", "aside", "form",
    "label", "option", "dt", "dd", "blockquote", "pre", "figcaption",
}


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.links: list[tuple[str, str]] = []
        self._skip = 0
        self._href: str | None = None
        self._anchor: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self._skip += 1
        if tag in BLOCK_TAGS:
            self.parts.append("\n")
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._anchor = []

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS and self._skip:
            self._skip -= 1
        if tag in BLOCK_TAGS:
            self.parts.append("\n")
        if tag == "a" and self._href is not None:
            self.links.append((" ".join("".join(self._anchor).split()), self._href))
            self._href = None

    def handle_data(self, data):
        if self._skip:
            return
        self.parts.append(data)
        if self._href is not None:
            self._anchor.append(data)


def fetch(url: str, timeout: int = 30) -> tuple[int, str, bytes, str]:
    """Retorna (status, content_type, corpo, url_final). Não lança em 4xx/5xx."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
            "Accept-Encoding": "gzip, deflate",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status, ctype, body, final = resp.status, resp.headers.get("Content-Type", ""), resp.read(), resp.geturl()
            enc = resp.headers.get("Content-Encoding", "")
    except urllib.error.HTTPError as exc:
        status, ctype, body, final = exc.code, exc.headers.get("Content-Type", ""), exc.read(), url
        enc = exc.headers.get("Content-Encoding", "")
    if "gzip" in enc:
        body = gzip.decompress(body)
    elif "deflate" in enc:
        body = zlib.decompress(body)
    return status, ctype, body, final


def decode(body: bytes, ctype: str) -> str:
    m = re.search(r"charset=([\w-]+)", ctype or "", re.I)
    candidates = [m.group(1)] if m else []
    head = body[:4096].decode("ascii", "ignore")
    m2 = re.search(r"<meta[^>]+charset=[\"']?([\w-]+)", head, re.I)
    if m2:
        candidates.append(m2.group(1))
    candidates += ["utf-8", "latin-1"]
    for enc in candidates:
        try:
            return body.decode(enc)
        except (LookupError, UnicodeDecodeError):
            continue
    return body.decode("utf-8", "replace")


def html_to_text(markup: str) -> tuple[str, list[tuple[str, str]]]:
    parser = _TextExtractor()
    parser.feed(markup)
    raw = html.unescape("".join(parser.parts))
    lines = [" ".join(line.split()) for line in raw.splitlines()]
    text = "\n".join(line for line in lines if line)
    return text, parser.links


def normalize(s: str) -> str:
    """Normalização usada para comparar trechos: Unicode NFKC, aspas e espaços uniformes, minúsculas."""
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def get_text(url: str, timeout: int = 30) -> dict:
    status, ctype, body, final = fetch(url, timeout)
    result = {"status": status, "content_type": ctype, "final_url": final, "text": "", "links": []}
    if "html" in ctype or "xml" in ctype or ctype.startswith("text/") or not ctype:
        markup = decode(body, ctype)
        if "html" in ctype or "<html" in markup[:2000].lower():
            result["text"], result["links"] = html_to_text(markup)
        else:
            result["text"] = markup
    return result


def contains(page_text: str, excerpt: str) -> bool:
    return normalize(excerpt) in normalize(page_text)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--grep", help="expressão regular (sem distinção de maiúsculas); mostra linhas com contexto")
    ap.add_argument("--context", type=int, default=1, help="linhas de contexto para --grep")
    ap.add_argument("--find", help="verifica se o trecho literal está na página (normalizando espaços e aspas)")
    ap.add_argument("--links", action="store_true", help="lista os links (texto -> href)")
    ap.add_argument("--max-chars", type=int, default=60000)
    args = ap.parse_args()

    try:
        res = get_text(args.url)
    except Exception as exc:  # noqa: BLE001 - relatório de falha de rede
        print(f"ERRO ao acessar {args.url}: {exc}", file=sys.stderr)
        return 2
    print(f"# status={res['status']} content_type={res['content_type']} final_url={res['final_url']}", file=sys.stderr)
    text = res["text"]
    if not text:
        print("# (sem texto extraível: conteúdo não-HTML ou renderizado por JavaScript)", file=sys.stderr)
    if args.find is not None:
        ok = contains(text, args.find)
        print("ENCONTRADO" if ok else "NAO_ENCONTRADO")
        return 0 if ok else 1
    if args.links:
        for anchor, href in res["links"]:
            print(f"{anchor} -> {href}")
        return 0
    if args.grep:
        lines = text.splitlines()
        rx = re.compile(args.grep, re.I)
        shown = set()
        for i, line in enumerate(lines):
            if rx.search(line):
                for j in range(max(0, i - args.context), min(len(lines), i + args.context + 1)):
                    if j not in shown:
                        print(f"{j}: {lines[j]}")
                        shown.add(j)
                print("--")
        return 0
    print(text[: args.max_chars])
    if len(text) > args.max_chars:
        print(f"\n# ... texto truncado em {args.max_chars} de {len(text)} caracteres", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
