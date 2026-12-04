# Privacidade — fronteira obrigatória (D-20261204-01)

**O arreda não recebe dados pessoais do cidadão no exercício de direitos, nem mesmo temporariamente.** Esta norma prevalece sobre requisitos e documentos anteriores. Identificadores, minutas, documentos, relatos, evidências, protocolos, respostas e histórico individuais nunca passam por infraestrutura, mantenedores ou serviços contratados pelo projeto. Consentimento, criptografia, anonimização prometida e descarte imediato não são exceções.

- Preparação, edição e organização exclusivamente no dispositivo, com persistência local opcional e controlada pelo cidadão. Sem cadastro, login próprio, sincronização, caixa de entrada, proxy, relay, telemetria, IA remota, upload ou formulário de relatos.
- Transmissão pelo cidadão diretamente ao destinatário externo, com revisão e autorização explícita, ou copiar/exportar localmente e abrir o canal oficial separadamente. Se a integração exigir intermediário, não implementá-la. Não colocar dados pessoais em URLs.
- Não solicitar selfies ou imagens de documentos como campos do arreda. Evidências já possuídas pelo titular podem ser organizadas localmente, com revisão de anexos e metadados, sem upload.
- Servidores podem distribuir material público, não receber dados da jornada, nem para suporte, diagnóstico ou estudos.
- Issues, PRs e mantenedores aceitam código, correções factuais não pessoais e fontes públicas; não aceitam casos individuais, relatos, documentos, respostas ou protocolos, mesmo supostamente anônimos. Avisar antes de contribuir. Se recebidos inadvertidamente em canal público de terceiros, não reproduzir, usar ou repassar; restringir/remover quando possível e avaliar obrigações incidentais. Não prometer eliminação de cópias de terceiros.
- Dados institucionais do catálogo são distintos dos dados da jornada; minimizar dados pessoais incidentais. IP, cabeçalhos e logs técnicos da hospedagem podem envolver tratamento pelo fornecedor: inventariar, minimizar, desabilitar registros opcionais, evitar rastreadores e informar limites reais. Não prometer anonimato absoluto ou ausência de qualquer tratamento de dados em sentido jurídico. Isso não autoriza o trânsito de conteúdo individual.

## Critérios de aceitação

1. Diagrama de fluxo, inventário de rede e dependências demonstram a fronteira; nenhum endpoint de ingestão de dados individuais.
2. Testes com marcadores sintéticos em campos, minutas, anexos e respostas capturam requisições, redirecionamentos, registros, cache, crash reports e falhas. Nenhum marcador sai para o projeto ou fornecedores; somente o destinatário externo explicitamente autorizado recebe o conteúdo previsto.
3. Preparação funciona localmente, inclusive offline após carregamento dos recursos necessários; egressos bloqueados por padrão, política de conteúdo restritiva, sem scripts externos, URLs com dados ou fallback remoto. Revisar integridade da distribuição.
4. Testar descarte local, exportação, autorização por destinatário, falhas parciais e ausência de reenvio silencioso. Usar dados fictícios, nunca dados reais de cidadãos.
5. Bloquear lançamento se a fronteira não for demonstrada. Redesenhar ou descartar qualquer funcionalidade incompatível.

Ver [arquitetura](ARCHITECTURE.md), [ameaças](THREAT_MODEL.md) e [decisões](DECISOES_2026-12-04.md).
