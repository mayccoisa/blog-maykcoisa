> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# Product Hub
- URL: https://blog.maykcoisa.com.br/pm-hub/
- Published: 2026-06-12T12:52:00.000Z
- Updated: 2026-12-24T11:48:44.000Z
- Description: Agentes de IA organizam pesquisa, decisões e entregas para sustentar minha operação de PM solo.
- Author: Maycon Rocha
- Tags: Produtos, #area-ia-e-produto, #rotulo-26-produtos, #rotulo-23-iniciativas, #rotulo-409-tarefas, #par-pm-hub, #traduzido

produtos mapeados no hub

26

iniciativas no Product Hub

23

tarefas registradas

409

tarefas concluídas

115

etapas do estúdio de protótipos

52/77

## O problema

Sou o único PM da WeON, com produto em produção e clientes pagantes, e ao mesmo tempo toco produtos próprios. O trabalho de produto ficava espalhado: PRD num editor, tarefas noutro, protótipo no Figma, métrica no GA4, decisão na memória. Com agentes de IA escrevendo boa parte do trabalho, o problema piorou: cada agente começava do zero, sem saber qual era a iniciativa, o que já tinha sido decidido nem onde guardar o que produziu. A pergunta deixou de ser como escrever mais rápido e passou a ser onde o trabalho de produto mora, para que pessoas e agentes leiam e escrevam no mesmo lugar.

frentes rodando em paraleloo que cede quando falta tempoDiscovery abertoRefinamento com engenhariaEscrita de PRDAlinhamento com CSPesquisa de usuárioAcompanhamento de delivery1 PMsoloFeature sem PRDvai pra engenharia mesmo assimAceite sem critériorefinamento fecha no "a gente sabe"Pesquisa pulada"o cliente já disse"O custo aparece semanas depois, longe do ponto em que o atalho foi tomado.

## A solução

Hoje o Product Hub é esse lugar. Cada produto tem iniciativas com status, prioridade, metas e progresso por etapas; uma árvore de documentos com PRDs, specs, pesquisas e relatórios; um quadro de tarefas onde cada card tem código, responsável e papel de agente; e um estúdio de protótipos com camadas, frames desktop e mobile e modo protótipo, que substitui o Figma na prototipação e no repasse para o dev. Por cima disso roda um MCP: os agentes (Claude Code, Codex) criam produtos, documentos, tarefas e telas direto no hub, e o changelog registra cada versão publicada.

## A entrega

- Tratei a iniciativa como a unidade de trabalho. Tudo se pendura nela: o porquê (objetivo, metas de negócio, impacto no usuário), os documentos vinculados, as tarefas e as telas. Sem isso, um agente que entra numa tarefa não sabe para que ela existe.
- Montei a árvore de documentos por produto, com tipo e status (rascunho, em revisão), para PRD, spec técnica, benchmark e relatório viverem ao lado da iniciativa que os gerou, e não numa pasta solta.
- Modelei o quadro de tarefas com papéis de agente e colunas que mostram onde o trabalho espera por mim (aguardando decisão, aguardando teste). O gargalo de um PM solo trabalhando com agentes é a revisão humana, e o quadro deixa isso visível.
- Construí o estúdio de protótipos para sair do Figma: canvas com páginas, camadas, frames desktop e mobile e modo protótipo, montado a partir dos componentes do design system. A iniciativa do estúdio está documentada no próprio hub e já tem 52 de 77 etapas concluídas.
- Abri o hub para os agentes via MCP. Em vez de colar contexto em cada conversa, o agente lê a iniciativa, cria o documento, abre a tarefa e desenha a tela pelo MCP, e o que ele produz fica rastreável no mesmo lugar onde eu reviso.
- Mantive um changelog público do próprio produto: cada versão diz o que foi adicionado, melhorado, corrigido ou removido, o que me obriga a fechar o ciclo de cada entrega em vez de só acumular código.

## Resultados

O hub virou a forma como opero: 26 produtos mapeados, 23 iniciativas no Product Hub, 409 tarefas registradas e 115 já concluídas, todas criadas por mim ou pelos agentes no mesmo lugar. O estúdio de protótipos, a iniciativa mais longa, está em 52 de 77 etapas, e o ganho principal não é velocidade, é rastreabilidade: dá para abrir uma iniciativa e ver por que ela existe, o que foi decidido, quais tarefas saíram dela e como a tela ficou. O limite é honesto: é uma ferramenta que construo para mim e para a WeON, sem base de usuários externa.

## Imagens

![Iniciativas do Product Hub: cada frente com tipo, prioridade e status, as que usam IA marcadas. Prova que o roadmap vive como dado, não como slide.](https://blog.maykcoisa.com.br/content/images/cases/pm-hub-01-iniciativas-lista.webp)

Iniciativas do Product Hub: cada frente com tipo, prioridade e status, as que usam IA marcadas. Prova que o roadmap vive como dado, não como slide.

![A iniciativa do estúdio de protótipos: descrição, por que existe e a meta de negócio (sair do Figma em 90 dias após o handoff). Prova que cada entrega nasce com um porquê declarado.](https://blog.maykcoisa.com.br/content/images/cases/pm-hub-02-iniciativa-estudio.webp)

A iniciativa do estúdio de protótipos: descrição, por que existe e a meta de negócio (sair do Figma em 90 dias após o handoff). Prova que cada entrega nasce com um porquê declarado.

![Quadro de tarefas com código, prioridade e responsável, incluindo as colunas que esperam por mim. Prova onde o trabalho com agentes realmente trava: na revisão humana.](https://blog.maykcoisa.com.br/content/images/cases/pm-hub-04-quadro-tarefas-agentes.webp)

Quadro de tarefas com código, prioridade e responsável, incluindo as colunas que esperam por mim. Prova onde o trabalho com agentes realmente trava: na revisão humana.

![Estúdio de protótipos com a landing do Register Life em desktop e mobile, camadas e modo protótipo. Prova que a prototipação já roda dentro do hub, sem Figma.](https://blog.maykcoisa.com.br/content/images/cases/pm-hub-05-estudio-prototipo-register-life.webp)

Estúdio de protótipos com a landing do Register Life em desktop e mobile, camadas e modo protótipo. Prova que a prototipação já roda dentro do hub, sem Figma.

![Documentos do produto: PRDs, specs técnicas e benchmarks com status. Prova que a decisão fica escrita ao lado da entrega.](https://blog.maykcoisa.com.br/content/images/cases/pm-hub-06-arvore-docs-prd.webp)

Documentos do produto: PRDs, specs técnicas e benchmarks com status. Prova que a decisão fica escrita ao lado da entrega.

![Changelog do hub: 206 versões e 1.117 mudanças registradas, cada uma dizendo o que entrou e por quê. Prova cadência de entrega contínua.](https://blog.maykcoisa.com.br/content/images/cases/pm-hub-08-novidades.webp)

Changelog do hub: 206 versões e 1.117 mudanças registradas, cada uma dizendo o que entrou e por quê. Prova cadência de entrega contínua.

![Perfil de uma funcionalidade: o PRD que a definiu, os chamados que ela gerou e as métricas de uso na mesma tela. É onde decisão, entrega e evidência se encontram.](https://blog.maykcoisa.com.br/content/images/cases/ph-funcionalidade.webp)

Perfil de uma funcionalidade: o PRD que a definiu, os chamados que ela gerou e as métricas de uso na mesma tela. É onde decisão, entrega e evidência se encontram.