# Fila de investigação (histórico da primeira rodada)

> **Registro histórico da pesquisa original.** Não usar os critérios legados de inclusão para novas decisões informativas. Aplicar a [metodologia vigente](../docs/METHODOLOGY.md), a [política por canal](../docs/CONTACT_POLICY.md) e a [norma de privacidade](../docs/PRIVACY.md); migrar o contrato antes de alterar registros.

Gerada a partir de `research/discovery.jsonl` (campo `candidate_id`). A investigação inicial dos lotes foi encerrada em 2026-12-03, com registros distribuídos entre confirmados, candidatos e excluídos. **Concluído** descreve o processamento do lote, não a comprovação de todas as entidades nem a disponibilidade de canais adequados para envio. As pendências atuais estão em `research/STATUS.md` e `docs/REVIEW_QUEUE.md`.

| Lote | Grupo | Candidatas (ids) | Status |
|---|---|---|---|
| L1 | Birôs de crédito | serasa-experian, equifax-boa-vista, spc-brasil, quod | concluído |
| L2 | Agregação e consulta | bigdatacorp, assertiva, neoway, uplexis | concluído |
| L3 | Prospecção e antifraude | econodata, speedio, leads2b, clearsale, konduto | concluído |
| L4 | Publicidade | navegg, epsilon, criteo | concluído |
| L5 | Consulta cadastral / localização (BR) | procob, credilink, previnity, direct-data, ph3a, shiftdata, think-data | concluído |
| L6 | APIs de consulta por CPF (BR) | data-stone, credify, fontedata, idcerberus, dabra, konsulte, up-consultas | concluído |
| L7 | APIs e hubs de consulta (BR) | api-brasil, cpf-cnpj, cpfhub, hub-do-desenvolvedor, infosimples | concluído |
| L8 | Localização de devedores e investigação | localize, datafour, pgmais, leme-forense, edossie, sismix, hunter, locacheck, relinq-score, risk-money, unit4-intouch | concluído |
| L9 | Mailing B2C (1) | data-mailing, marketdata, contatus, contact-pro, telekall, infortexto, help-data, veles | concluído |
| L10 | Mailing B2C (2) | base-mailing, personale, ged-leads, ananda-mailing, fg-mailing, midia-mundial, telek, data-base-brasil | concluído |
| L11 | Prospecção B2B estrangeira | apollo-io, lusha, zoominfo, snov-io, clearbit, forager, leadgenius | concluído |
| L12 | Prospecção B2B (BR, 1) | ramper, prospectei, capturama, casa-dos-dados, cnpj-biz, empresaqui, driva, cortex | concluído |
| L13 | Prospecção B2B (BR, 2) | prospecta, prospecto, kaptto, dataseek, wivo, fulgurite, nock, leadeasy, leadfinder | concluído |
| L14 | Identidade e antifraude (BR) | idwall, unico, certta, allowme, brscan, serpro, netrin | concluído |
| L15 | Risco e identidade (estrangeiras) | lexisnexis-risk, transunion, mastercard-ekata, incode, sumsub, didit, oscilar | concluído |
| L16 | Background check | guep, hireright, first-advantage, checkr, hs-prevent, sherlocker | concluído |
| L17 | Dados judiciais e compliance | escavador, jusbrasil, judit, tramitafind, alude, auto-crivo, advice-compliance | concluído |
| L18 | Audiência e DMP | tail, retargetly, opl-digital, social-miners, liveramp, acxiom, eyeota | concluído |
| L19 | Mensuração e redes de anúncio | nielsen, comscore, kantar-ibope-media, similarweb, taboola, teads, start-io | concluído |
| L20 | Telecom, varejo e localização | incognia, kido-dynamics, claro, tim-ads, vivo-ads, rd-ads, stix, carrefour-brasil | concluído |
| L21 | Diversos | n-share-wifi-experience, engage-hub, mosaic-ai, economapas, zipcode, oneblinc, faciap-bcf, cacb-ac-protesto, nuclea | concluído |
| L22 | Veículos, marketplaces e outros | consulta-de-placa, vistocar, zyla-labs, techsalerator, brazilayer, nfe-io, totvs | concluído |
| L23 | Grupos estrangeiros (consolidação) | experian, equifax | consolidado com L1 (sem investigação separada) |

Ordem de prioridade: L5, L9, L8, L14, L18, L20, L6, L11, L12, L16, L17, L15, L10, L7, L13, L19, L21, L22.

A prioridade de trabalho agora é a revisão operacional dos achados duvidosos, não a reabertura integral destes lotes. A futura investigação dos `probable` e `unverified` deve ser programada em rodada própria.
