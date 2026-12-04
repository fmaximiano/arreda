# Auditoria independente: think-data (auditorPub, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (retorno do WebFetch) | Sustenta / contradiz |
|---|---|---|---|---|
| https://www.thinkdata.com.br/lgpd/ | 2026-12-03 | Sim (formulário exibe "Passo 1 de 10") | "Para maiores informações relacionadas ao processo da LGPD, tratamento de dados, contatar o DPO e exercício dos seus direitos, preencha os dados dos formulários a seguir" "para confirmar sua identidade*" | Confirma ev7: canal é formulário com validação de identidade. |
| idem | 2026-12-03 | Sim | Campos: "Nome*; Sobrenome**; CPF**; Data de Nascimento*; Nome da Mãe*; E-mail**; Confirmar E-mail; Telefone*" (com VALIDAR/CONFIRMAR/REENVIAR por SMS); "Foto do Documento (RG ou CNH) - Frente*"; "Verso*"; "Captura de uma Selfie*"; endereço completo; "Deixe uma Mensagem*"; checkbox "Consentir*"; CAPTCHA | Confirma e amplia `identity_verification_requirements` (inclui mensagem, caixa de consentimento e CAPTCHA). Rótulos copiados da lista do WebFetch. |
| idem | 2026-12-03 | Sim | "Para garantir a segurança dos titulares dos dados, anexe uma foto do documento que esteja com data e vencimento válida" / "Para confirmar sua identidade, anexe uma foto do seu rosto." | Justificativa declarada; sem informação de retenção nem alternativa sem documento. |
| idem | 2026-12-03 | Sim | "Em casos de dificuldades de contato por e-mail, poderemos entrar em contato por telefone" | Única menção a outro meio; não há e-mail do DPO publicado. |
| idem | 2026-12-03 | Sim | "O titular do dado poderá a qualquer momento e através de um de nossos canais de atendimento" | Confirma ev8 (direitos após validação de identidade). |
| idem | 2026-12-03 | Sim | "Nossos dados possuem origem de fontes públicas e privadas legalmente constituídas" / "Não coletamos sob nenhuma hipótese informações consideradas de quebra de sigilo ou dados sensíveis" | Confirma ev6. Hipóteses citadas: proteção ao crédito, legítimo interesse, consentimento. |
| idem (rodapé) | 2026-12-03 | Sim | Think Data Consultoria e Tecnologia LTDA, CNPJ 29.329.573/0001-45, Av. Paulista, 2064, 14º andar (paráfrase do retorno) | Confirma ev9. |
| https://www.thinkdata.com.br/produtos/localizacao-de-clientes-online/ | 2026-12-03 | Sim | "Através do nosso Big Data disponibilizamos uma infinidade de informações cadastrais" "para Análise de Crédito e Combate à Fraude." / "Parentes, Sócios" / "Estado Civil, Nome do Cônjuge, Nome da Mãe, RG, Óbito, Veículos" / "Faixa de Renda Presumida, Bolsa Família, Status da Restituição de Imposto de Renda, Seguro Desemprego" | Confirma ev1, ev2; oferta atual (botão "SOLICITE UM TESTE", "ACESSAR CONTA" em thinkweb.thinkdata.com.br). |
| https://www.thinkdata.com.br/produtos/enriquecimento-cadastral-em-alto-volume/ | 2026-12-03 | Sim | "Robôs consultam mais de 400 fontes de fé pública" / "A Think Data é parceira exclusiva de Serasa Experian, Claro, Vivo e TIM no Brasil e já atende mais de 1.000 empresas" | Confirma ev3, ev4. |
| https://www.thinkdata.com.br/ | 2026-12-03 | Sim | "Quebra de Captcha" / "Utilização de Robôs e Inteligência Artificial para o rastreamento automatizado" | Confirma nota existente. Lista de produtos atual inclui também "Localização de Veículos por Placa", "Telefone Hot", "KYC – Valida Identidade", "Consulta CNPJ e CPF Serasa Experian". Telefone institucional no rodapé; nenhum e-mail ou DPO. |

## 2. Avaliação A

- Identidade: **atendido** (rodapé; ev10 não relida, BrasilAPI bloqueia o WebFetch).
- Oferta atual no Brasil: **atendido** (produtos ativos, acesso de clientes).
- Pessoas físicas: **atendido** (dados pessoais, financeiros, relacionais, óbito, veículos).
- Fontes externas: **atendido** (robôs em mais de 400 fontes; fontes públicas e privadas).
- Entrega a terceiros: **atendido** (plataforma, API, lote).
- Observação: o produto "Consulta CNPJ e CPF Serasa Experian" é revenda; nesse produto a controladora dos dados de crédito é a Serasa S.A., não a Think Data.

## 3. Avaliação B

- PJ: Think Data Consultoria e Tecnologia Ltda. Controladora das bases próprias de localização e enriquecimento; para a revenda Serasa, o titular deve procurar a Serasa.
- Canal: formulário em https://www.thinkdata.com.br/lgpd/#fale-conosco, para DPO e direitos; não exige conta de cliente; atende "titular do dado" de forma geral (não restrito a clientes).
- Dados exigidos: nome, sobrenome, CPF, data de nascimento, nome da mãe, e-mail confirmado, telefone validado por SMS, foto de RG ou CNH frente e verso, selfie, endereço completo, mensagem, marcação "Consentir" e CAPTCHA.
- Proporcionalidade: a verificação de identidade é legítima para uma empresa que entrega dados de localização (evita que um terceiro obtenha dados alheios pelo pedido de acesso). Ainda assim, o conjunto é extenso: soma prova documental, biometria facial e perguntas de conhecimento (nome da mãe) e exige endereço completo, para qualquer pedido, inclusive simples oposição ou eliminação. Não há alternativa sem documento, não há informação de retenção das imagens nem e-mail do DPO. A caixa "Consentir*" não diz a que se consente. Não decido legalidade; registro como ponto de atenção.
- Aviso ao titular (necessário): o arreda não deve coletar nem repassar documento ou selfie; o titular deve preencher o formulário diretamente no site da Think Data, ciente de que entregará imagens de documento e do rosto a uma empresa de localização de pessoas, sem prazo de retenção informado. Opcionalmente, pode tentar pedido escrito por outro meio (endereço da sede no rodapé), mas a empresa não declara aceitar esse meio.

## 4. Classificação

- Anterior: confirmed. Recomendada: **confirmed (mantida)**.

## 5. Resultado operacional

- **ready**, com aviso obrigatório. O canal é oficial, abrange titulares em geral e os requisitos estão publicados. Não testado. O produto deve: (i) não automatizar envio; (ii) avisar que o formulário exige documento, selfie e validação por SMS; (iii) lembrar que dados da revenda Serasa devem ser pedidos à Serasa.
- Se o projeto entender que exigir selfie e documento para qualquer pedido torna o canal inadequado sem alternativa, rebaixar para review_required; não há fundamento para do_not_contact.

## 6. Correções propostas

- `privacy.identity_verification_requirements` -> "O formulário (10 etapas) pede nome, sobrenome, CPF, data de nascimento, nome da mãe, e-mail confirmado, telefone validado por código SMS, foto de RG ou CNH frente e verso, selfie e endereço completo, além de mensagem, caixa 'Consentir' e CAPTCHA. Não informa retenção das imagens nem alternativa sem documento (ev7)."
- `privacy.channels[0].notes` += " Não há e-mail do DPO publicado; a página só diz que a empresa pode contatar por telefone em caso de dificuldade com e-mail. O canal não deve ser usado pelo arreda para coletar ou repassar documento ou selfie."
- `privacy.notes` += " Para o produto 'Consulta CNPJ e CPF Serasa Experian' (revenda), a controladora dos dados é a Serasa S.A."
- `products` += {name: "Consulta CNPJ e CPF Serasa Experian", description: "Revenda de consulta da Serasa Experian.", evidence_ids: [nova evidência]} se o projeto quiser registrar; nova evidência: url https://www.thinkdata.com.br/, title "Think Data, página inicial", source_type official_website, excerpt "Consulta CNPJ e CPF Serasa Experian" (nome do produto no menu, a confirmar por raw_text_match), supports [products].
- `notes` += " Lista de produtos em 2026-12-03 inclui também Localização de Veículos por Placa, Telefone Hot, KYC Valida Identidade e Think SMS, não avaliados individualmente."

## 7. Limitações

Etapas 2 a 10 do formulário foram lidas pelo HTML estático (rótulos); nada foi preenchido. BrasilAPI (ev10) não relida. Não verifiquei se o site aceita pedido por correio.
