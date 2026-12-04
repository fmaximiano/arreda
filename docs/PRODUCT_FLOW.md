# Fluxo de solicitação: simplicidade para o titular

**Status:** proposta funcional em revisão, sujeita à avaliação jurídica, técnica e de privacidade. Não descreve funcionalidades já implementadas. A direção e as decisões pendentes constam em [DECISOES_2026-12-04.md](DECISOES_2026-12-04.md).

## Decisão de produto

O arreda deve permitir que a pessoa **faça um único requerimento inicial por destinatário**, sem obrigá-la a esperar a resposta de um pedido de acesso para depois solicitar a eliminação.

No requerimento inicial, a ferramenta deve combinar, conforme o caso:

1. Confirmação da existência de tratamento e acesso aos dados do titular.
2. Informação sobre finalidades, origem dos dados, critérios aplicáveis e entidades com as quais houve compartilhamento, respeitados os limites legais.
3. Solicitação de eliminação de dados tratados com consentimento, ressalvadas as hipóteses legais de conservação, e de anonimização, bloqueio ou eliminação de dados desnecessários, excessivos ou tratados irregularmente, **quando essas hipóteses estiverem presentes**.
4. Oposição a tratamento sem consentimento que descumpra a LGPD, quando aplicável.
5. Pedido de fundamentação específica para eventual impossibilidade de atendimento e, quando o destinatário não for o controlador, indicação do responsável, sempre que possível.

Não pressupor que todo tratamento seja irregular nem prometer eliminação irrestrita. A ferramenta pode oferecer ajustes opcionais, mas **não exigir a escolha de cada direito individualmente** como condição para prosseguir.

Referências: LGPD, arts. 18 e 19 (https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm); orientações da ANPD (https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados-1/direito-dos-titulares).

## Jornada simples

1. A pessoa consulta o catálogo público em linguagem simples e escolhe empresas entre os **destinatários considerados aptos após revisão operacional**. O catálogo pode mostrar empresas bloqueadas, com o motivo, sem oferecê-las para contato. Exigência de selfie impede recomendação; dúvida material impede disponibilizar como apto.
2. O arreda exibe o canal, a finalidade e a quantidade mínima de dados necessária. CPF, identificadores digitais e outras informações adicionais não são solicitados indiscriminadamente.
3. O navegador prepara o texto localmente. A pessoa revisa texto, canal e dados por destinatário e autoriza explicitamente o envio direto quando disponível. Nos demais casos, pode copiar ou exportar a minuta e abrir o canal oficial. Não há envio automático pela simples presença no catálogo.
4. A solução deve ajudar a pessoa a guardar comprovantes e acompanhar respostas, prazos e providências. O mecanismo local, a persistência e o acesso a respostas ainda precisam ser definidos; não se presume uma caixa de entrada ou histórico no servidor.
5. Somente quando a resposta exigir uma decisão real o aplicativo apresenta uma nova opção ao titular. Esse segundo passo não é obrigatório em todos os casos.

## Minuta-base a adaptar por destinatário

> Solicito a confirmação da existência de tratamento de dados pessoais relativos a mim e, em caso positivo, o acesso aos dados e às informações cabíveis sobre finalidade, origem e compartilhamentos. Solicito também, nas hipóteses previstas na LGPD, a eliminação dos dados tratados com base em consentimento, bem como a anonimização, o bloqueio ou a eliminação de dados desnecessários, excessivos ou tratados em desconformidade com a lei. Quando aplicável, oponho-me ao tratamento realizado sem consentimento em descumprimento da LGPD. Caso alguma providência não possa ser adotada, peço a indicação dos fundamentos pertinentes. Se essa organização não for responsável pelo tratamento, solicito a identificação do controlador, sempre que possível.

Esta é uma **minuta de trabalho**, não um modelo jurídico definitivamente validado. Não inserir todas as cláusulas cegamente se o contexto da empresa exigir outra formulação.

## Restrições de privacidade

- Todo destinatário é potencialmente não confiável. O catálogo não comprova que a empresa possua dados daquela pessoa.
- Um requerimento pode revelar dados novos a um destinatário. A ferramenta deve avisar sobre isso antes do envio.
- Não solicitar, receber, armazenar ou encaminhar imagens de documentos de identidade ou selfies. Se houver exigência de selfie, o arreda não recomenda essa empresa para contato. Outras exigências de identificação precisam de avaliação específica; não orientar entrega automática de documentos.
- Não reter dados pessoais ou histórico em base central. Preparar no dispositivo por padrão. Eventual trânsito por servidor requer necessidade demonstrada, revisão de privacidade e controles verificáveis. Ver [arquitetura](ARCHITECTURE.md).
- O prazo de 15 dias do art. 19 **não** é prazo universal para eliminação, oposição e todos os demais direitos.
- O resultado de uma eventual petição à ANPD depende dos procedimentos e requisitos aplicáveis.

## Fora do MVP inicial

Envio indiscriminado em massa, automação de CAPTCHA ou formulários restritos, armazenamento de documentos de identidade, inferência de canais de contato e decisão automática sobre a legalidade de cada tratamento.

## Comunicação e atuação coletiva

A interface deve facilitar a preparação e o envio a várias empresas selecionadas, com revisão dos destinatários, do texto e das informações. Um requerimento por empresa continua sendo a referência funcional, sem obrigar pedidos separados de acesso e eliminação. O modo de autorização de um conjunto de envios, os meios disponíveis por canal e o acompanhamento precisam ser projetados. A conveniência não elimina o risco de revelar dados a empresas que não os possuíam; o projeto deve alertar e bloquear fluxos considerados inadequados.

Em frente distinta, o arreda poderá receber relatos voluntários e fundamentar manifestações próprias de interesse coletivo com evidências públicas e investigação independente. Não presumir autorização para repassar dados identificáveis nem confundir relatos com denúncia individual em nome do titular. O titular preserva a possibilidade de denunciar por conta própria. Os meios de recebimento, triagem, verificação e eliminação de relatos são pendências; sem um desenho seguro e verificável, a funcionalidade não deve ser anunciada como disponível.

## Denúncia individual e petição de titular

| Via | Finalidade | Preparação assistida |
| --- | --- | --- |
| Denúncia | Comunicar à autoridade uma possível infração à legislação de proteção de dados. | Descrever a prática, identificar a organização quando possível e organizar indícios verificáveis. Explicar os requisitos da via anônima quando disponível. |
| Petição de titular | Reclamar à ANPD de direito individual que o controlador não atendeu ou não resolveu satisfatoriamente. | Identificar titular e controlador, organizar o pedido anterior, comprovante de contato e resposta ou registro da falta de resposta. |

A assistência deve distinguir fatos, indícios e alegações, remover identificadores dispensáveis e revisar anexos e metadados. Antes do protocolo pela própria pessoa, explicar quais dados são necessários e quem poderá recebê-los. A autoridade pode compartilhar informações com o agente de tratamento conforme o procedimento aplicável. Reconferir canal oficial, autenticação, exigências de prova, anonimato, sigilo e compartilhamento antes de implementar. Consulte a [orientação da ANPD](https://www.gov.br/anpd/pt-br/canais_atendimento/cidadao-titular-de-dados/denuncia-peticao-de-titular-referente-lgpd).

Para manifestações próprias, publicar apenas protocolos divulgáveis, providências e resultados revisados quanto a sigilo e reidentificação. Consulte o [modelo de ameaças](THREAT_MODEL.md).
