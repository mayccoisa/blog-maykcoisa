> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# How Content Studio organizes the articles on Maykcoisa
- URL: https://blog.maykcoisa.com.br/en/how-content-studio-works/
- Published: 2026-11-16T09:00:00.000Z
- Updated: 2026-12-24T01:52:33.000Z
- Description: The editorial studio I built to turn an idea into an article, a post, a carousel and a script, with review and version history.
- Author: Maycon Rocha
- Tags: Technology, #par-content-studio, #traduzido, #en

I have always wanted to have a blog. Now that I am finally making it happen, I want to find a way to keep it going alongside my full-time job, with time to prepare topics and to come back to the texts when I can give them proper attention.

Maykcoisa is where I want to show the projects I am building and a bit of how I work with product, along with the personal experiences that come up along the way. To feed this space, I need to organize ideas and know which texts are ready, which need adjustments and which I still want to develop.

I started building Content Studio in October 2026 to take care of that work. It runs on my computer and brings together content preparation, text versions and review decisions. It is one of the products I am creating with the help of AI to keep other ideas moving, in this case, the blog itself.

## Coming back to a text without losing context

When I open the Studio, I see the status of each piece and can pick up where I left off. One idea can become an article for the blog and a post for LinkedIn, each with its own role: the article has room to develop an experience; the post can introduce the subject and invite people to read.

The same structure also works for carousels and video scripts. I choose the formats in the idea, and each one becomes a piece that can be written and reviewed separately. That lets me follow the content without relying on the last reply in a conversation to remember what is left to do.

![Content list with one idea and two pieces in review, each with its channel and format.](https://blog.maykcoisa.com.br/content/images/projetos/content-studio/conteudos.jpg)

The list separates what is still an idea from what is in review. The screens in this article use sample content.

In review, I read the text on the left and find the decisions on the right. I can edit, approve, reject or send it back with a note explaining what needs to change. Each save creates a new version, while the previous one stays in the history.

![Detail of an article in review, with the buttons to approve, send back with a note and reject the piece.](https://blog.maykcoisa.com.br/content/images/projetos/content-studio/artigo.jpg)

The history and the supporting information stay next to the text. I can leave it waiting and come back to review it later; approving in the Studio is still a separate step from publishing on the blog.

## How the agent takes part in the writing

The agent that helps me write is called Otavio and works outside the application. It reads the request, considers my voice, the references and the chosen template, when there is one, and saves a version for review through the Studio's command line.

Each channel has a profile with its own purpose and formats. LinkedIn presents my work in a more formal tone, while Maykcoisa gathers my creator content, including the blog. The Voice section keeps who I am, who I write for, and the guidance on tone and what to avoid.

![Profiles screen with the Maykcoisa and LinkedIn cards, each with its own formats and colors.](https://blog.maykcoisa.com.br/content/images/projetos/content-studio/perfis.jpg)

The profiles help the agent prepare each piece for the channel where it will be used, without treating an article as if it were a video script.

To write articles, Otavio uses the \`escrever-blog\` skill. When I arrive with a topic that is still underdeveloped, it guides a conversation to make use of what I have already said and dig into the vague parts. Before writing, the agent presents its interpretation and a proposed structure for me to confirm. If I have already provided the material or asked for a specific revision, it continues from that context.

After the draft comes \`humanizer\`. I adapted [Humanizer, by blader](https://github.com/blader/humanizer?ref=localhost), for the project, with guidance on Portuguese and on the rhythm of my texts. I want more continuity between ideas and fewer choppy sentences, while preserving the facts and what I am trying to say.

Otavio's instruction file and these skills live with the project, in the \`.claude/agents/\` and \`.claude/skills/\` folders. When I spot a recurring problem in the writing, I can adjust the corresponding guidance and track the change in Git. The resulting text comes back to me to read before I decide what to do with it.

## Building the tool and adjusting how I use it

The application uses Next.js and stores its data locally in SQLite. The business rules live in a service layer used by the interface, the CLI and the local MCP server, which gives compatible clients editorial access. The application organizes the context, validates the content it receives and keeps the versions; the call to the AI model happens in the agent that works outside it.

This split lets me adjust the writing guidance without having to change the interface. It also makes clear where I make the decisions: when I send an article back saying it became too technical, for example, Otavio prepares another version and I can compare the result with what I asked for.

The interface went through review too. I asked for three prototypes with the same content, called Reading, Review and Context, and chose Context, with the text on the left and the decisions on the right. Then came a navigable prototype with 15 screens and a design system with the components used in the product.

![Design system catalog with colors, channels, editorial fields and piece states.](https://blog.maykcoisa.com.br/content/images/projetos/content-studio/design-system.jpg)

The catalog shows the same components as the screens, which helps keep the interface choices consistent as the application changes.

## A blog I can actually keep going

I want to use Content Studio day to day to notice what is missing and what turned out more complicated than it needed to be. That includes both the tool and the writing instructions. The goal is to be able to develop topics, review calmly and keep the blog going while I balance personal projects and work.

Building a Palworld fan game and building a tool to take care of the blog answer different wishes. They are two examples of what I have been able to try with AI, bringing to the projects the work of defining what I want and checking what was delivered.

The Studio's code is in a private repository. My other projects are on the [Maykcoisa projects page](https://blog.maykcoisa.com.br/en/projects/), where I also want to share the decisions and adjustments as they come up.

When building gets easy, what do you bring to life? If you have created a tool to keep an idea running in your routine, tell me how it became part of your day.