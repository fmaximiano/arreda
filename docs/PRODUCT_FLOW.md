# Fluxo de solicitação: simplicidade para o titular

**Status:** proposta funcional para o MVP, sujeita à revisão jurídica. Não descreve funcionalidades já implementadas.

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

1. A pessoa escolhe uma ou mais empresas entre os **destinatários considerados aptos após revisão operacional**. Registros com dúvidas materiais não são oferecidos como prontos para envio.
2. O arreda exibe o canal, a finalidade e a quantidade mínima de dados necessária. CPF, identificadores digitais e outras informações adicionais não são solicitados indiscriminadamente.
3. A pessoa revisa o texto e autoriza explicitamente o envio ou abre o canal externo. Não há envio automático pela simples presença no catálogo.
4. O aplicativo registra localmente o pedido e o comprovante, quando fornecido, e ajuda a acompanhar respostas, prazos específicos e providências cabíveis.
5. Somente quando a resposta exigir uma decisão real o aplicativo apresenta uma nova opção ao titular. Esse segundo passo não é obrigatório em todos os casos.

## Minuta-base a adaptar por destinatário

> Solicito a confirmação da existência de tratamento de dados pessoais relativos a mim e, em caso positivo, o acesso aos dados e às informações cabíveis sobre finalidade, origem e compartilhamentos. Solicito também, nas hipóteses previstas na LGPD, a eliminação dos dados tratados com base em consentimento, bem como a anonimização, o bloqueio ou a eliminação de dados desnecessários, excessivos ou tratados em desconformidade com a lei. Quando aplicável, oponho-me ao tratamento realizado sem consentimento em descumprimento da LGPD. Caso alguma providência não possa ser adotada, peço a indicação dos fundamentos pertinentes. Se essa organização não for responsável pelo tratamento, solicito a identificação do controlador, sempre que possível.

Esta é uma **minuta de trabalho**, não um modelo jurídico definitivamente validado. Não inserir todas as cláusulas cegamente se o contexto da empresa exigir outra formulação.

## Restrições de privacidade

- O catálogo não comprova que a empresa possua dados daquela pessoa.
- Um requerimento pode revelar dados novos a um destinatário. A ferramenta deve avisar sobre isso antes do envio.
- Não solicitar nem armazenar imagens de documentos de identidade ou selfies. Se um canal externo exigir comprovação, a pessoa trata disso diretamente com a empresa.
- Dados e histórico permanecem locais, sem cadastro central ou telemetria.
- O prazo de 15 dias do art. 19 **não** é prazo universal para eliminação, oposição e todos os demais direitos.
- O resultado de uma eventual petição à ANPD depende dos procedimentos e requisitos aplicáveis.

## Fora do MVP inicial

Envio indiscriminado em massa, automação de CAPTCHA ou formulários restritos, armazenamento de documentos de identidade, inferência de canais de contato e decisão automática sobre a legalidade de cada tratamento.
