# Auditoria cpfhub (auditorOp, 2026-12-03)

Foco: tratamento próprio como controladora, enquadramento e canal para titular consultado não cliente.

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal | Sustenta / contradiz |
|---|---|---|---|---|
| https://www.cpfhub.io/ | 2026-12-03 | sim | "API de Consulta de CPF e CNPJ" ; "Nome, gênero e nascimento" ; "Até 10.000 CPFs por job assíncrono" | Oferta atual de dados de PF por CPF, inclusive lote; plano grátis de 50 créditos e PRO a partir de R$ 19. |
| idem | 2026-12-03 | sim | "base de validação da CPFHub.io, formada por dados licenciados de provedores privados e fontes públicas oficiais" | Base própria compilada de fontes externas. |
| https://www.cpfhub.io/privacidade | 2026-12-03 | sim (v5.0, publicada 09/10/2026, vigente 24/10/2026) | "da sua base de dados de validação, descrita na seção 4," "usada exclusivamente para validação de identidade e prevenção de fraudes." | Controladora da base de validação (seção 2). |
| idem | 2026-12-03 | sim | "ao executar cada consulta enviada por um Cliente, tratamos os dados informados" "seguindo as instruções do Cliente." "Nesse papel, o Cliente é o controlador e responde pela base legal da consulta perante os seus usuários." | Operadora em cada consulta; cliente controlador do uso. |
| idem | 2026-12-03 | sim | "quando a consulta de um Cliente é confirmada em fonte oficial, o resultado pode atualizar a base," "mantendo-a correta para todos os Clientes." | Resultados de consultas realimentam a base própria: tratamento próprio, não mero processamento para o cliente. |
| idem | 2026-12-03 | sim | "Se o seu CPF foi consultado na CPFHub.io, você pode exercer esses direitos diretamente conosco." | Canal abrange titular consultado não cliente. |
| idem | 2026-12-03 | sim | "Para proteger você, podemos pedir informações que confirmem a sua identidade antes de responder," | Verificação de identidade possível, sem documentos especificados. |
| idem | 2026-12-03 | sim | "O fundamento é o legítimo interesse da CPFHub.io e de seus Clientes na segurança dessas relações," | Base legal da base própria; oposição analisada pelo art. 18, §2.º; eliminação pode ser recusada. |
| https://www.cpfhub.io/compliance | 2026-12-03 | sim (v5.0) | "Titulares, inclusive pessoas cujo CPF foi consultado, podem usar esse canal para exercer seus direitos." | Confirma ev5 (dpo@cpfhub.io; prazo "em até 15 dias"). Também: "não operamos como data broker" (autodeclaração, não decisiva). |
| https://www.cpfhub.io/termos-de-uso | 2026-12-03 | sim (v5.0) | "Oferecemos consulta e validação de dados cadastrais por CPF" ; "O serviço é feito para empresas e profissionais que usam a consulta nos seus próprios produtos e processos (B2B)." | Confirma ev2. Revenda e white label (4.2). Seção 4.3: parceiros devem identificar o cliente que fez cada consulta "caso a CPFHub.io precise dessa informação para atender um titular ou uma autoridade". |
| https://brasilapi.com.br/api/cnpj/v1/10903481000107 | 2026-12-03 | não (robots_disallowed) | n/a | Não relido; ev6 depende da verificação anterior. |

## 2. Avaliação A (enquadramento)

- Identidade: atendido (política: LIGLU DESENVOLVIMENTO DE SISTEMAS LTDA., CNPJ 10.903.481/0001-07, Santa Catarina). Pendência menor: registro anota fundação em 2024 pela página Sobre; CNPJ não relido hoje para conferir data de início (pode ser PJ preexistente que lançou a marca).
- Oferta atual no Brasil: atendido (v5.0 vigente desde 24/10/2026; home com planos).
- Pessoas físicas: atendido.
- Fontes externas: atendido (provedores privados licenciados e fontes públicas oficiais).
- Disponibilização a outras organizações: atendido. Diferente de operador puro: a empresa mantém base própria como controladora e devolve nome, gênero e nascimento a partir do CPF (consulta, não mera validação de formato), inclusive em lote e por revenda/white label.
- Controlador x operador: controladora da base de validação e dos dados de clientes; operadora na execução de cada consulta. O tratamento relevante para o titular (presença na base) é da empresa como controladora.
- Autodeclaração "não operamos como data broker" não afasta os critérios.

## 3. Avaliação B (destinatário)

- PJ: LIGLU DESENVOLVIMENTO DE SISTEMAS LTDA (marca CPFHub.io).
- Papel: controladora da base de validação (relevante para o titular); operadora nas consultas, cujo controlador é o cliente.
- Canal: e-mail dpo@cpfhub.io, publicado como canal do encarregado para titulares, com menção expressa a pessoas cujo CPF foi consultado (política e página de compliance). Prazo declarado 15 dias.
- Abrangência a não clientes: sim, expressa.
- Dados exigidos: não especificados; a empresa "pode pedir informações que confirmem a sua identidade". Nenhuma exigência de login, selfie ou documento publicada. O titular deve informar ao menos CPF (identificador da base).
- Limites do pedido: eliminação/oposição na base sujeitas a análise por legítimo interesse (art. 18, §2.º); a empresa pode recusar. Para saber qual cliente consultou, a empresa diz exigir rastreabilidade dos parceiros (termos 4.3), o que favorece pedido de acesso e de informação sobre compartilhamento.
- Riscos: nenhum indício de risco de segurança ou identidade; empresa recente e de pequeno porte, mas com identidade documentada.

## 4. Classificação

- Anterior: confirmed.
- Recomendada: confirmed (mantida). Fontes relidas hoje sustentam os cinco critérios, e a política confirma tratamento próprio como controladora de base compilada de fontes externas e realimentada por consultas.

## 5. Resultado operacional

- Recomendado: ready, com ressalvas: canal não testado; possível pedido de comprovação de identidade; eliminação pode ser negada com base em legítimo interesse; pedidos sobre o uso por um cliente específico devem ir também ao cliente controlador.
- Próxima providência: reler CNPJ (data de início e situação) por fonte alternativa ou em nova tentativa da BrasilAPI.

## 6. Correções propostas ao registro

- privacy.channels[0].requires_identity_verification: manter null (a política diz "podemos pedir", não exige sempre) e acrescentar em channels[0].notes: "Política v5.0: 'podemos pedir informações que confirmem a sua identidade antes de responder'; documentos não especificados."
- privacy.identity_verification_requirements: null -> "Pode solicitar informações que confirmem a identidade antes de responder; não especifica documentos (política v5.0)."
- privacy.notes: acrescentar "Eliminação ou oposição na base de validação são analisadas conforme legítimo interesse (art. 18, §2.º)."
- Nova evidência:
  - url https://www.cpfhub.io/privacidade ; title "CPFHub.io, Política de Privacidade v5.0, direitos" ; source_type privacy_policy ; excerpt "Se o seu CPF foi consultado na CPFHub.io, você pode exercer esses direitos diretamente conosco." ; supports [privacy_channel] ; accessed_at 2026-12-03.
  - url https://www.cpfhub.io/privacidade ; title "CPFHub.io, Política v5.0, base realimentada" ; source_type privacy_policy ; excerpt "quando a consulta de um Cliente é confirmada em fonte oficial, o resultado pode atualizar a base," ; supports [external_sources, data_sources].
- data_sources: avaliar acrescentar client_contributed (resultados de consultas de clientes confirmados em fonte oficial atualizam a base).
- notes: registrar versão 5.0 dos documentos (publicada 09/10/2026, vigente 24/10/2026).

## 7. Limitações

- BrasilAPI bloqueada por robots nesta rodada; CNPJ e data de início não relidos.
- Provedores privados licenciados não identificados pela empresa.
- Canal não testado (proibido pelo brief).
- Nenhuma instrução dirigida a IA encontrada.
