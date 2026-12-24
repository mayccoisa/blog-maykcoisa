> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# Playnite Hub
- URL: https://blog.maykcoisa.com.br/playnite-hub/
- Published: 2026-08-22T12:50:00.000Z
- Updated: 2026-12-24T01:52:33.000Z
- Description: Biblioteca, horas jogadas e saves dos meus aparelhos reunidos numa conta.
- Author: Maycon Rocha
- Tags: Produtos, #area-biblioteca-de-jogos, #rotulo-1-462-jogos-2-aparelhos, #rotulo-sessao-somada-por-aparelho, #rotulo-pt-en-es, #par-playnite-hub, #traduzido

[Ver o produto no ar](https://playnite-hub.web.app/?ref=localhost)

## O problema

Jogo em duas máquinas, um PC e um portátil, e uso o Playnite para reunir as bibliotecas das várias lojas numa interface só. O problema é que o Playnite é um programa de desktop: cada instalação guarda o próprio histórico, no próprio disco. Na prática isso significa que o mesmo jogo tem duas contagens de hora que nunca se somam, que o fim do ano produz dois relatórios parciais e nenhum verdadeiro, que o save fica preso na máquina em que foi feito, e que consultar a biblioteca no celular, na fila do mercado, simplesmente não existe como possibilidade. Eu já tinha atacado pedaços disso com extensões dentro do próprio Playnite, inclusive uma retrospectiva anual que publiquei para a comunidade, e foi aí que o teto ficou claro: extensão enxerga a máquina onde roda, e o problema era justamente o que acontece entre máquinas.

a dor que eu sentia como usuárioo que eu construíHora contada por máquinaportátil e PC nunca somavamSessão somada na contacada aparelho manda a própria parteAno em dois relatórioscada instalação lê só o próprio discoRetrospectiva do ano inteiroa leitura sai do disco e vai para a contaSave preso no aparelhotrocar de máquina era recomeçarCofre de saveso backup de uma máquina alcança a outraA extensão continua no Playnite, mas quem lê e soma é o hub, que abre também no celular.

## A solução

O Playnite Hub tira a biblioteca do disco e coloca numa conta. Cada aparelho tem a própria chave, gerada no site e colada na extensão, e manda para o hub a biblioteca e as sessões que o Playnite já registrava ali; o servidor guarda a parte de cada aparelho separada e soma. O que aparece no site é uma biblioteca única, com perfil por jogo, histórico sessão a sessão dividido por aparelho, retrospectiva do ano, tier list exportável, lista de desejos com preço e data de lançamento acompanhados sozinhos, e um cofre onde os saves de uma máquina ficam ao alcance da outra. Abre no computador, no tablet e no celular, em português, inglês e espanhol.

## A entrega

- Escolhi a referência pelas lacunas dela, não pelo que ela fazia bem. O Your Gamer Profile monta um perfil de gamer bonito, e as três coisas que ele não faz viraram o meu produto: ele não mostra sessão, ele repete o mesmo jogo uma vez por loja em vez de tratar como jogo único, e ele não devolve nada para o programa de origem. Copiar o que a referência acerta é fácil, mas o espaço do produto estava no que ela deixa de fora.
- Construí o visual inteiro antes de existir servidor, banco ou login. O app lia um arquivo gerado do que o Playnite deixa legível em disco, e só depois de as telas estarem decididas eu escrevi schema, autenticação e sincronismo. Eu não sabia até onde ia levar o projeto, e desenhar banco para uma tela que ainda pode mudar é o tipo de trabalho que se joga fora inteiro.
- Campo que a fonte não sabe informar aparece vazio, com aviso, e nunca preenchido por estimativa. Gênero, status de conclusão e plataforma ficavam de fora enquanto a extensão não os enviava. Preencher no chute deixaria a tela bonita e a biblioteca mentirosa, e ninguém confere mil e quatrocentos jogos para descobrir onde está o erro.
- Tratei cada aparelho como autoridade sobre a própria parte, com o servidor apenas somando. Isso resolve três coisas de uma vez: reenviar o mesmo lote não dobra hora nenhuma, dá para revogar a chave do portátil sem derrubar o PC, e o gráfico consegue mostrar quanto de cada jogo foi em cada máquina, que é a informação que eu queria desde o começo.
- Transferi as capas de responsabilidade da pessoa para o sistema depois de medir o tamanho real do buraco: de mil quatrocentos e sessenta e dois jogos, mil cento e vinte e cinco estavam sem capa, quase todos de emulação, que nenhuma loja conhece. Existia um botão em Configurações para buscar arte, e um botão que a pessoa precisa descobrir e apertar é a nossa falha entregue de presente para ela. A busca virou rotina noturna do servidor, com credencial do produto.
- Defini a fronteira do que é pago pela regra mais simples que consegui defender: guardar save custa, reaver o que já é seu não. Listar, baixar e restaurar continuam abertos mesmo com o plano vencido. Uma assinatura que sequestra o backup da pessoa quando ela para de pagar resolve a conversão de curto prazo e destrói a única coisa que faz alguém confiar anos de save a um serviço de terceiro.
- Coloquei celular e tablet como requisito, não como polimento, porque descobri usando que abaixo de mil e vinte e quatro pixels o aplicativo simplesmente não tinha navegação: quem abrisse no celular chegava numa tela sem saída. Virou barra de cima, gaveta e barra de baixo, com alvo de toque mínimo garantido por regra de estilo em vez de disciplina tela a tela.
- Descontinuei a minha própria extensão de retrospectiva quando o hub passou a fazer o mesmo melhor. Ela continua instalada e funcionando para quem já a tem, com aviso claro no repositório de para onde ir e por quê. Manter dois lugares fazendo a mesma leitura, um deles condenado a enxergar só metade das horas, seria confortável para mim e confuso para quem usa.

## Resultados

O hub está no ar com a biblioteca dos dois aparelhos entrando sozinha pela extensão, e a pergunta que originou o projeto passou a ter resposta: quanto eu joguei disso, somando tudo. O ganho de produto que levo para o trabalho é sobre fronteira e sobre corte. Fronteira, porque decidir o que é pago numa regra que eu consigo explicar em uma frase valeu mais do que qualquer tabela de planos. E corte, porque descontinuar uma extensão que eu mesmo escrevi e publiquei foi mais difícil do que construir a próxima funcionalidade, e é exatamente o tipo de decisão que se paga caro para adiar. O limite continua honesto: a cobrança ainda não está ligada, a base de usuários hoje sou eu e quem eu convido, e a devolução das coleções para dentro do Playnite segue como direção, não como coisa pronta.