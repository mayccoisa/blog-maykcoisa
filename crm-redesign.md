> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# De omnichannel a CRM
- URL: https://blog.maykcoisa.com.br/crm-redesign/
- Published: 2026-06-12T12:53:00.000Z
- Updated: 2026-12-24T01:52:33.000Z
- Description: Reposicionamos o produto pela arquitetura de informação e pelo histórico unificado.
- Author: Maycon Rocha
- Tags: WeON, #area-experiencia, #rotulo-arquitetura-de-informacao, #rotulo-historico-unificado, #par-crm-redesign, #traduzido

## Contexto

A plataforma carregava o estigma de ser "só atendimento omnichannel" no olhar do mercado. Comercial precisava entrar em RFP de CRM e era barrada na primeira pergunta. O reflexo natural (começar a construir features de CRM) era caro, lento e provavelmente o tipo errado de resposta. A pergunta de produto que coloquei foi: o problema é falta de funcionalidade, ou falta de leitura da funcionalidade que já existe?

## A escolha

- Avaliamos reescrever módulos como CRM nativo, partindo de pipeline de vendas, mas descartamos: 12+ meses de dev, e o cliente queria entrar em RFP no mesmo trimestre.
- Considerei só rebrand de UI sem mexer em arquitetura, mas descartei: marketing detectaria, e a percepção de upgrade duraria um release.
- Escolhi tratar como problema de Arquitetura de Informação, não de feature: reorganizar o que já existia (conversas, contatos, tags) na linguagem de CRM, e adicionar pipeline kanban como camada nova, não como módulo paralelo.

## O que entreguei

- Pipeline de vendas visual (kanban) construído sobre a base de dados existente, sem reescrever modelo
- Histórico de cliente unificado por contato, antes fragmentado por canal de origem
- Arquitetura de informação reformulada: vocabulário, navegação e hierarquia de tela alinhadas ao mental model de quem vende, não de quem só atende
- Design System aprofundado para sustentar a nova hierarquia visual sem fragmentar o produto

## O que mudou

O produto passou a ser aceito em conversas comerciais de CRM que antes travavam na primeira pergunta. Do lado de quem já usava, a migração não gerou rejeição, porque o fluxo diário de atendimento continuou de pé e ganhou camadas em vez de ser substituído. O ganho maior não foi de funcionalidade, foi de categoria: o WeON passou a ser avaliado ao lado de plataformas de CRM, e não mais de ferramentas de atendimento.

## Imagens

![Perfil de contato com histórico unificado: WhatsApp, voz, chat e análise de IA na mesma linha do tempo, antes fragmentados por canal de origem.](https://blog.maykcoisa.com.br/content/images/cases/weon-contato.webp)

Perfil de contato com histórico unificado: WhatsApp, voz, chat e análise de IA na mesma linha do tempo, antes fragmentados por canal de origem.