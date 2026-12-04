# Auditoria infosimples (auditorOp, 2026-12-03)

Foco: papel (controladora x operadora) por produto, enquadramento (automação de consulta a fonte pública x intermediação de base própria) e aptidão do canal para titular consultado não cliente.

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal | Sustenta / contradiz |
|---|---|---|---|---|
| https://infosimples.com/ | 2026-12-03 | sim | "As consultas feitas através da plataforma de automação da Infosimples são realizadas em tempo real nas fontes originais," | Sustenta fontes externas; indica que a empresa não mantém a base, apenas executa a consulta na fonte. |
| https://infosimples.com/ | 2026-12-03 | sim | "A Infosimples não comercializa bases de dados de nenhuma natureza." | Contraevidência relevante para "intermediação de dados mantidos pela empresa". Não há base própria declarada. |
| https://infosimples.com/ | 2026-12-03 | sim | "A Infosimples opera de maneira estritamente independente como uma ferramenta tecnológica de automação de processo," | Autodescrição como ferramenta (software), não como fornecedora de dados. |
| https://infosimples.com/consultas/receita-federal-cpf/ | 2026-12-03 | sim | "A API permite consultar dados cadastrais de uma Pessoa Física e sua situação fiscal perante a Receita Federal" | Sustenta pessoa física e produto (ev1). Fonte consultada indicada é o portal público ConsultaPublica.asp da Receita, que exige CPF e data de nascimento. |
| https://infosimples.com/termos/ | 2026-12-03 | sim | Lista: "Termos Específicos do Serviço de Automação de Consultas" (05/11/2026); "Política de Privacidade e Proteção de Dados Pessoais da Infosimples" (21/08/2026) | Política de 21/08/2026 continua a vigente; termos de automação foram atualizados em 05/11/2026. |
| https://storage.googleapis.com/infosimples-termos/2026-08-21/politica-de-privacidade-e-protecao-de-dados-pessoais.pdf | 2026-12-03 | sim | "As atividades da INFOSIMPLES a caracterizam predominantemente como uma operadora de dados pessoais." | Papel: operadora nas consultas (item 2.1.1). |
| idem | 2026-12-03 | sim | "O Usuário declara-se ciente de que, no contexto da LGPD, atuará como controlador em relação aos dados pessoais" | Cliente é controlador (item 2.1.2). |
| idem | 2026-12-03 | sim | "A finalidade é definida pelo Usuário (controlador) e a INFOSIMPLES atua apenas" "como operadora." | Tabela de tratamentos: dados de consulta sob controle do cliente. |
| idem | 2026-12-03 | sim | "Produzir registro e/ou prova, para os Clientes/contratantes e/ou para autoridades competentes," "da realização do tratamento como operadora," | Item 2.2(b): a empresa é controladora de registros que provam as consultas. Pode haver registro de consulta sobre o titular retido como controladora. |
| idem | 2026-12-03 | sim | "Remoção de dados pessoais, sendo que dados pessoais trocados com controladores são removidos após 7 (sete) dias corridos." | Item 8.2(b): retenção curta dos resultados; não há acervo próprio duradouro. |
| idem | 2026-12-03 | sim | "Assim, o Usuário declara-se ciente e se compromete a garantir todos os direitos dos Titulares previstos" "dos art. 17 ao 22 da LGPD," | Item 4.3: atendimento de direitos sobre consultas cabe ao cliente. |
| idem | 2026-12-03 | sim | "Em caso de requisições quanto aos dados tratados pela Infosimples, o Titular pode entrar em contato" (e-mail privacidade@infosimples.com.br) | Canal existe (item 6.2), mas o item 6.1 oferece os direitos do art. 18 "quando atuar como controladora". Não menciona titular consultado por cliente nem encaminhamento ao cliente. |
| https://storage.googleapis.com/infosimples-termos/2026-11-05/termos-especificos-do-servico-de-automacao-de-consultas.pdf | 2026-12-03 | sim | "solução de automação de consultas a Dados, que tem como objetivo automatizar e otimizar processos de negócios" | Natureza de software de automação. Cláusula 1.5: cliente declara ter obtido licitamente os dados e as autorizações. Sem cláusula sobre titulares, papéis ou retenção. |

## 2. Avaliação A (enquadramento)

- Identidade e vínculo marca e PJ: atendido (política, item de identificação com razão social e CNPJ; ev4, ev6 do registro). BrasilAPI não relida nesta rodada.
- Oferta atual no Brasil: atendido (home e página da API carregaram em 2026-12-03; termos atualizados em 05/11/2026).
- Pessoas físicas identificáveis: atendido (API Receita/CPF devolve nome, situação cadastral, ano de óbito).
- Fontes externas: atendido no sentido literal (portal público da Receita e 850+ portais), mas os dados são obtidos em tempo real, por ordem do cliente, na fonte original; não há base agregada pela empresa ("não comercializa bases de dados").
- Disponibilização individualizável a outras organizações: atendido apenas como condução técnica. Quem disponibiliza o dado é a fonte pública; a Infosimples executa a consulta como operadora em nome do cliente controlador e elimina o resultado em 7 dias. Não está demonstrado que a empresa forneça dado que ela própria detenha ou compile. Este é o ponto do brief "software que só repassa consultas de fontes públicas x intermediação de dados mantidos pela empresa": as fontes apontam para o primeiro.
- Consulta x validação: a API de CPF exige CPF e data de nascimento (requisito do próprio portal da Receita) e devolve nome e situação; é consulta, não mera validação, mas sobre dado que o portal público já entrega a quem tem CPF e nascimento.
- Controlador x operador: operadora nas consultas (2.1.1, 2.1.2, 4.1, 4.3); controladora apenas de dados de cadastro de clientes, navegação e registros de prova das consultas (2.2).

## 3. Avaliação B (destinatário)

- PJ: INFOSIMPLES PROCESSAMENTO DE DADOS LTDA, CNPJ 13.480.077/0001-58.
- Papel por produto: API Receita/CPF e demais APIs de consulta: operadora; controlador é o cliente que consulta (desconhecido do titular). A base de origem do dado é da Receita Federal (controladora da base CPF), que o publica em portal próprio. Registros de prova de consulta (2.2 b): Infosimples controladora.
- Canal: e-mail do encarregado privacidade@infosimples.com.br (item 6.2). É canal de titulares, mas o item 6.1 restringe os direitos aos tratamentos em que a empresa é controladora. Não declara atender quem só foi consultado por cliente, nem prevê encaminhamento ao cliente.
- Abrangência para não clientes: não demonstrada. O único tratamento em que um titular consultado poderia ter interesse junto à Infosimples como controladora são os registros de prova (2.2 b), para confirmação/acesso e identificação do cliente controlador (art. 18, VII). Pedido de eliminação tende a ser inócuo: resultado é removido em 7 dias e a fonte é a Receita.
- Dados exigidos: a política não especifica; nenhuma exigência desproporcional publicada (sem login, selfie ou documento declarados).
- Riscos: nenhum indício de risco de identidade ou segurança; o risco é de destinatário inadequado (pedido de eliminação a operadora sem base própria).

## 4. Classificação

- Anterior: confirmed.
- Recomendada: probable. Os cinco critérios são atendidos em sentido literal, mas o critério de entrega a terceiros de dados obtidos pela empresa não está demonstrado: as fontes primárias descrevem ferramenta de automação, operadora, sem base própria e com eliminação em 7 dias. Exclusão exigiria regra positiva do projeto (por exemplo, "automação de consulta a fonte pública como operadora, sem base própria"), que hoje não existe nos critérios de excluded; por isso não recomendo excluded. Se o projeto adotar essa regra, há fundamento positivo nas fontes (home "não comercializa bases de dados"; política 2.1.1, 2.1.2, 8.2 b).

## 5. Resultado operacional

- Recomendado: review_required.
- Por quê: canal publicado não cobre expressamente o titular consultado; a empresa é operadora e o controlador é o cliente; a eliminação dirigida à Infosimples não alcança o tratamento relevante.
- Próxima providência: decidir regra de escopo para "automação de consultas como operadora"; se mantido no catálogo, só oferecer o canal para pedido de confirmação/acesso aos registros que a Infosimples guarda como controladora (2.2 b) e de informação sobre o cliente controlador, nunca como pedido padrão de eliminação.

## 6. Correções propostas ao registro

- classification: confirmed -> probable; rationale removido ou reescrito; pending_checks:
  - "Decidir se automação de consultas em tempo real a fontes públicas, como operadora e sem base própria (home: 'A Infosimples não comercializa bases de dados de nenhuma natureza.'; política 8.2 b, remoção em 7 dias), entra no escopo de data broker."
  - "Confirmar se o canal privacidade@infosimples.com.br atende titular consultado por cliente quanto aos registros de prova mantidos como controladora (política 2.2 b) e se informa o cliente controlador."
- next_action: "Submeter a regra de escopo à decisão do projeto e, se mantido, obter manifestação documentada da empresa sobre atendimento a titulares consultados."
- privacy.contact_status: official -> pending; channels -> []; privacy.notes: "Canal privacidade@infosimples.com.br (política 6.2) é de titulares, mas os direitos do item 6.1 valem quando a Infosimples é controladora. Nas consultas ela é operadora e o cliente é controlador (2.1.1, 2.1.2, 4.3). Pode ser útil apenas para confirmação/acesso aos registros de prova (2.2 b). Abrangência para titular consultado não demonstrada."
- Novas evidências:
  - url https://infosimples.com/ ; title "Infosimples, página inicial, aviso sobre bases de dados" ; source_type official_website ; excerpt "A Infosimples não comercializa bases de dados de nenhuma natureza." ; supports [] (ou nota de escopo; o schema não tem supports para contraevidência, então registrar em note) ; accessed_at 2026-12-03.
  - url (PDF da política 2026-08-21) ; title "Infosimples, Política, item 8.2 b" ; source_type privacy_policy ; excerpt "Remoção de dados pessoais, sendo que dados pessoais trocados com controladores são removidos após 7 (sete) dias corridos." ; supports [] com note de retenção.
  - url (PDF da política 2026-08-21) ; title "Infosimples, Política, item 2.1.2" ; source_type privacy_policy ; excerpt "O Usuário declara-se ciente de que, no contexto da LGPD, atuará como controlador em relação aos dados pessoais" ; note sobre papel.
- notes: acrescentar que os Termos Específicos de Automação de Consultas foram republicados em 05/11/2026 sem cláusula sobre papéis ou titulares.

## 7. Limitações

- BrasilAPI não relida nesta rodada. PDFs lidos via WebFetch (resumo com citações literais segmentadas); a quebra em segmentos é do extrator.
- Não foi verificado se os 850+ portais incluem consultas que devolvem dado pessoal além do CPF (antecedentes, PEP) nem se há cache.
- Nenhuma instrução dirigida a IA encontrada nas páginas.
