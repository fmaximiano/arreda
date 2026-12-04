# Achados duvidosos e revisão operacional do catálogo

**Revisão documental em 2026-12-03.** Esta fila registra questões que precisam ser verificadas antes de utilizar os registros como destinos de requerimentos. **Não é lista de empresas infratoras, acusação de fraude nem reclassificação automática do catálogo.**

As observações partem dos registros e da documentação disponíveis no repositório. Não equivalem a uma verificação independente e atualizada de todos os sites, serviços e canais. Os números do relatório de pesquisa e os arquivos `data/*.json` permanecem inalterados até revisão de fontes.

## Duas perguntas independentes

1. **Enquadramento na pesquisa:** a entidade satisfaz a definição operacional de data broker? É o que o campo `classification` procura representar.
2. **Aptidão para o requerimento:** há identificação suficientemente confiável do destinatário, ele pode ser o controlador do tratamento visado e o canal atende titulares naquela condição? Um `privacy.contact_status = official` confirma a publicação do canal, **não** seu funcionamento, sua abrangência para qualquer titular ou a viabilidade do envio.

Para o futuro MVP, recomenda-se uma avaliação operacional separada: **apto**, **revisão necessária** ou **não disponibilizar para envio**. Essa avaliação ainda **não existe no schema**, portanto não deve ser apresentada como um campo já implementado. Na ausência de confirmação, o destino permanece indisponível para envio automático ou orientado pela ferramenta.

## Fila prioritária

| Registro | Prioridade | Achado ou dúvida | Verificação necessária |
|---|---|---|---|
| `consulta-de-placa` | Crítica | Empresa de constituição muito recente, cuja oferta declarada inclui dados pessoais do proprietário obtidos por placa; o próprio registro relata fontes de contatos pouco detalhadas e canal ofuscado. Isso não é prova de fraude ou irregularidade. | Conferir independentemente identidade, responsável, produto real, origem documentada, política e canal; não apresentar como destino pronto para envio antes disso. |
| `casa-dos-dados` | Alta | Canal `official` é um contato geral que menciona exclusão de dados de usuários cadastrados, sem prova de atendimento a sócios que apenas constam de bases republicadas. | Verificar canal específico para pessoa física não usuária; se a dúvida persistir, alterar `contact_status` para `pending` na fonte canônica após revisão. |
| `infosimples` | Alta | Política indica atuação predominantemente como operadora em consultas feitas por clientes. | Identificar, por produto, quem é controlador e se o canal recebe requerimentos do titular consultado. |
| `serpro` | Alta | Há tratamentos e serviços distintos; o próprio registro alerta que controladores podem ser outros órgãos. | Diferenciar consulta e validação, identificar responsável pelo tratamento e canal aplicável. |
| `cpfhub` | Alta | O registro relata incerteza de papel e de canal para titulares consultados por clientes. | Verificar se há tratamento próprio como controladora e canal que aceite terceiros não clientes. |
| `think-data` | Alta | Formulário de direitos pede dados pessoais extensos e comprovação documental. | Conferir canal e requisitos atuais; verificar se há exigência de selfie; se houver, não recomendar contato. Avaliar outras exigências sem coletar documentos no arreda. |
| `vivo-ads` | Alta | Há divergência material entre ativação de audiência para anunciantes e entrega de dados individualizados; política e canal estavam inacessíveis à pesquisa automatizada. | Rever suficiência do enquadramento e papel do anunciante; validar canal em navegador. |
| `start-io` | Alta | A presença no Brasil foi inferida de páginas de audiências por cidade; documentação não identifica entidade ou política brasileira. | Confirmar operação brasileira relevante, destinatário e canal aplicável ao titular. |
| `incode`, `sumsub`, `liveramp`, `taboola` | Alta | Registros internacionais apresentam ressalvas de entidade responsável, atuação no Brasil ou abrangência do canal. | Conferir por produto, território e papel de controlador/operador; manter as pendências explícitas. |
| `empresaqui` | Média | Oferta baseada em republicação de quadro societário de fonte pública; direitos de eliminação podem depender do tratamento e da base legal. | Confirmar escopo da oferta, papel da entidade e o que o canal admite para sócio não cliente. |
| `serasa-experian` | Média | Há evidências consistentes do enquadramento; a navegação e as exigências de alguns portais de titulares não foram testadas. | Confirmar manualmente qual canal usar por produto e quais dados são exigidos. |
| `tim-ads` | Média | Já classificada como `probable` pela pesquisa; não está claro se há entrega de dados individualizados ou apenas relatórios. | Não promover sem fonte primária adicional. |

## Regra conservadora para selfie e consequências

Quando a empresa exigir selfie, ela pode permanecer no catálogo informativo, mas o arreda não a recomenda nem a habilita como destinatária. Registrar a exigência e a fonte, indicar o bloqueio e seu motivo em linguagem simples; não presumir que a exigência seja ilegal. Se a exigência ou sua abrangência forem desconhecidas, não transformar desconhecimento em confirmação de segurança: manter revisão pendente conforme as regras operacionais. A política pode excluir contatos legítimos e essa limitação é aceita. Não se trata de reclassificação automática dos registros nem de funcionalidade já implementada.

## Regra de revisão e publicação

- **Não converter automaticamente** um registro `confirmed` em destinatário apto.
- Quando houver dúvida material sobre a própria identidade do serviço ou sobre a segurança de fornecer dados, impedir recomendação de contato até revisão independente.
- Verificar a aplicação do canal a pessoas **sem vínculo contratual com a empresa**, especialmente em ofertas B2B e operadoras.
- Classificação de empresa, aptidão de canal, fundamento jurídico de pedido e funcionamento do canal são conclusões diferentes; registrar evidências para cada uma.
- Alterações efetivas em `research/records/<id>.json` exigem releitura das fontes, atualização de `last_verified_at` conforme a metodologia, remontagem dos dados e validação. Não alterar datas apenas por acrescentar notas nesta fila.
- Uma classificação duvidosa **não** implica ilegalidade. Não divulgar suspeitas como constatações.

## Critério de saída

O registro sai desta fila apenas quando a dúvida recebe resolução documentada, com fonte e data. Se não for possível resolver, permanece visível para pesquisa, mas não deve ser tratado como canal pronto para envio no produto.
