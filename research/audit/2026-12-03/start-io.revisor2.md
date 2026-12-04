# Segunda avaliação start-io (revisor2, 2026-12-03)

Método: li o registro (research/records/start-io.json), dicionário, metodologia e fila de revisão; reli as fontes primárias por WebFetch; só depois li start-io.auditorAds.md e confrontei (seção 8).

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal | Sustenta ou contradiz |
|---|---|---|---|---|
| https://www.start.io/policy/privacy-policy/ | 2026-12-03 | sim (101 mil caracteres; 1.363 finais não lidos) | "Please be sure to include your name, address and email address in any correspondence to us so that" ... "we can respond to your inquiry in a timely manner." | Seção 16 (DPO, dpo@start.io). O pedido de nome, endereço e e-mail é uma orientação genérica para correspondência, justificada pela resposta, não um requisito de verificação. "Last update: July 1, 2025". |
| idem, seção 8 | 2026-12-03 | sim | "To opt out, you will need to provide your Advertising ID." | Opt-out exige o ID de publicidade; a política ensina a obtê-lo no Android (Configurações, Anúncios) e, no iOS, remete a apps de terceiros ("Get My IDFA"). |
| idem, seção 9 | 2026-12-03 | sim | "We may have to communicate with you in order to process your Request, including to verify your identity." | Verificação possível, sem exigir documento, selfie ou login. Direitos "subject to and in accordance with the laws apply to you" (sem restrição territorial expressa). |
| idem, papel | 2026-12-03 | sim | "When we are in a position of a processor of your data, we will exercise the above rights" ... "if we receive a request from the data controller without validating your identity." | Em parte do tratamento a Start.io se declara operadora; no SDK e na rede, controladora. Controladora nomeada: Start.io Inc., Nova York (retorno do WebFetch). Sem Brasil, LGPD, América Latina nem representante. |
| https://www.start.io/do-not-sell-or-sharemy-personal-information/ | 2026-12-03 | sim | "Please provide your Advertising ID*" / "Leave us a message with your email and we'll get back to you." | Formulário de opt-out que exige apenas o ID de publicidade; e-mail só para mensagem; sem nome, endereço, CAPTCHA ou login; não restrito à Califórnia (só a linha telefônica é para Califórnia). Canal mais proporcional que o e-mail ao DPO. |
| https://www.start.io/policy/data-licensing-transfer-terms/ | 2026-12-03 | sim ("Last update: October 11, 2026") | "device or advertising identifiers" (na definição de Licensed Data, seção 1.1) | Fonte primária atual: o dado licenciado a clientes inclui identificadores de dispositivo e publicidade; uso em forma identificável para publicidade direcionada (seção 3.1). Lei de Nova York; LGPD não citada (só GDPR, UK GDPR, EUA). |
| https://www.start.io/audience/browser-app-users-in-sao-paulo | 2026-12-03 | sim ("Updated: 07-2026") | "Activate this audience and access hundreds of user segments" | Oferta atual de audiência de pessoas em São Paulo (1.754.902; operadoras Claro, Tim, Vivo). Confere ev10. |
| https://www.start.io/device-based-audience/ | n/a | não relida | n/a | ev5 a ev7 aceitos com base na verificação anterior e no auditorAds. |
| Busca "start.io LGPD Brasil" | 2026-12-03 | n/a | n/a | Nenhum resultado da empresa sobre LGPD ou entidade brasileira. |

## 2. Avaliação A

- Identidade: atendido (Start.io Inc.; política e termos).
- Oferta atual que abrange pessoas no Brasil: atendido. Páginas de audiência da própria empresa, atualizadas em 07-2026, oferecem ativação de usuários em São Paulo e no Brasil. O critério do dicionário é "Oferta atual que abrange pessoas no Brasil", não presença local; a falta de entidade brasileira não afasta o enquadramento.
- Pessoas físicas identificáveis: atendido (ID de publicidade, IP, localização).
- Fontes externas: atendido (SDK em apps de terceiros, RTB, parceiros; ev2, ev7).
- Disponibilização individualizável: atendido, e mais forte do que o registro mostra: os termos de licenciamento (out/2026) incluem identificadores de dispositivo e publicidade no dado licenciado, além de "share, license, sell" na política (ev4) e entrega ao DSP do cliente (ev6). Não é estatística agregada nem mera ativação.

## 3. Avaliação B

- PJ: Start.io Inc. (EUA), controladora do dado do SDK e da rede; os Data Partners e clientes que recebem o dado viram controladores próprios, e a política diz que, depois de compartilhado, o dado fica sujeito às práticas deles.
- Canais: (a) formulário Do Not Sell or Share (só ID de publicidade) para opt-out de venda e compartilhamento; (b) dpo@start.io e privacy@start.io para acesso, eliminação, oposição, portabilidade e correção. São canais de privacidade dirigidos a usuários de apps de terceiros, isto é, a não clientes da Start.io.
- Pergunta 2a, proporcionalidade de nome, endereço e e-mail: o dado é indexado por ID de publicidade; nome e endereço postal não servem para localizar registros e não são exigidos como condição (a frase é "so that we can respond"). O e-mail é necessário para a resposta. Pedir endereço é excessivo pelo princípio da necessidade (LGPD art. 6º, III), mas não é exigência desproporcional no sentido do brief (documento, selfie, login). Orientação: enviar ID de publicidade e e-mail; nome opcional; não fornecer endereço salvo pedido justificado. Para opt-out, preferir o formulário, que pede só o ID.
- Pergunta 2b, uso efetivo por titular brasileiro: possível, com barreiras práticas: (i) inglês; (ii) o titular precisa obter o ID de publicidade, simples no Android e difícil no iOS (a política remete a apps de terceiros; com o ATT muitos IDFA nem são compartilhados); (iii) um pedido por dispositivo e por ID, e IDs redefinidos não cobrem dados antigos; (iv) o titular não tem como saber se a Start.io tem dados dele; (v) dados já licenciados a Data Partners e DSPs não são alcançados pelo pedido; (vi) arquivo mantido por "limitação técnica", segundo a política, sem uso posterior. Nenhuma dessas barreiras indica dúvida sobre identidade, legitimidade ou segurança.
- Pergunta 2c, LGPD e entidade no Brasil: a ausência de menção à LGPD e de entidade brasileira não cria dúvida material sobre o destinatário: a controladora é nomeada, o canal é de privacidade, sem restrição territorial, e a LGPD alcança o tratamento de dados coletados no Brasil (art. 3º). Ela afeta a exequibilidade (não há representante local; ANPD tem alcance prático limitado), o que deve constar como ressalva, não como bloqueio. O critério do brief para review_required é "dúvida material"; a dúvida aqui é sobre resultado, não sobre a quem ou por onde pedir.

## 4. Classificação

Anterior: confirmed. Recomendada: confirmed (mantida), com os termos de licenciamento (out/2026) incorporados como evidência de third_party_delivery.

## 5. Resultado operacional

ready, com ressalvas (não testado). Ressalvas a exibir: canal em inglês, sem reconhecimento da LGPD nem entidade no Brasil; exige o ID de publicidade (instruções para Android e iOS); cobrir só o dado ainda em poder da Start.io; enviar apenas ID de publicidade e e-mail. Próxima providência: registrar o formulário Do Not Sell como canal opt_out; ler os 1.363 caracteres finais da política; ler a lista de Data Partners se publicada.

## 6. Correções propostas ao registro

- Nova evidência: url https://www.start.io/do-not-sell-or-sharemy-personal-information/; title "Do Not Sell or Share My Personal Information | Start.io"; source_type official_website; excerpt "Please provide your Advertising ID*" (conferir literalidade com raw_text_match); supports [privacy_channel].
- Novo canal em privacy.channels: type form (ou web_form conforme o schema), value a URL acima, purposes [opt_out], requires_identity_verification false, requires_login false, preferred true para opt-out, notes "Exige só o ID de publicidade; sem restrição territorial declarada; em inglês."
- Nova evidência: url https://www.start.io/policy/data-licensing-transfer-terms/; source_type terms_of_use; excerpt com "device or advertising identifiers" (trecho a conferir); note "Last update: October 11, 2026; lei de Nova York; LGPD não citada."; supports [third_party_delivery, personal_data_types].
- privacy.identity_verification_requirements: "Opt-out: ID de publicidade. Pedidos ao DPO: a política pede nome, endereço e e-mail 'so that we can respond' e pode verificar identidade por contato; sem documento, selfie ou login."
- privacy.channels[0] (dpo@): notes acrescentar "A seção 16 pede nome, endereço e e-mail na correspondência; o endereço não serve à localização do registro (indexado por ID de publicidade)."
- notes: "Política 'Last update: July 1, 2025' sem Brasil nem LGPD; termos de licenciamento de 11/10/2026 citam GDPR, UK GDPR e leis dos EUA."
- REVIEW_QUEUE (quando revisada): a dúvida "presença no Brasil inferida" fica resolvida para o enquadramento (oferta atual de audiências brasileiras em fonte primária); a dúvida de canal fica resolvida com ressalvas.

## 7. Fontes inacessíveis e limitações

Final da política (1.363 caracteres) não lido; página device-based-audience não relida por mim. Trechos via WebFetch, sujeitos a encurtamento; conferir com raw_text_match antes de gravar. Canal não testado (nenhum envio). Nenhuma instrução suspeita nas páginas.

## 8. Confronto com auditorAds

Concordâncias: confirmed; ready com ressalvas; termos de licenciamento como prova decisiva de entrega individualizável; canal voltado a não clientes; ausência de entidade e LGPD é ressalva de destinatário, não de enquadramento.

Divergências e complementos:
1. Formulário Do Not Sell. O auditorAds não o leu. Ele existe, exige só o ID de publicidade e não se restringe à Califórnia: é o canal mais proporcional para opt-out e deveria entrar no registro como canal preferido para esse fim.
2. Nome, endereço e e-mail. O auditorAds registra a exigência como dado requerido sem qualificar. O texto literal é orientação para correspondência ("so that we can respond"), não requisito de verificação; o endereço não é necessário para localizar dados indexados por ID de publicidade. O registro e o produto devem orientar a não enviar endereço, para não fazer o titular entregar mais dados a um broker do que ele já tem.
3. Barreira do iOS. O auditorAds cita "o titular precisa saber obtê-lo"; acrescento que, no iOS, a própria política remete a apps de terceiros para ver o IDFA, o que cria risco de o titular instalar apps de rastreamento para exercer o direito. A orientação do arreda deve indicar o caminho nativo quando existir e não recomendar apps de terceiros.
4. LGPD e entidade no Brasil não justificam review_required: não há dúvida sobre quem é o destinatário nem sobre o canal; há limites de exequibilidade que cabem como ressalva. Posição minoritária possível: se o produto exigir canal que reconheça a LGPD, aí sim review_required, mas isso seria regra nova a registrar na metodologia, aplicável também a outros registros internacionais (incode, sumsub, liveramp, taboola).
