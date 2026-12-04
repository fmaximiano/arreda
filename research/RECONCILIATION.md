# Conciliação entre os dois briefings

> **Registro histórico da pesquisa original.** Não usar os critérios legados de inclusão para novas decisões informativas. Aplicar a [metodologia vigente](../docs/METHODOLOGY.md), a [política por canal](../docs/CONTACT_POLICY.md) e a [norma de privacidade](../docs/PRIVACY.md); migrar o contrato antes de alterar registros.

Esta rodada segue dois documentos do mantenedor: `research/BRIEF.md` (doravante B1, "Missão: primeira versão do catálogo") e `research/BRIEF_2.md` (B2, "Pesquisar e validar data brokers"). Eles se complementam na maior parte. Onde divergem, a decisão adotada está abaixo. Leia este arquivo junto com os dois briefings; em caso de conflito, ele prevalece.

## Contradições e decisões

| # | Tema | B1 | B2 | Decisão adotada |
|---|---|---|---|---|
| 1 | Commit e publicação | Commits por etapa, push e PR sem merge | "Não publique alterações ou faça commit" | Commits na branch de trabalho e PR sem merge (B1). O ambiente é efêmero: sem commit/push o trabalho se perde. O PR não altera a `main`, e a revisão humana continua obrigatória. |
| 2 | Nome da branch | `catalogo-v1` | (não define) | `claude/magical-brown-rqo103`, branch designada pelo ambiente de execução, que só permite push nela. Pode ser renomeada na revisão. |
| 3 | Status do canal | `verified` / `unverified` / `unavailable`, campos planos (`privacy_email`, `dpo_email`, `request_form_url`...) | `official` / `not_found` / `pending`, lista `channels[]` com `evidence_id` | Modelo de B2. Cada canal aponta para a evidência oficial que o publica, o que permite auditar canal a canal. O `unverified` de B1 ("canal encontrado fora de fonte oficial") conflita com a regra, comum aos dois, de não usar contatos de agregadores; por isso não existe aqui. Mapeamento: `verified`→`official`, `unavailable`→`not_found`, dúvidas→`pending`. O CSV achata os canais em colunas por tipo. |
| 4 | Trecho da evidência | Literal, nunca paráfrase | "Trecho literal curto ou paráfrase identificada" | `excerpt` sempre literal (até 300 caracteres). Contexto ou paráfrase vão em `note`, separados. Evidência sem trecho literal não sustenta `confirmed`. |
| 5 | Categorias | 13 códigos | 14 (acrescenta `background_check`) | União: 14 códigos. |
| 6 | Campos do registro | `primary_identifiers`, `exclusion_reason`, `notes`, privacidade plana | `products`, `data_sources`, `delivery_modes`, `rationale`, `channels`, `evidence[].id` | União dos campos, com o modelo de privacidade de B2. |
| 7 | Exportação CSV | `scripts/build_csv.py` | `validate_catalog.py --export-csv` | Ambos: `build_csv.py` faz a exportação; o validador expõe `--export-csv`, que chama o mesmo código. |
| 8 | Dicionário de dados | `docs/DATA_DICTIONARY.md` separado | Dentro de `docs/METHODOLOGY.md` | Arquivo separado, referenciado pela metodologia. |
| 9 | Volume de referência | 50 confirmadas | 30 como meta inicial, seguir até saturação | Seguir até saturação ou limite operacional, sem meta a cumprir. Nenhum critério é flexibilizado por volume. |
| 10 | Uso de agentes | Subagentes por grupo de categorias, um arquivo por empresa | Agentes com conjuntos distintos; revisão e escrita final centralizadas | Compatíveis: subagentes gravam `research/records/<id>.json`; a sessão principal consolida e escreve `data/`. |
| 11 | Excluídas | `exclusion_reason` | "Cite o motivo e a fonte" | `exclusion_reason` obrigatório e ao menos uma evidência. |

## Regras operacionais derivadas

- `confirmed` exige evidências cobrindo os quatro critérios de B2 (identidade, Brasil, pessoas físicas, atividade de intermediação) e ao menos uma fonte primária sustentando a atividade. Isso aparece em `evidence[].supports`.
- Os trechos literais devem ser copiados do texto da página obtido por `python3 scripts/fetch_text.py <url>` (texto bruto da página) e não de resumos gerados por ferramentas, que podem parafrasear sem aviso.
- Canais de e-mail só são registrados se o endereço aparecer literalmente no `excerpt` da evidência indicada.
