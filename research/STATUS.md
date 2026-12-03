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

## Retomada (2026-12-03, 10:50 UTC)
- Limite de uso atingido de novo; reinicia às 15:10 UTC. Lotes L5, L8, L9, L14, L18 e L20 interrompidos com registros parciais em `research/records/` (40 arquivos, todos validam). Retomar cada agente (SendMessage) ou refazer o lote pulando ids que já têm arquivo.
- Decisões do mantenedor: commit, push e PR liberados (PR 1); merge só ao fim, após verificação independente; ofuscação óbvia de e-mail ("(arroba)") aceita; neoway/B3 explícito ao usuário; Serpro e operadoras sob o mesmo teste de escopo; seguir até o limite, salvando incrementalmente.

## Decisões anteriores do mantenedor (histórico)
- Commit/push/PR: os briefings divergem (ver RECONCILIATION.md, item 1). O push foi bloqueado pela permissão do ambiente; aguardando decisão. Só existe o commit local das etapas 0 e 1.

## Próximas etapas
4 consolidação; 5 verificação independente; 6 entregáveis; 7 fechamento.

## Estado em 2026-12-03

Etapas 1 a 6 concluídas: 71 `confirmed`, 83 candidatos (48 `probable`, 35 `unverified`), 10 `excluded`. Falta apenas a revisão final do PR #1 e o merge, autorizado pelo usuário, depois da verificação independente. Ver `docs/RESEARCH_REPORT.md`.

Pendências para o lançamento: segunda leitura humana dos `confirmed` com ressalvas (ver `docs/METHODOLOGY.md`) e limpeza do histórico do git, que o responsável pelo projeto fará antes de publicar.
