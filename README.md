# arreda

**Uai, e quem deixou?**

Envia pedidos de eliminação de dados pessoais a data brokers, com base na LGPD, e cobra quem não responde. Livre, gratuito e de código aberto.

> **Status:** em desenvolvimento. Ainda não há uma versão utilizável. Este documento descreve a proposta do projeto.

## Por que existe

Seu nome, CPF, telefone, endereço e outros dados pessoais podem circular entre empresas que coletam, cruzam e comercializam informações. Essas empresas são conhecidas como *data brokers* (corretores de dados).

A [Lei Geral de Proteção de Dados (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) permite que você descubra quais dados uma empresa possui sobre você, de onde vieram, com quem foram compartilhados e solicite sua eliminação nas hipóteses previstas em lei.

Exercer esses direitos dá trabalho: descobrir quem são essas empresas, encontrar seus canais de atendimento, escrever os requerimentos, guardar os comprovantes e insistir quando a resposta não vem.

O arreda existe para facilitar esse trabalho.

## Como vai funcionar

1. Você consulta o catálogo e escolhe quais empresas deseja contatar. O arreda distingue empresas pesquisadas de **destinatários com canal adequado para o seu pedido**.
2. O arreda prepara **um requerimento inicial por destinatário**, reunindo confirmação e acesso aos dados, informações sobre origem e compartilhamento e, quando cabível, eliminação ou oposição ao tratamento. Você não precisa esperar uma resposta para só então solicitar as providências legais aplicáveis.
3. Você revisa os destinatários, o texto e as informações pessoais estritamente necessárias e autoriza cada envio ou utiliza o canal externo indicado.
4. O arreda registra os pedidos, acompanha as respostas e prepara cobranças quando necessário, respeitando os prazos aplicáveis a cada direito.
5. Se o pedido não for atendido adequadamente, o arreda organiza as evidências para uma eventual petição à ANPD.

Se uma resposta revelar outros agentes de tratamento ou exigir uma decisão sua, o arreda poderá sugerir um novo passo, sempre mediante sua aprovação. O fluxo proposto está detalhado em [Fluxo de solicitação](docs/PRODUCT_FLOW.md).

## Privacidade por princípio

- Sem cadastro, assinatura, publicidade ou telemetria.
- Dados pessoais e histórico de solicitações armazenados localmente, sem uma base central de usuários.
- Nenhum requerimento enviado sem sua autorização.
- Nenhum documento de identidade ou selfie coletado ou armazenado pela ferramenta. Quando a empresa exigir comprovação, o titular tratará disso diretamente no canal oficial dela.

Enviar um requerimento a uma empresa que ainda não possui seus dados pode acabar revelando informações a ela. Por isso, você escolhe os destinatários e quais informações fornecer.

## Base legal

| Dispositivo da LGPD | Direito do titular |
| --- | --- |
| Art. 18, I e II | Confirmação do tratamento e acesso aos dados |
| Art. 18, IV | Anonimização, bloqueio ou eliminação de dados desnecessários, excessivos ou tratados irregularmente |
| Art. 18, VI | Eliminação de dados tratados com consentimento, ressalvadas as hipóteses do art. 16 |
| Art. 18, VII | Informação sobre as entidades com as quais houve compartilhamento de dados |
| Art. 18, IX | Revogação do consentimento |
| Art. 18, § 2º | Oposição ao tratamento sem consentimento quando houver descumprimento da LGPD |
| Art. 18, § 1º | Direito de peticionar à ANPD |
| Art. 18, § 5º | Atendimento gratuito do requerimento |
| Art. 19 | Confirmação e acesso em formato simplificado imediatamente, ou declaração completa em até 15 dias |

O prazo de 15 dias do art. 19 não se aplica indistintamente a todos os pedidos. O acompanhamento considerará os prazos legais e regulamentares aplicáveis a cada solicitação.

Saiba mais sobre os [direitos dos titulares](https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados-1/direito-dos-titulares) e o [procedimento de petição à ANPD](https://www.gov.br/anpd/pt-br/fluxo-da-peticao-do-titular).

## Limites

O arreda não presta assessoria jurídica nem garante a eliminação dos dados. A LGPD admite hipóteses de tratamento e conservação que independem do consentimento. Quando houver necessidade legítima de comprovação de identidade, caberá ao titular avaliar como proceder por um canal oficial e seguro.

A inclusão de uma empresa no catálogo não significa que ela tenha cometido qualquer irregularidade ou que possua seus dados. A existência de um canal publicado também não garante que seja adequado para todas as pessoas ou todos os tratamentos. Consulte os [achados que exigem revisão](docs/REVIEW_QUEUE.md).

## Como contribuir

O catálogo de empresas que atuam no Brasil é uma parte central do projeto. Conhece uma empresa que deveria estar na lista? Encontrou um canal de privacidade desatualizado? Abra uma issue com as respectivas fontes.

Contribuições de código, revisão jurídica dos requerimentos e relatos sobre o atendimento das empresas também são bem-vindos.

Não publique dados pessoais, documentos, requerimentos ou respostas identificáveis nas issues ou pull requests.

## Inspiração

Inspirado no projeto [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers), com foco no contexto brasileiro e na LGPD.

## Licenças

- Código-fonte: [GNU AGPL v3.0](https://www.gnu.org/licenses/agpl-3.0.html).
- Catálogo de dados e documentação originais: [CC BY-SA 4.0](LICENSE-DATA.md), na medida em que sejam protegidos por direitos aplicáveis.

Trechos citados, evidências e demais conteúdos de terceiros não são relicenciados pelo arreda; permanecem sujeitos aos direitos e limitações legais aplicáveis. Consulte [LICENSE-DATA.md](LICENSE-DATA.md).
