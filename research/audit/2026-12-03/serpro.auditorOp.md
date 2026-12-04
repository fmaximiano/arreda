# Auditoria serpro (auditorOp, 2026-12-03)

Foco: papel do Serpro por produto (Datavalid, Consulta CPF), controladores das bases (Receita Federal, Senatran), consulta x validação, escopo de data broker de empresa pública, aptidão dos canais.

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal | Sustenta / contradiz |
|---|---|---|---|---|
| https://www.serpro.gov.br/menu/noticias/noticias-2026/produtos-setor-financeiro | 2026-12-03 | sim (publicada 20/08/2026) | "dados obtidos diretamente das bases da Receita Federal" ; "feitas pelos seus mais de mil clientes" ; "Utilizado por mais de 1.300 empresas" | Sustenta fornecimento de dados da Receita (Consulta CPF) e oferta atual a empresas. A expressão "setor financeiro" está no catálogo geral, não na frase do Consulta CPF (nota de ev2 levemente imprecisa). |
| https://www.gov.br/pt-br/servicos/obter-solucao-de-consulta-de-dados-de-cadastro-de-pessoa-fisica-cpf | 2026-12-03 | sim | "Este é um serviço do(a) Serviço Federal de Processamento de Dados." ; "se conecta diretamente nas bases da Secretaria da Receita Federal (RFB)." | Consulta CPF: prestador Serpro, base RFB; contratante "Pessoa Jurídica" com e-CNPJ. Base normativa: Portaria MF 457/2016, Portarias RFB 167/2022 e 220/2022. |
| https://www.gov.br/pt-br/servicos/obter-solucao-digital-para-validacao-de-identidade-datavalid | 2026-12-03 | sim | "o índice de similaridade para os campos descritivos e verdadeiro/falso para os campos objetivos." | Datavalid devolve similaridade e verdadeiro/falso: validação, não entrega de dados da base. Base normativa inclui Portaria Denatran 015/2016 e Portarias RFB 167 e 220/2022. |
| https://www.gov.br/anpd/pt-br/centrais-de-conteudo/documentos-tecnicos-orientativos/nt-68_2022_cgf_anpd.pdf/@@display-file/file | 2026-12-03 | sim | "o terceiro interessado celebrará contrato com o Serpro" ; "não se vislumbrou incompatibilidade do tratamento pretendido pela Portaria 167/2022" | Fornecimento de dados da RFB a terceiros via contrato com o Serpro é desenho normativo da RFB; NT não rotula expressamente controlador/operador. |
| https://serpro.gov.br/menu/noticias/noticias-2022/dados-pessoais-pertencem-ao-cidadao-e-as-solucoes-publicas-avancam-continuamente-para-adequar-se-a-essa-realidade | 2026-12-03 | sim (2022) | "Os órgãos públicos são os possuidores dos dados, na Lei Geral de Proteção de Dados Pessoais, são chamados de controladores." ; "Cabe a eles dar anuência ou não para permitir o acesso a terceiros, ou seja, outros órgãos públicos ou empresas privadas." | Controlador das bases é o órgão (RFB, Senatran), que autoriza o acesso de empresas privadas. |
| https://www.serpro.gov.br/privacidade-protecao-dados | 2026-12-03 | sim | "Desta forma, é fácil compreender que o Serpro é, na maioria dos casos, o Operador" | Papel geral: operador (ev6). |
| idem | 2026-12-03 | sim | "o titular deverá requerer seus direitos assegurados pela LGPD diretamente no canal de comunicação" "disponibilizado pelo órgão público controlador." ; "Em geral o canal utilizado é o FalaBr." | Quando operador, Serpro remete ao órgão controlador. |
| idem | 2026-12-03 | sim | "Sua requisição será respondida considerando o tratamento de dados pessoais realizado pelo Serpro em seu papel de controlador" | O canal do Serpro só responde pelo que ele controla. |
| idem | 2026-12-03 | sim | "criando a sua conta no GOV.BR (nível prata ou ouro) para legitimar a sua identificação" | Exigência de identificação: login GOV.BR prata/ouro (ev7). E-mail do encarregado publicado: encarregado@serpro.gov.br (para dúvidas). |
| https://www.serpro.gov.br/privacidade-protecao-dados/aviso-de-privacidade-biovalid-en | 2026-12-03 | sim (atualizado 30/06/2022) | "RFB and SENATRAN have the legal competence to attend to these rights." | Em produto correlato (Biovalid, que usa retorno do Datavalid), correção de dados das bases cabe à RFB e Senatran via Fala.BR; Serpro atende acesso/confirmação no PDC. Página nomeia encarregado (nome não registrado). |
| https://www.serpro.gov.br/privacidade-protecao-dados/aviso_privacidade-pdc-resposta-ao-titular_v1.pdf/@@download/file/Aviso_Privacidade- PDC-Resposta-ao-Titular_V1.pdf | 2026-12-03 | sim | "O Privacidade Digital do Cidadão (PDC) é o Canal de Comunicação com o Titular de Dados Pessoais" | PDC é canal de titulares; exige GOV.BR prata ou ouro; não menciona Datavalid nem Consulta CPF. |
| https://apicenter.estaleiro.serpro.gov.br/documentacao/datavalid/en/ e /transparencia_ativa/ | 2026-12-03 | não (robots.txt inacessível, duas tentativas) | n/a | Não relidos; ev4 e ev9 do registro dependem da verificação anterior. |

## 2. Avaliação A (enquadramento)

- Identidade e vínculo: atendido (empresa pública federal, CNPJ 33.683.111/0001-07; páginas oficiais).
- Oferta atual no Brasil: atendido (notícia de 20/08/2026; páginas de serviço gov.br ativas).
- Pessoas físicas: atendido (CPF; biometria no Datavalid).
- Fontes externas à relação com o titular: atendido (bases da RFB e Renach/Senatran, não da relação do titular com o Serpro nem com o cliente).
- Disponibilização individualizável a outras organizações:
  - Consulta CPF: atendido. Devolve nome, situação cadastral, nascimento e nome social da base RFB a mais de mil clientes contratantes (PJ com e-CNPJ). É consulta a base externa, não mera validação.
  - Datavalid: sozinho seria validação (retorno de similaridade e verdadeiro/falso, sem devolver os dados), o que pelas regras do projeto não prova intermediação. O enquadramento do registro deve se apoiar no Consulta CPF.
- Controlador x operador: o Serpro opera bases cujo controlador é o órgão (RFB para CPF; Senatran para CNH/Renach), e o acesso de empresas decorre de ato normativo da RFB (Portaria RFB 167/2022) e de contrato com o Serpro. O cliente contratante é controlador do uso que faz do resultado. O papel de operador não é, nos critérios do projeto, motivo de exclusão; não há fundamento positivo de excluded (não só processa base do cliente; não é estatística; oferta ativa).
- Observação: ser operador de base pública cujo controlador decidiu a disponibilização é materialmente diferente de um data broker privado que compila dados; isso afeta o destinatário, não os critérios documentais.

## 3. Avaliação B (destinatário)

- PJ: SERVICO FEDERAL DE PROCESSAMENTO DE DADOS (SERPRO).
- Papel por produto:
  - Consulta CPF: Serpro operador; controladora da base: Receita Federal; controlador do uso: cliente contratante.
  - Datavalid (validação cadastral e biométrica): Serpro operador; controladoras das bases: RFB (CPF) e Senatran (Renach/CNH); controlador do uso: cliente.
  - Registros de transparência do Datavalid e PDC: segundo o registro (ev9, não relido), consultáveis pelo titular no PDC; o PDC tem o Serpro como controlador.
- Canais:
  - PDC (cidadao.pdc.serpro.gov.br): canal de titulares do Serpro; exige login GOV.BR prata ou ouro; atende qualquer cidadão (não depende de ser cliente), mas apenas para tratamentos de que o Serpro é controlador e, segundo a documentação do Datavalid, para consulta dos registros de tratamento feitos pelo Datavalid. Útil para acesso/confirmação e para saber quais organizações validaram o CPF.
  - Fala.BR (RFB, Senatran): canal adequado para correção ou questões sobre a base; eliminação não é cabível em regra (cadastro mantido por obrigação legal).
  - encarregado@serpro.gov.br: indicado para dúvidas, não como canal de requerimento.
  - Cliente contratante: destinatário para oposição/eliminação do uso que ele faz.
- Exigências: GOV.BR prata/ouro (login com validação de identidade governamental). Não é desproporcional no contexto, mas impede envio pelo arreda e exclui quem não tem conta nesse nível.
- Riscos: nenhum de identidade ou segurança; risco de destinatário inadequado para pedido de eliminação ou oposição.

## 4. Classificação

- Anterior: confirmed.
- Recomendada: confirmed, mantida com base no Consulta CPF (fornecimento de dados individualizados da base RFB a clientes contratantes), não no Datavalid. Rationale deve deixar explícito que o Datavalid é validação e que o Serpro é operador de bases cujo controlador é a RFB/Senatran. Não há fundamento positivo de exclusão. Ressalva: evidências ev4, ev5, ev9 (apicenter) não puderam ser relidas hoje; ev1 e ev2 foram relidas e conferem.

## 5. Resultado operacional

- Recomendado: do_not_contact como destinatário de requerimento padrão do arreda (eliminação/oposição).
- Por quê: o próprio Serpro declara ser operador na maioria dos casos e remete o titular ao órgão controlador; o canal próprio (PDC) responde só pelo papel de controlador e exige login GOV.BR, inviável para envio; eliminação na base CPF/Renach não é cabível em regra.
- Orientação ao titular (texto informativo, não envio): para saber quais empresas validaram seu CPF via Datavalid, usar o PDC com GOV.BR prata/ouro; para dados da base, RFB ou Senatran via Fala.BR; para o uso feito por uma empresa, a própria empresa controladora.
- Próxima providência: reler apicenter (transparencia_ativa) em navegador para confirmar o alcance do PDC no Datavalid e verificar se há registro equivalente para o Consulta CPF.

## 6. Correções propostas ao registro

- name: "Serpro (Datavalid)" -> "Serpro" (o enquadramento repousa no Consulta CPF; aliases já incluem Datavalid e Consulta CPF). O id não muda.
- rationale: reescrever: "Entrega a terceiros: o Consulta CPF devolve dados da base da Receita Federal a mais de mil clientes (ev2, nova evidência gov.br). O Datavalid é validação (ev4) e não sustenta isoladamente o critério. O Serpro atua como operador de bases cujo controlador é a Receita Federal (CPF) ou a Senatran (CNH), conforme ev6."
- ev3: retirar third_party_delivery de supports (prova só contratação de validação) ou manter com nota de que é validação.
- ev2.note: corrigir; a frase sobre setor financeiro está no catálogo geral da notícia, não na do Consulta CPF.
- privacy.contact_status: manter pending; privacy.notes acrescentar: "Datavalid e Consulta CPF: Serpro operador; controladoras das bases RFB e Senatran (canal Fala.BR); controlador do uso: cliente contratante. PDC (GOV.BR prata/ouro) serve para acesso aos registros do Datavalid e tratamentos em que o Serpro é controlador. Não recomendado como destinatário de pedido de eliminação."
- Novas evidências:
  - url https://www.gov.br/pt-br/servicos/obter-solucao-de-consulta-de-dados-de-cadastro-de-pessoa-fisica-cpf ; title "gov.br, Consulta CPF (Serpro)" ; source_type government ; excerpt "se conecta diretamente nas bases da Secretaria da Receita Federal (RFB)." ; supports [external_sources, products, third_party_delivery] ; accessed_at 2026-12-03.
  - url https://www.serpro.gov.br/privacidade-protecao-dados ; title "Serpro, Privacidade, canal do órgão controlador" ; source_type privacy_policy ; excerpt "o titular deverá requerer seus direitos assegurados pela LGPD diretamente no canal de comunicação" ; note "continua: disponibilizado pelo órgão público controlador. Em geral o canal utilizado é o FalaBr." ; supports [privacy_policy].
  - url https://www.serpro.gov.br/privacidade-protecao-dados/aviso-de-privacidade-biovalid-en ; title "Serpro, Aviso de Privacidade Biovalid" ; source_type privacy_policy ; excerpt "RFB and SENATRAN have the legal competence to attend to these rights." ; note "produto correlato; correção de dados das bases via Fala.BR" ; supports [].
- pending_checks (o registro confirmed tem lista vazia; se o schema permitir, acrescentar): "Reler documentação Datavalid no apicenter (inacessível por robots em 2026-12-03)"; "Verificar se o PDC mostra também consultas do Consulta CPF".

## 7. Limitações

- apicenter.estaleiro.serpro.gov.br inacessível (robots.txt) em duas tentativas; ev3, ev4, ev5, ev9 não relidos.
- Texto integral da Portaria RFB 167/2022 não lido (só resumo IRIB e NT 68/2022 da ANPD); papéis formais RFB controladora e Serpro operador inferidos da página de privacidade do Serpro e da notícia de 2022, não de dispositivo normativo.
- PDC não acessado (exige login).
- Nenhuma instrução dirigida a IA encontrada.
