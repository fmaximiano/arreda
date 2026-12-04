# Auditoria tim-ads (auditorAds, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal | Sustenta / contradiz |
|---|---|---|---|---|
| https://timads.digital/ | 2026-12-03 | sim | "Utilizamos +1300 data points TIM para identificar com precisão pessoas, locais e momentos ideais." / "Cada pessoa é um CPF." / "Não temos usuários, temos indivíduos." / "Mensuração 1:1 e insights sobre sua audiência." / "Impacte usuários valiosos em toda a internet com nosso inventário" / "© TIM S/A. Todos os direitos reservados." | Identidade (rodapé com TIM S/A, CNPJ 02.421.421/0001-11 e endereço na Barra da Tijuca), pessoas identificáveis e base indexada por CPF (no tratamento interno). Não diz que o anunciante recebe dado individual. "+ de 500K leads captados" sem detalhe do fluxo. |
| https://timads.digital/files/tim.pdf | 2026-12-03 | sim | "+34 MM de usuários acionáveis e ativos com opt-in" / "Utilize a audiência TIM para oferecer canais externos." / "+1.000 data points disponíveis para clusterização" / "tim.ads@tim.com.br" | Ativação on network e off network. O off network indica uso da audiência em inventário externo, mas o documento não descreve match, IDs ou entrega ao anunciante. tim.ads@tim.com.br é contato comercial. |
| https://timads.digital/politica-de-privacidade.pdf | 2026-12-03 | sim | "A Política Externa de Privacidade da EMPRESA" / "através do email adm@timads.digital" | Política do site (visitantes e leads), sem razão social; não cobre clientes cujos dados formam audiências. Não é canal adequado. |
| https://api.mziq.com/mzfilemanager/v2/d/4c4aa51f-1235-4aa1-8b83-adc92e8dacc3/3cddc718-4d44-cbbc-23db-3271820e203b?origin=2 | 2026-12-03 | sim | "Como a TIM usa Dados Pessoais para direcionar materiais publicitários de terceiros" / "No primeiro caso, em regra não compartilhamos seus Dados com os nossos parceiros." / "E-mail para contato: dpo@timbrasil.com.br" / "A lei autoriza o Tratamento de Dados Pessoais mesmo que Você não seja nosso cliente." / "poderemos pedir o seu documento de identificação e algumas informações," | Política de Privacidade da TIM (atualizada em 31/03/25), hospedada no provedor de RI usado pela TIM. Contraevidência para entrega: em regra não compartilha dados com parceiros na publicidade direcionada; compartilhamento só para produto do parceiro, com consentimento quando exigido. Traz DPO, formulário na Central de Privacidade e abrangência a não clientes. Não cita TIM Ads nem anunciantes, nem traz razão social. |
| https://teletime.com.br/09/11/2026/uol-tim-adds/ | 2026-12-03 | sim | "anunciantes atendidos pelo UOL utilizem os canais de comunicação e os dados da operadora" | Imprensa: o UOL revende a solução; não diz que os dados são entregues ao UOL ou a anunciantes. |
| https://www.mobiletime.com.br/?p=701456 | 2026-12-03 | sim | "de forma anônima na entrega de publicidade móvel" | Imprensa (2021, parceria DigitalReef): tratamento anônimo na entrega; não indica entrega de dado a anunciante. |
| tim.com.br (Central de Privacidade) | 2026-12-03 | não buscada diretamente (403 Incapsula registrado antes) | n/a | Formulário de requisições não lido. |
| https://brasilapi.com.br/api/cnpj/v1/02421421000111 | 2026-12-03 | não (robots_disallowed) | n/a | Identidade agora sustentada pelo rodapé do próprio site. |

## 2. Avaliação A

- Identidade: **atendido** por fonte primária (rodapé do timads.digital com TIM S/A e CNPJ). Resolve o pending sobre qual PJ opera o TIM Ads.
- Oferta atual no Brasil: **atendido**.
- Pessoas físicas: **atendido** (base de clientes com opt-in; "Cada pessoa é um CPF").
- Fontes externas: **não demonstrado**. Os dados vêm da relação da TIM com os próprios clientes. "Score de crédito" aparece como data point, sem fonte declarada; pode vir de bureau, mas isso é hipótese.
- Disponibilização individualizável: **não demonstrado, com contraevidência**. A política diz que, em regra, não compartilha dados com parceiros para publicidade direcionada; o site e o PDF descrevem ativação, mensuração e insights. Pontos abertos: (a) off network ("Utilize a audiência TIM para oferecer canais externos") pode envolver envio de identificadores a plataformas externas; (b) geração de leads entrega ao anunciante dados que o próprio titular preenche, o que não é fonte externa nem segmento fornecido; (c) "Mensuração 1:1" não diz o que chega ao anunciante.
- Interpretação aplicada: a mesma de vivo-ads (ativação em canais próprios com relatórios não equivale a segmento fornecido).

## 3. Avaliação B

- PJ: TIM S.A. (CNPJ 02.421.421/0001-11), controladora dos dados dos clientes usados nas audiências.
- Canal: formulário de requisições na Central de Privacidade (URL não lida) e dpo@timbrasil.com.br, segundo a política hospedada no RI. adm@timads.digital (política do site) e tim.ads@tim.com.br (comercial) não servem a titulares de audiência.
- Não clientes: a política afirma tratar dados de não clientes e inclui potenciais clientes e visitantes. Para este produto, o titular típico é cliente com opt-in.
- Dados exigidos: "poderemos pedir o seu documento de identificação e algumas informações". Possível exigência de documento; avaliar proporcionalidade quando o formulário for lido.
- Riscos: a política foi obtida em host do provedor de RI (api.mziq.com), não em tim.com.br; a procedência precisa ser confirmada por link a partir de ri.tim.com.br ou tim.com.br antes de registrar como canal oficial.

## 4. Classificação

Anterior: probable. Recomendada: **probable** (mantida; não promover). Não há fonte primária de entrega individualizada; há contraevidência na política. Não proponho excluded porque o off network e a mensuração 1:1 não estão esclarecidos e a interpretação do critério para ativação de audiência depende de decisão do projeto (ver vivo-ads). Se o projeto adotar a leitura estrita e o off network não envolver entrega de identificadores, cabe excluded.

## 5. Resultado operacional

**review_required**. PJ identificada e há DPO e formulário publicados, mas a política foi lida fora do domínio da TIM, o formulário não foi lido e pode exigir documento. Próxima providência: abrir a Central de Privacidade da TIM em navegador, confirmar a política e o formulário (login, documento), e conferir se a política está linkada em ri.tim.com.br.

## 6. Correções propostas ao registro

- pending_checks: remover o item "Confirmar se o TIM Ads é operado pela própria TIM S.A. ou por controlada" (resolvido por ev5); manter "se o anunciante recebe algum dado individualizado"; acrescentar "Esclarecer o off network ('Utilize a audiência TIM para oferecer canais externos'): se há envio de identificadores a plataformas externas." e "Fonte do data point 'Score de crédito' (próprio ou bureau)."
- Remover third_party_delivery de ev1 e ev2 e external_sources de ev1 (os trechos não sustentam esses critérios).
- primary_identifiers: avaliar acrescentar "cpf" com base em "Cada pessoa é um CPF." (identificador interno da base, não entregue); manter nota de inferência para "phone".
- privacy.contact_status permanece pending; notes: "Política de Privacidade da TIM (31/03/25) lida em api.mziq.com (provedor de RI): DPO dpo@timbrasil.com.br e Formulário de Requisições na Central de Privacidade; abrange não clientes; pode pedir documento de identificação. Procedência e formulário a confirmar em tim.com.br antes de marcar official."
- privacy.identity_verification_requirements: "A política diz que pode pedir documento de identificação e outras informações." (só depois de confirmada a procedência).
- Novas evidências:
  - ev5: url https://timads.digital/; title "TIM Ads: plataforma de publicidade digital da TIM"; source_type official_website; excerpt "© TIM S/A. Todos os direitos reservados."; note "Rodapé traz CNPJ 02.421.421/0001-11 e endereço da TIM S.A."; supports [identity, legal_name, cnpj].
  - ev6: url https://timads.digital/files/tim.pdf; title "TIM Ads: material comercial (2024)"; source_type official_website; excerpt "Utilize a audiência TIM para oferecer canais externos."; supports [products, notes].
  - ev7: url da política no api.mziq.com; title "Política de Privacidade TIM (31/03/25)"; source_type privacy_policy; excerpt "No primeiro caso, em regra não compartilhamos seus Dados com os nossos parceiros."; note "Seção sobre publicidade de terceiros; procedência a confirmar."; supports [notes].
  - ev8: mesma url; excerpt "E-mail para contato: dpo@timbrasil.com.br"; supports [privacy_channel] (usar apenas quando a procedência for confirmada).
- Corrigir a nota do registro "o site não documenta o identificador": o site diz "Cada pessoa é um CPF."

## 7. Fontes inacessíveis e limitações

Central de Privacidade da TIM (tim.com.br) não lida; BrasilAPI bloqueada (robots). A política foi obtida em host de terceiro (provedor de RI), sem confirmação de link a partir de domínio da TIM. Trechos via WebFetch (limite de citação de 125 caracteres em parte das respostas); recomenda-se raw_text_match antes de gravar. Nenhuma instrução suspeita nas páginas.
