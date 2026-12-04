# Segunda avaliação vivo-ads (revisor2, 2026-12-03)

Método: li primeiro o registro (research/records/vivo-ads.json), docs/DATA_DICTIONARY.md, docs/METHODOLOGY.md, docs/REVIEW_QUEUE.md e os registros claro, tim-ads, epsilon, retargetly, rd-ads, carrefour-brasil, stix, criteo e teads; depois reli as fontes primárias por WebFetch. Só então li vivo-ads.auditorAds.md e confrontei (seção 8).

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal | Sustenta ou contradiz |
|---|---|---|---|---|
| https://vivoads.terra.com.br/ | 2026-12-03 | sim | "Todas as informações de nossos clientes são anônimas, agrupadas em perfis e obtidas com a sua autorização." | Oferta atual de segmentação a anunciantes (ev1 confere). A própria empresa declara dados agrupados em perfis: contraevidência à entrega individualizável. Nenhum link de política nem canal de titular. |
| https://vivoads.terra.com.br/faq | 2026-12-03 | parcial | "entre em contato conosco através do email falecom@timevivoads.com.br" | Suporte comercial a anunciantes, não canal de titular. Domínio "timevivoads" não conferido. |
| https://www.terra.com.br/especial/anuncie/_especs/formato-vivoads-geolocalizacao.pdf | 2026-12-03 | sim | "Fazemos o match com a base de Vivo Ads com os clientes que deram Optin" / "O anunciante envia os dados da localização que deseja monitorar" / "entrega de pós venda com os resultados da campanha" | O anunciante envia coordenadas; o match é interno; o retorno é resultado de campanha. Sustenta ativação interna, não entrega. Capa 2025. |
| https://www.terra.com.br/especial/anuncie/_especs/formato-vivoads-retail-media.pdf | 2026-12-03 | sim | "Relatórios estratégicos sem exportação de dados proprietários." / "utilizamos a chave única do PDV" ... "seja da maquininha, programa de pontos ou cadastro do mercado" ... "para vincular a transação ao comprador." / "Relatório analítico de identificação do usuário até o PDV, comprovando a efetividade da ação" | Contraevidência primária à exportação. Porém mostra INGESTÃO de dados transacionais de terceiros (maquininha, fidelidade, cadastro do varejista) vinculados ao comprador: indício de external_sources (cruzamento com fonte externa), não de entrega. "Identificação do usuário até o PDV" permanece ambíguo. |
| https://www.terra.com.br/especial/anuncie/_especs/formato-vivoads-terra-insights.pdf | 2026-12-03 | sim | "Compartilhamento dos dados com a marca" / "Coleta de dados declarados" / "*Coleta de Dados anonimizados" | Pacote M prevê compartilhar dados declarados de respondentes com a marca; não diz se individuais nem se identificados. Dado colhido do próprio respondente (não é fonte externa). Sem ano. Insuficiente para o critério. |
| https://vivo.com.br/content/dam/vivo-sites/vivo-com-br/pdf/a-vivo/informacoes-aos-clientes/politica_de_privacidade.pdf | 2026-12-03 | sim | "a Telefônica se reserva o direito de usar as informações coletadas dos Titulares de forma anônima" / "Interlocução com os Titulares e com a(s) autoridade(s) de controle" | Política corporativa POL_ADM_063, rev. 02 (aprovação 22/07/2026; histórico interno cita 01/05/2025). Não cita Vivo Ads, publicidade nem anunciantes; sem e-mail, URL ou formulário. |
| https://senalnews.com/es/eventos/terra-vivo-ads-lanzaron-su-nueva-solucion-de-medios-vivo-ads-track | 2026-12-03 | sim (imprensa, 17/10/2025) | "la primera solución de medios en el mercado brasileño que utiliza datos propios de la base de datos de la operadora Vivo" / alcance "abarca toda internet más allá de los canales exclusivos del grupo" | SECUNDÁRIA. Indica que audiências derivadas da base Vivo são ativadas em inventário fora do grupo (display, CTV, DOOH), o que normalmente exige transmitir identificadores ou segmentos a plataformas de terceiros (DSP, SSP). Não prova entrega; é a pista mais relevante para uma eventual confirmação. |
| https://propmark.com.br/?p=136877 | 2026-12-03 | sim (imprensa, 12/11/2026) | Vivo Ads Track "utiliza dados primários da Vivo para analisar campanhas em tempo real" | SECUNDÁRIA e atual: Vivo Ads Track, Vivo Geosense e "Vivo Ads Insights" seguem ofertados. Não menciona DSP nem entrega de dados. |
| https://nossomeio.com.br/terra-vivo-ads-apresenta-estrategia-comercial-baseada-em-dados-e-projetos-para-2027/ | 2026-12-03 | sim (imprensa) | "informações de mais de 88 milhões de pessoas, incluindo hábitos, interesses, consumo e navegação na internet" / Vivo Ads Track: "solução de análise de campanhas e construção de segmentos de audiência" | SECUNDÁRIA. Escala e atualidade; não mostra entrega a terceiros. |
| vivo.com.br Centro de Privacidade (privacidade, exercicio-dos-direitos, perguntas-frequentes) | 2026-12-03 | não (client_error) | n/a | Canal de titular segue não lido. |

Buscas (só localização): "Vivo Ads" com DSP, clean room, Xandr, The Trade Desk, DV360; nenhuma fonte primária ou secundária encontrada sobre onboarding de audiências Vivo em DSP, DMP ou clean room de terceiros.

## 2. Avaliação A

- Identidade (Telefônica Brasil S.A.): atendido (ev6; PDFs rotulados Telefónica; política corporativa).
- Oferta atual no Brasil: atendido (site ativo, PDFs 2025, imprensa de nov/2026).
- Pessoas físicas identificáveis: atendido no tratamento interno (linhas móveis com opt-in).
- Fontes externas: não demonstrado como está no registro, mas com indício primário novo. O argumento do registro ("externo do ponto de vista do comprador") só foi aceito em claro porque lá há entrega individual (score por CPF). No retail media, porém, a Vivo cruza dados transacionais vindos de maquininha, programa de pontos ou cadastro do varejista com seus usuários: isso é cruzamento com fonte externa à relação operadora e titular. Ainda assim, o PDF não diz quem fornece a chave nem se é oferta corrente, e o critério só faz diferença junto com a entrega.
- Disponibilização individualizável a outras organizações: não demonstrado, com contraevidência primária ("sem exportação de dados proprietários"; "anônimas, agrupadas em perfis"; match interno e relatório pós venda). Pistas não resolvidas: (i) Vivo Ads Track ativado "más allá de los canales exclusivos del grupo" (imprensa); (ii) Terra Insights pacote M; (iii) relatório "de identificação do usuário até o PDV".

### Pergunta 1: há fonte primária atual de entrega individualizável?

Não encontrei. Nenhuma fonte primária mostra onboarding em DSP, parceria com DMP, clean room ou exportação de lista. A única indicação de ativação fora da rede própria é imprensa (Vivo Ads Track), que não basta pelo dicionário (fonte secundária leva no máximo a probable).

### Coerência da leitura "ativação na própria rede não é fornecimento"

É coerente com o dicionário ("segmentos fornecidos a outras organizações") e com os precedentes do próprio catálogo:
- tim-ads: probable porque "não está claro se o anunciante recebe dado individualizado ou apenas relatórios agregados".
- rd-ads: probable porque a política diz que o anunciante recebe relatórios agregados; pendência explícita sobre listas codificadas enviadas a canais externos e clean room.
- carrefour-brasil: probable por falta de prova de que marcas recebam audiências individualizáveis.
- teads: excluded por não compartilhar perfis com terceiros.
- Do outro lado, os confirmed de publicidade (epsilon, retargetly, criteo, start-io) têm fonte primária de envio de IDs ou segmentos a DSP, DMP, exchanges ou exportação granular ao cliente.

Vivo Ads como confirmed é o ponto fora da curva: mesma situação de tim-ads, com contraevidência ainda mais explícita. Ressalva de coerência: pela régua de epsilon e retargetly (sincronização de IDs com exchanges e DSPs conta como fornecimento), se o Vivo Ads Track transmitir segmentos ou IDs derivados da base Vivo a DSPs ou SSPs para veicular "em toda a internet", o critério passaria a ser atendido. Por isso não concordo em tratar excluded como desfecho provável apenas resolvendo os resíduos do Terra Insights e do relatório de PDV: o mecanismo de ativação externa do Vivo Ads Track também precisa ser esclarecido.

## 3. Avaliação B

- PJ: Telefônica Brasil S.A. (CNPJ 02.558.157/0001-62), controladora da base de clientes usada. Papel do Terra (quem controla os dados "Terra & Vivo Ads", inclusive respondentes do Terra Insights, e os dados "que pertencem ao Terra & Vivo Ads" no retail media) não esclarecido; o Terra pode ser PJ distinta.
- Canal: não lido. A política corporativa remete a canais e ao Centro de Privacidade sem endereço; as páginas da Vivo bloqueiam acesso automatizado. falecom@timevivoads.com.br é suporte comercial. O opt-out de mensageria é descadastro publicitário.
- Não clientes: a política fala em "qualquer outro detentor interessado de dados pessoais" (retorno do WebFetch), sugerindo abrangência ampla; para este produto os titulares relevantes são clientes Vivo com opt-in, que normalmente usam o canal de clientes.
- Dados exigidos: desconhecidos (possível login no app Meu Vivo ou CPF, não verificado).
- Riscos: nenhum indício de ilegitimidade; dúvida é sobre canal e escopo.

## 4. Classificação

Anterior: confirmed. Recomendada: probable. third_party_delivery não demonstrado com contraevidência primária; external_sources só com indício novo (retail media) que não foi lido em conjunto com entrega. Não recomendo excluded: falta resolver o Vivo Ads Track (ativação fora do grupo), o Terra Insights pacote M e o relatório de PDV.

## 5. Resultado operacional

review_required. PJ clara, mas canal de titular não lido e enquadramento rebaixado. Próxima providência: leitura em navegador do Centro de Privacidade Vivo (exercício de direitos: canal, login, documentos); buscar documento primário do Vivo Ads Track (PDF de formato em terra.com.br/especial/anuncie/_especs ou página oficial) que diga como a ativação fora do grupo ocorre.

## 6. Correções propostas ao registro

- classification: confirmed -> probable. next_action: "Localizar fonte primária do Vivo Ads Track que descreva a ativação fora dos canais do grupo (DSP, SSP, envio de IDs) e ler em navegador o Centro de Privacidade Vivo."
- Remover third_party_delivery de ev1 e ev2 (os trechos não mostram fornecimento) e de ev3; manter external_sources em ev3 apenas se o excerpt for trocado pelo trecho da chave do PDV (abaixo); remover external_sources de ev2.
- pending_checks (substituir os atuais):
  - "third_party_delivery não demonstrado: materiais oficiais indicam match interno, relatórios 'sem exportação de dados proprietários' e dados 'agrupados em perfis'; confirmar se o Vivo Ads Track, que segundo a imprensa veicula 'más allá de los canales exclusivos del grupo', envia segmentos ou identificadores a DSP, SSP ou outras plataformas de terceiros."
  - "Esclarecer o pacote M do Terra Insights ('Compartilhamento dos dados com a marca'): dados individuais ou agregados, identificados ou não, e controlador (Terra ou Telefônica)."
  - "Esclarecer o 'Relatório analítico de identificação do usuário até o PDV' do retail media e a origem da 'chave única do PDV' (maquininha, programa de pontos, cadastro do mercado)."
  - "Ler o Centro de Privacidade Vivo em navegador (canal, login, documentos)."
  - Manter o pending sobre a PJ do Terra.
- data_sources: acrescentar commercial_partners apenas se confirmada a origem da chave do PDV; por ora registrar em notes.
- Novas evidências (verificar com raw_text_match antes de gravar):
  - url https://www.terra.com.br/especial/anuncie/_especs/formato-vivoads-retail-media.pdf; title "Vivo Ads: formato Retail Media (2025)"; source_type official_website; excerpt "Relatórios estratégicos sem exportação de dados proprietários."; supports [notes, delivery_modes].
  - mesma url; excerpt "para vincular a transação ao comprador."; note "Frase completa: a chave única do PDV, 'seja da maquininha, programa de pontos ou cadastro do mercado', é usada para vincular a transação ao comprador."; supports [external_sources, data_sources] (o validador exige fonte primária, atendido).
  - url https://vivoads.terra.com.br/; excerpt "Todas as informações de nossos clientes são anônimas, agrupadas em perfis e obtidas com a sua autorização."; supports [notes].
  - url https://senalnews.com/es/eventos/terra-vivo-ads-lanzaron-su-nueva-solucion-de-medios-vivo-ads-track; source_type press; excerpt "abarca toda internet más allá de los canales exclusivos del grupo" (conferir literalidade); supports [notes].
- privacy: policy_url -> PDF da política corporativa (com evidência privacy_policy); contact_status permanece pending.
- delivery_modes: acrescentar reports.

## 7. Fontes inacessíveis e limitações

Centro de Privacidade Vivo: client_error em todas as páginas tentadas. Não reli BrasilAPI (identidade já verificada em ev6). Trechos vieram do WebFetch, que pode encurtar frases; o trecho do Señal News pode estar parafraseado na tradução do modelo. Nenhuma instrução suspeita nas páginas.

## 8. Confronto com auditorAds

Concordâncias: rebaixar para probable; review_required; leitura de que ativação interna não é fornecimento; Terra Insights e relatório de PDV como resíduos; falecom@ é suporte comercial; política corporativa sem canal específico.

Divergências:
1. Caminho para excluded. O auditorAds condiciona excluded apenas aos resíduos do Terra Insights e do relatório de PDV e à decisão metodológica. Diverjo: o Vivo Ads Track (lançado em out/2025, ainda ofertado em nov/2026) é descrito pela imprensa como ativado "más allá de los canales exclusivos del grupo". Pela régua já aplicada a epsilon e retargetly, envio de IDs ou segmentos a DSPs e exchanges conta como fornecimento. Excluir sem esclarecer esse mecanismo seria fundamento negativo insuficiente. Deve virar pending_check próprio.
2. external_sources. O auditorAds conclui "não demonstrado: dados vêm da relação da operadora com os próprios clientes". O retail media mostra cruzamento com dados transacionais de terceiros (maquininha, programa de pontos, cadastro do mercado) para vincular compra ao comprador. É indício primário de fonte externa; proponho registrá-lo em vez de simplesmente retirar external_sources.
3. Sentença de 2019. Não reli a cópia do InternetLab; aceito como fato judicial de 1º grau, mas ela reflete a oferta de 2019 (Mídia Geolocalizada) e não o Vivo Ads Track atual; não deve pesar como prova de ausência de entrega hoje.
4. Sem divergência no resultado operacional.
