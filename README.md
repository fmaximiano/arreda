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

1. Você consulta o catálogo de empresas e escolhe quais deseja contatar.
2. O arreda prepara os requerimentos com os dados estritamente necessários e a fundamentação legal aplicável.
3. Você revisa e autoriza o envio pelos canais oficiais das empresas.
4. O arreda registra os pedidos, acompanha as respostas e prepara cobranças quando necessário.
5. Se o pedido não for atendido adequadamente, o arreda organiza as evidências para uma eventual petição à ANPD.

Você também poderá solicitar informações sobre a origem e o compartilhamento dos seus dados. As empresas identificadas nas respostas poderão ser incluídas em novas rodadas de solicitações, mediante sua aprovação.

## Privacidade por princípio

- Sem cadastro, assinatura, publicidade ou telemetria.
- Dados pessoais e histórico de solicitações armazenados localmente, sem uma base central de usuários.
- Nenhum requerimento enviado sem sua autorização.
- Nenhum documento de identidade coletado pela ferramenta.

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

A inclusão de uma empresa no catálogo não significa que ela tenha cometido qualquer irregularidade ou que possua seus dados.

## Como contribuir

O catálogo de empresas que atuam no Brasil é uma parte central do projeto. Conhece uma empresa que deveria estar na lista? Encontrou um canal de privacidade desatualizado? Abra uma issue com as respectivas fontes.

Contribuições de código, revisão jurídica dos requerimentos e relatos sobre o atendimento das empresas também são bem-vindos.

Não publique dados pessoais, documentos, requerimentos ou respostas identificáveis nas issues ou pull requests.

## Inspiração

Inspirado no projeto [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers), com foco no contexto brasileiro e na LGPD.

## Licenças

- Código-fonte: [GNU AGPL v3.0](https://www.gnu.org/licenses/agpl-3.0.html).
- Catálogo de dados e documentação: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), na medida em que sejam protegidos por direitos aplicáveis.

Conteúdos de terceiros permanecem sujeitos às suas respectivas licenças.
