# Licenças dos projetos de referência

Acesso em 2026-12-02, por `python3 scripts/fetch_text.py` (raw.githubusercontent.com). A API do GitHub não foi usada.

| Projeto | Licença encontrada | Arquivo | Escopo declarado | Compatível com CC BY-SA 4.0 para reúso de dados? |
|---|---|---|---|---|
| marco-jardim/fuxico-dos-dados | GNU GPL v3 | https://raw.githubusercontent.com/marco-jardim/fuxico-dos-dados/main/LICENSE ; confirmada no README (seção "Licença": "GNU GPLv3 © 2025 Marco Jardim") em https://raw.githubusercontent.com/marco-jardim/fuxico-dos-dados/main/README.md | O repositório inteiro, inclusive `src/data.js`, que contém a base de brokers. Não há licença separada para os dados. | Não. A GPLv3 é copyleft de software e não é compatível com CC BY-SA 4.0 nesse sentido (a compatibilidade oficial é só de CC BY-SA 4.0 para GPLv3, não o inverso). Uso restrito à descoberta de nomes. |
| gary23w/f-ck_data_brokers | MIT (código) | https://raw.githubusercontent.com/gary23w/f-ck_data_brokers/main/LICENSE ; README, seção "License": https://raw.githubusercontent.com/gary23w/f-ck_data_brokers/main/README.md | O README diz: "MIT. Take it, change it, share it. The broker list is a public record published by the State of California and is not covered by this license." Logo `brokers.json` (registros oficiais da Califórnia, Oregon e Texas) não está coberto pela MIT. `more_brokers.json` (curadoria dos contribuidores, onde estão as entradas brasileiras) não tem licença própria declarada; presume-se coberto pela MIT do repositório, mas isso não está explícito. | Parcial e incerto. A MIT, em si, é permissiva e poderia ser incorporada a obra CC BY-SA 4.0 mantendo o aviso de copyright. Mas a lista de registros oficiais está declaradamente fora da MIT e `more_brokers.json` não tem licença explícita. Uso restrito à descoberta de nomes. |

## Decisão aplicada nesta etapa

- Dos dois projetos, só foram aproveitados nomes de empresas com atuação no Brasil. Nenhuma descrição, contato, e-mail, URL de canal ou classificação foi copiada.
- Nos achados de `policy_trail.jsonl` com `front = reference_project`, `website` fica `null` de propósito: o site de cada empresa será obtido de forma independente na investigação.
- Fuxico-dos-dados: usadas apenas as entradas da seção `comerciais` e a lista "help wanted" do README. As seções `publicos` (portais governamentais) e `ilegais` não foram aproveitadas. A seção de ilegais não teve nomes ou links registrados em nenhum arquivo.
- f-ck_data_brokers: a lista principal vem de registros dos EUA. Foram selecionadas só as entradas com sinal explícito de Brasil em `more_brokers.json` (campo `only` = `brazil`, ou menção a Brasil nas seções `looked_at` e `left_out`). Empresas americanas sem sinal de Brasil no próprio projeto ficaram de fora desta frente.
