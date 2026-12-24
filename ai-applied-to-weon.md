> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# XRM: da conversa à decisão
- URL: https://blog.maykcoisa.com.br/ai-applied-to-weon/
- Published: 2026-06-12T12:58:00.000Z
- Updated: 2026-12-24T11:48:44.000Z
- Description: Transformei conversas em inteligência para o CRM, com IA e aprovação humana.
- Author: Maycon Rocha
- Tags: WeON, #area-ia-aplicada, #rotulo-churnbuster, #rotulo-monitoria, #par-ai-applied-to-weon, #traduzido

## Contexto

Todo CRM depende de alguém registrar depois o que aconteceu na conversa, e essa é justamente a tarefa que a operação mais pula. O resultado é um retrato do passado, incompleto e atrasado, enquanto tudo o que importa sobre o cliente já foi dito, com todas as letras, no WhatsApp, na ligação e no e-mail. A frente de IA nasceu dentro da Orgânia, uma subempresa que deveria operar apartada, com produto, login e contrato próprios. Defendi, junto à liderança e ao time, a virada: o valor não estava em vender IA solta, e sim em tratar a conversa que o cliente já gera todo dia como a matéria-prima do relacionamento. Daí veio o XRM, e a analogia que usamos para explicá-lo. A conversa é um diamante bruto: ninguém vende pedra bruta, o valor aparece na lapidação, e o XRM é esse processo.

a lapidação da conversaConversaa pedra brutaWhatsApp e vozo que o cliente disseChat e Instagramdo jeito que disseE-mailno mesmo históricoLapidara IA lêQualificAIclassificaMonitorIAmede o atendimentoChurnBusterprevê o riscoEngastarvira registroCRM vivocontato e empresaPipelineo assunto do negócioAprovaçãonada entra sem alguémBrilhovira açãoNôapróxima ação prontaHealth Scorequem está em riscoCarteiraquem precisa de contatoNinguém vende pedra bruta: o valor aparece na lapidação.

## A escolha

- Inverti o posicionamento original da Orgânia, de empresa apartada para camada nativa do WeON. Vender IA solta duplicaria onboarding, login e base de contato; integrar nativamente transforma o atendimento que já roda em matéria-prima de inteligência, sem custo de coleta novo. O trade-off real foi de roadmap: ganhei dependência crítica do core do produto e perdi a flexibilidade de levar a Orgânia para outros verticais sem alinhar com a plataforma.
- Recusei a tentação de vender uma única análise de atendimento genérica. Cada setor (suporte, comercial, sucesso) tem critério próprio de qualidade: cordialidade não pesa igual em vendas e em suporte, follow-up não pesa igual em onboarding e em renovação. A MonitorIA avalia por tópicos configurados por setor pelo gestor, e não por um prompt mestre. É mais lento de implantar e exige um setup por cliente, mas evita o caminho em que análise genérica vira ruído e o gestor para de abrir o produto na segunda semana.
- Separei explicitamente quem está sendo analisado em cada camada. A MonitorIA olha para o agente da empresa que atendeu; o ChurnBuster olha para o contato do outro lado. Avaliei juntar tudo num score único e descartei: misturar os dois lados esconde de quem é o problema. Um atendimento ruim porque o agente errou pede coaching; um atendimento ruim porque o cliente já está com um pé fora pede ação comercial. São rotas de decisão diferentes, com donos diferentes.
- Nenhuma escrita no CRM sai sem aprovação humana. A IA lê o histórico, propõe o que preencher e quem atende aprova item a item; o Nôa segue a mesma regra, com a mensagem, a proposta e a tarefa prontas, mas só enviadas por uma pessoa. É mais fricção do que o preenchimento silencioso, mas o preenchimento sem aprovação destrói a confiança no dado no primeiro erro visível, e o CRM deixa de ser fonte de verdade. Confiança é mais cara de reconstruir do que fricção é de tolerar.
- Fiz o Pipeline nascer separado do módulo de Tarefas. Os dois pareciam a mesma coisa (quadro, colunas, cards), mas tarefa é algo a fazer com prazo, e o card do Pipeline é um assunto de negócio que atravessa semanas e várias conversas. Juntar teria sido mais rápido de entregar e faria o produto chamar duas coisas diferentes pelo mesmo nome. A ponte ficou de mão única: o card gera tarefa, a tarefa nunca vira card.

## O que entreguei

- O conceito de XRM: o CRM deixa de ser formulário preenchido depois e passa a ser alimentado pela própria conversa, com cada camada de IA responsável por lapidar uma parte dela, do sinal à ação.
- QualificAI: lê, transcreve e classifica cada atendimento, e grava a qualificação da IA separada da humana, para as duas nunca disputarem o mesmo campo.
- MonitorIA: dá nota ao agente com base em tópicos configurados por setor pelo gestor (cordialidade, aderência ao script, qualidade da explicação, próximos passos) e devolve um feedback que diz o que ele acertou, o que precisa melhorar e em qual trecho da conversa o problema apareceu.
- ChurnBuster: procura indícios de cancelamento no lado do contato, mesmo quando o cliente não diz que quer sair. Lê padrões de linguagem, mudança de tom ao longo do tempo, queda de engajamento e menções indiretas a concorrente, e marca a conta antes do pedido formal de cancelamento.
- CRM vivo: recebe um intervalo de tempo, lê todos os atendimentos do contato ou da empresa nesse intervalo e extrai o contexto que ninguém anotou (tarefas em aberto, sinais de insatisfação, decisões pendentes, próximos passos prometidos). Propõe, pede aprovação e só então preenche o CRM.
- Nôa: o agente que já leu a conversa antes de quem atende. Responde sobre produto, política e cliente dentro da tela de atendimento e chega com a próxima ação pronta (mensagem, proposta ou tarefa), que só sai com a aprovação de uma pessoa.
- Pipeline: conduzi o PRD da peça que faltava ao XRM, o lugar onde o assunto que atravessa várias conversas (uma negociação, um chamado, uma ordem de serviço) vive do começo ao fim. Cada card reúne contatos, empresa, atendimentos, arquivos e os dados que aquele processo exige, em etapas configuradas por área e com acesso controlado por Pipe.

## O que mudou

O insight de atendimento, que dependia de alguém sentar e ouvir conversa por conversa, passou a chegar no instante em que o atendimento termina, com qualificação, nota, feedback e indício de churn no mesmo lugar. A janela entre o problema acontecer e o gestor enxergar encolheu de dias para minutos, e a decisão (orientar o agente, acionar o cliente, mexer no playbook) deixou de competir com a lentidão da análise. O CRM deixou de ser um formulário preenchido depois e virou uma base alimentada pela própria conversa, com aprovação humana, o que tirou da operação justamente a tarefa que mais produz dado faltante. E a aposta se inverteu comercialmente: a Orgânia, que nasceria como empresa apartada, virou a camada de IA nativa do WeON, e o XRM passou a ser a categoria com que a WeON se apresenta ao mercado.

## Imagens

![ChurnBuster e MonitorIA dentro da própria tela do atendimento: sinais de churn categorizados, score de sentimento e a transcrição que sustenta cada conclusão.](https://blog.maykcoisa.com.br/content/images/cases/weon-ia-analise.webp)

ChurnBuster e MonitorIA dentro da própria tela do atendimento: sinais de churn categorizados, score de sentimento e a transcrição que sustenta cada conclusão.