# Metodologia

## Princípios

- Só consulta pública e passiva: leitura de páginas, documentação de API, políticas, termos e registros públicos. Não foram criadas contas, enviados formulários, consultados CPFs nem testadas APIs de consulta. A única consulta pontual permitida foi de CNPJ de empresa (BrasilAPI), para conferir razão social e situação cadastral.
- Nenhum e-mail foi deduzido do padrão do domínio nem copiado de agregadores: um e-mail só entra se aparecer literalmente (após desofuscar "(arroba)", "[at]" ou `data-cfemail`) no `excerpt` da evidência do canal.
- A classificação diz respeito ao enquadramento no escopo, não à legalidade. Descrições são neutras; indícios de práticas ilícitas, quando existem, ficam em `notes`, rotulados e com fonte.
- Serviços ilegais de consulta (painéis, bases vazadas, bots) não foram acessados nem registrados. Só há contagem agregada em `RESEARCH_REPORT.md`.
- "Oficial" descreve a publicação de um canal. Nenhum registro autoriza envio automático de requerimentos.

## Três dimensões independentes

A classificação informativa mede evidência de atuação no mercado de dados; a natureza descreve atividades por produto; a aptidão mede cada canal, finalidade e público conforme [CONTACT_POLICY.md](CONTACT_POLICY.md). Inclusão não comprova ilegalidade, posse de dados de alguém ou adequação de destinatário.

O campo legado `privacy.contact_status = official` comprova publicação, não funcionamento nem aptidão. A auditoria de 03/12 registrou resultados históricos por entidade, sem teste de envio; não convertê-los automaticamente. A verificação automatizada de trechos confirma correspondência literal, não interpretação jurídica.

**Transição de contrato:** arquivos, schema e validador representam a régua estrita histórica. As regras abaixo são a nova norma informativa, a implementar em migração coordenada. Não promover registros nem divulgar novos totais sem revalidação.

## Etapas da pesquisa original (histórico)

1. Estrutura: schema JSON (`schemas/broker.schema.json`), dicionário (`docs/DATA_DICTIONARY.md`) e validador (`scripts/validate_catalog.py`).
2. Descoberta (`research/discovery/*.jsonl`, consolidada em `research/discovery.jsonl`): lista inicial, projetos de referência (só nomes; licenças em `research/discovery/reference_licenses.md`), registros oficiais, imprensa e pesquisa, mercado e rastro em políticas de privacidade.
3. Investigação em 22 lotes, um registro por entidade responsável em `research/records/`, guiada por `research/INVESTIGATION_GUIDE.md`.
4. Consolidação (`research/consolidate.py`): fusão de marcas absorvidas (aliases), pistas sem arquivo viram `unverified` mínimos.
5. Verificação independente (`research/verify_auto.py` e `research/apply_verification.py`): cada URL de evidência dos `confirmed` é reaberta por script e o trecho é comparado ao texto; PDFs passam por `pdftotext`. Falhas do script foram revistas à mão (ver `note` em cada `verification`). Rebaixamentos por escopo foram decididos na revisão.
6. Montagem (`scripts/assemble.py`): só entra em `data/brokers.json` o `confirmed` cuja evidência inteira foi `passed`.

## Critérios informativos vigentes (contrato futuro)

- `confirmed`: identidade verificável, atuação atual relevante no Brasil, dados de pessoas físicas identificadas ou identificáveis e participação material no ecossistema de dados demonstrada por produto/serviço, com fonte primária para a atividade e verificação independente. Não exige simultaneamente fontes externas e entrega a terceiros.
- `probable`: indícios relevantes, evidência insuficiente ou conflito material; explicar lacunas. `unverified`: investigação insuficiente. `excluded`: evidência de ausência de escopo (só PJ sem dados pessoais, estatísticas genuinamente anônimas, oferta encerrada, tratamento incidental comum sem atividade relevante). Falta de prova não justifica exclusão.
- Participação material inclui intermediação, comercialização, consulta, agregação, enriquecimento, identidade, crédito, antifraude, processamento especializado por conta de terceiros, perfilamento e publicidade baseada em dados pessoais, inclusive ativação interna. Não incluir toda empresa que trata dados de empregados ou clientes incidentalmente.
- Descrever por produto a natureza e o papel: broker/intermediário, operador especializado, controlador de base própria, plataforma/ativador de audiência ou outro papel fundamentado; podem coexistir. Intermediação estrita continua exigindo fontes externas e entrega de dados, consultas, perfis ou segmentos individualizáveis a terceiros. Ativação interna com relatórios agregados não prova essa entrega, mas pode comprovar participação informativa. Base própria não é requisito de intermediação.

### Teste factual de papéis

Não aceitar autodeclaração de operador/controlador ou de que não vende dados como conclusão suficiente. Verificar por produto: quem define finalidade e meios essenciais; origem; quem consulta, cruza, reutiliza e compartilha; o que o cliente recebe; base própria, instruções contratuais, ativação externa, enriquecimento, retenção ou reutilização independente. Confrontar política, termos, documentação técnica e outras fontes primárias; registrar divergências e incertezas. Não inferir entrega individualizável de relatórios agregados. Aplicar a operadoras de telecomunicações e varejistas. Não testar consultas com dados reais.

### Migração

Adicionar critérios de evidência de atividade relevante, dimensão de papel/natureza por produto e indicador separado de intermediação estrita. Rever exclusões históricas; atualizar fontes, schema, dicionário, validador, montagem, exportação e registros conjuntamente. Nenhum dado histórico muda nesta revisão. Ver [dicionário](DATA_DICTIONARY.md) e [fila](REVIEW_QUEUE.md).

## Decisões de escopo que merecem leitura crítica

As ressalvas deste bloco integram a pesquisa, não acusações de irregularidade. Uma fila específica de **achados duvidosos e adequação dos canais de titulares** está em [`REVIEW_QUEUE.md`](REVIEW_QUEUE.md). Nenhum desses apontamentos altera automaticamente a classificação atual; a correção dos arquivos canônicos exige revalidação das fontes.

A oferta de dados pessoais republicados de bases públicas também deve ser distinguida da capacidade efetiva de excluir dados que têm origem em obrigações legais ou registros oficiais.

- Casa dos Dados e Empresaqui permanecem `confirmed`: expõem e vendem (planilha e API) o quadro societário por nome de sócio, que é dado pessoal, ainda que republicado da base pública da Receita. Se o projeto decidir que dados públicos republicados sem enriquecimento ficam fora do escopo, os dois devem ser reavaliados.
- Consulta de Placa permanecia `confirmed` na primeira rodada: a recência do CNPJ não é critério de exclusão. Na auditoria de 2026-12-03 foi rebaixada para `probable` por outros motivos (identidade do responsável contraditória entre páginas e origem dos dados de contato não declarada), com resultado operacional `do_not_contact`.
- Advice permanece `confirmed` sem CNPJ confirmado: o CNPJ não é critério de `confirmed`; a identidade vem da política de proteção de dados. A pendência fica em `pending_checks`.
- Incode, Sumsub, Start.io, LiveRamp, Taboola e Vivo Ads eram `confirmed` com ressalvas em `pending_checks` (sem entidade brasileira ou CNPJ localizado, ou canal de titulares não lido). Na auditoria de 2026-12-03, Taboola e Vivo Ads foram rebaixadas para `probable` porque a oferta documentada é ativação de audiência na própria rede, sem entrega de dado individualizável demonstrada; a interpretação histórica está em [`OPERATIONAL_REVIEW.md`](OPERATIONAL_REVIEW.md). Reavaliar participação informativa pela nova régua; a confirmação de intermediação estrita continua pendente onde a fonte for insuficiente.
- O aviso do validador sobre o domínio `epsilon.com` repetido em `epsilon` e `retargetly` é esperado: são entidades distintas, cada uma com CNPJ próprio.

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

Testes negativos feitos na primeira rodada, em cópia temporária de `data/`: um `confirmed` sem evidência e sem produtos, e um canal com e-mail que não consta no `excerpt`, são rejeitados pelo validador (além da divergência do CSV). Repita-os após qualquer mudança no schema ou no validador.

Para atualizar um registro: edite `research/records/<id>.json`, releia as fontes, atualize `last_verified_at` e reexecute a montagem. O `id` nunca muda.

## Política de contato

Aplicar [CONTACT_POLICY.md](CONTACT_POLICY.md); nenhuma classificação informativa autoriza contato.
