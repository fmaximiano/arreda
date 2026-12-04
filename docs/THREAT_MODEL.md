# Modelo de ameaças

Modelo inicial para orientar o desenho e a revisão antes da implementação de fluxos com dados reais. Revisar a cada nova integração, mudança de finalidade ou descoberta relevante.

**Ativos e fronteiras.** Identificadores, minutas, respostas, protocolos, evidências, identidade dos participantes e integridade do catálogo. Mapear dispositivo e navegador, hospedagem e dependências, serviços intermediários, destinatários, autoridades e publicação coletiva. Tratar destinatários externos como potencialmente não confiáveis mesmo quando há evidência positiva de enquadramento ou de publicação do canal.

| Ameaça | Impacto | Salvaguarda e verificação |
| --- | --- | --- |
| Destinatário usa dados do pedido para enriquecer sua base ou vincular identidade | Ampliação da exposição do titular | Revisar finalidade e identificação mínima por canal, avisar sobre dados novos e mostrar a carga antes da autorização. Bloquear selfie e dúvida material. |
| Canal fraudulento, desatualizado ou do controlador errado | Entrega a terceiro ou coleta indevida | Conferir identidade, domínio, fonte primária, escopo, redirecionamentos e atendimento a pessoas sem cadastro. Suspender diante de divergência. |
| Logs, cache, diagnósticos, filas, backups ou serviços de entrega retêm dados | Cópias fora do controle da pessoa | Manter preparação local, inventariar terceiros e testar ausência de conteúdo em tráfego e registros indevidos, inclusive em erros. Validar expiração e descarte de qualquer trânsito excepcional. |
| Dependência externa ou código comprometido lê o formulário | Vazamento em escala | Reduzir dependências e scripts externos, revisar atualizações e política de conteúdo e testar destinos de rede permitidos. |
| Dispositivo compartilhado, extensão ou arquivo exportado expõe conteúdo | Acesso local indevido | Evitar persistência por padrão, explicitar exportações e retenção local opcional e testar limpeza na interface. |
| Falha parcial ou repetição de envio | Duplicidade ou falsa confirmação | Testar interrupção e novas tentativas com dados fictícios. Indicar estado por destinatário e impedir reenvio automático ambíguo. |
| Denúncia fabricada, abusiva ou com dados de terceiros | Acusação indevida, assédio ou exposição | Triagem humana, evidência independente, distinção entre alegação e fato, remoção de identificadores e revisão antes de encaminhar ou publicar. |
| Anexos, metadados ou protocolos revelam participantes | Reidentificação, exposição ou retaliação | Revisar versão de envio e publicação, metadados e cruzamentos. Explicar quem pode receber os dados, inclusive quando a autoridade os compartilhar com o agente investigado. |
| Incidente em infraestrutura ou acesso interno indevido | Vazamento e perda de integridade | Minimizar dados recebidos, restringir acessos, testar descarte e definir responsáveis por suspender o fluxo e tratar incidentes. |

## Condições de lançamento

- **Catálogo informativo:** conferir fontes, neutralidade, ausência de dados pessoais de participantes e apresentação clara dos casos bloqueados ou pendentes. O catálogo pode ser publicado independentemente dos fluxos de contato.
- **Comunicação individual:** validar fluxo e ameaças em ambiente de teste, aprovar a revisão técnica, de privacidade e jurídica aplicável, e documentar decisão por canal e finalidade, campos mínimos, explicação de risco, autorização, entrega e contingência. Sem evidência suficiente, o canal permanece indisponível.
- **Denúncias e petições assistidas:** confirmar procedimentos oficiais vigentes, requisitos, identidade, evidências, sigilo e risco de compartilhamento. Testar edição, remoção de metadados e revisão final com dados fictícios.
- **Relatos e atuação coletiva:** validar coleta mínima, triagem, critérios de encaminhamento, acesso, descarte e resposta a incidentes. Confirmar quem protocola, competência, sigilo e regras de divulgação antes de receber relatos reais. Revisar toda atualização pública quanto à reidentificação.

Cada fluxo requer registro dos riscos residuais, responsáveis e evidências de validação. Este modelo documenta condições de trabalho e não certifica canais ou controles implementados. Ver [arquitetura](ARCHITECTURE.md).
