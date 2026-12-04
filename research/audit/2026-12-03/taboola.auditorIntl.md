# Auditoria taboola (auditorIntl, 2026-12-03)

## 1. Fontes lidas

| URL | Acesso | Carregou? | Trecho literal (retorno do WebFetch) | Sustenta ou contradiz |
|---|---|---|---|---|
| https://policies.taboola.com/privacy-policy/ | 2026-12-03 | Sim ("Last Update: October 7, 2026") | "Taboola Brasil Internet Ltda. will be the controller of your Personal Data" | Confirma ev1: controladora para residentes no Brasil. |
| idem | 2026-12-03 | Sim | "We offer a number of data segments, both proprietary and from our data partners" | Confirma ev4. Segmentos oferecidos a clientes para direcionar na rede Taboola: ativação de audiência, não entrega de dado. |
| idem | 2026-12-03 | Sim | "We may disclose User Information to other unaffiliated third parties, specifically with (i) our data partners" | Confirma ev5. Divulgação de identificadores a parceiros de dados; finalidade declarada: permitir que anunciantes direcionem segmentos. Cláusula genérica, não é produto de venda de dados. |
| idem | 2026-12-03 | Sim | "(ii) our programmatic demand and supply partners, so that we can serve you with tailored advertisements." | Compartilhamento programático para veicular anúncios (bidstream). |
| idem | 2026-12-03 | Sim | "We may also obtain Information about you from our data partners." | Fontes externas. |
| idem | 2026-12-03 | Sim | "We may sell or share for targeted advertising purposes, the following categories of personal information about you" | Seção 5.3.2, específica de estados dos EUA; não demonstra o mesmo para o Brasil. |
| idem | 2026-12-03 | Sim | "THE ENTITY MAINTAINING THIS WEBSITE IS A DATA BROKER UNDER TEXAS LAW." | Fato do Texas; não estabelece entrega no Brasil. |
| idem | 2026-12-03 | Sim | "You have the right to request that Taboola (i) confirm whether we are processing your Personal Data" | Confirma ev6 (seção 5.5.3). |
| idem | 2026-12-03 | Sim | "please visit Taboola's Data Subject Access Request Portal" / "please first contact us at support@taboola.com" / "you may also contact our Data Protection Officer at dpo@taboola.com" | Canais para o Brasil: portal, suporte (primeiro contato), DPO. Confirma ev7. |
| https://accessrequest.taboola.com/access | 2026-12-03 | Parcial | "You need to enable JavaScript to run this app." | Portal não renderizou; campos exigidos desconhecidos. |
| https://www.taboola.com/pdf/lgpd-overview-for-advertisers-portuguese | 2026-12-03 | Sim (conteúdo de 2020) | "atuamos como um "controlador" independente (como definido pela LGPD)." | Taboola controladora independente dos dados de usuários; "Honramos os pedidos de acesso de titulares de dados pessoais, em tempo real" via portal. Documento antigo. |
| https://policies.taboola.com/wp-content/uploads/2026/04/Taboola-Brazil-Publisher-Agreement-3.0D-T_C-clean.pdf | 2026-12-03 | Sim | "TABOOLA BRASIL INTERNET LTDA. DIGITAL PROPERTY SERVICES AGREEMENT" | Contrato atual (2026) para publishers no Brasil; sem CNPJ; delega serviços a Taboola.com Ltd. |
| https://realize.com/help/en/articles/10470736-targeting-marketplace-audiences (redirecionado de taboola.com/help) | 2026-12-03 | Sim | "audience segments from our data marketplace" | Marketplace de audiências 1P e 3P (Bombora, Connexity, Neustar etc.) para segmentação em campanhas na rede; "Most of the audiences are available globally." Não diz que anunciantes recebem os dados nem cita o Brasil. Indica ativação, não entrega. |
| https://policies.taboola.com/terms-and-conditions/brazil/ | não reaberta | n/a | n/a | ev9 não relido. |

## 2. Avaliação A

- Identidade: atendido (Taboola Brasil Internet Ltda. na política e no contrato de 2026). CNPJ não localizado.
- Brasil: atendido (seção 5.5, contrato de publisher e termos para anunciantes no Brasil).
- Pessoas físicas: atendido (identificadores pseudônimos tratados como dado pessoal).
- Fontes externas: atendido (coleta em sites de clientes; dados de parceiros).
- Entrega individualizável a terceiros: NÃO DEMONSTRADO como oferta. A oferta comercial documentada (segmentos e marketplace de audiências) é ativação na própria rede; a central de ajuda não indica que anunciantes recebam dados. A cláusula de divulgação a parceiros de dados e programáticos é genérica e acessória à veiculação; a "venda" declarada é apenas no regime de estados dos EUA. Pelos critérios do arreda (venda de dados x mera ativação), o critério fica não demonstrado para o Brasil.

## 3. Avaliação B

- PJ: Taboola Brasil Internet Ltda., controladora para residentes no Brasil; serviços delegados a Taboola.com Ltd. CNPJ não localizado.
- Papel: controladora (política 5.5.1; LGPD overview).
- Canal: portal https://accessrequest.taboola.com/access (citado na seção do Brasil); support@taboola.com como primeiro contato; dpo@taboola.com como escalonamento.
- Não usuários: sim. Os titulares visados ("Users") são visitantes de sites de terceiros, nunca clientes da Taboola, e a seção do Brasil se dirige a eles.
- Dados exigidos: não declarados; portal é app JavaScript, provavelmente atrelado ao cookie do navegador (não confirmado). A Taboola afirma não tratar nome nem e-mail, então pedido por e-mail precisará de identificador do navegador ou dispositivo.
- Riscos: baixa capacidade de vincular pedido por e-mail ao titular; nenhum indício de risco de segurança.

## 4. Classificação

Anterior: confirmed. Recomendada: probable. Motivo: third_party_delivery não está demonstrado com fonte primária como disponibilização de dados individualizáveis a outras organizações em relação ao Brasil; a evidência é de ativação de audiência na própria rede mais cláusula genérica de compartilhamento programático. A declaração de data broker é do Texas.

## 5. Resultado operacional

ready (com ressalvas). Controladora brasileira expressa, canais publicados para residentes no Brasil e dirigidos a não clientes. Ressalvas: portal não renderizado, sem lista de campos; pedido deve ser feito do navegador/dispositivo afetado ou informar identificador; CNPJ não confirmado. Próxima providência: abrir o portal em navegador (sem enviar) e registrar o que exige.

## 6. Correções propostas

- classification: confirmed -> probable.
- pending_checks: ["Demonstrar com fonte primária disponibilização de dados individualizáveis de pessoas no Brasil a outras organizações (a oferta documentada é ativação na rede Taboola).", "CNPJ da Taboola Brasil Internet Ltda. não localizado em documento da empresa.", "Portal accessrequest não renderizado: campos exigidos desconhecidos."]
- next_action: "Ler termos para parceiros de dados (Privacy Terms for Digital Property Owners e Advertiser Data Use Policy) e central de ajuda para verificar se há envio de segmentos ou identificadores a terceiros fora da rede."
- rationale: manter como histórico ou ajustar para probable (o dicionário só exige rationale em confirmed e excluded).
- ev4.note: "Segmentos usados para direcionar campanhas na própria rede (ativação)."
- ev5.note: "Divulgação genérica a parceiros de dados e programáticos; não descreve produto de entrega de dados."
- Nova evidência ev10: url https://realize.com/help/en/articles/10470736-targeting-marketplace-audiences, title "Targeting Marketplace Audiences", source_type official_website, excerpt "audience segments from our data marketplace", supports ["products", "data_sources"], note "Marketplace de audiências 1P e 3P para segmentação na rede; não indica entrega de dados a anunciantes nem disponibilidade no Brasil."
- Nova evidência ev11: url https://www.taboola.com/pdf/lgpd-overview-for-advertisers-portuguese, title "LGPD overview for advertisers (português)", source_type official_website, excerpt "atuamos como um \"controlador\" independente (como definido pela LGPD).", supports ["privacy_policy"], note "Documento de 2020."
- privacy.channels: incluir em notes do portal "Página é app JavaScript; não renderizou em leitura automatizada." Manter contact_status official.

## 7. Inacessíveis e limitações

Portal accessrequest não renderizado. Termos de anunciantes Brasil (ev9) e "Privacy Terms for Digital Property Owners" não lidos. CNPJ não buscado por nome (só por número conhecido é permitido) e não localizado.
