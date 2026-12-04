# Auditoria incode (auditorIntl, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (retorno do WebFetch) | Sustenta ou contradiz |
|---|---|---|---|---|
| https://developer.incode.com/general-reference/ekyc-reference-brazil.md | 2026-12-03 | Sim | "Brazil eKYC verification matches submitted individual data against Brazilian government sources of truth." | Sustenta Brasil e fontes externas (ev1). Mas o retorno do eKYC é status de correspondência (exact, nomatch, approximatematch), não os valores da base: é validação, não entrega de dado. |
| idem | 2026-12-03 | Sim | "BR GOVT 1: Verifies submitted data against Brazilian government records associated with the provided tax ID (CPF)." | Sustenta consulta a base governamental por CPF (validação). |
| idem | 2026-12-03 | Sim | "BR Income Verification \| Retrieves employment and estimated income data for a valid CPF." | Confirma ev2 literalmente. Produto que devolve dado individual (por CPF) ao cliente. |
| idem | 2026-12-03 | Sim | "Brazil also supports a separate income verification endpoint that returns employment and income data for a valid CPF." | Sustenta third_party_delivery: endpoint `POST /omni/externalVerification/income` devolve tipo de emprego, setor e faixa de renda. |
| idem | 2026-12-03 | Sim | "Estimated monthly income range in Brazilian Real (R$), based on a statistical prediction model." | Esclarece a natureza do dado de renda: inferência estatística por CPF; fornecedor da base não nomeado (pendência mantida). |
| https://incode.com/privacy-policy | 2026-12-03 | Sim (Last Modified: July 27, 2026) | "Incode Technologies, Inc., including its subsidiaries and affiliates" | Sustenta identidade (ev3). |
| idem | 2026-12-03 | Sim | "when we process personal data on behalf of, and at the direction of, our Customers" (truncado pelo WebFetch) | Papel de operadora na maioria dos serviços. |
| idem | 2026-12-03 | Sim | "please refer to the organization that directed you to Incode's Services." (truncado) | O canal da Incode remete o titular ao cliente quando age como operadora. Limita a utilidade do canal para o titular consultado. |
| idem | 2026-12-03 | Sim | "Inferences or fraud risk pattern signals derived from successful or suspicious identity verification transactions." | Indício de base própria de sinais de fraude (seção 3.1). |
| idem | 2026-12-03 | Sim | "Financial information, such as fraudulent financial activity reported by Customers." | Indício de dados de fraude contribuídos por clientes. |
| idem | 2026-12-03 | Sim | "Government agencies/databases or third-party data providers, such as when we compare your personal data" (truncado) | Confirma ev4 (texto do registro coincide no início). |
| idem | 2026-12-03 | Sim | "may use Incode's [Privacy Inquiry Webform](https://www.incode.com/privacy-inquiries)" (truncado) | CONTRADIZ o registro: o link atual do webform é https://www.incode.com/privacy-inquiries, não https://privacy.incode.com/. |
| idem | 2026-12-03 | Sim | "the identification of the Data Subject, a description of the facts, an address" (seção 9.4, conforme retorno) | Dados exigidos no pedido (já registrado). Não há entidade brasileira, CNPJ nem encarregado na política; único endereço em San Francisco. |
| https://devhub.omnihub.incode.com/features-and-modules/trust-graph-new.md | 2026-12-03 | Sim | "It aggregates risk signals such as biometric reuse,  devices, and behavioral anomalies across a global network of customers." | Rede de fraude entre clientes (Trust Graph). Sem menção ao Brasil. |
| idem | 2026-12-03 | Sim | "...contribute confirmed fraud cases back to the network using the Report Fraud feature..." | Clientes contribuem casos para a rede. |
| idem | 2026-12-03 | Sim | "...while preserving user privacy through fully anonymized insights." | A empresa afirma que os insights são anonimizados; resposta da API traz traceId/candidateId e status, sem dado bruto no exemplo. Não demonstra entrega de dado pessoal identificado a terceiros. |
| https://incode.com/platform/trust-graph | 2026-12-03 | Sim | "Privacy-preserving trust network" | Página comercial; não descreve mecanismo nem Brasil. |
| https://startups.com.br/negocios/ma/ma-no-vale-incode-adquire-metamap-para-ganhar-escala/ (imprensa) | 2026-12-03 | Sim | "Com escritório em São Paulo desde outubro do ano passado" | Indício secundário (2024) de presença no Brasil; também registra aquisição da MetaMap (jun/2024). Não serve como prova. |
| https://www.incode.com/privacy-inquiries | 2026-12-03 | Não (robots_disallowed) | n/a | Canal não lido. |
| https://privacy.incode.com/ | 2026-12-03 | Não (robots_disallowed) | n/a | URL registrada não verificável e não é mais a linkada pela política. |
| https://brasilapi.com.br/api/cnpj/v1/52810625000112 | 2026-12-03 | Não (robots_disallowed) | n/a | Tentativa de checar CNPJ citado por agregador em busca; não confirmado (e não há fonte da empresa ligando esse CNPJ à Incode). |

## 2. Avaliação A (enquadramento)

- Identidade: atendido (política, ev3). Vínculo com entidade no Brasil: não demonstrado.
- Atuação no Brasil (oferta atual): atendido por documentação de API específica do Brasil, atual (ev1, ev2). Página de API é mais que página comercial, mas não prova volume de uso.
- Pessoas físicas: atendido (CPF, nome, nascimento, renda).
- Fontes externas: atendido para o eKYC (bases governamentais) e ev4. Fonte dos dados de renda: não demonstrada (modelo estatístico, fornecedor não nomeado).
- Entrega individualizável a terceiros: atendido apenas pelo endpoint de renda (devolve tipo de emprego, setor e faixa de renda estimada por CPF a clientes). O eKYC devolve só status de correspondência (validação). Trust Graph: rede entre clientes, declarada anonimizada e sem prova de Brasil; não sustenta entrega de dado identificado.
- Papel: operadora na maior parte; a política não esclarece quem é controlador da inferência de renda devolvida.

## 3. Avaliação B (destinatário)

- PJ: Incode Technologies, Inc. (EUA). Nenhuma entidade brasileira, CNPJ ou encarregado em fonte da empresa.
- Papel: operadora quando atua para clientes (política remete ao cliente); controladora para serviços diretos, melhoria de produto e sinais de fraude.
- Canal: webform "Privacy Inquiry Webform"; URL atual na política é https://www.incode.com/privacy-inquiries; ambas as URLs bloqueadas para leitura automatizada. Não verificado se aceita não usuários nem quais campos pede.
- Abrangência a não usuários: duvidosa. O titular consultado por um banco tende a ser remetido ao cliente.
- Dados exigidos: identificação do titular, descrição dos fatos, endereço; verificação "based on the information we have on file". Possível exigência de biometria não descartada (empresa de biometria), não demonstrada.
- Riscos: canal cujo link mudou; formulário não lido; incerteza de controlador da inferência de renda.

## 4. Classificação

Anterior: confirmed. Recomendada: confirmed (com ressalva). Os cinco critérios têm fonte primária atual, mas a inclusão se apoia essencialmente no endpoint BR Income Verification; o eKYC é validação. Se o projeto decidir que inferência estatística de renda não é "dado obtido de fonte externa", rebaixar para probable.

## 5. Resultado operacional

review_required. Motivos: link do canal registrado diverge do link atual da política; formulário não lido; papel predominante de operadora com remissão ao cliente; sem entidade no Brasil. Próxima providência: abrir https://www.incode.com/privacy-inquiries em navegador (sem enviar), registrar campos exigidos e se há opção para titular de cliente; confirmar quem responde como controlador pela consulta de renda.

## 6. Correções propostas ao registro

- privacy.channels[0].value: de https://privacy.incode.com/ para https://www.incode.com/privacy-inquiries (a política atual linka esta URL); atualizar evidence ev6.note: "O link do texto aponta para https://www.incode.com/privacy-inquiries (política de 27/07/2026)."
- privacy.contact_status: official -> pending, com notes: "Webform linkado pela política mudou de URL e não pôde ser lido; a política remete ao cliente quando a Incode age como operadora; abrangência para titular consultado por cliente não confirmada." (channels fica vazio, conforme dicionário.)
- rationale: explicitar que entrega a terceiros decorre do endpoint de renda (ev2) e que o eKYC (ev1) devolve só status de correspondência.
- Nova evidência ev7: url https://developer.incode.com/general-reference/ekyc-reference-brazil.md, title "Incode, eKYC Brasil (documentação)", source_type api_docs, excerpt "Estimated monthly income range in Brazilian Real (R$), based on a statistical prediction model.", supports ["personal_data_types", "data_sources"], note "Natureza inferida do dado de renda; fornecedor não nomeado."
- Nova evidência ev8 (contexto, não critério): url https://devhub.omnihub.incode.com/features-and-modules/trust-graph-new.md, title "Incode, Trust Graph (documentação)", source_type api_docs, excerpt "It aggregates risk signals such as biometric reuse,  devices, and behavioral anomalies across a global network of customers.", supports ["products"], note "Rede de sinais de fraude entre clientes; declarada anonimizada; sem menção ao Brasil."
- notes: acrescentar "Indício (imprensa, 2024): escritório em São Paulo e aquisição da MetaMap; não usado como evidência."
- pending_checks: acrescentar "Confirmar controlador da consulta BR Income Verification e se o canal atende titulares consultados por clientes." e "Verificar se o Trust Graph opera com dados de pessoas no Brasil."

## 7. Inacessíveis e limitações

Webform (ambas URLs) e BrasilAPI bloqueados por robots. O WebFetch truncou alguns trechos em 125 caracteres (marcados). Não foram testadas APIs nem enviado formulário.
