# Auditoria independente: empresaqui (auditorPub, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (retorno do WebFetch) | Sustenta / contradiz |
|---|---|---|---|---|
| https://www.empresaqui.com.br/politica.php | 2026-12-03 | Sim; "Versão 2, vigente desde 18/08/2026." | "Titular – pessoa natural a quem se referem os dados pessoais tratados, incluindo o USUÁRIO" "e demais pessoas naturais identificadas ou identificáveis." | Titular inclui não usuários: sustenta abrangência do canal. |
| idem | 2026-12-03 | Sim | "Esses direitos podem ser exercidos por requisição expressa do titular ou de seu representante legal," "enviada ao canal oficial de privacidade da EMPRESAQUI: juridico@empresaqui.com." | Confirma ev7 (canal oficial de privacidade). |
| idem | 2026-12-03 | Sim | "Para proteger os dados e evitar fraudes, a EMPRESAQUI pode solicitar informações adicionais" "necessárias à confirmação da identidade e da legitimidade de quem solicita." | Exigência de identificação genérica, sem lista de documentos. |
| idem | 2026-12-03 | Sim | "O pedido de eliminação é atendido quando juridicamente possível." | Ressalva sobre eliminação. |
| idem | 2026-12-03 | Sim | "Quando informações empresariais incluírem dados pessoais de pessoas naturais vinculadas a pessoas jurídicas," "a EMPRESAQUI avalia a base legal aplicável à finalidade específica e não presume a inaplicabilidade da LGPD" | A empresa reconhece dados de sócios como dados pessoais sob a LGPD. |
| idem | 2026-12-03 | Sim | "A EMPRESAQUI pode receber dados pessoais por meio de terceiros que tenham relação legítima com o titular," "de prestadores necessários à execução dos serviços, de bases públicas ou de fontes cuja consulta" | Fontes externas (públicas e terceiros). |
| idem | 2026-12-03 | Sim | "dados pessoais de pessoas naturais ligadas a pessoas jurídicas, como sócios, administradores," | Confirma ev5. Identificação (razão social e CNPJ 21.792.257/0001-01) também presente. |
| https://www.empresaqui.com.br/termos.php | 2026-12-03 | Sim; "Versão 2 vigente desde 18/08/2026." | "você passa a atuar como controlador desses dados, na forma da Lei nº 13.709/2018 (LGPD)." | Item 7.4: o cliente que usa os dados é controlador; o titular pode ter de procurar também os clientes. |
| idem | 2026-12-03 | Sim | (paráfrase do WebFetch, não literal) item 16.3 indica juridico@empresaqui.com como canal para questões jurídicas e notificações; item 16.4 indica suporte ao usuário em contato@commsoftbrasil.com.br | O mesmo e-mail é jurídico geral nos termos, mas a política o qualifica como canal de privacidade. Domínio do suporte é de outra marca (Commsoft), não avaliado. |
| https://www.empresaqui.com.br/ | 2026-12-03 | Sim | "Exportações em Excel, CSV, PDF e outros formatos — até 50 mil empresas por mês" / "API, integrações, importação, ICP, agenda, funil, anotações e Docs Automáticos." / "Nomes, dados dos sócios e conexões societárias" | Confirma ev3, ev4 (oferta atual, entrega a terceiros, sócios). |
| idem | 2026-12-03 | Sim | "Encontre e-mails, LinkedIn, Instagram, sites e novos contatos." / "Telefone, WhatsApp e e-mails" | Enriquecimento de contatos no plano Plus; a página fala em contato com "cada empresa", sem dizer se os contatos são pessoais de sócios. |
| https://www.empresaqui.com.br/consulta-cnpj | 2026-12-03 | Sim | "Fonte: Mapa de Empresas · Governo Federal · dados exibidos em julho/2026." / "A consulta de uma empresa pode apresentar o quadro de sócios e administradores disponível na base cadastral." | Confirma ev2, ev6. Sem menção a LGPD ou remoção. |
| https://www.empresaqui.com.br/docs | 2026-12-03 | Sim (OpenAPI interativo não carregou) | Campos: `socios_nome`, `socios_cpf_cnpj`, `socios_entrada`, `socios_qualificacao`, `socios_faixa_etaria`; contatos: `ddd_1`, `tel_1`, `ddd_2`, `tel_2`, `email` | API por token devolve nome e documento (CPF/CNPJ) do sócio e faixa etária; telefones e e-mail aparecem como campos da empresa, não do sócio. |
| https://brasilapi.com.br/api/cnpj/v1/21792257000101 | 2026-12-03 | Não tentado com sucesso (o domínio recusa o WebFetch por robots, como no caso casa-dos-dados) | (nada) | ev8 não relida. |

Nota sobre conteúdo não confiável: numa primeira leitura de /docs o resumidor relatou uma "instrução embutida"; na releitura dirigida, afirmou que o texto da página não contém instruções a assistentes. Provável confusão com a própria pergunta; sem instrução seguida.

## 2. Avaliação A

- Identidade: **atendido** (política com razão social e CNPJ, relida hoje).
- Oferta atual no Brasil: **atendido** (planos, exportação e API vigentes; termos e política versão 2 de 18/08/2026).
- Pessoas físicas: **atendido** (quadro de sócios e administradores; API com `socios_nome` e `socios_cpf_cnpj`; política reconhece sócios como titulares).
- Fontes externas: **atendido** (Mapa de Empresas, Governo Federal; política cita bases públicas e terceiros).
- Entrega a terceiros: **atendido** (exportação Excel/CSV/PDF, API, CRM).
- Contatos de pessoa física: **não demonstrado**. Os campos de telefone e e-mail são da empresa; o plano Plus anuncia encontrar "e-mails, LinkedIn, Instagram, sites e novos contatos" sem dizer de quem. A política lista "profissionais de contato" como titulares, o que sustenta `professional_contact`, mas não `email`/`phone` pessoais.

## 3. Avaliação B

- PJ: EmpresAqui Tecnologia da Informação Ltda., CNPJ 21.792.257/0001-01.
- Papel: controladora da base republicada e enriquecida; clientes que exportam dados tornam-se controladores (termos 7.4).
- Canal: juridico@empresaqui.com, publicado pela política como "canal oficial de privacidade" e contato do encarregado. Nos termos, o mesmo e-mail é o canal jurídico e de notificações. **Não há canal separado para sócio não usuário**, mas a política define titular de forma a incluir pessoas naturais identificáveis que não são usuárias, sem exigir conta.
- Dados exigidos: não especificados; a empresa "pode solicitar informações adicionais" para confirmar identidade e legitimidade. Sem exigência declarada de documento, selfie ou login.
- Ressalvas: eliminação "quando juridicamente possível" (dado de origem pública); dados já exportados ficam com clientes controladores; domínio do e-mail é .com (sem .br), conforme publicado.

## 4. Classificação

- Anterior: confirmed. Recomendada: **confirmed (mantida)**.

## 5. Resultado operacional

- **ready**, com ressalvas: canal publicado pela própria empresa como canal de privacidade, para titulares definidos de forma a incluir não usuários, sem login. Não testado. Avisar o titular de que a eliminação de dado republicado de fonte pública pode ser negada ou limitada, de que podem pedir informações adicionais de identificação, e de que clientes que já exportaram os dados respondem como controladores próprios.
- Próxima providência: nenhuma bloqueante; acompanhar mudanças de política (versão 2 de 18/08/2026).

## 6. Correções propostas

- `privacy.contact_status`: manter **official**.
- `privacy.channels[0].scope` -> "Canal oficial de privacidade e do encarregado; a política define titular como o usuário e demais pessoas naturais identificadas ou identificáveis, sem exigir conta. Os termos usam o mesmo endereço como canal jurídico e de notificações."
- `privacy.channels[0].notes` += " A política diz que o pedido de eliminação é atendido quando juridicamente possível e que dados exportados ficam sob responsabilidade dos clientes como controladores (termos, item 7.4)."
- `privacy.identity_verification_requirements` -> "A política diz que a empresa pode solicitar informações adicionais necessárias à confirmação da identidade e da legitimidade de quem solicita; não lista documentos."
- `personal_data_types`: remover `email` e `phone` ou justificar em `notes` que são contatos cadastrais da empresa, sem prova de serem pessoais. Manter `name`, `corporate_roles`, `professional_contact`; considerar `cpf` (campo `socios_cpf_cnpj` na API), anotando que a Receita publica CPF de sócio mascarado e que a fonte não mostra o formato.
- Nova evidência: url https://www.empresaqui.com.br/termos.php, title "Termos de Uso da EmpresAqui", source_type terms_of_use, excerpt "você passa a atuar como controlador desses dados, na forma da Lei nº 13.709/2018 (LGPD).", locator "7.4", supports [third_party_delivery].
- Nova evidência: url https://www.empresaqui.com.br/politica.php, source_type privacy_policy, excerpt "O pedido de eliminação é atendido quando juridicamente possível.", locator "8. Direitos do usuário", supports [privacy_channel].
- Nova evidência (api_docs): url https://www.empresaqui.com.br/docs, title "Documentação da API EmpresAqui", excerpt a confirmar contendo `socios_cpf_cnpj`, supports [natural_persons, delivery_modes, third_party_delivery].
- `notes`: substituir "a fonte não demonstra se os contatos associados a sócios são pessoais" por versão que cite os campos de contato da API (ddd_1, tel_1, ddd_2, tel_2, email) como da empresa, e o plano Plus que anuncia encontrar e-mails e redes sociais.

## 7. Limitações

BrasilAPI não relida (robots). O exemplo OpenAPI de /docs não carregou; os nomes de campos vêm do texto da página. Nada foi enviado ou testado.
