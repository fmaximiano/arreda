# Fontes

| Natureza | Uso | Restrições |
|---|---|---|
| Sites, documentação de API, políticas de privacidade e termos das próprias empresas | Evidência primária de produto, identidade, fontes, entrega e canais | Trechos curtos (até 300 caracteres), literais, com URL e data de acesso |
| Registros públicos (BrasilAPI para consulta pontual de CNPJ, comunicados oficiais, documentos de governo e tribunais) | Razão social, CNPJ, situação cadastral, sucessão | Sem sócios ou administradores; sem bases inteiras |
| Imprensa, pesquisa acadêmica, relatórios de ONGs | Descoberta e contexto; sozinhas levam no máximo a `probable` | Não comprovam a atividade |
| Lista oficial de gestores de bancos de dados e registros da ANPD e de reguladores | Descoberta | Páginas JS não foram lidas por script |
| Projetos de referência (fuxico-dos-dados, GPLv3; f-ck_data_brokers, MIT no código, lista oficial fora da licença) | Apenas nomes de empresas, para descoberta | Nenhuma descrição, contato ou classificação foi copiada; ver `research/discovery/reference_licenses.md` |
| Agregadores de contato e buscadores | Não usados como fonte de canais | Nenhum e-mail foi copiado deles |

Fontes que não puderam ser lidas por script (Cloudflare, Incapsula, Akamai, páginas só com JavaScript, lista do BCB, portais da Serasa, Quod, Navegg, Neoway/OneTrust) ficaram registradas em `pending_checks` dos registros afetados. O detalhe de cada pista de descoberta está em `research/discovery.jsonl`.
