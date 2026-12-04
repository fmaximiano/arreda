# arreda

**Uai, e quem deixou?**

Ajuda pessoas a conhecer empresas que tratam dados pessoais, exercer seus direitos e contribuir para uma atuação coletiva fundamentada. Livre, gratuito e de código aberto.

> **Status:** em desenvolvimento. Ainda não há uma versão utilizável. Este documento descreve a proposta do projeto.

## Por que existe

Seu nome, CPF, telefone, endereço e outros dados pessoais podem circular entre empresas que coletam, cruzam e comercializam informações. Essas empresas são conhecidas como *data brokers* (corretores de dados).

A [Lei Geral de Proteção de Dados (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) permite que você descubra quais dados uma empresa possui sobre você, de onde vieram, com quem foram compartilhados e solicite sua eliminação nas hipóteses previstas em lei.

Exercer esses direitos dá trabalho: descobrir quem são essas empresas, encontrar seus canais de atendimento, escrever os requerimentos, guardar os comprovantes e insistir quando a resposta não vem.

O arreda existe para facilitar esse trabalho.

## O que o arreda pretende fazer

- Oferecer um catálogo público, compreensível e fundamentado em fontes, incluindo empresas cuja inclusão não signifique que sejam destinatárias adequadas.
- Facilitar a comunicação individual com empresas escolhidas pela pessoa, em um só lugar quando viável. A pessoa decide quais informações fornecer e autoriza o envio; também poderá usar diretamente os canais disponíveis.
- Ajudar a preparar denúncias de possíveis infrações e petições de titular, organizando evidências, removendo identificadores desnecessários e orientando o protocolo individual pelo canal oficial.
- Reunir relatos voluntários e evidências para fundamentar uma possível atuação coletiva do próprio projeto junto às autoridades competentes. A iniciativa individual é independente. O projeto pretende publicar protocolos divulgáveis, providências e resultados, com revisão de sigilo e risco de identificação.

O projeto não pretende intermediar continuamente uma conversa entre a pessoa e a empresa. A forma de envio, o recebimento de respostas e o acompanhamento ainda dependem de definição técnica e de privacidade. Veja [fluxo do produto](docs/PRODUCT_FLOW.md) e [decisões e pendências](docs/DECISOES_2026-12-04.md).

Veja a [visão de produto](docs/PRODUCT_VISION.md) e o [status das entregas](research/STATUS.md).

## Privacidade por princípio

- Sem cadastro, assinatura, publicidade ou telemetria, conforme a proposta atual.
- Os dados pessoais devem permanecer sob controle da pessoa. O projeto não deve reter dados pessoais ou histórico em uma base central; qualquer trânsito necessário deve ser minimizado, protegido e explicado.
- O tratamento ocorre no dispositivo por padrão. Cada uso de backend exige necessidade demonstrada. Veja a [arquitetura](docs/ARCHITECTURE.md) e o [modelo de ameaças](docs/THREAT_MODEL.md).
- Os destinatários são potencialmente não confiáveis, mesmo quando a pesquisa confirma o enquadramento ou encontra um canal oficial. O envio pode revelar dados a uma empresa que ainda não os possuía. A pessoa deve receber avisos claros, escolher os destinatários e os dados, e autorizar a ação.
- A presença no catálogo não autoriza contato. Empresas que exigem selfie não serão recomendadas para contato pelo arreda, ainda que possam constar do catálogo. Outros canais com risco ou adequação não resolvidos permanecem bloqueados até revisão.
- O arreda não solicita, recebe nem encaminha imagens de documentos de identidade ou selfies. Os detalhes de armazenamento local, envio e tratamento de relatos ainda dependem de definição e validação.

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

Saiba mais sobre os [direitos dos titulares](https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados-1/direito-dos-titulares) e o [procedimento de petição à ANPD](https://www.gov.br/anpd/pt-br/canais_atendimento/cidadao-titular-de-dados/denuncia-peticao-de-titular-referente-lgpd).

## Limites

O arreda não presta assessoria jurídica nem garante a eliminação dos dados. A LGPD admite hipóteses de tratamento e conservação que independem do consentimento. Exigências de identificação e a segurança dos canais devem ser avaliadas caso a caso; o arreda não recomenda contato com empresas que exijam selfie.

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
