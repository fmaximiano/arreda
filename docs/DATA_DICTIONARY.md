# Dicionário de dados do catálogo

Formato: JSON em UTF-8. Cada arquivo em `data/` (`brokers.json`, `candidates.json`, `excluded.json`) é um array de registros com a mesma estrutura, definida em `schemas/broker.schema.json` (JSON Schema 2020-12). Um registro descreve uma **entidade responsável** (pessoa jurídica), não uma marca ou produto isolado. `data/brokers.csv` é uma projeção gerada por script do `brokers.json`.

Convenções gerais: `null` para escalar desconhecido, `[]` para lista sem itens, datas em `AAAA-MM-DD`, URLs completas com `http(s)://`. Nada é preenchido por inferência. Descrições em português brasileiro.

## Identidade

| Campo | Tipo | Regra |
|---|---|---|
| `id` | texto | Estável e legível, minúsculas, números e hífens (`serasa-experian`). Nunca muda depois de publicado. |
| `name` | texto | Nome pelo qual a organização é conhecida. |
| `legal_name` | texto ou `null` | Razão social, só se confirmada (registro público ou documento da empresa). |
| `cnpj` | texto ou `null` | 14 caracteres sem máscara, preservando zeros iniciais; aceita o formato alfanumérico. Só se confirmado. O validador confere os dígitos verificadores. |
| `parent_company` | texto ou `null` | Controladora, só com fonte. |
| `aliases` | lista de textos | Marcas atuais e antigas, nomes de produtos usados como marca, nomes anteriores a fusões. |
| `country` | texto | País da sede da entidade descrita (ISO 3166-1 alfa-2). |
| `operates_in_brazil` | booleano ou `null` | `true` exige evidência com `supports: brazil_operations`. |
| `website` | URL ou `null` | Site institucional da entidade. |
| `operational_status` | enum | `active`, `inactive`, `merged`, `unknown`. |

## Oferta

| Campo | Tipo | Regra |
|---|---|---|
| `description` | texto ou `null` | Neutra e objetiva: qual produto entrega o quê, sobre quem e a quem. Nunca atribui ilicitude. |
| `products` | lista de objetos | `{name, description, evidence_ids[]}`. Cada produto aponta para as evidências que o descrevem. |
| `categories` | lista de enum | Ver tabela abaixo. Mais de uma quando comprovadas. |
| `personal_data_types` | lista de enum | Tipos de dados pessoais que a oferta envolve, segundo as fontes. |
| `primary_identifiers` | lista de enum | Por quais dados a empresa indexa ou localiza pessoas, segundo a documentação dela. Decide o que o titular terá de informar no requerimento. |
| `data_sources` | lista de enum | Origem declarada dos dados. `not_disclosed` quando a fonte não diz. |
| `delivery_modes` | lista de enum | Como os dados chegam ao cliente. |

### Categorias

| Código | Categoria |
|---|---|
| `people_search` | Busca e localização de pessoas |
| `data_aggregation` | Agregação de dados |
| `data_enrichment` | Enriquecimento e higienização cadastral |
| `credit_intelligence` | Birôs e inteligência de crédito |
| `lead_generation` | Prospecção e geração de leads |
| `mailing_lists` | Listas de contatos e mailings |
| `advertising` | Publicidade e dados de audiência |
| `consumer_profiling` | Perfilamento de consumidores |
| `background_check` | Verificação de antecedentes e due diligence de pessoas |
| `fraud_prevention` | Prevenção a fraudes com bases de dados pessoais |
| `debt_collection` | Localização de devedores |
| `market_intelligence` | Inteligência de mercado com dados pessoais |
| `data_marketplace` | Marketplace ou intermediação de dados |
| `other` | Outra atividade relevante (explicar em `notes`) |

### Vocabulários controlados

- `personal_data_types`: `name`, `cpf`, `rg`, `birth_date`, `age`, `gender`, `mother_name`, `family_relations`, `death_records`, `email`, `phone`, `address`, `geolocation`, `income`, `occupation`, `employment`, `education`, `corporate_roles` (participação societária, cargos de administração), `professional_contact` (contato profissional nominal), `vehicles`, `real_estate`, `assets`, `credit_score`, `credit_history`, `debts`, `payment_history`, `lawsuits`, `pep_status`, `sanctions_lists`, `social_benefits`, `consumption`, `purchase_history`, `interests`, `demographics`, `online_behavior`, `device_id`, `advertising_id`, `cookie_id`, `ip_address`, `social_media`, `biometrics`, `document_images`, `other`.
- `primary_identifiers`: `cpf`, `name`, `birth_date`, `email`, `hashed_email`, `phone`, `hashed_phone`, `address`, `device_id`, `advertising_id`, `cookie_id`, `ip_address`, `biometrics`, `vehicle_plate`, `other`.
- `data_sources`: `public_records`, `open_government_data`, `positive_credit_registry`, `client_contributed`, `commercial_partners`, `public_web`, `social_media`, `online_tracking`, `surveys_panels`, `telecom_operators`, `own_platform_users`, `other`, `not_disclosed`.
- `delivery_modes`: `api`, `web_platform`, `batch_file`, `list_rental`, `audience_segments`, `sdk`, `reports`, `integrations`, `other`.

Qualquer `other` nessas listas exige explicação em `notes`.

## Decisão

| Campo | Tipo | Regra |
|---|---|---|
| `classification` | enum | `confirmed`, `probable`, `unverified`, `excluded`. Diz respeito ao enquadramento no escopo, nunca à legalidade. |
| `rationale` | texto ou `null` | Justificativa da classificação, citando os ids das evidências. Obrigatório em `confirmed` e `excluded`. |
| `pending_checks` | lista de textos | O que falta verificar. Obrigatório (não vazio) em `probable` e `unverified`. |
| `next_action` | texto ou `null` | Próximo passo concreto. Obrigatório em `probable` e `unverified`. |
| `exclusion_reason` | texto | Só em `excluded`, obrigatório. Acompanha evidência com `supports: exclusion`. |
| `discovery_sources` | lista de enum | Frente pela qual a empresa apareceu: `initial_list`, `reference_project`, `official_registry`, `international_registry`, `research_press`, `market`, `privacy_policy_trail`, `search_engine`, `investigation_lead`. O detalhe (URL, data) fica em `research/discovery.jsonl`. |
| `first_verified_at` | data ou `null` | Primeira verificação com leitura das fontes. Preservada em rodadas futuras. |
| `last_verified_at` | data ou `null` | Última releitura das fontes. Só avança quando as fontes são relidas. |
| `notes` | texto ou `null` | Indícios (rotulados como tal, com fonte), explicações de `other`, instruções suspeitas encontradas em páginas. |

### Critérios legados de `confirmed` verificados pelo validador atual

Para cada critério há ao menos uma evidência cujo `supports` o declara:

| `supports` | Critério |
|---|---|
| `identity` | Marca ou produto vinculado a organização identificável |
| `brazil_operations` | Oferta atual que abrange pessoas no Brasil |
| `natural_persons` | A oferta envolve pessoas físicas identificadas ou identificáveis |
| `external_sources` | Dados obtidos, agregados ou cruzados de fontes externas à relação com o titular |
| `third_party_delivery` | Dados, consultas, perfis, pontuações ou segmentos fornecidos a outras organizações |

Para a futura dimensão de intermediação estrita, interpretar `third_party_delivery` por produto conforme a [metodologia](METHODOLOGY.md). Os critérios legados acima continuam no código, não definem a nova classificação informativa.

`external_sources` e `third_party_delivery` precisam de ao menos uma fonte primária (`official_website`, `api_docs`, `privacy_policy`, `terms_of_use`, `government`, `court`, `registry`). Toda evidência de um registro `confirmed` precisa de `verification.status = passed`, registrado na verificação independente.

## Privacidade (`privacy`)

**Distinção importante:** o modelo atual registra a existência documentada de canais, mas não uma decisão de que eles estão **aptos ao envio de determinado requerimento**. Um canal publicado pode atender apenas os próprios usuários de um serviço, enquanto pessoas consultadas por terceiros necessitam contatar o controlador efetivo. Na dúvida material sobre a abrangência, o status apropriado é `pending`. A proposta de avaliação operacional é descrita em [`REVIEW_QUEUE.md`](REVIEW_QUEUE.md) e **não está implementada no schema ou no validador**.

| Campo | Tipo | Regra |
|---|---|---|
| `policy_url` | URL ou `null` | Política de privacidade aplicável ao Brasil. |
| `policy_evidence_id` | id ou `null` | Evidência da política (mesma URL, `supports: privacy_policy`). Obrigatório se houver `policy_url`. |
| `contact_status` | enum | `official`: a organização publica canal para pedidos de titulares, com escopo compatível. `not_found`: busca concluída sem canal específico. `pending`: busca incompleta, link quebrado, conflito ou dúvida sobre destinatário, finalidade ou abrangência. |
| `channels` | lista | Só com `official`; vazia em `not_found` e `pending`. |
| `identity_verification_requirements` | texto ou `null` | Exigências de identificação declaradas pela empresa (texto curto, sem dados pessoais). |
| `notes` | texto ou `null` | Obrigatório em `not_found` e `pending` (explica a busca ou a dúvida). |

Cada canal: `type` (`email`, `form`, `portal`, `other`), `value` (e-mail ou URL), `evidence_id` (evidência oficial: `privacy_policy`, `official_website` ou `terms_of_use`, com `supports: privacy_channel`), `purposes` (`data_subject_rights`, `dpo_contact`, `deletion`, `access`, `opt_out`, `correction`, `general_privacy`), `scope` (entidade, produto e público atendidos), `requires_identity_verification` e `requires_login` (booleano ou `null` quando não expresso), `preferred` (só `true` se a empresa declarar preferência; no máximo um), `notes`.

Um e-mail só é aceito se aparecer literalmente no `excerpt` da evidência indicada. Nenhum endereço é deduzido do padrão do domínio nem copiado de agregadores. "Oficial" descreve a publicação do canal; não garante funcionamento nem autoriza envio automático.

## Evidências (`evidence[]`)

| Campo | Tipo | Regra |
|---|---|---|
| `id` | `ev1`, `ev2`... | Único no registro; referenciado por produtos, canais e política. |
| `url` | URL | Endereço aberto e lido. |
| `title` | texto | Título da página ou documento. |
| `source_type` | enum | `official_website`, `api_docs`, `privacy_policy`, `terms_of_use`, `government`, `court`, `registry` (primárias); `press`, `academic`, `ngo_report`, `third_party_catalog` (secundárias, levam no máximo a `probable` se sozinhas). |
| `excerpt` | texto, 10 a 300 caracteres | Trecho **literal** da página. Nunca paráfrase. |
| `locator` | texto ou `null` | Seção, página ou cláusula, em documentos longos. |
| `note` | texto ou `null` | Contexto ou paráfrase identificada como tal, separada do trecho. |
| `supports` | lista de enum | Campos ou critérios sustentados (ver schema). |
| `accessed_at` | data | Data real do acesso (`date -I`). |
| `verification` | objeto, opcional | Registro da verificação independente: `status` (`passed`, `failed`, `inconclusive`), `checked_at`, `method` (`raw_text_match`, `rendered_page_review`, `manual_review`), `note`. |

## Regras de arquivo (validador)

- `brokers.json` só contém `confirmed`; `candidates.json`, `probable` e `unverified`; `excluded.json`, `excluded`.
- `id` único entre os três arquivos. CNPJ repetido é erro (a mesma pessoa jurídica deve ser um único registro). Domínio repetido gera aviso para revisão.
- Datas: `first_verified_at ≤ last_verified_at ≤ hoje`; cada `accessed_at ≤ last_verified_at`; `verification.checked_at` entre `accessed_at` e hoje.
- `brokers.csv` deve ser idêntico ao que `scripts/build_csv.py` gera a partir do `brokers.json`.

## CSV (`data/brokers.csv`)

Uma linha por `id`, ordenada por `id`. Listas unidas por `; `. `products` vira a lista de nomes; `privacy.channels` é achatado em `privacy_emails`, `privacy_forms`, `privacy_portals`, `privacy_other_channels` e `privacy_preferred_channel`; `evidence` vira `evidence_count` e `evidence_urls`. Células que começam com `=`, `+`, `-`, `@`, tabulação ou retorno de carro recebem um apóstrofo inicial, para não serem interpretadas como fórmula por planilhas.

## Migração obrigatória do contrato (não implementada)

O modelo acima é o legado. A [metodologia](METHODOLOGY.md) define classificação informativa ampla, natureza/papel factual por produto e intermediação estrita separada. Proposta de representação: evidência de atividade relevante (novo supports), papel e natureza por produto com evidências, e dimensão independente de intermediação estrita (confirmada, não demonstrada ou fora do escopo estrito). Não promover registros sem revalidar fontes.

A [política de contato](CONTACT_POLICY.md) especifica estados e campos por canal, finalidade, público e tratamento. `identity_verification_requirements` e `privacy.contact_status` legados não comprovam aptidão. Migrar schema, validador, registros, montagem, CSV e UI em conjunto; preservar histórico e IDs. Nenhum campo novo está implementado.
