# Relatório da primeira rodada de pesquisa

Data: 2026-12-03.

## Totais

> Números da primeira rodada, preservados como registro histórico. Após a auditoria substantiva de 2026-12-03 ([`OPERATIONAL_REVIEW.md`](OPERATIONAL_REVIEW.md)), o catálogo tem 67 `confirmed`, 52 `probable`, 35 `unverified` e 10 `excluded`; entre os `confirmed`, 50 têm canal `official`.

| Item | Quantidade |
|---|---|
| Pistas distintas descobertas | 173 |
| Entidades registradas (após fusões) | 164 |
| `confirmed` (em `brokers.json`, evidência toda verificada) | 71 |
| `probable` | 48 |
| `unverified` | 35 |
| `excluded` | 10 |

Pistas que não viraram registro: 4 (identidade não verificável ou já cobertas por outro registro: Experian e Equifax, grupos estrangeiros consolidados em `serasa-experian` e `equifax-boa-vista`; FonteData consolidada em `dabra`; um site de consulta veicular sem identificação). Cinco marcas absorvidas viraram aliases (ClearSale, AllowMe, BrScan → `serasa-experian`; Konduto → `equifax-boa-vista`; DataFour → `unit4-intouch`).

Das entidades registradas, 14 constavam da lista inicial do projeto; as demais são novas desta rodada (descobertas por mercado, buscas, projetos de referência, imprensa, registros internacionais, rastro em políticas e pistas de investigação).

## Distribuição dos `confirmed`

Por categoria (um registro pode ter várias):

| Categoria | Registros |
|---|---|
| `data_enrichment` | 33 |
| `background_check` | 31 |
| `data_aggregation` | 31 |
| `fraud_prevention` | 31 |
| `lead_generation` | 23 |
| `people_search` | 22 |
| `credit_intelligence` | 21 |
| `consumer_profiling` | 11 |
| `debt_collection` | 10 |
| `mailing_lists` | 8 |
| `advertising` | 8 |
| `data_marketplace` | 4 |
| `market_intelligence` | 3 |

Por identificador principal (como a empresa localiza pessoas):

| Identificador | Registros |
|---|---|
| `cpf` | 43 |
| `name` | 30 |
| `email` | 14 |
| `phone` | 14 |
| `other` | 9 |
| `biometrics` | 7 |
| `birth_date` | 6 |
| `cookie_id` | 5 |
| `advertising_id` | 5 |
| `vehicle_plate` | 4 |
| `hashed_email` | 4 |
| `address` | 4 |
| `device_id` | 3 |
| `hashed_phone` | 1 |

Publicidade e audiência indexam por cookie, ID de publicidade ou e-mail com hash, não por CPF: o titular precisará informar esses dados no requerimento.

## Canais de privacidade

| Status | `confirmed` (71) | candidatos (83) |
|---|---|---|
| `official` | 54 (76%) | 22 |
| `pending` | 14 | 57 |
| `not_found` | 3 | 4 |

Tipos de canal nos `confirmed`: email (45), form (19), other (11), portal (10). A maioria dos candidatos está `pending` porque a busca de canais só foi feita nos registros investigados.

## Verificação independente

Das 659 evidências dos registros `confirmed` ao fim da investigação, 654 passaram na releitura automática da URL e 5 foram conferidas à mão (HTML com quebras de linha, JSON com chaves não adjacentes, e-mail ofuscado pelo Cloudflare); todas passaram. A verificação confere o trecho literal contra a página, não a interpretação do pesquisador sobre o que ele prova. Essa segunda leitura, sobre os critérios, foi feita por revisão dos registros com pendências conhecidas e resultou em três rebaixamentos de `confirmed` para `probable`:

- `tim-ads`: não está claro se o anunciante recebe dado individualizado ou só relatórios.
- `didit`: fonte externa da verificação sem documento no Brasil não nomeada.
- `zoominfo`: cobertura de contatos no Brasil não declarada em fonte primária.

Ficaram como `confirmed` com ressalvas registradas em `pending_checks` (por exemplo, Incode, Sumsub, Start.io, LiveRamp, Taboola e Vivo Ads, que atuam no Brasil sem entidade brasileira ou CNPJ localizado ou com canal de titulares não lido). A releitura das regras de escopo por revisor humano continua recomendada para esses casos.

## Serviços ilegais ou não identificáveis (contagem agregada)

Sem nomes e sem acesso: cerca de 5 a 6 serviços distintos de consulta por CPF, painéis ou bots foram vistos em 7 ocorrências na frente de mercado; 3 pistas adicionais de consulta por CPF e 1 de consulta veicular sem identificação do responsável foram descartadas. Três serviços de mailing sem identificação (não necessariamente ilegais) viraram `unverified`. Os demais pesquisadores relataram 0.

## Exclusões

Dez entidades: Acxiom (oferta para o Brasil só por marketplace de terceiros), Engage Hub, Kido Dynamics (estatística anônima), MarketData (processa base do cliente), N Share Wi-Fi (oferta encerrada), Similarweb, Social Miners (encerrada), Teads, Telekall (site desativado segundo a ANPD) e TOTVS (software, operadora). Cada uma com `exclusion_reason` e evidência.

## Lacunas

- A saturação não foi atingida formalmente nas frentes de pesquisa oficial e de rastro em políticas (os pesquisadores pararam com 47 e 71 pistas). Há 83 candidatos aguardando investigação ou prova.
- 35 `unverified` são registros mínimos, sem evidência, que dependem de investigação.
- Portais bloqueados por Cloudflare, Incapsula e Akamai, páginas só com JavaScript e a lista do BCB não foram lidos por script.
- Alguns portais de titulares de grandes birôs e de operadoras não puderam ter funcionamento e requisitos de acesso verificados quando exigiam JavaScript; os status dos respectivos registros refletem as evidências de cada canal.
- O e-mail de contato de alguns registros veio mascarado e foi tratado como `pending`.
- A conferência de que cada canal funciona (entrega, resposta, escopo para não clientes) não foi feita e não deve ser automática.

## Fontes promissoras não exploradas

Frentes que pararam antes da saturação (pesquisa oficial e rastro em políticas), a lista de gestores de bancos de dados do Banco Central lida em navegador (a página depende de JavaScript) e os registros estrangeiros de data brokers, hoje usados só pela descoberta inicial.

## Revisão operacional posterior à pesquisa

A conclusão de 71 registros `confirmed` expressa o **enquadramento documental na definição operacional do arreda**. Não representa 71 destinos prontos para envio, comprovação de posse de dados de qualquer pessoa, nem conclusão sobre legalidade das atividades. Dos 71, 54 tinham canal publicado como `official`, mas a publicação não equivale a teste de atendimento nem assegura abrangência para titulares que não são clientes.

A revisão documental do projeto em 2026-12-03 identificou pendências adicionais a tratar **antes de usar os registros como destinatários**. Exemplos: `consulta-de-placa` (identificação, oferta e canal demandam conferência independente prioritária), `casa-dos-dados` (canal geral não demonstra atendimento a sócios não cadastrados), `infosimples` e `serpro` (papéis de controlador e operador variam conforme produto), `think-data` (exigências extensas de identificação), `vivo-ads` (distinção entre ativação de audiência e disponibilização de dados) e `start-io` (comprovação de operação brasileira e abrangência do canal).

Esses pontos são **achados duvidosos ou pendências de adequação operacional**, não acusações nem reclassificações efetivadas. A relação com prioridades e critérios de saída está em [`REVIEW_QUEUE.md`](REVIEW_QUEUE.md). As contagens deste relatório referem-se à primeira rodada. A auditoria substantiva de 2026-12-03 tratou esses pontos e rebaixou quatro registros; ver [`OPERATIONAL_REVIEW.md`](OPERATIONAL_REVIEW.md).

A proposta de produto é um **pedido inicial único por destinatário**, reunindo acesso e providências de eliminação/oposição quando legalmente cabíveis, em vez de exigir dois envios sucessivos. Ver [`PRODUCT_FLOW.md`](PRODUCT_FLOW.md).

## Atualização de direção do produto em 2026-12-04

A pesquisa e a auditoria permanecem preservadas. Após a auditoria, o catálogo continha 67 `confirmed`, 52 `probable`, 35 `unverified` e 10 `excluded`. A presença no catálogo é independente da aptidão de contato. A política posterior impede recomendar empresas que exijam selfie; Think Data e Serasa Experian ficam sem recomendação pela evidência registrada na auditoria. Os cinco resultados `ready` da auditoria são históricos e devem ser revistos. Esta atualização não altera os dados ou as contagens. Ver [decisões](DECISOES_2026-12-04.md).
