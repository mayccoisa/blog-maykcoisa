> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# Register Life
- URL: https://blog.maykcoisa.com.br/register-life/
- Published: 2026-05-21T12:51:00.000Z
- Updated: 2026-12-24T11:48:44.000Z
- Description: Tarefas, hábitos e métricas num só fluxo, com menos esforço para registrar e manter a constância.
- Author: Maycon Rocha
- Tags: Produtos, #area-rotina-e-habitos, #rotulo-kanban-rotinas, #rotulo-streaks-entre-modulos, #rotulo-offline-primeiro, #par-register-life, #traduzido

## O problema

Eu tentava sustentar três coisas ao mesmo tempo: uma rotina de estudos, hábitos de saúde e a lista de tarefas do dia. Cada uma vivia num app diferente, e o custo não era a assinatura, era o atrito de abrir três lugares para responder uma pergunta simples, o que eu preciso fazer agora e como está minha constância. O padrão se repetia: a disciplina durava algumas semanas, um dos apps parava de ser aberto e, quando eu percebia, tinha perdido justamente o histórico que dava sentido ao esforço. O problema não era falta de ferramenta, era histórico partido em três.

## A solução

O Register Life junta tarefa, rotina e métrica no mesmo fluxo. As tarefas rodam num Kanban que a pessoa configura, as rotinas recorrentes se regeneram sozinhas em vez de depender de recriação manual, e as métricas se atualizam a partir do que foi concluído, não do que foi planejado. A camada de constância atravessa os módulos: manter a sequência vale tanto para estudo quanto para exercício, porque o que eu queria medir era regularidade, não volume. O app funciona offline e sincroniza quando a rede volta, condição para ser usado no instante em que a tarefa acontece, que raramente é o instante em que se está sentado na frente do computador.

## A entrega

- Comecei pelo que eu abandonava, não pelo que eu queria ter. Mapeei em que semana cada tentativa anterior de organização morria e o que acontecia ali. A resposta recorrente era o custo de registrar, não a falta de recurso, e isso virou a regra do produto: registrar precisa custar menos do que a própria tarefa.
- Escolhi a sequência (streak) como métrica principal, em vez de produtividade acumulada. Total de horas premia quem já vai bem; sequência premia quem voltou hoje depois de falhar ontem, que é exatamente o comportamento que eu precisava sustentar.
- Deixei o Kanban configurável em vez de fixo, porque estudo, casa e trabalho não têm o mesmo ciclo de vida, e impor um fluxo único obrigaria a pessoa a adaptar a rotina ao app em vez do contrário.
- Tratei offline como requisito, não como melhoria futura. Se o registro depende de conexão, ele é adiado, e registro adiado é registro perdido.
- Construí sobre Supabase com regra de acesso por linha desde o início, porque é dado de rotina pessoal e de saúde. Tratar isso como conteúdo comum seria irresponsável mesmo num projeto de uso próprio.
- Quando a ideia de um assistente de RH amadureceu, ela não virou produto próprio: entrou como módulo Carreira do Register Life, com 1:1, PDI e um estúdio de LinkedIn. A IA conversa pelo MCP em vez de rodar no app, então não existe chave de modelo no navegador, e uma única base de provas de carreira alimenta post, currículo e entrevista, para o número de um nunca contradizer o do outro.

## Resultados

É o sistema que eu uso de fato, e num projeto pessoal essa é a validação que importa: sobreviveu à fase em que a novidade passa. O ganho de produto foi entender na prática a diferença entre uma métrica que informa e uma que muda comportamento, e esse aprendizado foi direto para o trabalho. Como produto para terceiros, o que existe hoje é um MVP com fluxo completo e sem base de usuários além de mim, então trato como laboratório, não como negócio validado.