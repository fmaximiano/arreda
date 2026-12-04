# Metodologia

## Princípios

- Só consulta pública e passiva: leitura de páginas, documentação de API, políticas, termos e registros públicos. Não foram criadas contas, enviados formulários, consultados CPFs nem testadas APIs de consulta. A única consulta pontual permitida foi de CNPJ de empresa (BrasilAPI), para conferir razão social e situação cadastral.
- Nenhum e-mail foi deduzido do padrão do domínio nem copiado de agregadores: um e-mail só entra se aparecer literalmente (após desofuscar "(arroba)", "[at]" ou `data-cfemail`) no `excerpt` da evidência do canal.
- A classificação diz respeito ao enquadramento no escopo, não à legalidade. Descrições são neutras; indícios de práticas ilícitas, quando existem, ficam em `notes`, rotulados e com fonte.
- Serviços ilegais de consulta (painéis, bases vazadas, bots) não foram acessados nem registrados. Só há contagem agregada em `RESEARCH_REPORT.md`.
- "Oficial" descreve a publicação de um canal. Nenhum registro autoriza envio automático de requerimentos.

## Enquadramento na pesquisa não é autorização de contato

A classificação `confirmed` informa que o registro atende aos critérios documentais de inclusão no catálogo. **Não** comprova que a organização possua dados de determinada pessoa, que seja controladora de todo tratamento descrito, que deva eliminá-los ou que exista canal adequado para receber o pedido de qualquer titular.

O campo `privacy.contact_status = official` descreve a publicação de um canal institucional indicado para direitos de titulares; **não é um teste de funcionamento nem uma autorização de envio**. O canal pode servir apenas aos próprios usuários da plataforma, enquanto pessoas consultadas por clientes precisam procurar outro controlador.

Antes de disponibilizar um destinatário no produto, deve haver revisão operacional distinta, que responda: (i) qual pessoa jurídica é destinatária; (ii) se atua como controladora no tratamento relevante ou pode indicar o controlador; (iii) se o canal contempla pessoas sem contrato/cadastro; (iv) quais dados mínimos são necessários; (v) se há indícios de risco que recomendam não contatar. Não tratar lacunas como confirmação. Tratar destinatários como potencialmente não confiáveis, mesmo quando documentados. A revisão está descrita em [`REVIEW_QUEUE.md`](REVIEW_QUEUE.md).

A aptidão operacional (`ready`, `review_required`, `do_not_contact`) **não é um campo do JSON Schema**. A auditoria de 03/12 registrou avaliações documentais para 15 entidades em [`OPERATIONAL_REVIEW.md`](OPERATIONAL_REVIEW.md); elas não alteram por si os dados canônicos. Uma representação futura exige mudança coordenada de schema, validador, dicionário, montagem e registros. A política posterior de selfie prevalece sobre recomendações históricas.

A revisão automatizada de `excerpt` confirma a presença literal do texto na URL, mas **não certifica a interpretação jurídica ou o enquadramento**. Para casos controvertidos, a fonte primária e o papel da entidade devem ser relidos por revisor independente.

## Etapas

1. Estrutura: schema JSON (`schemas/broker.schema.json`), dicionário (`docs/DATA_DICTIONARY.md`) e validador (`scripts/validate_catalog.py`).
2. Descoberta (`research/discovery/*.jsonl`, consolidada em `research/discovery.jsonl`): lista inicial, projetos de referência (só nomes; licenças em `research/discovery/reference_licenses.md`), registros oficiais, imprensa e pesquisa, mercado e rastro em políticas de privacidade.
3. Investigação em 22 lotes, um registro por entidade responsável em `research/records/`, guiada por `research/INVESTIGATION_GUIDE.md`.
4. Consolidação (`research/consolidate.py`): fusão de marcas absorvidas (aliases), pistas sem arquivo viram `unverified` mínimos.
5. Verificação independente (`research/verify_auto.py` e `research/apply_verification.py`): cada URL de evidência dos `confirmed` é reaberta por script e o trecho é comparado ao texto; PDFs passam por `pdftotext`. Falhas do script foram revistas à mão (ver `note` em cada `verification`). Rebaixamentos por escopo foram decididos na revisão.
6. Montagem (`scripts/assemble.py`): só entra em `data/brokers.json` o `confirmed` cuja evidência inteira foi `passed`.

## Critérios de classificação

`confirmed` exige, com fonte e evidência marcada em `supports`: identidade, atuação no Brasil, pessoas físicas, fontes externas e entrega a terceiros (os dois últimos com fonte primária). Faltou algum: `probable`. Sem investigação suficiente: `unverified`. Fora do escopo com fundamento (só PJ, só processa base do cliente, estatística anônima, oferta encerrada): `excluded`. Falta de prova nunca justifica exclusão.

### Operadores e publicidade

- Executar consultas ou processar dados exclusivamente por conta de terceiros não qualifica a entidade por essa atividade. Avaliar papéis por produto. A ausência de base própria não exclui uma oferta que intermedeie dados individualizáveis de fontes externas para terceiros, inclusive sob consulta em tempo real.
- Ativar audiências na própria rede sem disponibilizar dados individualizáveis a terceiros não caracteriza entrega. Relatórios agregados ao anunciante são compatíveis com esse cenário. Investigar separadamente ofertas que entreguem registros, identificadores ou segmentos individualizáveis utilizáveis pelo cliente fora do controle do provedor.
- Aplicar a regra na revisão de evidências e manter pendências por produto quando faltar prova. Ver [fila de revisão](REVIEW_QUEUE.md).

Regras de escopo aplicadas: CPF não é o único identificador (publicidade indexa por cookie, ID de dispositivo ou e-mail com hash); validação de formato de CPF não prova intermediação; operadoras e varejistas só entram com oferta a terceiros; sócios e decisores nominais são dados pessoais, dados só de PJ não; site ou tradução em português não provam atuação no Brasil. A Neoway consta sob a B3 S.A. (sucessora), explicitado em `notes`. Marcas absorvidas (ClearSale, AllowMe, BrScan, Konduto, DataFour) são aliases das controladoras.

## Decisões de escopo que merecem leitura crítica

As ressalvas deste bloco integram a pesquisa, não acusações de irregularidade. Uma fila específica de **achados duvidosos e adequação dos canais de titulares** está em [`REVIEW_QUEUE.md`](REVIEW_QUEUE.md). Nenhum desses apontamentos altera automaticamente a classificação atual; a correção dos arquivos canônicos exige revalidação das fontes.

A oferta de dados pessoais republicados de bases públicas também deve ser distinguida da capacidade efetiva de excluir dados que têm origem em obrigações legais ou registros oficiais.

- Casa dos Dados e Empresaqui permanecem `confirmed`: expõem e vendem (planilha e API) o quadro societário por nome de sócio, que é dado pessoal, ainda que republicado da base pública da Receita. Se o projeto decidir que dados públicos republicados sem enriquecimento ficam fora do escopo, os dois devem ser reavaliados.
- Consulta de Placa permanecia `confirmed` na primeira rodada: a recência do CNPJ não é critério de exclusão. Na auditoria de 2026-12-03 foi rebaixada para `probable` por outros motivos (identidade do responsável contraditória entre páginas e origem dos dados de contato não declarada), com resultado operacional `do_not_contact`.
- Advice permanece `confirmed` sem CNPJ confirmado: o CNPJ não é critério de `confirmed`; a identidade vem da política de proteção de dados. A pendência fica em `pending_checks`.
- Incode, Sumsub, Start.io, LiveRamp, Taboola e Vivo Ads eram `confirmed` com ressalvas em `pending_checks` (sem entidade brasileira ou CNPJ localizado, ou canal de titulares não lido). Na auditoria de 2026-12-03, Taboola e Vivo Ads foram rebaixadas para `probable` porque a oferta documentada é ativação de audiência na própria rede, sem entrega de dado individualizável demonstrada; a interpretação adotada está em [`OPERATIONAL_REVIEW.md`](OPERATIONAL_REVIEW.md) e foi incorporada aos critérios acima. A confirmação de entrega por produto continua pendente onde a fonte for insuficiente.
- O aviso do validador sobre o domínio `epsilon.com` repetido em `epsilon` e `retargetly` é esperado: são entidades distintas, cada uma com CNPJ próprio.

## Reproduzir e manter

```bash
pip install -r requirements.txt
python3 scripts/validate_catalog.py --records research/records --pre-verification
python3 research/verify_auto.py
python3 research/apply_verification.py
python3 scripts/assemble.py
python3 scripts/validate_catalog.py --export-csv
python3 scripts/validate_catalog.py --check-urls   # lento, opcional
```

Testes negativos feitos na primeira rodada, em cópia temporária de `data/`: um `confirmed` sem evidência e sem produtos, e um canal com e-mail que não consta no `excerpt`, são rejeitados pelo validador (além da divergência do CSV). Repita-os após qualquer mudança no schema ou no validador.

Para atualizar um registro: edite `research/records/<id>.json`, releia as fontes, atualize `last_verified_at` e reexecute a montagem. O `id` nunca muda.

## Política de contato de 04/12/2026

O catálogo público informativo e a seleção para contato são avaliações distintas. O arreda não recomenda empresas que exijam selfie, mesmo que permaneçam no catálogo. Exigência desconhecida é pendência, não ausência comprovada. A auditoria identificou a exigência na Think Data e na Central de Ajuda da Serasa Experian; ambas ficam sem recomendação, sem reclassificação automática. Os demais resultados históricos `ready` também precisam de revisão antes de recomendação. Ver [decisões](DECISOES_2026-12-04.md).
