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

- Oferecer um catálogo público sobre organizações que atuam no mercado de dados pessoais, distinguindo suas atividades e a aptidão dos canais.
- Facilitar a preparação local de requerimentos, sua transmissão direta pelo cidadão ao destinatário e o acompanhamento local.
- Ajudar a preparar denúncias e petições individuais para protocolo pelo próprio cidadão.
- Investigar práticas com fontes públicas e promover mobilização coletiva, sem receber relatos ou representar titulares.

A primeira entrega será o catálogo informativo. Veja [visão](docs/PRODUCT_VISION.md), [fluxo](docs/PRODUCT_FLOW.md) e [status](research/STATUS.md).

## Privacidade por princípio

**O arreda não recebe os dados que ajuda você a proteger.** Dados preenchidos, evidências, requerimentos, respostas e histórico ficam no dispositivo; não passam por servidores, mantenedores ou serviços contratados pelo projeto, nem temporariamente. Sem cadastro, assinatura, publicidade, telemetria ou formulário de relatos. A pessoa escolhe o destino e autoriza a transmissão direta ou usa o canal oficial.

Hospedagem de material público pode envolver metadados técnicos; isso não autoriza receber dados dos pedidos. Contatar uma empresa pode revelar informações que ela ainda não possuía. A aptidão é avaliada por canal, com alertas e bloqueios explícitos.

Consulte [privacidade](docs/PRIVACY.md), [arquitetura](docs/ARCHITECTURE.md), [política de contato](docs/CONTACT_POLICY.md), [ameaças](docs/THREAT_MODEL.md), [atuação coletiva](docs/COLLECTIVE_ACTION.md) e [decisões](docs/DECISOES_2026-12-04.md).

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

O arreda não presta assessoria jurídica nem garante a eliminação dos dados. A LGPD admite hipóteses de tratamento e conservação que independem do consentimento. Exigências de identificação e segurança são avaliadas conforme a [política de contato](docs/CONTACT_POLICY.md).

A inclusão de uma empresa no catálogo não significa que ela tenha cometido qualquer irregularidade ou que possua seus dados. A existência de um canal publicado também não garante que seja adequado para todas as pessoas ou todos os tratamentos. Consulte os [achados que exigem revisão](docs/REVIEW_QUEUE.md).

## Como contribuir

O catálogo de empresas que atuam no Brasil é uma parte central do projeto. Conhece uma empresa que deveria estar na lista? Encontrou um canal de privacidade desatualizado? Abra uma issue com as respectivas fontes.

Contribuições de código, correções com fontes públicas e revisão jurídica dos modelos são bem-vindas.

Não envie relatos de atendimento, casos individuais, dados pessoais, documentos, requerimentos, protocolos ou respostas, mesmo anonimizados, às issues, pull requests ou mantenedores. Procure diretamente a autoridade competente.

## Inspiração

Inspirado no projeto [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers), com foco no contexto brasileiro e na LGPD.

## Licenças

- Código-fonte: [GNU AGPL v3.0](https://www.gnu.org/licenses/agpl-3.0.html).
- Catálogo de dados e documentação originais: [CC BY-SA 4.0](LICENSE-DATA.md), na medida em que sejam protegidos por direitos aplicáveis.

Trechos citados, evidências e demais conteúdos de terceiros não são relicenciados pelo arreda; permanecem sujeitos aos direitos e limitações legais aplicáveis. Consulte [LICENSE-DATA.md](LICENSE-DATA.md).
