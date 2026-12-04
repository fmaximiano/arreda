# Auditoria substantiva e revisão operacional dos destinatários

> **Aplicação posterior da política de selfie (04/12/2026):** esta auditoria e seus totais são históricos. A avaliação `ready` não equivale à recomendação atual. A auditoria identificou selfie para **Think Data** e na Central de Ajuda da **Serasa Experian**; ambas ficam sem recomendação de contato pelo arreda sob a política conservadora. No caso Serasa, não se presume que o e-mail do encarregado seja exceção. As exigências dos demais casos `ready` devem ser verificadas antes de qualquer recomendação. Esta atualização documental não altera os registros, o schema ou os resultados históricos da auditoria. Ver [decisões](DECISOES_2026-12-04.md) e [fila de revisão](REVIEW_QUEUE.md).

**Aplicação posterior dos critérios de escopo (04/12/2026).** A [metodologia](METHODOLOGY.md) formaliza a regra de operadores e a interpretação sobre publicidade. As conclusões e os totais de 03/12 permanecem históricos. A [fila](REVIEW_QUEUE.md) registra as verificações por produto que ainda precisam ser feitas.

**Data:** 2026-12-03. **Escopo:** as 15 entidades da fila prioritária de [`REVIEW_QUEUE.md`](REVIEW_QUEUE.md). Os totais abaixo valem **somente para essas 15 entidades** e não se estendem ao catálogo inteiro.

Esta auditoria responde a duas perguntas independentes para cada entidade: (A) se ela se enquadra na definição operacional de data broker do arreda, e (B) se é um destinatário adequado para requerimentos de titulares. O resultado operacional (`ready`, `review_required`, `do_not_contact`) **não é uma nova classificação de data broker** e **não existe no schema**. Ele fica registrado apenas neste documento, conforme a regra de [`METHODOLOGY.md`](METHODOLOGY.md).

Na auditoria, `ready` significava que havia evidência suficiente, segundo os critérios então aplicados, para recomendar o canal ao titular com as ressalvas indicadas. A política posterior de selfie prevalece sobre essa conclusão histórica. **Nenhum canal foi testado por envio.** `ready` não garante resposta, prazo, eliminação nem ausência de exigências adicionais no momento do pedido.

## Método

- Cada caso foi lido por um auditor com responsabilidade delimitada (um lote por tema), sem edição dos registros. Os papéis de trabalho, com URL, data de acesso e trechos, estão em [`research/audit/2026-12-03/`](../research/audit/2026-12-03/).
- Segunda avaliação independente foi feita para o caso crítico (`consulta-de-placa`, dois avaliadores que não leram o trabalho um do outro) e para os casos em que a primeira avaliação mudava a classificação ou recomendava `ready` em caso antes duvidoso (`cpfhub`, `infosimples`, `vivo-ads`, `start-io`). O segundo avaliador leu as fontes antes de ler o primeiro relatório. Divergências estão registradas abaixo e nos papéis de trabalho.
- Concordância entre avaliadores não foi usada como evidência. Onde a dúvida material persistiu, adotou-se a opção mais conservadora.
- As correções nos registros foram aplicadas por uma única pessoa, depois das avaliações, em `research/records/`. Os arquivos derivados foram regenerados por `scripts/assemble.py` e `scripts/validate_catalog.py --export-csv`.

### Limitação de acesso às fontes

O ambiente desta rodada bloqueou o acesso direto do shell a sites externos, de modo que `scripts/fetch_text.py` não pôde ser executado. As páginas foram lidas pela ferramenta WebFetch, que devolve o texto renderizado, mas não garante correspondência byte a byte. Por isso, **toda evidência nova desta auditoria tem `verification.method = manual_review`**, com nota explicando a limitação e pedindo reconferência com `scripts/fetch_text.py --find` em ambiente com rede. Os trechos podem conter diferenças mínimas de pontuação ou espaçamento em relação à página.

A BrasilAPI recusou o acesso automatizado (robots). Quando foi preciso conferir CNPJ, usou-se o espelho de dados abertos `minhareceita.org`, que é fonte de terceiros; essas conferências estão marcadas como tal e devem ser repetidas na BrasilAPI.

### Interpretação adotada para entrega a terceiros em publicidade

O dicionário define `third_party_delivery` como "dados, consultas, perfis, pontuações ou segmentos fornecidos a outras organizações". Nesta auditoria, um segmento foi considerado **fornecido** quando a outra organização recebe registros ou identificadores individuais, ou recebe o segmento de forma utilizável fora do controle do provedor (lista, envio a DSP ou DMP do cliente, licenciamento). **Ativação de audiência dentro da própria rede, com relatórios agregados ao anunciante, não foi considerada fornecimento.** Essa leitura é coerente com o tratamento anterior de `tim-ads`, `rd-ads`, `carrefour-brasil` (probable) e `teads` (excluded), e com os `confirmed` de publicidade que têm fonte de envio a DSP ou DMP (`epsilon`, `retargetly`, `criteo`). A metodologia de 04/12 incorporou essa interpretação.

## Resultado por entidade

Legenda de papel: **C** controladora, **O** operadora, quando comprovado por fonte da própria empresa. "Ev." remete aos ids de evidência do registro em `research/records/<id>.json` e aos papéis de trabalho.

| Id e nome | Classificação anterior → recomendada | Resultado operacional | Papel | Principais achados e dúvidas | Ev. | Próxima providência |
|---|---|---|---|---|---|---|
| `consulta-de-placa` (Consulta de Placa) | confirmed → **probable** | **do_not_contact** | Indeterminado entre duas PJs | Ver seção própria abaixo. | ev1 a ev12 | Revisão humana em navegador; reexame até 2027-03. |
| `casa-dos-dados` (Casa dos Dados) | confirmed → confirmed | **review_required** | Não demonstrado | A API pública devolve quadro societário com nome, documento e faixa etária de sócios e busca por nome de sócio, com chave e saldo pagos (ev8). O único canal é o e-mail geral, indicado para exclusão de cadastro de usuários; nenhum canal para sócio que apenas consta da base. `contact_status` passou de `official` para `pending`. O site recusou acesso automatizado e ev1 a ev6 não foram relidos. | ev6, ev8 | Ler termos e contato em navegador; se ev1 a ev6 não puderem ser relidos, reavaliar a classificação. |
| `infosimples` (Infosimples) | confirmed → **probable** | **review_required** | O nas consultas (cliente é C); C só de cadastro, navegação e registros de prova | Consulta fontes públicas em tempo real em nome do cliente, declara não comercializar bases e remover em 7 dias os dados trocados com clientes (ev7, ev9). O canal de privacidade vale para tratamentos em que é controladora (ev8). `contact_status` passou de `official` para `pending`. | ev1, ev2, ev5, ev7 a ev9 | Decisão de escopo do projeto; verificar APIs de antecedentes e PEP por nome. |
| `serpro` (Serpro) | confirmed → confirmed | **do_not_contact** | O nas bases da Receita (CPF) e Senatran (CNH); cliente é C do uso | Enquadramento passa a repousar no Consulta CPF, que devolve dados da Receita a mais de mil clientes (ev2, ev10). O Datavalid é validação. A própria política remete o titular ao órgão controlador, em geral via Fala.BR (ev11). O portal PDC exige conta GOV.BR prata ou ouro. | ev2, ev6, ev7, ev10, ev11 | Orientar o titular a pedir à Receita Federal ou à Senatran pelo Fala.BR e à empresa que consultou. Reler documentação Datavalid. |
| `cpfhub` (CPFHub.io, LIGLU) | confirmed → confirmed | **ready**, condicionado | C da base de validação; O em cada consulta | A política v5.0 diz literalmente que quem teve o CPF consultado pode exercer direitos diretamente com a empresa (ev7). Com só o CPF, a consulta devolve nome, gênero e nascimento (ev9). A base é realimentada por consultas de clientes confirmadas em fonte oficial (ev8). Pode pedir informações de identidade, sem documento especificado. | ev4, ev5, ev7 a ev9 | Condição: o produto deve orientar o envio apenas de CPF e e-mail e pedir que os dados do pedido não alimentem a base. Sem essa orientação, rebaixar para `review_required`. Reconfirmar CNPJ na BrasilAPI. |
| `think-data` (Think Data) | confirmed → confirmed | **review_required** | C das próprias bases; para a revenda de consulta Serasa, a C é a Serasa | Formulário de 10 etapas exige nome, CPF, nascimento, nome da mãe, e-mail, telefone validado por SMS, RG ou CNH frente e verso, selfie, endereço, caixa de consentimento sem objeto declarado e CAPTCHA, sem alternativa e sem prazo de retenção das imagens. | ev7, ev8 | Decisão humana sobre a proporcionalidade das exigências; o arreda não deve coletar nem repassar documento ou selfie. |
| `vivo-ads` (Vivo Ads, Telefônica Brasil) | confirmed → **probable** | **review_required** | Não demonstrado | Materiais oficiais indicam cruzamento interno e "relatórios sem exportação de dados proprietários" (ev7, ev8). Entrega a terceiros não demonstrada pela interpretação adotada. Resíduos que impedem exclusão: Vivo Ads Track, que a imprensa descreve como veiculado além dos canais do grupo; pacote do Terra Insights; chave do PDV vinda de maquininha ou programa de pontos (ev9, ev10). Central de Privacidade inacessível. | ev2, ev3, ev7 a ev10 | Fonte primária sobre o Vivo Ads Track; ler a Central de Privacidade em navegador. |
| `start-io` (Start.io Inc.) | confirmed → confirmed | **ready**, com ressalvas | C | Termos de licenciamento incluem identificadores de dispositivo e publicidade (ev9); oferta de audiências no Brasil (ev10). O canal de privacidade se dirige a usuários de apps de terceiros. Formulário de opt-out pede só o ID de publicidade (ev13, novo canal). Ressalvas: política em inglês, sem LGPD nem entidade no Brasil; o encarregado pede nome, endereço e e-mail para resposta; não alcança dados já licenciados a parceiros. | ev9 a ev13 | Orientar envio só do ID de publicidade e e-mail; não recomendar apps de terceiros para ver o IDFA. |
| `incode` (Incode Technologies) | confirmed → confirmed | **review_required** | O no eKYC; papel no produto de renda não demonstrado | Entrega de dado individual decorre do endpoint de renda estimada por CPF (ev2, ev7); o eKYC de identidade é validação. O webform mudou de URL e não pôde ser lido; a política remete ao cliente quando a Incode é operadora. `contact_status` passou de `official` para `pending`. | ev2, ev6, ev7 | Confirmar controlador do produto de renda e se o canal atende titular consultado. |
| `sumsub` (Sum and Substance) | confirmed → confirmed | **review_required** | O na verificação; C em antifraude e Sumsub ID | Existe a Sumsub Brasil LTDA (ev6, ev7), não atribuída a este registro. Nos enriquecimentos do Brasil a empresa remete o titular ao cliente (ev8). E-mail do aviso ofuscado; formulário é de suporte geral. Nota de ev2 corrigida. | ev2, ev5 a ev8 | Decidir qual PJ o registro descreve; ler e-mail desofuscado em navegador. |
| `liveramp` (LiveRamp) | confirmed → confirmed | **ready**, com ressalvas | Divergente: processadora (política brasileira e cláusulas, ev11) x controladora conjunta (texto ATS para o Brasil, ev10) | Texto ATS para publishers no Brasil diz que o código pode ser compartilhado com parceiros e outras empresas e indica o e-mail do Brasil a usuários desses sites (ev10). Sem CNPJ. | ev7, ev10, ev11 | O pedido pode ser respondido com remissão ao cliente; registrar a divergência de papel. |
| `taboola` (Taboola Brasil Internet Ltda.) | confirmed → **probable** | **review_required** | C declarada para residentes no Brasil (ev11) | Segmentos e marketplace de audiências são ativação na rede (ev4, ev10); a venda de dados é declarada apenas para estados dos EUA. Os canais se dirigem a visitantes de sites de terceiros, mas o portal não renderizou e os dados exigidos são desconhecidos. | ev4 a ev6, ev10, ev11 | Ler termos para parceiros de dados e o portal em navegador. |
| `empresaqui` (EmpresAqui) | confirmed → confirmed | **ready**, com ressalvas | C | A política define titular incluindo não usuários e chama o e-mail jurídico de canal oficial de privacidade, sem exigir conta. Eliminação atendida "quando juridicamente possível" (ev10); quem exporta os dados passa a ser controlador (ev9). Contatos da API são da empresa, não do sócio. | ev7, ev9, ev10 | Avaliar remover `email` e `phone` de `personal_data_types`. |
| `serasa-experian` (Serasa S.A.) | confirmed → confirmed | **ready** para o e-mail do encarregado, com ressalvas | C | A política diz que os direitos não dependem de cadastro. A Central de Ajuda pede selfie e documento para pedidos LGPD (ev18). Insights Hub segue ofertando extração de dados (ev19). Portais carregados por JavaScript não lidos. Clientes que recebem dados viram controladores autônomos. | ev7, ev18, ev19 | Verificar em navegador login e abrangência dos portais. |
| `tim-ads` (TIM S.A.) | probable → probable | **review_required** | Não demonstrado | Identidade resolvida pelo rodapé (ev5). Política da TIM lida só em cópia no provedor de relações com investidores, dizendo que em regra não compartilha dados com parceiros na publicidade direcionada. Oferta "off network" a esclarecer (ev6). | ev5, ev6 | Não promover; confirmar política e canal em tim.com.br. |

## Consulta de Placa (`consulta-de-placa`)

**Resultado:** classificação rebaixada de `confirmed` para `probable`; resultado operacional **`do_not_contact`**. Os dois avaliadores independentes concordaram em `do_not_contact`. Divergiram na classificação: o primeiro manteria `confirmed` como enquadramento documental com ressalvas; o segundo recomendou `probable`. A divergência foi resolvida pela opção mais conservadora depois que uma terceira leitura confirmou o achado decisivo do segundo avaliador (identidade divergente no rodapé da página do produto).

**O que está demonstrado**

- A CONSULTA DE PLACA LTDA existe, consta como ativa, com início de atividade em 2026-11-04 e endereço igual ao das páginas do site (ev3, ev5; reconferido em espelho de terceiros porque a BrasilAPI bloqueou o acesso).
- A oferta de dados pessoais do proprietário é anunciada em várias páginas, não só no arquivo para LLMs: página inicial, `/produtos`, `/produtos/placa-dados` (R$ 14,97 por consulta, com nome, CPF, endereços, telefones "prontos para WhatsApp" e e-mails, ev6) e `/assinaturas` (ev10).
- A política reconhece que o proprietário do veículo consultado, que não é usuário, pode pedir acesso, correção ou eliminação (ev4).

**O que não está demonstrado ou é contraditório**

- **Identidade do responsável.** A página que vende os dados do proprietário indica no rodapé outra pessoa jurídica, Md Trabalhos e Soluções Digitais LTDA, ativa desde 2019, em outra sala do mesmo endereço (ev7, ev8). As demais páginas, os termos e a política indicam a CONSULTA DE PLACA LTDA. Não se sabe qual é a controladora.
- **Origem dos dados.** A política lista só fontes veiculares oficiais (DETRAN/SENATRAN, FIPE). Os termos falam em "fontes públicas, APIs comerciais, bancos de dados abertos e parceiros" e em "mera intermediadora tecnológica". A origem de telefones, e-mails e CPF do proprietário não é declarada.
- **Funcionamento.** Não há relatório de exemplo. O blog do próprio site afirma que nele "o usuário encontra apenas informações do automóvel" e que oferta paga de nome ou CPF estaria fora da legalidade (ev9), o que contradiz a página do produto.
- **Consistência institucional.** Domínios anteriores ao CNPJ (`.com` de 2024, que redireciona ao `.net` de 2026-01); política atualizada no próprio dia da auditoria; bases legais com inciso trocado (o texto do art. 7º, III aparece rotulado como IV) e inciso X (proteção do crédito) sem relação clara com a finalidade; termos que listam emissão de CRLV-e, serviço que o governo presta gratuitamente ao proprietário (ev12); métricas de uso divergentes entre páginas.
- **Contexto regulatório.** A Portaria DENATRAN 15/2016, publicada no gov.br, veda a cessão a terceiros e "qualquer tipo de intermediação" de dados obtidos por essa via (ev11). A vigência atual desses dispositivos não foi confirmada e o site não declara autorização ou contrato. **Isso não foi tratado como prova de irregularidade.**

**Canal do titular**

O e-mail da política está ofuscado no HTML. Desofuscado pelos dois avaliadores, é o e-mail geral de suporte e vendas, em domínio diferente do site. Não há encarregado, prazo, procedimento de verificação nem opção LGPD no formulário de contato.

**Riscos para o titular que usasse o canal**

- Para pedir, o titular teria de informar placa, nome ou CPF a quem vende dados de contato ligados ao CPF, podendo confirmar ou enriquecer exatamente os dados comercializados.
- Sem procedimento de verificação publicado, um terceiro poderia se passar pelo titular num pedido de acesso, e o titular poderia ser levado a enviar documentos a um endereço cuja titularidade não é verificável.
- Com fornecedores não identificados e controlador indeterminado, o pedido pode ter pouco efeito.

**Recomendação:** não recomendar que usuários forneçam dados ao serviço nem o apresentem como destinatário. Vias alternativas para o titular, a avaliar: ANPD e os canais do SENATRAN e do DETRAN. Reexame previsto até 2027-03.

**Limites desta seção:** nenhuma conta foi criada, nenhuma placa, CPF ou pessoa foi consultada, nada foi comprado ou enviado. O histórico do site (Wayback) e o RDAP do `.com.br` estavam inacessíveis. O arquivo para LLMs contém um convite genérico dirigido a agentes de IA, que foi ignorado.

## Totais (somente as 15 entidades auditadas)

| Item | Quantidade |
|---|---|
| Entidades revisadas | 15 |
| Mantiveram a classificação | 11 (10 `confirmed`, 1 `probable`) |
| Reclassificadas | 4, todas de `confirmed` para `probable`: `consulta-de-placa` (identidade contraditória e origem não declarada), `infosimples` (operadora sem base própria demonstrada; decisão de escopo pendente), `vivo-ads` e `taboola` (entrega a terceiros não demonstrada; oferta documentada é ativação na própria rede) |
| `ready` (com ressalvas) | 5: `cpfhub` (condicionado), `start-io`, `liveramp`, `empresaqui`, `serasa-experian` |
| `review_required` | 8: `casa-dos-dados`, `infosimples`, `think-data`, `vivo-ads`, `incode`, `sumsub`, `taboola`, `tim-ads` |
| `do_not_contact` | 2: `consulta-de-placa`, `serpro` (destinatário inadequado: operador que remete ao órgão controlador) |
| `contact_status` alterado de `official` para `pending` | 3: `casa-dos-dados`, `infosimples`, `incode` |

Efeito no catálogo: `confirmed` passou de 71 para 67 e `probable` de 48 para 52. `unverified` (35) e `excluded` (10) não mudaram.

## Fontes inacessíveis

- Acesso direto do shell a todos os sites (bloqueio de rede do ambiente); páginas lidas por WebFetch.
- BrasilAPI (robots), em todos os casos; usado o espelho `minhareceita.org`.
- `casadosdados.com.br` e portal (recusaram acesso automatizado).
- Central de Privacidade da Vivo (`vivo.com.br`) e da TIM (`tim.com.br`).
- Webform da Incode (`privacy.incode.com` e `incode.com/privacy-inquiries`), por robots.
- Documentação do Datavalid no apicenter do Serpro, por robots; portal PDC exige login GOV.BR.
- Portais da Serasa `conheca-seus-direitos` e `gerenciar-preferencias` e portal `accessrequest` da Taboola (dependem de JavaScript).
- Wayback Machine e `rdap.registro.br`.

## Pendências após aplicação das decisões

1. **Consulta de Placa:** confirmar em navegador qual pessoa jurídica responde pela página do produto e se a política nova trouxe encarregado e procedimento. Manter `do_not_contact` até lá.
2. **Infosimples:** verificar oferta distinta das consultas por conta do cliente que satisfaça os demais critérios. Ausência de base própria, isoladamente, é insuficiente para excluir.
3. **Publicidade:** aplicar a regra por produto em `vivo-ads`, `taboola`, `tim-ads`, `rd-ads` e `carrefour-brasil`. Verificar se alguma oferta entrega dados individualizáveis a terceiros.
4. **Exigências de identificação** (`think-data` e `serasa-experian`): a política posterior já impede recomendação quando a empresa exige selfie. Verificar a abrangência da exigência e outras exigências sem presumir exceção para outro canal. A auditoria histórica não foi refeita.
5. **Condição do `ready` da CPFHub:** a sugestão de minimização da auditoria é histórica. Reconferir requisitos, finalidade, riscos e aptidão antes de oferecer qualquer orientação de envio.
6. **Canais de empresas estrangeiras sem LGPD na política** (`start-io`, `liveramp`, `incode`, `sumsub`, `taboola`): esta auditoria tratou a ausência de menção à LGPD como ressalva de exequibilidade, não como impedimento. Exigir canal que reconheça a LGPD seria regra nova.
7. **Sumsub:** decidir se o registro descreve a Sum and Substance Ltd. ou a Sumsub Brasil LTDA.
8. **Reconferência literal:** rodar `scripts/fetch_text.py --find` sobre as evidências com `method = manual_review` desta data, em ambiente com rede, e repetir as consultas de CNPJ na BrasilAPI.

## Proposta de estrutura (não implementada)

O resultado operacional continua fora do schema. Se o projeto decidir incorporá-lo, a proposta mínima é um objeto separado da classificação, por exemplo `operational_review: {status: ready | review_required | do_not_contact, reviewed_at, conditions[], notes}`, com atualização coordenada de schema, validador, dicionário, montagem e exportação, e com a regra de que `ready` nunca é inferido de `contact_status = official`. Nenhuma dessas mudanças foi feita nesta rodada.

## Triagem dos demais `confirmed`

Não realizada nesta rodada. A fila prioritária consumiu o tempo disponível com duas avaliações nos casos críticos e contraditórios. Recomenda-se, na próxima rodada, triar primeiro os `confirmed` com `contact_status = official` cujo canal seja e-mail geral ou de suporte, e os de consulta por placa, CPF ou telefone voltados ao público, pelo risco de expor dados de titulares a destinatários inadequados.

## Validação executada

Em 2026-12-03, após as correções e a remontagem:

```
python3 scripts/validate_catalog.py --records research/records --pre-verification
  164 registros avulsos verificados em research/records
  0 erro(s), 0 aviso(s)
python3 scripts/assemble.py
  brokers 67 / candidates 87 / excluded 10
python3 scripts/validate_catalog.py --export-csv
python3 scripts/validate_catalog.py
  0 erro(s), 1 aviso(s)   (aviso preexistente: domínio epsilon.com em epsilon e retargetly)
```

`research/verify_auto.py` e `--check-urls` não foram executados, porque dependem de acesso de rede que o ambiente bloqueou. Schema, validador e scripts não foram alterados; por isso os testes negativos da metodologia não precisaram ser repetidos.
