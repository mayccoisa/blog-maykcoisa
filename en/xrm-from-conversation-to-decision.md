> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# XRM: from conversation to decision
- URL: https://blog.maykcoisa.com.br/en/xrm-from-conversation-to-decision/
- Published: 2026-06-12T12:58:00.000Z
- Updated: 2026-12-24T01:52:33.000Z
- Description: Turned conversations into CRM intelligence, with AI and human approval.
- Author: Maycon Rocha
- Tags: WeON, #area-en-applied-ai, #rotulo-en-churnbuster, #rotulo-en-monitoria, #par-ai-applied-to-weon, #traduzido, #en

## Context

Every CRM depends on someone recording afterwards what happened in the conversation, and that is exactly the task operations skip the most. The result is a picture of the past, incomplete and late, while everything that matters about the customer has already been said, in so many words, on WhatsApp, on the call and in the email. The AI front was born inside Orgânia, a subsidiary meant to run separately, with its own product, login and contract. Alongside leadership and the team, I argued for the flip: the value was not in selling AI on the side, but in treating the conversation the customer already generates every day as the raw material of the relationship. That is where XRM came from, along with the analogy we use to explain it. The conversation is a rough diamond: nobody sells a rough stone, the value shows up in the cutting, and XRM is that process.

cutting the conversationConversationthe rough stoneWhatsApp and voicewhat the customer saidChat and Instagramthe way they said itEmailin the same historyCutAI reads itQualificAIclassifiesMonitorIAscores the serviceChurnBusterpredicts riskSetbecomes a recordLiving CRMcontact and companyPipelinethe business matterApprovalnothing goes in unseenShinebecomes actionNôanext action, readyHealth Scorewho is at riskPortfoliowho needs a callNobody sells a rough stone: the value shows up in the cutting.

## The choice

- I flipped Orgânia's original positioning, from a standalone company to a native layer of WeON. Selling AI on the side would duplicate onboarding, login and contact base; integrating natively turns the service work that already runs into raw material for intelligence, with no new collection cost. The real trade-off was roadmap: I gained critical dependency on the product core and lost the flexibility to take Orgânia to other verticals without aligning with the platform.
- I refused the temptation to sell a single generic conversation analysis. Each sector (support, sales, success) has its own quality criteria: politeness doesn't weigh the same in sales and in support, follow-up doesn't weigh the same in onboarding and in renewal. MonitorIA evaluates against topics configured per sector by the manager, not a master prompt. It is slower to roll out and demands a setup per customer, but it avoids the path where generic analysis turns into noise and the manager stops opening the product by week two.
- I made it explicit which side each layer analyzes. MonitorIA looks at the company's agent who answered; ChurnBuster looks at the contact on the other side. I considered merging everything into a single score and discarded it: mixing the two sides hides who the problem belongs to. A bad conversation because the agent slipped asks for coaching; a bad conversation because the customer already has one foot out asks for a commercial move. They are different decision routes with different owners.
- Nothing is written into the CRM without human approval. The AI reads the history, proposes what to fill in, and whoever is serving the customer approves item by item; Nôa follows the same rule, with the message, the proposal and the task ready, but only sent by a person. It is more friction than silent auto-fill, but auto-fill without approval destroys trust in the data at the first visible mistake, and the CRM stops being a source of truth. Trust is more expensive to rebuild than friction is to tolerate.
- I had the Pipeline launch separate from the Tasks module. They looked like the same thing (board, columns, cards), but a task is something to do with a deadline, and a Pipeline card is a business matter that spans weeks and many conversations. Merging them would have shipped faster and made the product call two different things by the same name. The bridge is one-way: a card creates a task, a task never becomes a card.

## What I delivered

- The XRM concept: the CRM stops being a form filled in afterwards and starts being fed by the conversation itself, with each AI layer responsible for cutting one facet of it, from signal to action.
- QualificAI: reads, transcribes and classifies every conversation, and stores the AI's qualification separately from the human one, so the two never compete for the same field.
- MonitorIA: scores the agent against topics configured per sector by the manager (politeness, script adherence, quality of explanation, next steps) and returns feedback saying what they got right, what to improve and which excerpt of the conversation surfaced the problem.
- ChurnBuster: looks for cancellation cues on the contact's side, even when the customer doesn't say they want to leave. Reads language patterns, tone shifts over time, drops in engagement and indirect mentions of competitors, and flags the account before the formal cancellation request.
- Living CRM: takes a time range, reads every conversation of the contact or company in it and extracts the context nobody wrote down (open tasks, dissatisfaction signals, pending decisions, promised next steps). It proposes, asks for approval and only then fills in the CRM.
- Nôa: the agent that has already read the conversation before the human does. It answers about product, policy and customer inside the service screen and arrives with the next action ready (message, proposal or task), which only goes out with a person's approval.
- Pipeline: I led the PRD for the piece XRM was missing, the place where a matter spanning many conversations (a negotiation, a ticket, a work order) lives from start to finish. Each card brings together contacts, company, conversations, files and the data that process requires, in stages configured per team and with access controlled per Pipeline.

## What changed

Conversation insight, which used to depend on someone sitting down to listen case by case, now arrives the instant the conversation ends, with qualification, score, feedback and churn signal in one place. The window between a problem happening and the manager seeing it shrank from days to minutes, and the decision (coach the agent, reach the customer, change the playbook) stopped competing with the slowness of analysis. The CRM stopped being a form filled in later and became a base fed by the conversation itself, with human approval, which removed from operations exactly the task that most often produces missing data. And the bet flipped commercially: Orgânia, which was meant to launch as a separate company, became WeON's native AI layer, and XRM became the category WeON uses to present itself to the market.

## Images

![ChurnBuster and MonitorIA inside the conversation view: categorized churn signals, sentiment score and the transcript backing every conclusion.](https://blog.maykcoisa.com.br/content/images/cases/weon-ia-analise.webp)

ChurnBuster and MonitorIA inside the conversation view: categorized churn signals, sentiment score and the transcript backing every conclusion.