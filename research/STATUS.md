# Status do catálogo v1

**Atualizado em 2026-12-04.** Este arquivo descreve o estado atual. Detalhes e interrupções das sessões anteriores permanecem no histórico de commits, nos briefings e na fila de investigação.

## Pesquisa concluída

- Preparação, schema, descoberta, investigação, consolidação, verificação de evidências e exportação realizadas na primeira rodada.
- Primeira rodada: 71 registros `confirmed`; 48 `probable`; 35 `unverified`; 10 `excluded` (164 entidades registradas).
- Auditoria substantiva de 2026-12-03 sobre as 15 entidades da fila prioritária ([`docs/OPERATIONAL_REVIEW.md`](../docs/OPERATIONAL_REVIEW.md)): quatro rebaixamentos de `confirmed` para `probable` (`consulta-de-placa`, `infosimples`, `vivo-ads`, `taboola`) e três canais de `official` para `pending`. Situação atual: 67 `confirmed`, 52 `probable`, 35 `unverified`, 10 `excluded`.
- 659 trechos de evidências dos `confirmed` conferidos quanto à correspondência textual (654 automaticamente e 5 manualmente). Essa conferência **não** substitui a revisão substantiva do enquadramento, da relação controlador/operador e da adequação dos canais.
- [PR #1](https://github.com/fmaximiano/arreda/pull/1) mesclado na `main` em 2026-12-03. [PR #2](https://github.com/fmaximiano/arreda/pull/2) também mesclado em 2026-12-03.
- Documentação de método, dicionário de dados, fontes e resultados em `docs/`.
- Os lotes originais foram investigados e encerrados nesta rodada, com candidatos e dúvidas remanescentes anotados nos registros e no relatório. A fila histórica está em [`QUEUE.md`](QUEUE.md).

## Pendências antes do uso por titulares

1. Revisão humana dos **achados duvidosos e da aptidão dos canais**: [`docs/REVIEW_QUEUE.md`](../docs/REVIEW_QUEUE.md). A auditoria de 2026-12-03 tratou a fila prioritária e registrou os resultados históricos e as verificações ainda necessárias em [`docs/OPERATIONAL_REVIEW.md`](../docs/OPERATIONAL_REVIEW.md); `consulta-de-placa` ficou como `do_not_contact`. Falta a triagem dos demais `confirmed`.
2. Definição de contrato de dados para a aptidão operacional, separada da classificação documental do catálogo. Qualquer mudança requer atualização coordenada de schema, validador, registros e exportação.
3. Revisão jurídica do **pedido inicial único** e de seus prazos, conforme [`docs/PRODUCT_FLOW.md`](../docs/PRODUCT_FLOW.md).
4. Piloto voluntário e supervisionado para validar funcionamento dos canais e exigências de identidade, **sem envios automáticos de teste**.
5. Validar as condições de segurança e privacidade de cada fluxo conforme o [modelo de ameaças](../docs/THREAT_MODEL.md). O catálogo informativo pode ser lançado independentemente dos fluxos de contato.

## Trabalho futuro

- Retomar investigação dos 52 registros `probable` e 35 `unverified` e as frentes não saturadas, sem sacrificar a qualidade das evidências.
- O mantenedor pretende revisar e, se necessário, limpar o histórico Git **antes do lançamento efetivo da ferramenta**. O repositório já é público; reescrever o histórico não garante retirada de cópias, forks ou caches. Esse trabalho não foi realizado nesta rodada e não há conclusão aqui sobre vazamento.

## Documentos de origem

- [`BRIEF.md`](BRIEF.md) e [`BRIEF_2.md`](BRIEF_2.md): escopo e regras solicitadas.
- [`RECONCILIATION.md`](RECONCILIATION.md): decisões entre instruções divergentes.
- [`docs/RESEARCH_REPORT.md`](../docs/RESEARCH_REPORT.md): números consolidados e lacunas.

## Direção de produto posterior (2026-12-04)

A pesquisa sustenta o catálogo público, acompanhado da proposta de comunicação individual facilitada e de atuação coletiva fundamentada. A nova política impede recomendar empresas que exijam selfie: a auditoria identificou exigência na Think Data e na Central de Ajuda da Serasa Experian; ambas ficam sem recomendação. Os demais resultados `ready` precisam de verificação antes de uso. Não houve alteração automática dos dados, schema ou contagens. A [metodologia](../docs/METHODOLOGY.md) formaliza as regras de operadores e publicidade. A [fila](../docs/REVIEW_QUEUE.md) registra as verificações por produto ainda pendentes.

A próxima entrega de produto é o catálogo público em linguagem acessível. A [visão de produto](../docs/PRODUCT_VISION.md) prevê também assistência individual a denúncias e petições e acompanhamento público das manifestações coletivas. A preparação ocorre no dispositivo por padrão. Envio, tratamento de relatos e qualquer uso de backend dependem de validação conforme a [arquitetura](../docs/ARCHITECTURE.md) e as [decisões](../docs/DECISOES_2026-12-04.md).
