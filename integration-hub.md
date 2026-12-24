> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# Integrações sem fila de engenharia
- URL: https://blog.maykcoisa.com.br/integration-hub/
- Published: 2026-06-12T12:55:00.000Z
- Updated: 2026-12-24T11:48:44.000Z
- Description: Abrimos automações e webhooks para conectar sistemas sem uma sprint por cliente.
- Author: Maycon Rocha
- Tags: WeON, #area-plataforma, #rotulo-rd-station, #rotulo-pipedrive, #rotulo-webhooks, #par-integration-hub, #traduzido

## Contexto

Cada nova integração com um CRM de mercado (RD Station, Pipedrive e similares) exigia uma sprint de engenharia dedicada. Isso criava três problemas ao mesmo tempo: uma fila de integrações que só crescia, clientes esperando semanas para conectar o WeON ao stack que já usavam, e contas que desistiam antes de chegar a vez delas. Pior, cada conector customizado virava dívida permanente de manutenção, então o custo não terminava no release. Na prática, a engenharia era o gargalo de entrada de todo cliente novo. A pergunta que coloquei não foi qual integração construir em seguida, e sim como o produto deixa de ser o gargalo.

## O que entreguei

- Módulo de Automações: o usuário configura gatilho e ação sem escrever código, eliminando o input manual de dados entre sistemas
- Webhooks de Entrada: endpoints públicos que permitem a qualquer sistema externo acionar ações dentro do WeON, sem conector dedicado
- UX e documentação desenhadas para o cliente concluir a configuração sozinho, sem abrir chamado no suporte

## O que mudou

Integrações saíram da lista de motivos de churn que o time de CS trazia das conversas de renovação. Parceiros que antes esperavam a fila da engenharia passaram a ativar sozinhos, em alguns casos no mesmo dia em que pediram. O efeito colateral foi de retenção: cliente que amarra o próprio fluxo de trabalho no produto não troca de fornecedor sem custo. Do lado de dentro, a engenharia parou de ser convocada a cada cliente novo e voltou a tocar roadmap.