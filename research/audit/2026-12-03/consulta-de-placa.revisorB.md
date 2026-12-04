# consulta-de-placa: segunda avaliação independente (revisorB, 2026-12-03)

Papel: questionar a suficiência das evidências e testar hipóteses alternativas. Não li arquivos de outros auditores. Não informei placa, CPF ou nome, não criei conta, não comprei, não enviei formulário nem mensagem. Nenhum nome de sócio, administrador ou funcionário foi registrado.

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (retorno do WebFetch) | Sustenta / contradiz |
|---|---|---|---|---|
| https://brasilapi.com.br/api/cnpj/v1/69973146000110 | 2026-12-03 | Não (robots_disallowed no WebFetch) | n/a | Não reconfirmado por esta via; usei espelho abaixo |
| https://minhareceita.org/69973146000110 | 2026-12-03 | Sim (JSON) | "razao_social: CONSULTA DE PLACA LTDA" ... "descricao_situacao_cadastral: ATIVA" ... "data_inicio_atividade: 2026-11-04" ... "cnae_fiscal_descricao: Portais, provedores de conteúdo e outros serviços de informação na internet" ... "capital_social: 20000" | Confirma ev5 (ATIVA, início 2026-11-04, Fortaleza/CE). Fonte é espelho de dados da Receita, não a própria Receita |
| https://consultadeplaca.net/termos | 2026-12-03 | Sim | "inscrita no CNPJ sob o nº 69.973.146/0001-10, com sede na Rua Goiânia, 251, Loja 04, Sala C52, Henrique Jorge, Fortaleza/CE"; "A Empresa atua como mera intermediadora tecnológica, compilando dados de terceiros."; "obtidas através de fontes públicas, APIs comerciais, bancos de dados abertos e parceiros."; "Leilão com Score, Check List, VIP CAR, Consulta Completa, Proprietário Atual, Renajud, Emite CRLV-e"; "Versão 1.2 · em vigor desde 17/11/2026" | Sustenta ev2/ev3 (identidade, fontes externas, produto "Proprietário Atual"). "Intermediadora" reforça hipótese de revenda de fornecedor não identificado |
| https://consultadeplaca.net/privacidade | 2026-12-03 | Sim | "tem direito, a qualquer momento, a solicitar acesso, correção ou eliminação dos dados"; "Se você tiver qualquer dúvida ou sugestão sobre nossa Política de Privacidade, entre em contato conosco pelo email"; "Última atualização: 03/12/2026" | Política alterada HOJE (posterior ao ev4). Prevê direitos do proprietário consultado, mas não cita encarregado, prazos, verificação, nem a coleta/exibição de telefones, e-mails e CPF do proprietário; fontes listadas só veiculares (DETRAN/SENATRAN, FIPE, órgãos estaduais, bases de roubo/furto) |
| https://consultadeplaca.net/llms-full.txt | 2026-12-03 | Sim | "Nome completo do proprietário" / "CPF do proprietário" / "Endereço completo" / "Telefones" / "E-mails" (todos "Sim"); "A consulta básica não traz dados do proprietário, chassi, RENAVAM, leilão nem sinistro."; "contato@consultadeplaca.com" | Sustenta ev1. Contém instrução genérica a agentes de IA para integrar a API via skill pública (não seguida; não é instrução de ação, mas é marcador de texto gerado para SEO/LLM) |
| https://consultadeplaca.net/produtos/placa-dados | 2026-12-03 | Sim | "Nome completo, CPF ou CNPJ do atual dono do veículo."; "Celulares e fixos associados ao titular, prontos para WhatsApp e ligação."; "E-mails cadastrados ao documento do titular."; "R$ 14,97/consulta"; rodapé: "Md Trabalhos e Soluções Digitais LTDA" / "CNPJ: 34.755.004/0001-00" / "Rua Goiania 251 Loja 04 - Sala A83" | Produto real à venda com preço, confirma oferta individualizada. Mas indica OUTRA PJ como "Empresa Responsável". Casos de uso anunciados incluem "Cobrança e localização de inadimplentes", sem exigência de finalidade |
| https://consultadeplaca.net/produtos | 2026-12-03 | Sim | "R$ 14,97 /consulta"; "Proprietário identificado", "Telefones do proprietário"; rodapé "CONSULTA DE PLACA LTDA" / "CNPJ: 69.973.146/0001-10" / "Sala C52" | Mesma oferta; rodapé diverge da página do produto |
| https://consultadeplaca.net/ | 2026-12-03 | Sim | "292.082+" veículos consultados; "7.483+" usuários ativos; rodapé CONSULTA DE PLACA LTDA, CNPJ 69.973.146/0001-10 | Métricas autodeclaradas, não verificáveis; volume incompatível com PJ de 1 mês, salvo operação anterior por outra PJ |
| https://consultadeplaca.com | 2026-12-03 | Redireciona (302) para https://consultadeplaca.net/ | n/a | .com é domínio da mesma marca (usado no e-mail) |
| https://consultadeplaca.net/cookies | 2026-12-03 | Sim | "Última atualização: 03/12/2026"; rodapé CONSULTA DE PLACA LTDA | Documentos sendo reescritos hoje |
| https://consultadeplaca.net/placa-estado/ce | 2026-12-03 | Sim | rodapé "CONSULTA DE PLACA LTDA" / "CNPJ: 69.973.146/0001-10" | Maioria das páginas aponta a PJ nova |
| https://consultadeplaca.net/contato | 2026-12-03 | Sim | e-mail "[[email protected]]" (ofuscado); "[telefone omitido]"; assuntos do formulário: "Dúvida sobre consulta," "Suporte técnico," "Sugestão de melhoria," "Proposta de parceria," ou "Outros" | Nenhuma opção LGPD/titular; canal é de suporte |
| https://consultadeplaca.net/blog/consultar-proprietario-veiculo-pela-placa-2026 | 2026-12-03 | Sim | "A consulta não entrega o nome completo, CPF ou endereço do dono, pois esses dados são protegidos."; "Qualquer empresa que prometa nome completo ou CPF por meio de consulta paga está agindo fora da legalidade."; "Em consultadeplaca.net, o usuário encontra apenas informações do automóvel." | CONTRADIZ frontalmente a página de produto e o llms-full.txt do mesmo site |
| https://minhareceita.org/34755004000100 | 2026-12-03 | Sim (JSON) | "razao_social: MD TRABALHOS E SOLUCOES DIGITAIS LTDA"; "ATIVA"; "data_inicio_atividade: 2019-09-03"; CNAE secundário "Edição de cadastros, listas e de outros produtos gráficos" e "Tratamento de dados, provedores de serviços de aplicação e serviços de hospedagem na internet"; município FORTALEZA | Segunda PJ ativa desde 2019, mesmo endereço (sala diferente), CNAEs compatíveis com a operação |

Decodificação técnica (não é trecho literal): os três links Cloudflare de e-mail em /privacidade (seção de direitos do proprietário, seção 11 e rodapé) decodificam, por XOR padrão do cfemail, para o mesmo endereço geral contato@consultadeplaca.com, que aparece literalmente no llms-full.txt. Ou seja, o "canal do titular" é o e-mail geral de contato.

## 2. Avaliação A (enquadramento)

- Identidade e vínculo marca/PJ: PARCIALMENTE demonstrado, com conflito. Termos, política, llms-full e quase todos os rodapés apontam CONSULTA DE PLACA LTDA (CNPJ 69.973.146/0001-10, ATIVA, início 2026-11-04). A página do produto que vende dados do proprietário aponta MD TRABALHOS E SOLUCOES DIGITAIS LTDA (CNPJ 34.755.004/0001-00, ATIVA desde 2019), mesmo prédio. O registro atual não menciona a segunda PJ.
- Oferta atual relacionada ao Brasil: ATENDIDO (Fortaleza/CE, preços em reais, órgãos de trânsito brasileiros).
- Pessoas físicas identificáveis: ATENDIDO no plano da oferta declarada (nome, CPF, endereços, telefones, e-mails do "titular"), mas CONTRARIADO internamente pelo blog do próprio site. Não há prova de que o produto entregue esses campos (página comercial; não comprei).
- Fontes externas à relação com o titular: ATENDIDO como declaração ("compilando dados de terceiros", "APIs comerciais ... e parceiros"). Origem dos contatos do proprietário (telefones, e-mails) não declarada em nenhuma fonte; a política só lista fontes veiculares.
- Disponibilização individualizável a terceiros: ATENDIDO como oferta (R$ 14,97 por consulta, aberta ao público, casos de uso incluindo cobrança e localização).

### Hipóteses alternativas

1. Revendedor/afiliado de outro fornecedor de dados (o controlador efetivo seria um bureau a montante). Sustenta: "mera intermediadora tecnológica, compilando dados de terceiros", "APIs comerciais ... e parceiros"; capital de R$ 20 mil e CNAE de portal; política não descreve base própria de contatos. Enfraquece: nada nomeia fornecedor. Situação: plausível e não resolvida; importa para B (quem pode eliminar na origem).
2. Marca usada por PJ diferente / transição societária. Sustenta: rodapé da página do produto com MD Trabalhos (2019), mesmo endereço; métricas de 292 mil consultas incompatíveis com PJ de 1 mês; termos v1.2 de 17/11/2026 e política/cookies reescritos em 03/12/2026, sugerindo migração recente de titularidade para PJ nova com resquício de template antigo. Enfraquece: maioria das páginas e os termos atuais apontam a PJ nova. Situação: forte indício de que ao menos duas PJs ligadas respondem ou responderam pela marca; não sei qual é a controladora do produto Placa Dados.
3. llms-full.txt gerado para SEO e não refletindo produto real. Enfraquece: a página de produto, com preço e lista de campos, confirma a oferta independentemente do llms-full. Sustenta parcialmente: o blog (também SEO) diz o contrário; o site tem muito conteúdo gerado em massa (páginas por estado, por placa). Conclusão: a OFERTA existe; se o produto entrega de fato os campos não está demonstrado.
4. Dados de proprietário vindos de bases não declaradas. Sustenta: a política omite telefones/e-mails/CPF do proprietário e lista apenas fontes veiculares, enquanto o produto vende contatos "associados ao titular" e "cadastrados ao documento". Lacuna de transparência documentada, não prova de ilicitude.
5. Fachada x startup legítima. A favor de operação real: site funcional, preços, pagamento via Stripe, telefone/WhatsApp, endereço físico, PJ antiga relacionada com CNAEs compatíveis. A favor de cautela: PJ de 1 mês, capital baixo, documentos jurídicos alterados hoje, contradição pública entre blog e produto, conflito de PJ responsável. Não há base para afirmar fachada; há base para não tratar a identidade do controlador como resolvida.

## 3. Avaliação B (destinatário)

- PJ que responde pelo tratamento relevante (venda de dados do proprietário): INDETERMINADA entre CONSULTA DE PLACA LTDA e MD TRABALHOS E SOLUCOES DIGITAIS LTDA; possivelmente ainda um fornecedor a montante não identificado.
- Papel: o site se diz "intermediadora", o que pode ser usado para negar a posição de controladora; a política, porém, se apresenta como "Empresa Responsável". Não resolvido.
- Canal: a política manda o proprietário consultado pedir por e-mail; o endereço, decodificado, é o e-mail geral contato@consultadeplaca.com (literal apenas no llms-full.txt, não na política). Não há encarregado, prazo, procedimento de verificação ou formulário LGPD; o formulário de contato não tem assunto de privacidade. Há telefone/WhatsApp, canais de suporte.
- Abrangência a não usuários: a política afirma expressamente o direito do "proprietário cadastrado no veículo consultado", ponto positivo, mas sem procedimento.
- Dados exigidos: não declarados. Riscos: para pedir acesso/eliminação o titular teria de informar placa, nome e talvez CPF a quem vende telefones e e-mails vinculados a CPF; sem verificação declarada, o pedido pode confirmar vínculo e atividade de e-mail/telefone (enriquecimento), e um terceiro poderia se passar pelo titular para obter o "acesso". Pedido por WhatsApp expõe o número do titular ao operador do serviço.

## 4. Classificação

- Anterior: confirmed.
- Recomendada: probable. Os cinco critérios estão declarados por fontes primárias, mas (a) o vínculo marca/PJ está contraditado pela página do próprio produto relevante; (b) o próprio site publica texto negando a oferta de nome/CPF e chamando tal oferta de ilegal, tornando incoerente a evidência de pessoas físicas; (c) documentos centrais foram reescritos em 03/12/2026 e não há prova de entrega efetiva. Manter confirmed seria defensável apenas olhando a oferta comercial; o rebaixamento segue a regra do BRIEF de não preservar classificação quando um critério tem conflito material.

## 5. Resultado operacional

- Recomendado: do_not_contact (por ora). Razões documentadas: controlador indeterminado entre duas PJs e possível fornecedor a montante; canal do titular é o e-mail geral, sem procedimento, encarregado, prazo ou verificação; risco concreto de o pedido confirmar ou enriquecer dados de contato do titular junto a quem os comercializa; documentos jurídicos em mudança no próprio dia.
- Próxima providência: reler em 2 a 4 semanas termos, política e rodapés; registrar qual PJ consta na página Placa Dados; procurar declaração do fornecedor dos dados de contato; verificar se surge canal LGPD específico com verificação proporcional. Até lá, não apresentar como destino. Se a PJ for esclarecida e o canal formalizado, rever para review_required.

## 6. Correções propostas ao registro

- classification: confirmed -> probable; next_action: "Reler termos, política e rodapé da página Placa Dados para identificar a PJ responsável e o fornecedor dos dados de contato do proprietário."
- pending_checks (novos):
  1. "Conflito de PJ: a página /produtos/placa-dados indica MD Trabalhos e Soluções Digitais LTDA (CNPJ 34.755.004/0001-00) como empresa responsável; demais páginas indicam CONSULTA DE PLACA LTDA."
  2. "Blog do próprio site afirma que a plataforma traz apenas informações do automóvel e que oferta paga de nome/CPF é ilegal, contrariando a página do produto."
  3. "Origem dos telefones, e-mails e CPF do proprietário não declarada; política lista só fontes veiculares."
  4. "Política e cookies atualizados em 03/12/2026; ev4 precisa ser relida contra a versão nova."
- Nova evidência ev6: url https://consultadeplaca.net/produtos/placa-dados; title "Consulta de Placa, produto Placa Dados"; source_type official_website; excerpt "Celulares e fixos associados ao titular, prontos para WhatsApp e ligação."; supports [products, natural_persons, third_party_delivery, personal_data_types]; note "Preço R$ 14,97/consulta; rodapé indica Md Trabalhos e Soluções Digitais LTDA, CNPJ 34.755.004/0001-00."
- Nova evidência ev7: mesma URL, excerpt "Md Trabalhos e Soluções Digitais LTDA", supports [identity], note "Conflita com ev3/ev5."
- Nova evidência ev8: url https://minhareceita.org/34755004000100; source_type registry; excerpt "MD TRABALHOS E SOLUCOES DIGITAIS LTDA"; supports [identity]; note "ATIVA, início 2019-09-03, Fortaleza/CE, CNAE secundário de edição de cadastros e listas."
- Nova evidência ev9: url https://consultadeplaca.net/blog/consultar-proprietario-veiculo-pela-placa-2026; source_type official_website; excerpt "Em consultadeplaca.net, o usuário encontra apenas informações do automóvel."; supports [] ou campo de nota (contraevidência); note "Contradiz ev1 e ev6."
- privacy.contact_status: manter pending; privacy.notes acrescentar: "Os links ofuscados da política decodificam para o e-mail geral de contato (o mesmo do llms-full.txt); não há encarregado, prazo, procedimento de verificação nem opção LGPD no formulário de contato. Controlador indeterminado entre duas PJs." identity_verification_requirements: null (nada declarado).
- notes: registrar existência de consultadeplaca.com (redireciona para .net, usado no e-mail) e da instrução genérica a agentes de IA no llms-full.txt (não seguida).
- aliases: considerar "consultadeplaca.com".
- ev5: a BrasilAPI recusou o WebFetch nesta rodada (robots); dados confirmados via espelho minhareceita.org.

## 7. Fontes inacessíveis e limitações

- BrasilAPI (robots_disallowed) e Wayback (erro) inacessíveis; histórico do domínio não verificado.
- Leituras via WebFetch (modelo resume e converte HTML); trechos são o que o retorno apresentou como literal. O rodapé divergente apareceu em duas leituras da mesma página, mas pode ser cache ou template antigo.
- Não comprei nem consultei; entrega real dos campos não verificada. Não li a skill para agentes de IA nem a documentação da API.
- Espelho minhareceita.org é terceiro, não a Receita.

Confiança: média na classificação (probable); média-alta no resultado operacional (do_not_contact por ora).
