# Arquitetura local-first: fronteira obrigatória

Aplicar [PRIVACY.md](PRIVACY.md). Local-first não significa preferência com fallback remoto: os dados da jornada individual são exclusivamente locais.

| Função | Caminho |
| --- | --- |
| Site e catálogo | Distribuição estática; eventual backend restrito a material público. |
| Pedidos, denúncias e petições | Seleção, edição, evidências, revisão e minutas no dispositivo. |
| Entrega | Direta pelo cidadão ao destinatário apto, com autorização explícita. Alternativa manual: copiar/exportar e abrir canal oficial. Não criar intermediário para contornar CORS, SMTP, login ou CAPTCHA. |
| Comprovantes, respostas e prazos | Respostas diretamente ao titular; histórico, lembretes e exportação opcionais exclusivamente locais. |
| Atuação coletiva | Pesquisa pública e apoio ao protocolo individual; nenhum recebimento de relatos. |
| Transparência | Material público próprio, protocolos próprios divulgáveis e resultados revisados. |

Inventariar dados, destinos, dependências e riscos por fluxo. Revisar conteúdo e destino, autorizar explicitamente, distinguir minuta, tentativa, confirmação técnica e resposta; não reenviar silenciosamente. Sem integração segura, saída manual é suficiente. Tecnologias, persistência local e autorização de lotes permanecem decisões de implementação subordinadas à fronteira. Aplicar testes de [privacidade](PRIVACY.md), [aptidão](CONTACT_POLICY.md) e [ameaças](THREAT_MODEL.md). A hospedagem pode envolver metadados técnicos; não confundir isso com trânsito de dados da jornada.
