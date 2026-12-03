# Fila de investigação

Gerada a partir de `research/discovery.jsonl` (campo `candidate_id`). Cada lote vai para um pesquisador. Status: `pendente`, `em andamento`, `concluído`, `interrompido`.

| Lote | Grupo | Candidatas (ids) | Status |
|---|---|---|---|
| L1 | Birôs de crédito | serasa-experian, equifax-boa-vista, spc-brasil, quod | concluído |
| L2 | Agregação e consulta | bigdatacorp, assertiva, neoway, uplexis | concluído |
| L3 | Prospecção e antifraude | econodata, speedio, leads2b, clearsale, konduto | concluído |
| L4 | Publicidade | navegg, epsilon, criteo | concluído |
| L5 | Consulta cadastral / localização (BR) | procob, credilink, previnity, direct-data, ph3a, shiftdata, think-data | em andamento (agente sonnet, só os ids sem arquivo) |
| L6 | APIs de consulta por CPF (BR) | data-stone, credify, fontedata, idcerberus, dabra, konsulte, up-consultas | pendente |
| L7 | APIs e hubs de consulta (BR) | api-brasil, cpf-cnpj, cpfhub, hub-do-desenvolvedor, infosimples, mega-consultas, consultacpfecnpj, antifraude-brasil | pendente |
| L8 | Localização de devedores e investigação | localize, datafour, pgmais, leme-forense, edossie, sismix, hunter, locacheck, relinq-score, risk-money, unit4-intouch | em andamento (agente sonnet, só os ids sem arquivo) |
| L9 | Mailing B2C (1) | data-mailing, marketdata, contatus, contact-pro, telekall, infortexto, help-data, veles | em andamento (agente sonnet, só os ids sem arquivo) |
| L10 | Mailing B2C (2) | base-mailing, personale, ged-leads, ananda-mailing, fg-mailing, midia-mundial, telek, data-base-brasil | pendente |
| L11 | Prospecção B2B estrangeira | apollo-io, lusha, zoominfo, snov-io, clearbit, forager, leadgenius | pendente |
| L12 | Prospecção B2B (BR, 1) | ramper, prospectei, capturama, casa-dos-dados, cnpj-biz, empresaqui, driva, cortex | pendente |
| L13 | Prospecção B2B (BR, 2) | prospecta, prospecto, kaptto, dataseek, wivo, fulgurite, nock, leadeasy, leadfinder | pendente |
| L14 | Identidade e antifraude (BR) | idwall, unico, certta, allowme, brscan, serpro, netrin | em andamento (agente sonnet, só os ids sem arquivo) |
| L15 | Risco e identidade (estrangeiras) | lexisnexis-risk, transunion, mastercard-ekata, incode, sumsub, didit, oscilar | pendente |
| L16 | Background check | guep, hireright, first-advantage, checkr, hs-prevent, sherlocker | pendente |
| L17 | Dados judiciais e compliance | escavador, jusbrasil, judit, tramitafind, alude, auto-crivo, advice-compliance | pendente |
| L18 | Audiência e DMP | tail, retargetly, opl-digital, social-miners, liveramp, acxiom, eyeota | em andamento (agente sonnet, só os ids sem arquivo) |
| L19 | Mensuração e redes de anúncio | nielsen, comscore, kantar-ibope-media, similarweb, taboola, teads, start-io | pendente |
| L20 | Telecom, varejo e localização | incognia, kido-dynamics, claro, tim-ads, vivo-ads, rd-ads, stix, carrefour-brasil | em andamento (agente sonnet, só os ids sem arquivo) |
| L21 | Diversos | n-share-wifi-experience, engage-hub, mosaic-ai, economapas, zipcode, oneblinc, faciap-bcf, cacb-ac-protesto, nuclea | pendente |
| L22 | Veículos, marketplaces e outros | consulta-de-placa, vistocar, zyla-labs, techsalerator, brazilayer, nfe-io, totvs | pendente |
| L23 | Grupos estrangeiros (consolidação) | experian, equifax | consolidar com L1 (não investigar à parte) |

Ordem de prioridade: L5, L9, L8, L14, L18, L20, L6, L11, L12, L16, L17, L15, L10, L7, L13, L19, L21, L22.
