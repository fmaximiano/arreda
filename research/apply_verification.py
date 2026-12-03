#!/usr/bin/env python3
"""Etapa 5 (aplicação): grava `verification` nas evidências dos `confirmed` a partir de
research/verification_auto.json, com sobrescritas manuais, e rebaixa registros por decisão de escopo."""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
REC = ROOT / "research" / "records"
today = subprocess.run(["date", "-I"], capture_output=True, text=True).stdout.strip()
auto = json.loads((ROOT / "research" / "verification_auto.json").read_text())

# conferidos manualmente após falha do verificador automático
MANUAL = {
    ("retargetly", "ev8"): "Os dois campos existem no JSON da BrasilAPI (chaves não adjacentes; o trecho do registro junta os dois).",
    ("midia-mundial", "ev1"): "Trecho presente no HTML após remoção de tags (o extrator separa as linhas em <br>).",
    ("midia-mundial", "ev2"): "Trecho presente no HTML após remoção de tags.",
    ("midia-mundial", "ev3"): "Trecho presente no HTML após remoção de tags.",
    ("netrin", "ev9"): "E-mail ofuscado pelo Cloudflare (data-cfemail); decodificado do HTML da página, resulta no endereço do trecho.",
}
# rebaixamentos por decisão de escopo: id -> (pendência, próxima ação)
DEMOTE = {
    "tim-ads": ("Entrega a terceiros não comprovada: não está claro se o anunciante recebe dado individualizado ou apenas relatórios agregados (mensuração 1:1 interna à TIM). Canal de titulares não lido (403).",
                "Ler política e materiais comerciais do TIM Ads em navegador e verificar se há segmentos individualizados ou dados entregues ao anunciante."),
    "didit": ("Fonte externa da verificação sem documento no Brasil não é nomeada; não há entidade brasileira declarada (contratante é Didit Identity, Inc.).",
              "Procurar na documentação pública a base ou parceiro consultado para CPF e confirmar a oferta a pessoas no Brasil."),
    "zoominfo": ("Cobertura de contatos no Brasil não declarada em fonte primária; a seção Brasil da política só trata de titulares localizados no Brasil. Texto da seção lido só no PDF.",
                 "Procurar fonte primária que mostre dados de profissionais no Brasil à venda (documentação, página de produto ou política) e conferir a seção no navegador."),
}
for f in sorted(REC.glob("*.json")):
    r = json.loads(f.read_text(encoding="utf-8"))
    if r["classification"] != "confirmed":
        continue
    if r["id"] in DEMOTE:
        r["classification"] = "probable"
        p, n = DEMOTE[r["id"]]
        r["pending_checks"] = [p] + r.get("pending_checks", [])
        r["next_action"] = n
        r["notes"] = ((r.get("notes") or "") + " Rebaixado de confirmed para probable na verificação independente (etapa 5): critério de enquadramento não demonstrado por fonte primária.").strip()
        r["rationale"] = None
        f.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        continue
    for e in r["evidence"]:
        a = auto[r["id"]][e["id"]]
        man = MANUAL.get((r["id"], e["id"]))
        if a["status"] == "passed":
            v = {"status": "passed", "checked_at": today, "method": "raw_text_match", "note": a.get("note") or None}
        elif man:
            v = {"status": "passed", "checked_at": today, "method": "manual_review", "note": man}
        else:
            v = {"status": a["status"], "checked_at": today, "method": a["method"], "note": a["note"]}
        if v["note"] is None:
            del v["note"]
        e["verification"] = v
    r["last_verified_at"] = today
    f.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
