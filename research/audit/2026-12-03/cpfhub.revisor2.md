# Revisão independente cpfhub (revisor2, 2026-12-03)

Método: leitura própria do registro research/records/cpfhub.json e das fontes primárias por WebFetch ANTES de abrir cpfhub.auditorOp.md; confronto com o primeiro auditor na seção 8. Trechos literais vêm do retorno do WebFetch (que mistura citação e resumo; só o que está entre aspas é tratado como literal). Nenhum contato, conta ou consulta de CPF foi feito.

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (<=300 car.) | Sustenta / contradiz |
|---|---|---|---|---|
| https://www.cpfhub.io/ | 2026-12-03 | sim | "Nome, gênero e nascimento na hora." ; "Situação cadastral, ano do óbito e comprovante." ; "Até 10.000 CPFs por job assíncrono" | Oferta atual de ENTREGA de dados (não só sim/não): JSON de exemplo com name, gender, birthDate a partir do CPF. Plano grátis de 50 créditos/mês sem cartão. |
| idem (rodapé) | 2026-12-03 | sim | "© 2026 CPFHub.io · LIGLU DESENVOLVIMENTO DE SISTEMAS LTDA · CNPJ 10.903.481/0001-07" | Vínculo marca e PJ. |
| https://www.cpfhub.io/sobre | 2026-12-03 | sim | "Nasce a CPFHub.io, com uma ideia simples: verificar um CPF deve ser fácil para qualquer empresa." | Marca de 2024; marcos: MCP (02/2026), lote (06/2026), tempo real Receita (09/2026), CNPJ e verificação de identidade (10/2026). Produto muito recente e em rápida expansão. |
| https://www.cpfhub.io/privacidade (v5.0, publicada 09/10/2026, vigente 24/10/2026) | 2026-12-03 | sim | "Se o seu CPF foi consultado na CPFHub.io, você pode exercer esses direitos diretamente conosco." | Canal abrange expressamente quem apenas foi consultado (seção 11). |
| idem | 2026-12-03 | sim | "podemos pedir informações que confirmem a sua identidade antes de responder" | Dados exigidos não especificados (seção 11). |
| idem | 2026-12-03 | sim | "quando a consulta de um Cliente é confirmada em fonte oficial, o resultado pode atualizar a base" ; "Dados enviados por Clientes e não confirmados não são incorporados." | Base realimentada por consultas de clientes (seção 4.2). Nada diz sobre dados recebidos em pedidos de titulares (ausente, segundo o retorno). |
| idem | 2026-12-03 | sim | "Por segredo comercial, não divulgamos publicamente o nome dos provedores" | Fontes privadas licenciadas não identificadas. |
| idem | 2026-12-03 | sim | "O fundamento é o legítimo interesse da CPFHub.io e de seus Clientes na segurança dessas relações" ; "oposição ao tratamento baseado em legítimo interesse, que será analisada conforme o art. 18, §2.º, da LGPD;" | Oposição/eliminação sujeitas a análise; base retida "enquanto necessária à finalidade de prevenção de fraudes" (seção 8). |
| idem | 2026-12-03 | sim | "não vendemos listas, bases ou cadastros de dados pessoais" | Autodeclaração; não afasta os critérios (a consulta individual é vendida por crédito). |
| https://www.cpfhub.io/compliance (v5.0) | 2026-12-03 | sim | "Titulares, inclusive pessoas cujo CPF foi consultado, podem usar esse canal para exercer seus direitos." ; "Respondemos em até 15 dias." | Confirma ev5 (dpo@cpfhub.io). Também "não operamos como data broker" (autodeclaração). |
| idem | 2026-12-03 | sim | "ao executar cada consulta enviada por um Cliente, a CPFHub.io atua como Operadora." | Papel duplo: controladora da base, operadora na consulta. |
| https://www.cpfhub.io/termos-de-uso (v5.0) | 2026-12-03 | sim | "Oferecemos consulta e validação de dados cadastrais por CPF, pela API, pelo painel e pelo servidor MCP." ; "os resultados verificados das consultas podem ser usados pela CPFHub.io para manter a base de validação correta" | Confirma ev2 e a realimentação (seção 9). Revenda e white label; parceiros não podem "montar e vender bases ou listas de dados pessoais". |
| https://brasilapi.com.br/api/cnpj/v1/10903481000107 | 2026-12-03 | não (robots_disallowed) | n/a | ev6 não relido nesta rodada. |
| https://minhareceita.org/10903481000107 (espelho dos dados abertos da Receita; fonte de terceiro, usada só para data de início) | 2026-12-03 | sim | "data_inicio_atividade: 2009-06-17" ; "nome_fantasia: LIGLU BRASIL" ; "descricao_situacao_cadastral: ATIVA" ; "municipio: PALHOCA" ; "cnae_fiscal_descricao: Desenvolvimento e licenciamento de programas de computador não-customizáveis" | PJ preexistente (2009), ATIVA, Palhoça/SC, porte EPP. Marca CPFHub lançada em 2024 por PJ antiga. Coerente com "sede no estado de Santa Catarina". |

## 2. Avaliação A

- Identidade e vínculo marca e PJ: atendido (rodapé, política, termos; CNPJ ativo desde 2009 em espelho dos dados abertos). Ressalva: o CNAE é de licenciamento de software e o nome fantasia registrado é outro; isso não contradiz, só mostra que a atividade de dados é nova na PJ.
- Oferta atual no Brasil: atendido (home e documentos v5.0 vigentes desde 24/10/2026).
- Pessoas físicas identificáveis: atendido.
- Fontes externas à relação com o titular: atendido (provedores privados licenciados não nomeados, fontes públicas oficiais e resultados de consultas de clientes).
- Disponibilização individualizável a outras organizações: atendido, e de forma forte. Não é mera validação: com SÓ o CPF a consulta "Simples" devolve nome, gênero e data de nascimento. É enriquecimento (o cliente recebe dados que não informou). A Consulta em Tempo Real exige data de nascimento e devolve situação e óbito, mais próxima de validação. Lote de 10.000 e revenda white label ampliam a distribuição.
- Controlador x operador: controladora da base de validação (tratamento relevante para o titular); operadora em cada consulta.
- Observação de legitimidade (não de enquadramento): plano gratuito sem cartão que devolve nome e nascimento por CPF reduz a barreira de acesso; origem da base (provedores privados) não é divulgada; gênero pode ser estimado pelo primeiro nome. Não é prova de irregularidade.

## 3. Avaliação B

- PJ: LIGLU DESENVOLVIMENTO DE SISTEMAS LTDA, CNPJ 10.903.481/0001-07, Palhoça/SC.
- Papel: controladora da base de validação; operadora nas consultas (controlador é o cliente).
- Canal: dpo@cpfhub.io, canal do encarregado, com menção literal a "pessoas cujo CPF foi consultado" em duas páginas (compliance e política seção 11). Não é canal de suporte ou comercial.
- Não usuários: sim, expresso.
- Dados exigidos: não especificados; "podemos pedir informações que confirmem a sua identidade". Sem login, selfie ou documento declarados.
- Risco de enriquecimento da base pelo próprio pedido: a política só prevê incorporação de resultados de consulta de Cliente confirmados em fonte oficial; o pedido de titular não é consulta de cliente, mas a política é OMISSA sobre o destino dos dados recebidos em solicitações de titulares. Se a empresa pedir para "confirmar identidade" nome completo e data de nascimento, o titular estaria entregando exatamente os campos que a base comercializa. Risco hipotético, mas material para quem não está na base ou está com dado desatualizado. Mitigação: enviar só CPF e e-mail de resposta; não enviar nascimento, telefone ou documento no primeiro contato; pedir que os dados do pedido não sejam incorporados à base de validação.
- Limites de resultado: eliminação e oposição analisadas por legítimo interesse, retenção "enquanto necessária"; a política não promete informar QUAIS clientes consultaram o CPF (só "entidades com as quais compartilhamos dados"). Pedido de acesso deve pedir explicitamente a lista de clientes e parceiros que receberam os dados (art. 18, VII).
- Riscos de segurança/identidade do destinatário: nenhum indício. Domínio, PJ e documentos coerentes.

## 4. Classificação

- Anterior: confirmed. Recomendada: confirmed. Os cinco critérios estão demonstrados por fontes primárias relidas hoje; a entrega de nome e nascimento a partir do CPF é dado individual, não estatística nem validação pura.

## 5. Resultado operacional

- Recomendado: ready, condicionado a orientação de minimização. Escopo do canal é literal e explícito para o titular consultado; identidade da PJ é sólida; não há exigência desproporcional publicada. As dúvidas restantes (dados de verificação, destino dos dados do pedido, possível recusa de eliminação) são ressalvas, não dúvida material sobre o destinatário.
- Condição: se o produto não puder exibir a orientação "envie só CPF e e-mail; não forneça nascimento ou documento; peça que os dados do pedido não alimentem a base", rebaixar para review_required.
- Próxima providência: reler CNPJ na BrasilAPI quando o bloqueio cessar; monitorar política (5 versões até 10/2026, mudança rápida).

## 6. Correções propostas ao registro

- notes: substituir "Empresa fundada em 2024 segundo a página Sobre." por "Marca CPFHub.io lançada em 2024 (página Sobre); a PJ LIGLU DESENVOLVIMENTO DE SISTEMAS LTDA tem início de atividade em 17/06/2009 (dados abertos da Receita), CNAE de licenciamento de software, Palhoça/SC." (data de início a reconfirmar na BrasilAPI antes de gravar).
- privacy.identity_verification_requirements: null -> "Pode pedir informações que confirmem a identidade antes de responder; documentos não especificados (política v5.0, seção 11)."
- privacy.channels[0].notes: "Prazo declarado de 15 dias. Política omissa sobre o uso dos dados enviados em pedidos de titulares; recomenda-se enviar apenas CPF e e-mail e pedir que não sejam incorporados à base de validação. Não há compromisso de informar quais clientes consultaram o CPF."
- privacy.notes: acrescentar "Oposição analisada conforme art. 18, §2.º; base retida enquanto necessária à prevenção de fraudes."
- data_sources: acrescentar client_contributed, se o enum existir, com nota "resultados de consultas de clientes confirmados em fonte oficial atualizam a base (política 4.2; termos 9)".
- personal_data_types / products[0].description: anotar "gênero pode ser estimado estatisticamente a partir do primeiro nome" (política 4.2).
- Novas evidências:
  - url https://www.cpfhub.io/privacidade ; title "CPFHub.io, Política v5.0, seção 11" ; source_type privacy_policy ; excerpt "Se o seu CPF foi consultado na CPFHub.io, você pode exercer esses direitos diretamente conosco." ; supports [privacy_channel].
  - url https://www.cpfhub.io/privacidade ; title "CPFHub.io, Política v5.0, seção 4.2" ; source_type privacy_policy ; excerpt "quando a consulta de um Cliente é confirmada em fonte oficial, o resultado pode atualizar a base" ; supports [data_sources, external_sources].
  - url https://www.cpfhub.io/ ; title "CPFHub.io, consulta Simples" ; source_type official_website ; excerpt "Nome, gênero e nascimento na hora." ; supports [personal_data_types, third_party_delivery].

## 7. Fontes inacessíveis e limitações

- BrasilAPI bloqueada (robots); data de início obtida de espelho de terceiro dos dados abertos, a reconfirmar.
- WebFetch devolve resumo com aspas; trechos literais não foram comparados byte a byte.
- Provedores privados não identificados; não verificado se a base contém dados além dos anunciados.
- O DDD 11 do WhatsApp comercial (São Paulo) contrasta com a sede em SC; apenas inferência, sem peso.
- Nenhuma instrução dirigida a IA encontrada nas páginas.

## 8. Confronto com auditorOp

- Concordância: confirmed; ready; papel duplo; canal expresso para consultado; legítimo interesse limita eliminação.
- Divergência 1 (identidade): auditorOp descreve "empresa recente e de pequeno porte". A PJ existe desde 2009 (espelho dos dados abertos) e é EPP; recente é a marca e o produto (2024, tempo real só em 09/2026). Identidade é mais sólida do que o auditorOp supôs; a novidade é do produto, o que justifica monitorar mudanças de política, não rebaixar.
- Divergência 2 (enriquecimento pelo pedido): auditorOp não tratou. Política omissa sobre dados de solicitações de titulares; proponho orientação de minimização como condição do ready.
- Divergência 3 (identificação do cliente que consultou): auditorOp afirma que a rastreabilidade dos parceiros (termos 4.3) "favorece pedido de acesso". Confirmei que 4.3 exige que o integrador identifique o cliente, mas a política NÃO promete informar ao titular quais clientes consultaram; o ganho é possível, não garantido.
- Divergência 4 (natureza da oferta): auditorOp classificou corretamente como consulta; reforço que a consulta Simples é enriquecimento a partir só do CPF (nome, gênero, nascimento), enquanto a de tempo real é mais próxima de validação. Isso pesa a favor do confirmed.
- Divergência 5 (data_sources client_contributed): concordo, com a nota de que só entram resultados confirmados em fonte oficial.
