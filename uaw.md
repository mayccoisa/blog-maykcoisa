> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# UAW: a carteira numa só tela
- URL: https://blog.maykcoisa.com.br/uaw/
- Published: 2026-09-15T12:57:00.000Z
- Updated: 2026-12-24T11:48:44.000Z
- Description: Consolidei dados de 141 clientes numa plataforma usada por cinco áreas.
- Author: Maycon Rocha
- Tags: WeON, #area-produto-interno, #rotulo-141-clientes, #rotulo-30-usuarios, #rotulo-cinco-areas, #par-uaw, #traduzido

usuários, da diretoria à engenharia

30

clientes cadastrados, a base inteira

141

áreas: diretoria, CSM, projetos, suporte e engenharia

5

do primeiro commit à produção

\~7 sem.

## Contexto

Na WeON, cada cliente tem a própria instância da plataforma, com login próprio, e é lá que mora o dado dele: quanto atende, por quais canais, quantos agentes usam, o que respondeu na última pesquisa. Para qualquer pergunta sobre um cliente, alguém entrava instância por instância. Rodar a mesma pesquisa de NPS ou CSAT em vários clientes significava recriar a campanha em cada um, e o resultado ficava preso no ambiente de cada cliente, sem leitura consolidada da carteira para a diretoria. Não havia um cadastro central das instâncias com o sinal de saúde da conexão, nem como medir o quanto cada cliente usava de fato a plataforma. A pergunta que coloquei foi: e se a empresa inteira olhasse para o mesmo cliente, no mesmo lugar, com o dado vindo da própria instância?

antes: uma instância e um login por clientehoje: 30 usuários de cinco áreasInstância do cliente 1login próprio, dado preso nelaInstância do cliente 2login próprio, dado preso nela…Instância do cliente 141login próprio, dado preso nelaUAWo cliente numa tela sóDiretoriaCSMProjetosSuporteEngenhariaO dado sai de cada instância e chega a todas as áreas no mesmo lugar.

## A escolha

- Web e multiusuário, não um app local. A documentação original previa um aplicativo desktop com banco local. Troquei, junto com o gerente de engenharia e registrado em decisão de arquitetura, por uma aplicação web com banco compartilhado (Nuxt, NestJS e Supabase): o dado coletado por uma pessoa precisa servir à empresa inteira, e não ficar na máquina de quem sincronizou. O custo foi assumir servidor, deploy e, logo depois, login com permissão por papel, que estava fora do escopo da primeira versão e eu trouxe para dentro.
- Guardar o histórico em vez de ler a instância ao vivo. A primeira versão consultava a instância do cliente a cada tela aberta. Isso responde "como está agora", mas não "como estava no mês passado", e comparar dois períodos custaria duas leituras caras. Separei coleta e leitura: a coleta traz o uso para o banco do UAW, e a tela só lê o que já está lá. Medido: coletar 60 dias de duas empresas levou 4,8 s, e ler o período da base inteira depois disso, 0,9 s. O preço foi a mediana passar a ser aproximada, e a tela diz isso em vez de esconder.
- Quem declara o Nível UAW é quem fala com o cliente. O indicador de aderência é declarado por Produto, Customer Success e Comercial, que conhecem o uso de relatórios, integrações e IA de cada conta. A diretoria lê, mas não declara: ler e declarar viraram permissões separadas justamente por isso.
- Velocidade de IA sem pular a etapa que pega o erro. Escrevi a maior parte do código com agentes de IA (Claude Code), mas cada fatia nasceu de uma especificação técnica e passou por teste e revisão de código antes de subir. Agente que escreve e se aprova na mesma passada sempre aprova.

## O que entreguei

- Discovery e documentação de produto: PRD, épicos e features, com quatro personas (Produto, Customer Success, Diretoria e Comercial) que viraram os próprios papéis de acesso do sistema.
- Empresas: cadastro central das instâncias dos 141 clientes, com monitoramento da saúde da conexão e da fase de implantação de cada um.
- Pesquisa: NPS e CSAT criados uma vez e disparados em lote para vários clientes, com sincronização das respostas, visão consolidada da carteira, visão por cliente e exportação.
- Dados de uso: coleta do uso real de cada instância (atendimentos por canal, presença de agentes, grupos e bots), com histórico por dia, semana e mês. É o que popula as informações de cada cliente e gera os alertas para gerentes de contas e diretoria.
- Nível UAW: indicador de aderência do cliente à plataforma, de 0 a 100, em cinco faixas de maturidade, que dá nome ao produto.
- Comunicação com a base: banners e novidades publicados nas instâncias dos clientes a partir do UAW, apoiando a comunicação de marketing.
- Acesso por papel e por módulo, para que cada área veja e opere só o que lhe cabe.
- A construção em si: especificação técnica por fatia, desenvolvimento com agentes de IA, teste e revisão antes de cada entrega, e o deploy em produção em setembro de 2026.
- Primeiro retrato de CSAT da implantação, medido pelo UAW: em outubro, 198 notas de 56 empresas, média 3,3 de 5\. É uma linha de base, não uma vitória: a pesquisa foi ativada em 26/10, e as justificativas (ligação caindo, sistema travando, mensagem que não chega) viraram a lista de melhorias priorizadas.

## O que mudou

O UAW virou a ferramenta onde a empresa inteira trabalha o dado do cliente: são 30 usuários, da diretoria a CSM, projetos, suporte e engenharia, sobre a base completa de 141 clientes cadastrados. O ganho é de eficiência: tudo o que se sabe de um cliente, do uso real à saúde da conexão, às pesquisas e ao nível de aderência, está numa tela só, e não espalhado em uma instância por cliente. O dado de uso coletado popula as informações de cada conta e gera alertas para os gerentes de contas e para a diretoria, e o produto passou a apoiar a comunicação de marketing com a base. E o caminho do primeiro commit à produção levou cerca de sete semanas, com um PM escrevendo a maior parte do código junto com agentes de IA. O primeiro CSAT de implantação lido pelo UAW (198 notas, 56 empresas, média 3,3 de 5 em outubro) serve de linha de base: mostra onde a experiência pesa, e não um resultado a comemorar.

## Imagens

![Análise do CSAT de Implantação de outubro, com nomes de clientes ocultos: 198 notas de 56 empresas, média 3,3 de 5. Prova que o UAW já mede a experiência da base e trata o número como ponto de partida.](https://blog.maykcoisa.com.br/content/images/cases/uaw-01-csat-implantacao.webp)

Análise do CSAT de Implantação de outubro, com nomes de clientes ocultos: 198 notas de 56 empresas, média 3,3 de 5\. Prova que o UAW já mede a experiência da base e trata o número como ponto de partida.