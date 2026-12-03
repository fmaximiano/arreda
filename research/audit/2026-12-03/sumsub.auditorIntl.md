# Auditoria sumsub (auditorIntl, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (retorno do WebFetch) | Sustenta ou contradiz |
|---|---|---|---|---|
| https://docs.sumsub.com/docs/supported-countries-for-database-validation | 2026-12-03 | Sim | "Brazil CPF Verification (bra_gov_cpf_basic)" | Confirma ev1. Linha marcada como ENRICHMENT, fonte "Government", campos CPF, nome completo, nome da mãe, situação do CPF, nascimento, gênero, nacionalidade. |
| idem | 2026-12-03 | Sim | "Brazil CPF Verification (bra_crd_cpf_prem)" | Linha ENRICHMENT, fonte "Credit Bureau"; campos incluem e-mail e telefone. Sustenta fonte de birô de crédito (o registro atribuía esses campos a bra_crd_id). |
| idem | 2026-12-03 | Sim | "Brazil CPF Verification (bra_crd_id)" | Confirma ev2 literalmente, mas os campos dessa linha são sobre documento de identidade (match/no match, cópia, tipo, validade); a nota do ev2 (nome da mãe, endereço, e-mail, telefone) corresponde a bra_crd_cpf_prem. Também há "Brazil CPF Verification (bra_gov_address_premium)" com histórico de endereços. |
| https://sumsub.com/privacy-notice-service/ | 2026-12-03 | Sim (Last updated: 19 March 2026) | "Our role is to provide Clients with reports containing information about the identity verification process and results" | Confirma ev4. |
| idem | 2026-12-03 | Sim | "Sumsub, in turn, is a Processor that conducts only those data processing activities that Clients request." | Papel de operadora no serviço. |
| idem | 2026-12-03 | Sim | "Brazil: Sumsub Brazil LTDA (CNPJ 59.949.822/0001-66)" (conforme retorno) | NOVO: CNPJ da entidade brasileira em fonte primária da empresa. |
| idem | 2026-12-03 | Sim | "Sumsub implements a fraud detection and control network based on the anti-fraud checks required by our Clients" | Rede de fraude própria; segundo a mesma política, clientes consultam o nível de risco "without access to any Personal data" (paráfrase do retorno). Não demonstra entrega de dado identificado. |
| idem | 2026-12-03 | Sim | "Sumsub may also analyse fraud patterns and indicators across different sessions, services, Clients, datasets" | Tratamento entre clientes (controladora). |
| idem | 2026-12-03 | Sim | "Clients ask Sumsub to create a data flow that exchanges previously verified Sumsub KYC data between two different services." | Reusable KYC: troca de dado verificado entre clientes, com consentimento do usuário. Entrega a terceiros com base no consentimento, não por fontes externas. |
| idem | 2026-12-03 | Sim | "please make that request directly to the Client that controls your verification process." | Remissão ao cliente para eliminação. |
| idem | 2026-12-03 | Sim | "Sumsub can only redirect a User's request to the Client for whom the User was verified." | Canal da Sumsub redireciona ao cliente (retirada de consentimento). |
| https://sumsub.com/privacy-notice-data-controller/ | 2026-12-03 | Sim (Last updated: 14 August 2026) | "Brazil: Sumsub Brasil LTDA" | Confirma ev3. Introduzido por "Sumsub is a group of companies established as a network of the following legal entities operating worldwide." |
| idem | 2026-12-03 | Sim | "Sumsub processes Personal data as an independent data controller to support and improve the delivery of its Services." | Controladora para fraude, AML e Sumsub ID. |
| idem | 2026-12-03 | Sim | "any individual whose personal data Sumsub may process, including, but not limited to, Sumsub’s Clients’ customers" | O aviso de controladora abrange clientes dos clientes: o canal deste aviso alcança titulares verificados para os tratamentos em que a Sumsub é controladora. |
| idem | 2026-12-03 | Sim | "To request that Sumsub executes the rights mentioned above, you should send a free form email to" | Canal por e-mail; endereço ofuscado (Cloudflare, "[email protected]"), não legível. Formulário: https://support.sumsub.com/. Sem menção à LGPD nem encarregado. |
| idem | 2026-12-03 | Sim | "provided that there is a legitimate interest or any other legal reason for doing so, obtained consent or where Sumsub has been instructed to share the information on behalf of our Clients" | Contexto do destinatário "Any other Clients" (seção 11[b]). |
| https://sumsub.com/newsroom/sumsub-joins-abfintechs-brazilian-fintech-association/ | 2026-12-03 | Sim | "Sumsub joins ABFintechs, Brazilian fintech association" | Confirma ev5, mas o comunicado é de 17/11/2022: não prova oferta atual. |
| https://minhareceita.org/59949822000166 | 2026-12-03 | Sim | "SUMSUB BRASIL LTDA" / "ATIVA" / "2025-03-18" / "6311900 - Tratamento de dados, provedores de serviços de aplicação e serviços de hospedagem na internet" / UF SP | Registro (espelho público da base da Receita) confirma o CNPJ indicado pela política. BrasilAPI bloqueada. |

## 2. Avaliação A

- Identidade: atendido (ev3; agora com CNPJ 59.949.822/0001-66 na política de serviço e registro ativo).
- Atuação no Brasil: atendido. Documentação atual de checagens específicas do Brasil e entidade brasileira ativa desde 2025. O ev5 (2022) é fraco e não deve ser a base.
- Pessoas físicas: atendido.
- Fontes externas: atendido (linhas "Government" e "Credit Bureau" do Brasil).
- Entrega individualizável a terceiros: atendido como ENRICHMENT, que devolve ao cliente dados de bases externas por CPF (nome da mãe, situação do CPF, histórico de endereços, e-mail, telefone). Ressalva: a Sumsub atua como operadora do cliente nessa consulta; não há prova de oferta de dados como controladora. A rede antifraude é declarada sem acesso a dado pessoal; o Reusable KYC depende de consentimento.
- Ressalva técnica: a tabela não separa claramente campos de entrada e de saída; "ENRICHMENT" indica retorno de dado.

## 3. Avaliação B

- PJ: Sum and Substance Ltd. (Reino Unido) como operadora e controladora dos tratamentos próprios; Sumsub Brasil LTDA (CNPJ 59.949.822/0001-66) integra o grupo, sem papel definido no Brasil nas políticas.
- Papel: operadora na verificação e no enriquecimento (cliente é controlador); controladora independente para fraude, AML, Sumsub ID, melhoria de serviço.
- Canal: e-mail ofuscado no aviso de controladora e https://support.sumsub.com/ (suporte geral). Sem e-mail legível, sem LGPD, sem encarregado.
- Não usuários: o aviso de controladora inclui "Clients' customers"; para dados do enriquecimento, a política manda ao cliente.
- Dados exigidos: não declarados.
- Riscos: canal não legível; suporte geral; remissão ao cliente.

## 4. Classificação

Anterior: confirmed. Recomendada: confirmed. Todos os critérios com fonte primária atual; a pendência de CNPJ foi resolvida. Substituir o ev5 como base de Brasil pela entidade com CNPJ.

## 5. Resultado operacional

review_required. Motivos: endereço de e-mail ofuscado (não pode ser registrado sem leitura literal); formulário é de suporte geral; para o tratamento relevante (enriquecimento por CPF) o titular deve procurar o cliente. Próxima providência: ler a página renderizada em navegador para extrair o e-mail desofuscado do aviso de controladora; verificar se a Sumsub Brasil LTDA tem canal ou encarregado próprio.

## 6. Correções propostas

- cnpj: null -> "59949822000166"; legal_name pode permanecer "Sum and Substance Ltd." com aliases incluindo "Sumsub Brasil LTDA" (política de controladora) e "Sumsub Brazil LTDA" (política de serviço), ou criar nota explicando que o CNPJ é da subsidiária brasileira. Decisão de qual PJ é o registro cabe ao projeto; se o registro passar a ser a Sumsub Brasil, country -> BR.
- Nova evidência ev6: url https://sumsub.com/privacy-notice-service/, title "Sumsub, Privacy Notice (Service Delivery)", source_type privacy_policy, excerpt "Brazil: Sumsub Brazil LTDA (CNPJ 59.949.822/0001-66)", supports ["identity", "cnpj", "brazil_operations"] (confirmar o literal no reabrir, pois o WebFetch reportou dentro de lista).
- Nova evidência ev7: url https://minhareceita.org/59949822000166, title "Minha Receita, CNPJ 59.949.822/0001-66", source_type registry, excerpt "SUMSUB BRASIL LTDA", supports ["cnpj", "legal_name"], note "Ativa, início 2025-03-18, CNAE 6311900, SP."
- ev2.note: corrigir para "Linha bra_crd_id (Credit Bureau) devolve dados de documento de identidade; os campos nome da mãe, e-mail e telefone estão em bra_crd_cpf_prem." Nova evidência ev8 com excerpt "Brazil CPF Verification (bra_crd_cpf_prem)" supports ["external_sources", "personal_data_types", "data_sources"].
- ev5.note: "Comunicado de 17/11/2022; não comprova oferta atual."
- Nova evidência ev9 (papel do canal): url https://sumsub.com/privacy-notice-service/, title "Sumsub, Privacy Notice (Service Delivery)", source_type privacy_policy, excerpt "Sumsub can only redirect a User's request to the Client for whom the User was verified.", supports ["privacy_policy"], note "Remissão do titular verificado ao cliente controlador."
- pending_checks: remover o item de CNPJ; manter o de canal; acrescentar "Ler o e-mail desofuscado do aviso de controladora em navegador." e "Verificar se a rede antifraude ou o Reusable KYC envolvem dados de pessoas no Brasil entregues a outros clientes."
- privacy.contact_status: manter pending.

## 7. Inacessíveis e limitações

E-mail de direitos ofuscado por Cloudflare (não decodificado). BrasilAPI bloqueada; CNPJ conferido em minhareceita.org (espelho da base pública da Receita). Política de serviço tem 116 mil caracteres; leitura por trechos.
