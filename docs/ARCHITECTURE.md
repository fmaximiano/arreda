# Arquitetura local-first

Diretriz de projeto. Componentes, tecnologias e integrações serão escolhidos após validar os fluxos e os riscos.

| Função | Caminho padrão | Quando avaliar backend |
| --- | --- | --- |
| Site e catálogo | Distribuir conteúdo público, com hospedagem estática quando suficiente | Publicar e atualizar conteúdo público. A hospedagem não precisa receber os dados preenchidos. |
| Preparação de pedidos, denúncias e petições | Selecionar destinatários, preencher, revisar, editar evidências e gerar a minuta no navegador | Exigir uma necessidade demonstrada para qualquer tratamento remoto. |
| Entrega individual | Envio direto apenas onde o canal revisado permite, com autorização explícita. Nos demais casos, copiar ou exportar o texto e abrir o canal oficial separadamente. | Avaliar trânsito temporário somente se a integração exigir e a alternativa manual for insuficiente. Restrições do navegador, autenticação e portais de terceiros podem impedir integração. |
| Comprovantes, respostas e prazos | Respostas nos canais escolhidos pelo titular. Avaliar histórico local opcional, exportação e descarte sob controle da pessoa. | Sincronização e notificações são benefícios possíveis, sujeitos à política de não retenção. Nenhuma caixa de entrada central está prevista. |
| Contribuições coletivas | Preparar e minimizar no dispositivo. Abrir recebimento apenas com triagem, tratamento e descarte validados. | Receber contribuições voluntárias já minimizadas se a investigação exigir centralização. Resolver previamente o tratamento de relatos identificáveis recebidos por engano. |
| Transparência coletiva | Publicar informações revisadas e divulgáveis | Hospedar apenas a versão pública, com acesso restrito ao material de trabalho autorizado. |

## Decisão por fluxo

Documentar finalidade, dados mínimos, origem, destino, terceiros, permissões, prazo de trânsito e descarte. Comparar execução local, saída manual e uso remoto quanto a exposição, entrega, abuso, custo e experiência. Um serviço remoto exige necessidade concreta, controles verificáveis, revisão de privacidade e alternativa segura se falhar. Sem isso, manter o fluxo local ou indisponível.

Evitar dados do formulário em URLs, diagnósticos, telemetria, caches, filas, backups e logs do aplicativo, da hospedagem ou dos fornecedores. Mapear e testar tráfego de rede, persistência e exclusão, inclusive em falhas e novas tentativas. Sessões compartilhadas, extensões, arquivos exportados e provedores de destino continuam sendo fronteiras de risco.

Para envios selecionados, mostrar o conteúdo e os dados por destinatário e pedir autorização explícita. Projetar estados de entrega e falhas parciais, evitando reenvios duplicados e distinguindo geração de minuta, tentativa de envio, confirmação técnica e resposta. Identidade do remetente, autorização em lote, persistência local, recuperação, respostas e integração são decisões de implementação. Ver [modelo de ameaças](THREAT_MODEL.md).
