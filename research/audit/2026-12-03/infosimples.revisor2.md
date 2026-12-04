# Revisão independente infosimples (revisor2, 2026-12-03)

Método: leitura própria do registro research/records/infosimples.json e das fontes primárias por WebFetch ANTES de abrir infosimples.auditorOp.md; confronto na seção 8. Só o que está entre aspas é tratado como literal (WebFetch mistura resumo e citação). Nenhuma consulta, conta ou contato.

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (<=300 car.) | Sustenta / contradiz |
|---|---|---|---|---|
| https://infosimples.com/ | 2026-12-03 | sim | "A Infosimples não comercializa bases de dados de nenhuma natureza." | Autodeclaração de ausência de base própria à venda. Não nega a entrega, por consulta, de dado individual obtido da fonte. |
| idem | 2026-12-03 | sim | "As consultas feitas através da plataforma de automação da Infosimples são realizadas em tempo real nas fontes originais" | Conduto técnico: a fonte é o portal público, não acervo da empresa. |
| idem | 2026-12-03 | sim | "Tribunais de Justiça, TRF, TST, TJ, STJ, TRT, TSE, TCU, TCE, Antecedentes Criminais, PEP" | Catálogo de compliance com fontes potencialmente nominais; retorno por PF não verificado. |
| idem (rodapé) | 2026-12-03 | sim | "Av. Paulista, 326, CJ 158-E. CEP: 01310-902. São Paulo, SP." | Brasil e identidade. |
| https://infosimples.com/consultas/receita-federal-cpf/ | 2026-12-03 | sim | "permite consultar dados cadastrais de uma Pessoa Física" ; campos incluem "nome", "nome_social", "data_inscricao", "ano_obito", "situacao_cadastral" | PF e entrega de dado individual. Entradas: CPF E data de nascimento; fonte declarada: ConsultaPublica.asp da Receita. |
| https://infosimples.com/termos/ | 2026-12-03 | sim | "A Infosimples atua de forma independente, sem vínculo formal, societário ou institucional com os órgãos, entidades" | Lista documentos vigentes: Termos Gerais 22/09/2026; Política 21/08/2026; Termos de Automação de Consultas 05/11/2026. |
| https://storage.googleapis.com/infosimples-termos/2026-08-21/politica-de-privacidade-e-protecao-de-dados-pessoais.pdf | 2026-12-03 | sim | "As atividades da INFOSIMPLES a caracterizam predominantemente como uma operadora de dados pessoais." | Papel de operadora (2.1.1). |
| idem | 2026-12-03 | sim | "Produzir registro e/ou prova, para os Clientes/contratantes e/ou para autoridades competentes" | 2.2.1(b): controladora de registros de prova das consultas; prazo só "pelo período estritamente necessário" (2.2.2). |
| idem | 2026-12-03 | sim | "Remoção de dados pessoais, sendo que dados pessoais trocados com controladores são removidos após 7 (sete) dias corridos." | 8.2(b): resultados trocados com clientes removidos em 7 dias. Não fica claro se alcança os registros de 2.2.1(b) nem os logs de 8.2(e). |
| idem | 2026-12-03 | sim | "Ao tratar dados pessoais na posição de controladora, a INFOSIMPLES oferecerá aos Titulares os direitos estabelecidos no art. 18 da LGPD" | 6.1 restringe direitos aos tratamentos como controladora. |
| idem | 2026-12-03 | sim | "Em caso de requisições quanto aos dados tratados pela Infosimples," ... "pode entrar em contato com o encarregado pelo tratamento através do e-mail privacidade@infosimples.com.br." | 6.2: canal do encarregado; não menciona titular consultado por cliente nem encaminhamento ao cliente. |
| https://storage.googleapis.com/infosimples-termos/2026-11-05/termos-especificos-do-servico-de-automacao-de-consultas.pdf | 2026-12-03 | sim | "Trata-se de solução de automação de consultas a Dados" ; "possui todas as autorizações necessárias, em especial quando envolvendo dados pessoais" | Natureza de automação; cliente declara autorizações (1.5). Nada sobre armazenar, cachear ou reutilizar resultados. |
| https://brasilapi.com.br/api/cnpj/v1/13480077000158 | 2026-12-03 | não tentado (BrasilAPI bloqueada por robots nesta sessão) | n/a | ev6 não relido. |

## 2. Avaliação A

- Identidade: atendido (política e rodapé; CNPJ 13.480.077/0001-58).
- Oferta atual no Brasil: atendido (documentos de 08 a 11/2026; página da API ativa).
- Pessoas físicas: atendido (nome, situação, óbito).
- Fontes externas: atendido, mas a fonte é o próprio portal público consultado em tempo real; a empresa não declara base própria.
- Disponibilização individualizável a terceiros: atendido literalmente (cliente recebe o resultado individual), mas como conduto técnico e operadora. Na API de CPF o cliente já precisa ter CPF e nascimento, e a Receita só responde se ambos baterem; o ganho do cliente é nome, situação e óbito. É meio-termo entre validação e consulta.
- Controlador x operador: operadora nas consultas; controladora só de cadastro, registros de prova e conformidade.

Sobre a pergunta do líder (a frase sobre não comercializar bases e a retenção de 7 dias sustentam o rebaixamento?):
- A frase da home, isolada, NÃO sustenta. É autodeclaração do mesmo tipo de "não operamos como data broker" da CPFHub, que os dois auditores desconsideraram. Além disso, diz respeito a vender bases, não a entregar resultado por consulta, que é exatamente o que a empresa faz.
- A retenção de 7 dias, isolada, também NÃO sustenta o rebaixamento quanto ao enquadramento: o critério é disponibilização, não armazenamento. E o 8.2(b) não cobre claramente os registros de prova (2.2.1 b) nem os logs (8.2 e), para os quais não há prazo.
- O que sustenta o probable é o conjunto estrutural, corroborado por fontes não autodeclaratórias: operadora (2.1.1), consulta em tempo real na fonte original, termos de automação sem base ou reutilização, entrada que exige dado que o cliente já detém. Isso configura uma questão de ESCOPO não resolvida pela metodologia (conduto de fonte pública como operadora), não falta de evidência dos cinco critérios.
- Fator que poderia restaurar confirmed: produtos de compliance (antecedentes, tribunais, PEP) que devolvam dado pessoal a partir de nome ou CPF sem exigir dado já detido. Não verificado.

## 3. Avaliação B

- PJ: INFOSIMPLES PROCESSAMENTO DE DADOS LTDA, São Paulo/SP.
- Papel relevante para o titular consultado: operadora; controlador é o cliente (desconhecido do titular); a base de origem é da Receita.
- Canal: privacidade@infosimples.com.br, canal do encarregado (não suporte), mas o 6.1 limita direitos aos tratamentos como controladora.
- Não usuários: não demonstrado para o pedido típico (eliminação). Plausível para confirmação e acesso aos registros de prova (2.2.1 b) e para pedir a identidade do cliente controlador; não há compromisso de informá-lo.
- Dados exigidos: não especificados; sem login, selfie ou documento publicados.
- Riscos: nenhum de segurança ou identidade. Risco de destinatário inadequado e de pedido inócuo (resultado já apagado; dado continua na Receita). Para localizar registros, a empresa provavelmente precisaria do CPF, que já recebe dos clientes; risco de enriquecimento baixo, pois não há base.

## 4. Classificação

- Anterior: confirmed. Recomendada: probable, com rationale corrigido: rebaixamento por questão de escopo (automação de consulta a fonte pública como operadora, sem base própria), não por contraevidência da frase de marketing nem pela retenção. Não recomendo excluded: falta regra positiva na metodologia. Se o projeto entender que entregar resultado individual de fonte externa basta, confirmed é sustentável pelas mesmas fontes; registrar a decisão em notes.

## 5. Resultado operacional

- Recomendado: review_required (concordo). Canal existe e é de titulares, mas não cobre expressamente o titular consultado no tratamento relevante.
- Próxima providência: (1) decisão de escopo do projeto; (2) verificar se APIs de compliance devolvem dados de PF por nome; (3) se mantido, oferecer o canal apenas para acesso aos registros de prova e identificação do cliente controlador, nunca como pedido padrão de eliminação.

## 6. Correções propostas ao registro

- classification: confirmed -> probable.
- rationale: reescrever indicando que os cinco critérios são atendidos literalmente, mas a entrega a terceiros ocorre como operadora e conduto em tempo real da Receita, sem base própria; enquadramento depende de regra de escopo.
- pending_checks:
  - "Decidir se automação de consultas em tempo real a fontes públicas, como operadora e sem base própria (política 2.1.1; home: consultas 'em tempo real nas fontes originais'), entra no escopo."
  - "Verificar se APIs de compliance (antecedentes, tribunais, PEP) devolvem dados de PF a partir de nome ou CPF sem exigir dado já detido pelo cliente."
  - "Confirmar prazo de guarda dos registros de prova (política 2.2.1 b) e logs (8.2 e); 8.2 b (7 dias) não os cobre expressamente."
- privacy.contact_status: official -> pending; channels -> []; privacy.notes: "Canal privacidade@infosimples.com.br (política 6.2) é do encarregado, mas o 6.1 limita os direitos a tratamentos 'na posição de controladora'. Nas consultas a empresa é operadora (2.1.1) e o cliente é controlador. Pode servir para acesso aos registros de prova (2.2.1 b) e para pedir a identidade do cliente; abrangência para titular consultado não demonstrada."
- Novas evidências (sem supports positivos, como nota):
  - url https://infosimples.com/ ; source_type official_website ; excerpt "As consultas feitas através da plataforma de automação da Infosimples são realizadas em tempo real nas fontes originais" ; note "conduto em tempo real, sem base própria".
  - url https://infosimples.com/ ; excerpt "A Infosimples não comercializa bases de dados de nenhuma natureza." ; note "autodeclaração; não decisiva".
  - url (PDF da política 2026-08-21) ; excerpt "Ao tratar dados pessoais na posição de controladora, a INFOSIMPLES oferecerá aos Titulares os direitos estabelecidos no art. 18 da LGPD" ; note "limite de abrangência do canal".
  - url (PDF da política 2026-08-21) ; excerpt "Remoção de dados pessoais, sendo que dados pessoais trocados com controladores são removidos após 7 (sete) dias corridos." ; note "retenção de resultados; não cobre expressamente registros de prova".

## 7. Fontes inacessíveis e limitações

- BrasilAPI bloqueada nesta sessão; CNPJ não relido.
- PDFs lidos via WebFetch; trechos não comparados byte a byte.
- Termos Gerais (22/09/2026) não lidos.
- Nenhuma instrução dirigida a IA encontrada.

## 8. Confronto com auditorOp

- Concordância: probable; review_required; contact_status pending; não excluded; papel de operadora; utilidade restrita do canal aos registros de prova.
- Divergência 1 (fundamento): auditorOp apoia o rebaixamento em parte na frase "não comercializa bases" e na remoção em 7 dias. Para mim nenhuma das duas, isolada, derruba critério: a frase é autodeclaração (incoerente tratá-la como decisiva aqui e não na CPFHub) e trata de venda de bases, não de entrega por consulta; os 7 dias tratam de retenção, não de disponibilização. O fundamento correto é estrutural (operadora, conduto em tempo real, entrada já detida pelo cliente) e configura questão de escopo.
- Divergência 2 (alcance dos 7 dias): auditorOp conclui "não há acervo próprio duradouro". O 8.2(b) cobre "dados pessoais trocados com controladores"; registros de prova (2.2.1 b) e logs (8.2 e) não têm prazo. Pode haver registro duradouro de que o CPF foi consultado, o que, aliás, é o que torna o canal útil.
- Divergência 3 (citação): auditorOp cita o 6.1 como "quando atuar como controladora"; o texto que obtive é "Ao tratar dados pessoais na posição de controladora". Sentido equivalente, mas a citação literal deve ser corrigida antes de virar excerpt.
- Divergência 4 (lacuna): recomendo verificar os produtos de compliance antes de fechar a classificação; podem restaurar confirmed.
