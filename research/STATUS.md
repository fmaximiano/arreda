# Status da rodada de pesquisa (catálogo v1)

Arquivo de retomada: atualizado ao fim de cada etapa. Leia também `research/RECONCILIATION.md`.

## Etapa 0, preparação: concluída (2026-12-02)
- Branch de trabalho: `claude/magical-brown-rqo103` (designada pelo ambiente; ver RECONCILIATION.md, item 2).
- Briefings copiados: `research/BRIEF.md` (B1) e `research/BRIEF_2.md` (B2). Conciliação em `research/RECONCILIATION.md`.

## Etapa 1, schema: concluída (2026-12-02)
- `schemas/broker.schema.json`, `docs/DATA_DICTIONARY.md`, `scripts/validate_catalog.py`, `scripts/build_csv.py`, `scripts/fetch_text.py`, `requirements.txt`.
- Modelo de registro para pesquisadores: `research/TEMPLATE_RECORD.json` (valores fictícios).
- `data/*.json` iniciados vazios; validador passa.

## Etapa 2, descoberta: em andamento
- Três frentes em paralelo, gravando em `research/discovery/*.jsonl`: oficial/internacional/pesquisa; mercado; rastro em políticas + projetos de referência + buscas.

## Próximas etapas
3 investigação em lotes (registros em `research/records/<id>.json`); 4 consolidação; 5 verificação independente; 6 entregáveis; 7 fechamento e PR.
