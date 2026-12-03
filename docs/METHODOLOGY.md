# Metodologia

## Princípios

- Só consulta pública e passiva: leitura de páginas, documentação de API, políticas, termos e registros públicos. Não foram criadas contas, enviados formulários, consultados CPFs nem testadas APIs de consulta. A única consulta pontual permitida foi de CNPJ de empresa (BrasilAPI), para conferir razão social e situação cadastral.
- Nenhum e-mail foi deduzido do padrão do domínio nem copiado de agregadores: um e-mail só entra se aparecer literalmente (após desofuscar "(arroba)", "[at]" ou `data-cfemail`) no `excerpt` da evidência do canal.
- A classificação diz respeito ao enquadramento no escopo, não à legalidade. Descrições são neutras; indícios de práticas ilícitas, quando existem, ficam em `notes`, rotulados e com fonte.
- Serviços ilegais de consulta (painéis, bases vazadas, bots) não foram acessados nem registrados. Só há contagem agregada em `RESEARCH_REPORT.md`.
- "Oficial" descreve a publicação de um canal. Nenhum registro autoriza envio automático de requerimentos.

## Etapas

1. Estrutura: schema JSON (`schemas/broker.schema.json`), dicionário (`docs/DATA_DICTIONARY.md`) e validador (`scripts/validate_catalog.py`).
2. Descoberta (`research/discovery/*.jsonl`, consolidada em `research/discovery.jsonl`): lista inicial, projetos de referência (só nomes; licenças em `research/discovery/reference_licenses.md`), registros oficiais, imprensa e pesquisa, mercado e rastro em políticas de privacidade.
3. Investigação em 22 lotes, um registro por entidade responsável em `research/records/`, guiada por `research/INVESTIGATION_GUIDE.md`.
4. Consolidação (`research/consolidate.py`): fusão de marcas absorvidas (aliases), pistas sem arquivo viram `unverified` mínimos.
5. Verificação independente (`research/verify_auto.py` e `research/apply_verification.py`): cada URL de evidência dos `confirmed` é reaberta por script e o trecho é comparado ao texto; PDFs passam por `pdftotext`. Falhas do script foram revistas à mão (ver `note` em cada `verification`). Rebaixamentos por escopo foram decididos na revisão.
6. Montagem (`scripts/assemble.py`): só entra em `data/brokers.json` o `confirmed` cuja evidência inteira foi `passed`.

## Critérios de classificação

`confirmed` exige, com fonte e evidência marcada em `supports`: identidade, atuação no Brasil, pessoas físicas, fontes externas e entrega a terceiros (os dois últimos com fonte primária). Faltou algum: `probable`. Sem investigação suficiente: `unverified`. Fora do escopo com fundamento (só PJ, só processa base do cliente, estatística anônima, oferta encerrada): `excluded`. Falta de prova nunca justifica exclusão.

Regras de escopo aplicadas: CPF não é o único identificador (publicidade indexa por cookie, ID de dispositivo ou e-mail com hash); validação de formato de CPF não prova intermediação; operadoras e varejistas só entram com oferta a terceiros; sócios e decisores nominais são dados pessoais, dados só de PJ não; site ou tradução em português não provam atuação no Brasil. A Neoway consta sob a B3 S.A. (sucessora), explicitado em `notes`. Marcas absorvidas (ClearSale, AllowMe, BrScan, Konduto, DataFour) são aliases das controladoras.

## Reproduzir e manter

```bash
pip install -r requirements.txt
python3 scripts/validate_catalog.py --records research/records --pre-verification
python3 research/verify_auto.py
python3 research/apply_verification.py
python3 scripts/assemble.py
python3 scripts/validate_catalog.py --export-csv
python3 scripts/validate_catalog.py --check-urls   # lento, opcional
```

Para atualizar um registro: edite `research/records/<id>.json`, releia as fontes, atualize `last_verified_at` e reexecute a montagem. O `id` nunca muda.
