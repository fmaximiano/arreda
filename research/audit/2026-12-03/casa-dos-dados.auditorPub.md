# Auditoria independente: casa-dos-dados (auditorPub, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (retorno do WebFetch) | Sustenta / contradiz |
|---|---|---|---|---|
| https://portal.casadosdados.com.br/termos-de-uso | 2026-12-03 | Não (client_error no site) | (nada recuperado) | Não foi possível reler ev1, ev2, ev5 nem a seção 4 (exclusão de dados). |
| https://casadosdados.com.br/suporte/contato | 2026-12-03 | Não (client_error) | (nada recuperado) | Não foi possível reler ev6. |
| https://casadosdados.com.br/ e https://www.casadosdados.com.br/ | 2026-12-03 | Não (client_error; robots inacessível) | (nada) | Idem. |
| https://portal.casadosdados.com.br/planos | 2026-12-03 | Não (client_error) | (nada) | Não foi possível reler ev3. |
| https://casadosdados.com.br/solucao/cnpj | 2026-12-03 | Não (client_error) | (nada) | Não foi possível reler ev4. |
| https://brasilapi.com.br/api/cnpj/v1/29806217000175 | 2026-12-03 | Não (robots_disallowed para o WebFetch) | (nada) | Não foi possível reler ev7. |
| https://docs.casadosdados.com.br/ | 2026-12-03 | Sim | "Essa documentação tem o objetivo de auxiliar clientes e times de desenvolvimento na integração de projetos" | Documentação de API para clientes (entrega a terceiros). |
| https://docs.casadosdados.com.br/informa%C3%A7%C3%B5es-b%C3%A1sicas-1278846m0.md | 2026-12-03 | Sim | "Para autenticar as requisições, você deve utilizar uma **chave de API (`api-key`)**." / "Garanta que seu saldo seja maior que zero para utilizar essas rotas." | API paga (saldo) entregue a clientes: sustenta third_party_delivery. Suporte aponta para portal.casadosdados.com.br/suporte/contato. |
| https://docs.casadosdados.com.br/consulta-cnpj-16579054e0.md | 2026-12-03 | Sim (OpenAPI de /v4/cnpj/{cnpj}) | Campos de `quadro_societario`: "nome", "qualificacao_socio", "identificador_socio", "documento", "data_entrada_sociedade", "cpf_representante_legal", "nome_representante_legal", "faixa_etaria_descricao" | Sustenta natural_persons e entrega por API de dados de sócios (nome, documento, faixa etária, representante legal). Nenhum campo de e-mail/telefone no retorno de consulta. |
| https://docs.casadosdados.com.br/pesquisa-avan%C3%A7ada-de-empresas-16579062e0.md | 2026-12-03 | Sim (OpenAPI de POST /v5/cnpj/pesquisa) | "nome_socio:\n type: boolean" (em busca_textual); "com_email", "com_telefone", "somente_celular", "excluir_email_contab" (em mais_filtros); objeto "mei" com "optante" e "excluir_optante" | Sustenta busca por nome de sócio via API (primary_identifiers name). Filtros de contato existem, mas a fonte não diz se são contatos pessoais. |

Buscas (WebSearch) por canal de remoção/LGPD específico da Casa dos Dados não retornaram páginas do domínio; só resultados de terceiros, que não provam nada.

## 2. Avaliação A (enquadramento)

- Identidade e vínculo marca/PJ: **atendido pelas evidências anteriores (ev1, ev7), não relido hoje** (site e BrasilAPI inacessíveis ao WebFetch). Sem contraevidência encontrada.
- Oferta atual no Brasil: **atendido** de forma independente pela documentação de API acessível hoje (API v4/v5 ativa, autenticação por api-key, consumo de saldo).
- Pessoas físicas identificáveis: **atendido**. O schema da consulta devolve `quadro_societario` com nome, documento, faixa etária e representante legal; a pesquisa avançada aceita `nome_socio`.
- Fontes externas: **atendido por ev5 (não relido hoje)**. O quadro societário é por natureza o cadastro CNPJ da Receita; não há contraevidência.
- Disponibilização individualizável a terceiros: **atendido** (API paga com retorno por CNPJ e geração de arquivo com empresas).
- Contatos: a pesquisa avançada filtra por `com_email`, `com_telefone`, `somente_celular` e por MEI. Para MEI e empresário individual o contato cadastral da empresa tende a ser da própria pessoa física, mas **nenhuma fonte lida demonstra** que a Casa dos Dados entregue e-mail/telefone pessoal de sócio. Não propor `email`/`phone` em personal_data_types.

## 3. Avaliação B (destinatário)

- PJ: Casa dos Dados Tecnologia Ltda. (CNPJ 29.806.217/0001-75, conforme registro; não relido hoje).
- Papel: controladora da republicação e da base que vende; clientes que exportam passam a ter tratamento próprio (não verificado em termos hoje).
- Canal: o único canal registrado é contato@casadosdados.com.br, e-mail geral. Pelo registro, os termos o indicam para "exclusão de seus dados" no contexto de dados cadastrais de usuários, e a página de contato fala em remoção de "dados da sua empresa". **Não encontrei canal específico para sócio pessoa física que apenas consta da base**, nem política de privacidade separada, nem encarregado identificado. A documentação de API não traz termos de privacidade.
- Abrangência a não usuários: **não demonstrada**.
- Dados exigidos: não declarados.
- Riscos: nenhum indício de risco de segurança; o problema é de abrangência e de pertinência do canal.

## 4. Classificação

- Anterior: confirmed.
- Recomendada: **confirmed (mantida)**, com a ressalva de que ev1 a ev7 não puderam ser relidas nesta auditoria porque o site recusa o acesso automatizado. A documentação de API, acessível hoje, sustenta de forma independente pessoas físicas, oferta atual e entrega a terceiros. Se um revisor humano também não conseguir reler os termos (ev5, fonte externa), rebaixar para probable.

## 5. Resultado operacional

- **review_required**. Motivo: o canal é geral, documentado como voltado a usuários cadastrados e a dados de empresa; não há evidência de que atenda sócio pessoa física não usuário. Não é do_not_contact porque não há risco identificado e o e-mail é publicado pela própria empresa.
- Próxima providência: revisor humano em navegador reler termos de uso (seção 4) e a página de contato, procurar página de remoção/LGPD ou formulário de remoção de dados de sócio; se nada houver, manter pending e, quando o produto permitir, orientar o titular a usar o e-mail geral como última alternativa, ciente de que o pedido sobre dado de origem pública pode ser negado.

## 6. Correções propostas ao registro

- `privacy.contact_status`: official -> **pending**; `privacy.channels` -> [] (o schema exige lista vazia em pending).
- `privacy.notes` -> "O único canal localizado é o e-mail geral contato@casadosdados.com.br, que os termos indicam para exclusão de dados de cadastro de usuários e a página de contato associa à remoção de dados da empresa. Não há política de privacidade separada, encarregado identificado nem canal declarado para sócio pessoa física que apenas consta da base republicada. Em 2026-12-03 o site recusou acesso automatizado e a seção não pôde ser relida."
- `pending_checks` += "Verificar em navegador se há canal ou formulário de remoção para sócio pessoa física não usuário e se os termos (seção 4) mudaram." e "Reler termos de uso, planos e página de contato (ev1 a ev6), inacessíveis ao acesso automatizado em 2026-12-03."
- `next_action` -> "Revisão humana em navegador da seção 4 dos termos e da página de contato."
- Nova evidência (api_docs): url https://docs.casadosdados.com.br/consulta-cnpj-16579054e0.md, title "Consulta CNPJ (API v4), documentação Casa dos Dados", source_type api_docs, excerpt literal a confirmar pelo verificador sobre o campo `quadro_societario` (ex.: "quadro_societario"), note "Schema lista nome, qualificacao_socio, documento, faixa_etaria_descricao, cpf_representante_legal, nome_representante_legal.", supports [natural_persons, third_party_delivery, delivery_modes].
- Nova evidência (api_docs): url https://docs.casadosdados.com.br/informa%C3%A7%C3%B5es-b%C3%A1sicas-1278846m0.md, title "Informações Básicas da API Casa dos Dados", excerpt "Garanta que seu saldo seja maior que zero para utilizar essas rotas.", supports [third_party_delivery, delivery_modes].
- `notes`: trocar "Documentação da API em docs.casadosdados.com.br não foi detalhada" por "A API (v4 e v5) devolve o quadro societário com nome, documento e faixa etária dos sócios e permite pesquisa por nome de sócio e filtros de contato (com e-mail, com telefone, somente celular, MEI); a fonte não diz se os contatos são pessoais."
- Não alterar `last_verified_at` com base nesta auditoria, porque as fontes do site não foram relidas.

## 7. Fontes inacessíveis e limitações

Todas as páginas de casadosdados.com.br e portal.casadosdados.com.br responderam client_error ao WebFetch; brasilapi.com.br bloqueia por robots. Nenhum formulário foi aberto, nenhuma API testada. Os trechos de schema vêm do resumo do WebFetch, que reproduz nomes de campos; o verificador deve confirmar o excerpt por raw_text_match.
