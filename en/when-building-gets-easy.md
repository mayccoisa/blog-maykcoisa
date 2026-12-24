> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# When building gets easy, what do you bring to life?
- URL: https://blog.maykcoisa.com.br/en/when-building-gets-easy/
- Published: 2026-11-16T10:00:00.000Z
- Updated: 2026-12-24T01:52:33.000Z
- Description: How I built a Palworld fan card game without knowing game development, by organizing the work of AI agents.
- Author: Maycon Rocha
- Tags: Games, Technology, #area-en-card-game, #estado-en-in-testing, #rotulo-en-official-card-game-rules, #rotulo-en-28-opponents-in-free-duel, #rotulo-en-windows-android-and-controller, #par-palworld-card-game, #traduzido, #en

Palworld was the game I played the most this year. I would turn on my PC eager to go back to that world, explore its biomes and discover monsters, items and dungeons. I wanted that experience to continue, and that same feeling led me to the card game.

The physical cards were out of my reach here in Brazil. So I decided to build a version where I could play against the computer and learn the rules along the way. I didn't know how to make games yet, but I had been learning to organize the work of AI agents and wanted to use that experience to give it a try.

Palworld Card Game is one of the personal ideas I managed to bring to life this way. Most of my projects are tied to product and to the way I work; this one started because I wanted to play. To build it, I had to explain what I wanted, define the scope and keep track of what the agents delivered.

It is an independent fan project, not affiliated with Pocketpair or Bushiroad.

## A game you learn by playing

The idea is to build a deck and play a match against the computer, with the game itself enforcing the rules. The tutorial and the training mode help you get started. After that, you can experiment in free duel and go back to the deck builder to adjust your choices.

I built the project in Godot. It has Portuguese and English, versions for PC and Android, and controller support. The initial scope was smaller: run on Windows, offer matches against a bot and use the available cards, with automatic rules and Portuguese text, and no in-game economy to manage.

That scope was written down in the GDD, the document that describes the game. It was a reference to go back to when new ideas or problems came up, instead of deciding everything again with each request.

![Palworld scope document open in Game Hub, with the vision for the game and the goal of the experience.](https://blog.maykcoisa.com.br/content/images/projetos/palworld-card-game/game-hub-escopo.jpg)

The scope describes the game I want to build before getting into implementation details.

## How I handed the idea to the agents

I started from something I already knew how to do: setting up a harness. That is the name for the structure around the AI agents, such as the instructions, the tasks they receive, the limits on what they can change and the way their work is checked.

In this project, that structure starts in the game's folder, with the written scope and an implementation plan. The plan splits the work into stages and sets criteria for checking each delivery. The tasks hold the requests, the implementation notes and the checks that were run.

![Palworld project open in Game Hub, with tasks organized by stage and progress.](https://blog.maykcoisa.com.br/content/images/projetos/palworld-card-game/game-hub-tarefas.jpg)

The Palworld board in Game Hub shows how the work is going and which tasks are waiting for me to test.

That way I can follow what the agent changed and what still needs review. Part of my role is watching the game run and pointing out what needs to change, including problems that only show up during a match.

## One card draw that seemed to happen several times

During a match, I noticed that the draw animation seemed to pull cards several times. I logged the problem in task PAL-0016\. The diagnosis found a specific cause: the draw events were animating the last cards of the hand's final state.

![Task PAL-0016 open in Game Hub, with the animation diagnosis and the four plan steps checked off.](https://blog.maykcoisa.com.br/content/images/projetos/palworld-card-game/game-hub-tarefa-plano.jpg)

What I noticed during the match became a task with a diagnosis and recorded steps.

The fix put the animations in a queue, one batch per draw. The verification report recorded eight card animations for eight cards drawn in a match. The task is still in review, so that is the result recorded by the check, not yet approved by me.

![Report for task PAL-0016 in Game Hub with testing instructions and the check of eight cards drawn for eight animations.](https://blog.maykcoisa.com.br/content/images/projetos/palworld-card-game/game-hub-tarefa-verificacao.jpg)

The report explains how to test the fix and what was checked before my review.

## Keeping the urge to create going

I am learning to make games while building a way to stay in that universe. AI made this attempt possible for me, and the work of explaining the idea, organizing the stages and checking the result took shape along with the game.

If you want to play too, the builds are on the [project's download page](https://github.com/mayccoisa/palworld-card-game-releases/releases/latest?ref=localhost).

When building gets easy, what do you bring to life? If an old wish of yours has already become a project with the help of AI, I would love to see what you made.

## What I learned building it

- Implementing the official rules made me understand each mechanic from the inside: deck size, copies per card, Souls, turn phases and how effects interact. Every rule got its own test script.
- Testing was the most revealing part: playing, getting stuck, going back and realizing the rule was right in the code but invisible on screen.
- The tutorial is a scripted match that introduces one mechanic at a time, from the objective to the win.
- Feedback also comes from animation: summons scale with card rarity, and attacks, damage and destruction each have their own visual response.

The game is in testing, installable on Windows and Android. Beyond the game itself, the takeaway is a product one: a correct rule is not enough, the user needs to see what happened and what they can do next. It is the same question I ask of any interface.

![Free Duel: 28 opponents across official decks, tournament winners and community lists, with saved scores.](https://blog.maykcoisa.com.br/content/images/cases/palworld-duelo-livre.webp)

Free Duel: 28 opponents across official decks, tournament winners and community lists, with saved scores.

![Combat table with the official rules: Souls, turn phases and decisions in the center.](https://blog.maykcoisa.com.br/content/images/cases/palworld-batalha.webp)

Combat table with the official rules: Souls, turn phases and decisions in the center.

![Rare summon: high-rarity cards get a full-screen scene with their artwork.](https://blog.maykcoisa.com.br/content/images/cases/palworld-invocacao-rara.webp)

Rare summon: high-rarity cards get a full-screen scene with their artwork.

![Catalog with search and filters by color, type and cost, with full effects in Portuguese or English.](https://blog.maykcoisa.com.br/content/images/cases/palworld-catalogo.webp)

Catalog with search and filters by color, type and cost, with full effects in Portuguese or English.