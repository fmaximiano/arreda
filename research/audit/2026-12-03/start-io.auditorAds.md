# Auditoria start-io (auditorAds, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal | Sustenta / contradiz |
|---|---|---|---|---|
| https://www.start.io/policy/privacy-policy/ | 2026-12-03 | sim (101 mil caracteres; últimos 1.363 não lidos) | "Start.io Inc.; 584 Broadway St. 12th Floor Suite 1206 New York, NY, 10012" / "Start.io may be a controller or processor of your personal data, dependent on the way data is collected" / "if you download an app, which our Start.io SDK is installed or embedded in" / "To opt-out, you will need your "Advertising ID."" / "Please be sure to include your name, address and email address in any correspondence to us" | Identidade, papel (controladora ou operadora conforme a coleta), titulares abrangidos (usuários de apps de terceiros com o SDK) e dados exigidos. Política "Last update: July 1, 2025" (metadados 2026-04-27). Não menciona Brasil, LGPD nem América Latina; cita EEA, UK, CCPA, COPPA e "other territories". |
| idem (seção de compartilhamento) | 2026-12-03 | sim | "third parties which run or operate their own data bases, solutions or platforms which may act as "controllers" of data" / "Once we share your data with a third party, the data becomes subject to that third-party privacy practices." | Sustenta entrega a terceiros que se tornam controladores; limita o alcance do pedido ao que a Start.io ainda detém. |
| https://www.start.io/policy/data-licensing-transfer-terms/ | 2026-12-03 | sim | "These Data Licensing and Transfer Terms (the "Terms") are a binding agreement between Start.io Inc." / "including personal data, pseudonymous data, device or advertising identifiers, location-related data," | Fonte primária decisiva: o dado licenciado ao cliente inclui identificadores de publicidade e localização, isto é, entrega individualizável (não mera ativação). Cita GDPR, UK GDPR e leis estaduais dos EUA, não a LGPD. |
| https://www.start.io/device-based-audience/ | 2026-12-03 | sim | "Custom segments are delivered directly to the DSP of your choice" / "Start.io's data is sourced directly through its own SDK, integrated across thousands of mobile apps" | Entrega de segmentos a plataformas do cliente; fonte externa (SDK em apps de terceiros). Página não cita Brasil. |
| https://www.start.io/audience/news-and-current-events-enthusiasts-in-brazil | 2026-12-03 | sim | "News and Current Events Enthusiasts in Brazil" / "Updated: 07-2026" / "Activate this audience and access hundreds of user segments, each containing millions of active consumers" | Oferta atual de audiência de pessoas no Brasil (tamanho declarado 49.038.521; operadoras Claro, Vivo, Tim). |
| https://www.start.io/audience/browser-app-users-in-sao-paulo | 2026-12-03 | sim | "Browser App Users in Sao Paulo" / "Updated: 07-2026" | Confirma ev10. A página mostra estatística agregada; a ativação leva ao portal. |
| Busca site:start.io (resultados) | 2026-12-03 | n/a | n/a | Dezenas de páginas de audiência "in Rio de Janeiro" e "in Brazil" (apenas localização; o conteúdo lido foi o das duas páginas acima). |
| https://www.start.io/llms.txt | 2026-12-03 | sim | "Headquartered in New York with offices in Tel Aviv, Beijing, the U.K., Ukraine, Poland, and India." | Nenhum escritório no Brasil ou LATAM; nenhuma aquisição ou mudança societária além do rebranding (2022). |
| https://partner-directory.liveramp.com/partners/start-io.md | 2026-12-03 | sim | "Regions: US, APAC" | Terceiro (secundário). Não cita Brasil; não contradiz a oferta da própria Start.io. |

## 2. Avaliação A

- Identidade: **atendido** (Start.io Inc., Nova York; política e termos).
- Oferta atual relacionada ao Brasil: **atendido, com ressalva**. A própria empresa oferece, com atualização 07-2026, audiências de pessoas no Brasil (país, São Paulo, Rio de Janeiro) com botão de ativação. Não há entidade, CNPJ, escritório, parceiro brasileiro declarado nem menção à LGPD. O critério pede oferta que abranja pessoas no Brasil, e isso está demonstrado por fonte primária; a ausência de operação local é relevante para o destinatário (B), não para o enquadramento. Página comercial não prova o funcionamento, mas prova a oferta.
- Pessoas físicas identificáveis: **atendido** (ID de publicidade, IP, localização).
- Fontes externas: **atendido** (SDK em apps de terceiros, RTB, parceiros).
- Disponibilização individualizável: **atendido**. Diferentemente de vivo-ads e tim-ads, não é ativação interna: os termos de licenciamento incluem "device or advertising identifiers, location-related data", a política fala em "share, license, sell" a Data Partners que atuam como controladores, e os segmentos são entregues ao DSP do cliente.

## 3. Avaliação B

- PJ: Start.io Inc. (EUA), controladora para dados do SDK e da rede; pode atuar como operadora em parte do tratamento. Clientes e Data Partners que recebem os dados passam a controladores próprios.
- Canal: dpo@start.io e privacy@start.io (direitos), privacy@start.io (opt-out), página Do Not Sell (não lida), support@start.io. São canais de privacidade, não comerciais.
- Não usuários: a política se dirige a quem baixou um app de terceiro com o SDK, ou seja, a não clientes da Start.io. Não há restrição territorial; os direitos são "subject to and in accordance with the laws apply to you". Não reconhece a LGPD expressamente, embora a LGPD alcance o tratamento de dados coletados no Brasil (art. 3º).
- Dados exigidos: Advertising ID do dispositivo (opt-out); nome, endereço e e-mail na correspondência ao DPO. Sem selfie, documento ou login. Fornecer o Advertising ID é proporcional, mas o titular precisa saber obtê-lo e cada dispositivo é um pedido.
- Riscos: atendimento em inglês; ausência de menção à LGPD; dados já repassados a Data Partners e DSPs ficam sujeitos às práticas desses terceiros (a política diz pedir a eles que repliquem); arquivos mantidos por "platform technical design limitation".

## 4. Classificação

Anterior: confirmed. Recomendada: **confirmed** (mantida). O critério Brasil fica sustentado pela oferta da própria empresa, agora reforçada por página de audiência nacional atualizada em 07-2026; a entrega individualizável fica sustentada pelos termos de licenciamento.

## 5. Resultado operacional

**ready, com ressalvas**: canal de privacidade oficial, voltado a usuários de apps de terceiros (não clientes), sem exigência desproporcional; ressalvas sobre LGPD não reconhecida, idioma, necessidade do Advertising ID e alcance limitado sobre dados já repassados. Não testado. Próxima providência: ler a página Do Not Sell e a lista de Data Partners; orientar o titular a incluir o Advertising ID e citar a LGPD.

## 6. Correções propostas ao registro

- Nova evidência ev13: url https://www.start.io/policy/data-licensing-transfer-terms/; title "Data Licensing and Transfer Terms | Start.io"; source_type terms_of_use; excerpt "including personal data, pseudonymous data, device or advertising identifiers, location-related data,"; supports [third_party_delivery, natural_persons, personal_data_types].
- Nova evidência ev14: url https://www.start.io/audience/news-and-current-events-enthusiasts-in-brazil; title "News and Current Events Enthusiasts in Brazil | Start.io"; source_type official_website; excerpt "Activate this audience and access hundreds of user segments, each containing millions of active consumers"; note "Página atualizada em 07-2026; audience size 49.038.521; operadoras Claro, Vivo, Tim."; supports [brazil_operations, products].
- Nova evidência ev15: url da política; source_type privacy_policy; excerpt "Start.io may be a controller or processor of your personal data, dependent on the way data is collected"; supports [notes].
- privacy.channels[0].scope: acrescentar "Política dirigida a quem baixou app de terceiro com o SDK (não clientes da Start.io); sem restrição territorial nem menção à LGPD."; requires_identity_verification permanece true; notes: "A política pede nome, endereço e e-mail na correspondência e o Advertising ID para opt-out."
- privacy.identity_verification_requirements: "Advertising ID do dispositivo para opt-out; nome, endereço e e-mail na correspondência ao DPO."
- rationale: citar ev13 e ev14 para third_party_delivery e brazil_operations; manter a ressalva de ausência de entidade brasileira.
- notes: registrar que a política tem "Last update: July 1, 2025" e que não há escritório no Brasil/LATAM (ev8).

## 7. Fontes inacessíveis e limitações

Página Do Not Sell e lista de Data Partners não lidas. Final da política (1.363 caracteres) não lido. Retorno do WebFetch sobre o prazo de 14 dias foi inconsistente entre leituras (verificação de identidade x atendimento); não usar esse prazo sem raw_text_match. Nenhuma instrução suspeita nas páginas.
