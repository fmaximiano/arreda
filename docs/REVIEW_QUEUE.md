# Achados duvidosos e revisão operacional do catálogo

> **Atualização de 2026-12-03 (auditoria substantiva).** A fila abaixo foi auditada com releitura das fontes e segunda avaliação independente nos casos críticos. O texto original de cada achado foi preservado; a última coluna registra a situação após a auditoria. Resultados detalhados, divergências entre avaliadores e limitações estão em [`OPERATIONAL_REVIEW.md`](OPERATIONAL_REVIEW.md). Quatro registros foram rebaixados de `confirmed` para `probable` e três canais passaram de `official` para `pending`; os arquivos `data/*.json` foram regenerados. Nenhum registro saiu desta fila por completo: mesmo os casos `ready` mantêm ressalvas e nenhum canal foi testado por envio.

**Revisão documental em 2026-12-03.** Esta fila registra questões que precisam ser verificadas antes de utilizar os registros como destinos de requerimentos. **Não é lista de empresas infratoras, acusação de fraude nem reclassificação automática do catálogo.**

As observações partem dos registros e da documentação disponíveis no repositório. Não equivalem a uma verificação independente e atualizada de todos os sites, serviços e canais. Os números do relatório de pesquisa e os arquivos `data/*.json` permaneciam inalterados até revisão de fontes (situação alterada pela auditoria de 2026-12-03, ver acima).

## Atualização de produto de 04/12/2026

Aplicar [metodologia](METHODOLOGY.md) e [política por canal](CONTACT_POLICY.md). As avaliações e classificações abaixo são históricas, não decisões atuais de aptidão.

- Infosimples: reavaliar participação informativa por consultas especializadas; aplicar teste factual de papel e verificar ofertas distintas.
- Vivo Ads e Taboola: reavaliar participação informativa por ativação de audiência; distinguir entrega individualizável de relatórios agregados. Aplicar também a TIM Ads, RD Ads e Carrefour Brasil. Reavaliar exclusões antigas sob nova régua.
- Think Data e Central de Ajuda da Serasa: evidência histórica de exigência de selfie justifica alto risco nos canais correspondentes, após reconfirmação. O e-mail do encarregado da Serasa exige avaliação independente; não presumir aptidão nem bloqueio por associação.
- CPFHub, Start.io, LiveRamp e Empresaqui: rever canais e ressalvas dos antigos ready. Consulta de Placa e Serpro: preservar cautela pelos fundamentos próprios até reavaliação.

Nenhuma promoção, alteração de schema ou contagem foi realizada. As três dimensões são evidência informativa, natureza/papel por produto e aptidão por canal. O contrato futuro ainda não existe no código. Sem verificação suficiente não habilitar envio.

## Fila prioritária

| Registro | Prioridade | Achado ou dúvida | Verificação necessária | Situação após a auditoria de 2026-12-03 |
|---|---|---|---|---|
| `consulta-de-placa` | Crítica | Empresa de constituição muito recente, cuja oferta declarada inclui dados pessoais do proprietário obtidos por placa; o próprio registro relata fontes de contatos pouco detalhadas e canal ofuscado. Isso não é prova de fraude ou irregularidade. | Conferir independentemente identidade, responsável, produto real, origem documentada, política e canal; não apresentar como destino pronto para envio antes disso. | **Pendente, agravado.** Rebaixado a `probable`; `do_not_contact`. Identidade do responsável contraditória (duas PJs), origem dos dados de contato não declarada, canal é e-mail geral. Nova investigação em navegador necessária. |
| `casa-dos-dados` | Alta | Canal `official` é um contato geral que menciona exclusão de dados de usuários cadastrados, sem prova de atendimento a sócios que apenas constam de bases republicadas. | Verificar canal específico para pessoa física não usuária; se a dúvida persistir, alterar `contact_status` para `pending` na fonte canônica após revisão. | **Parcialmente resolvido.** `contact_status` alterado para `pending` na fonte canônica, como previsto; `review_required`. Classificação mantida pela documentação da API. Pendente: reler termos (site recusou acesso automatizado). |
| `infosimples` | Alta | Política indica atuação predominantemente como operadora em consultas feitas por clientes. | Identificar, por produto, quem é controlador e se o canal recebe requerimentos do titular consultado. | **Papel documentado; evidência por produto pendente.** Operadora nas consultas, cliente é controlador. Rebaixada a `probable` e canal a `pending`; `review_required`. A conclusão é histórica sob a régua estrita; reavaliar pelo critério informativo e pelo teste factual. |
| `serpro` | Alta | Há tratamentos e serviços distintos; o próprio registro alerta que controladores podem ser outros órgãos. | Diferenciar consulta e validação, identificar responsável pelo tratamento e canal aplicável. | **Resolvido.** Operador; controladoras das bases são Receita Federal e Senatran (Fala.BR). Classificação mantida, fundamentada no Consulta CPF; `do_not_contact` como destinatário do pedido padrão. |
| `cpfhub` | Alta | O registro relata incerteza de papel e de canal para titulares consultados por clientes. | Verificar se há tratamento próprio como controladora e canal que aceite terceiros não clientes. | **Resolvido com condição.** Controladora da base de validação; canal atende expressamente quem foi consultado. `ready` condicionado a orientação de minimização. |
| `think-data` | Alta | Formulário de direitos pede dados pessoais extensos e comprovação documental. | Documentar os requisitos e os canais, sem coletar documento ou selfie. | A auditoria documentou exigência no formulário; `review_required` é seu resultado histórico. Reavaliar por canal. |
| `vivo-ads` | Alta | Há divergência material entre ativação de audiência para anunciantes e entrega de dados individualizados; política e canal estavam inacessíveis à pesquisa automatizada. | Rever suficiência do enquadramento e papel do anunciante; validar canal em navegador. | **Parcialmente resolvido.** Rebaixado a `probable` (ativação sem entrega demonstrada); `review_required`. Pendentes: Vivo Ads Track, Terra Insights e canal (Central de Privacidade inacessível). |
| `start-io` | Alta | A presença no Brasil foi inferida de páginas de audiências por cidade; documentação não identifica entidade ou política brasileira. | Confirmar operação brasileira relevante, destinatário e canal aplicável ao titular. | **Resolvido com ressalvas.** Oferta de audiências brasileiras em fonte primária; canal para não usuários. `ready` com ressalvas (sem LGPD nem entidade no Brasil). |
| `incode`, `sumsub`, `liveramp`, `taboola` | Alta | Registros internacionais apresentam ressalvas de entidade responsável, atuação no Brasil ou abrangência do canal. | Conferir por produto, território e papel de controlador/operador; manter as pendências explícitas. | **Parcialmente resolvido.** `incode` e `sumsub`: `review_required` (remetem ao cliente; `incode` com canal alterado para `pending`). `liveramp`: `ready` com ressalvas (divergência de papel registrada). `taboola`: rebaixada a `probable`; `review_required`. |
| `empresaqui` | Média | Oferta baseada em republicação de quadro societário de fonte pública; direitos de eliminação podem depender do tratamento e da base legal. | Confirmar escopo da oferta, papel da entidade e o que o canal admite para sócio não cliente. | **Resolvido com ressalvas.** Política abrange não usuários; `ready` com ressalvas (eliminação quando juridicamente possível). |
| `serasa-experian` | Média | Há evidências consistentes do enquadramento; a navegação e as exigências de alguns portais de titulares não foram testadas. | Confirmar manualmente a abrangência das exigências por produto e canal, sem presumir exceção. | A Central de Ajuda pede selfie e documento; `ready` para o e-mail é resultado histórico. Reavaliar separadamente. |
| `tim-ads` | Média | Já classificada como `probable` pela pesquisa; não está claro se há entrega de dados individualizados ou apenas relatórios. | Reavaliar atividade informativa e eventual entrega individualizável com fonte primária. | **Pendente.** Identidade resolvida (TIM S.A.); entrega e canal não demonstrados. Mantida `probable`; `review_required`. |

## Regra de revisão e publicação

- **Não converter automaticamente** um registro `confirmed` em destinatário apto.
- Quando houver dúvida material sobre a própria identidade do serviço ou sobre a segurança de fornecer dados, impedir recomendação de contato até revisão independente.
- Verificar a aplicação do canal a pessoas **sem vínculo contratual com a empresa**, especialmente em ofertas B2B e operadoras.
- Classificação de empresa, aptidão de canal, fundamento jurídico de pedido e funcionamento do canal são conclusões diferentes; registrar evidências para cada uma.
- Alterações efetivas em `research/records/<id>.json` exigem releitura das fontes, atualização de `last_verified_at` conforme a metodologia, remontagem dos dados e validação. Não alterar datas apenas por acrescentar notas nesta fila.
- Uma classificação duvidosa **não** implica ilegalidade. Não divulgar suspeitas como constatações.

## Critério de saída

O registro sai desta fila apenas quando a dúvida recebe resolução documentada, com fonte e data. Se não for possível resolver, permanece visível para pesquisa, mas não deve ser tratado como canal pronto para envio no produto.

## Novas investigações abertas pela auditoria

- `consulta-de-placa`: identificar a pessoa jurídica responsável pela página do produto Placa Dados (rodapé com outra empresa) e reler a política atualizada em 2026-12-03.
- Aplicar a metodologia por produto e rever fontes primárias nos casos de operadores e ativação de audiência destacados acima.
- `sumsub`: existência da Sumsub Brasil LTDA; decidir qual PJ o registro descreve.
- Reconferência literal, com `scripts/fetch_text.py`, das evidências registradas em 2026-12-03 com `method = manual_review`, e das consultas de CNPJ na BrasilAPI.
- Triagem dos demais `confirmed` não foi feita nesta rodada.
