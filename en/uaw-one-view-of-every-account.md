> ## Content Index
> Fetch the complete content index at: https://blog.maykcoisa.com.br/llms.txt
> Use this file to discover other available public pages before exploring further.

# UAW: one view of every account
- URL: https://blog.maykcoisa.com.br/en/uaw-one-view-of-every-account/
- Published: 2026-09-15T12:57:00.000Z
- Updated: 2026-12-24T01:52:33.000Z
- Description: Consolidated data from 141 customers in one platform used by five teams.
- Author: Maycon Rocha
- Tags: WeON, #area-en-internal-product, #rotulo-en-141-customers, #rotulo-en-30-users, #rotulo-en-five-teams, #par-uaw, #traduzido, #en

users, from leadership to engineering

30

customers registered, the whole base

141

teams: leadership, CSM, projects, support and engineering

5

from first commit to production

\~7 wks

## Context

At WeON, every customer has their own instance of the platform, with its own login, and that is where their data lives: how much they serve, through which channels, how many agents use it, what they answered in the last survey. For any question about a customer, someone logged in instance by instance. Running the same NPS or CSAT survey across several customers meant recreating the campaign in each one, and the results stayed locked in each customer's environment, with no consolidated read of the portfolio for leadership. There was no central registry of instances with a connection health signal, and no way to measure how much each customer actually used the platform. The question I posed was: what if the whole company looked at the same customer, in the same place, with data coming from the instance itself?

before: one instance and one login per customertoday: 30 users across five teamsCustomer instance 1its own login, data locked insideCustomer instance 2its own login, data locked inside…Customer instance 141its own login, data locked insideUAWthe customeron one screenLeadershipCSMProjectsSupportEngineeringData leaves each instance and reaches every team in the same place.

## The choice

- Web and multi-user, not a local app. The original documentation assumed a desktop app with a local database. Together with the engineering manager, and recorded as an architecture decision, I switched to a web application with a shared database (Nuxt, NestJS and Supabase): data collected by one person has to serve the whole company, not sit on the machine of whoever synced it. The cost was taking on a server, deployment and, soon after, role-based login, which was out of scope for the first version and I brought in.
- Store the history instead of reading the instance live. The first version queried the customer's instance every time a screen opened. That answers "how is it now", but not "how was it last month", and comparing two periods would cost two expensive reads. I split collection from reading: collection brings usage into the UAW database, and the screen only reads what is already there. Measured: collecting 60 days for two companies took 4.8 s, and reading the period for the whole base afterwards, 0.9 s. The price was the median becoming approximate, and the screen says so instead of hiding it.
- Whoever talks to the customer declares the UAW Level. The adoption indicator is declared by Product, Customer Success and Sales, who know how each account uses reports, integrations and AI. Leadership reads it but does not declare it: reading and declaring became separate permissions precisely for that.
- AI speed without skipping the step that catches the bug. I wrote most of the code with AI agents (Claude Code), but every slice started from a technical spec and went through testing and code review before shipping. An agent that writes and approves its own work in the same pass always approves.

## What I delivered

- Discovery and product documentation: PRD, epics and features, with four personas (Product, Customer Success, Leadership and Sales) that became the system's own access roles.
- Companies: a central registry of the instances of all 141 customers, monitoring connection health and each one's onboarding phase.
- Surveys: NPS and CSAT created once and sent in batch to many customers, with response sync, a consolidated portfolio view, a per-customer view and export.
- Usage data: collection of each instance's real usage (conversations per channel, agent presence, groups and bots), with daily, weekly and monthly history. It is what populates each customer's information and raises the alerts for account managers and leadership.
- UAW Level: the customer's platform adoption indicator, from 0 to 100 across five maturity bands, which gives the product its name.
- Talking to the base: banners and announcements published into customer instances from UAW, supporting marketing communication.
- Role- and module-based access, so each team sees and operates only what belongs to it.
- The build itself: a technical spec per slice, development with AI agents, testing and review before every delivery, and the production deploy in September 2026.
- First implementation CSAT snapshot, measured through UAW: in October, 198 ratings from 56 companies, average 3.3 out of 5\. It's a baseline, not a win: the survey went live on Oct 26, and the comments (calls dropping, the system freezing, messages not arriving) became the prioritized improvement list.

## What changed

UAW became the tool where the whole company works with customer data: 30 users, from leadership to CSM, projects, support and engineering, over the full base of 141 registered customers. The gain is efficiency: everything known about a customer, from real usage to connection health, surveys and adoption level, is on one screen instead of scattered across one instance per customer. The collected usage data populates each account's information and raises alerts for account managers and leadership, and the product now supports marketing communication with the base. And the path from first commit to production took about seven weeks, with a PM writing most of the code alongside AI agents. The first implementation CSAT read through UAW (198 ratings, 56 companies, 3.3/5 average in October) serves as a baseline: it shows where the experience hurts, not a result to celebrate.

## Images

![October implementation CSAT analysis, client names hidden: 198 ratings from 56 companies, 3.3/5 average. Shows UAW already measures the base's experience and treats the number as a starting point.](https://blog.maykcoisa.com.br/content/images/cases/uaw-01-csat-implantacao.webp)

October implementation CSAT analysis, client names hidden: 198 ratings from 56 companies, 3.3/5 average. Shows UAW already measures the base's experience and treats the number as a starting point.