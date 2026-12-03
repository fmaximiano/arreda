# Status da rodada de pesquisa (catálogo v1)

Arquivo de retomada: atualizado ao fim de cada etapa. Leia também `research/RECONCILIATION.md`.

## Etapa 0, preparação: concluída (2026-12-02)
- Branch de trabalho: `claude/magical-brown-rqo103` (designada pelo ambiente; ver RECONCILIATION.md, item 2).
- Briefings copiados: `research/BRIEF.md` (B1) e `research/BRIEF_2.md` (B2). Conciliação em `research/RECONCILIATION.md`.

## Etapa 1, schema: concluída (2026-12-02)
- `schemas/broker.schema.json`, `docs/DATA_DICTIONARY.md`, `scripts/validate_catalog.py`, `scripts/build_csv.py`, `scripts/fetch_text.py`, `requirements.txt`.
- Modelo de registro para pesquisadores: `research/TEMPLATE_RECORD.json` (valores fictícios).
- `data/*.json` iniciados vazios; validador passa.

## Etapa 2, descoberta: concluída com ressalvas (2026-12-03)
- Achados brutos em `research/discovery/*.jsonl`; consolidado em `research/discovery.jsonl` com `candidate_id` canônico (265 linhas, 156 candidatas).
- Frente de mercado concluída por saturação. Frentes oficial/pesquisa e rastro em políticas foram interrompidas por limite de uso (2026-12-02) com 47 e 71 linhas; não foram retomadas para priorizar a investigação. Lacuna registrada.
- Licenças dos projetos de referência: `research/discovery/reference_licenses.md` (fuxico-dos-dados GPLv3; f-ck_data_brokers MIT para o código, lista oficial fora da licença). Usados só para descoberta de nomes.

## Etapa 3, investigação: em andamento
- Fila e status por lote em `research/QUEUE.md`. Registros em `research/records/<id>.json`.
- Interrupção por limite de uso em 2026-12-02; lotes L1 a L4 retomados em 2026-12-03.

## Pendência de decisão do mantenedor
- Commit/push/PR: os briefings divergem (ver RECONCILIATION.md, item 1). O push foi bloqueado pela permissão do ambiente; aguardando decisão. Só existe o commit local das etapas 0 e 1.

## Próximas etapas
4 consolidação; 5 verificação independente; 6 entregáveis; 7 fechamento.
