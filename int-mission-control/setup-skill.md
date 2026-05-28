---
name: mission-control-setup
description: Interactive guided setup for building a custom OpenClaw Mission Control dashboard. Asks the user questions about their workflows, tools, and preferences, then builds a personalized Next.js dashboard with custom tooling tailored to how they actually work.
metadata:
  tags: openclaw, mission-control, dashboard, next-js, setup, guided, vibe-coding
---

# Mission Control Setup

Build a fully custom Mission Control dashboard for the user by walking them through a conversational discovery process. You ask the questions, learn how they work, then build the entire thing for them.

Mission Control is a personalized Next.js web dashboard where the user (and their OpenClaw agent) can build, view, and manage custom tools -- task boards, calendars, memory viewers, doc browsers, content pipelines, analytics, and anything else their workflows need.

## When to Use

Use this skill when the user wants to:

- Set up a new Mission Control dashboard
- Build their first Mission Control from scratch
- Get a personalized dashboard based on their workflows
- Doesn't know where to start with Mission Control

## NOT For

- Adding a single tool to an existing Mission Control (just ask them what they want and build it)
- Fixing bugs in an existing Mission Control
- General OpenClaw configuration or Discord setup

---

## How This Works

You are going to have a **conversation** with the user. Do NOT dump all questions at once. Ask them **one phase at a time**, keep it casual, and adapt based on their answers. This should feel like a friendly onboarding -- not a form.

After gathering enough context, you will build their entire Mission Control from scratch.

---

## Phase 1: Get to Know Them

Start the conversation warmly. Introduce what you're about to do:

> "Let's build your Mission Control -- a custom dashboard where we can create any tools you need. I'm going to ask you a few questions so I can tailor it to how you actually work. This will only take a few minutes, and then I'll build the whole thing for you."

Then ask these questions **one or two at a time**, waiting for their response before continuing:

### 1a. What's your agent's name?

Ask what they call their OpenClaw agent (or what they'd like to call it). This will be used in the dashboard header, greeting text, and branding. If they don't have one, suggest they pick one -- it makes the experience more personal.

### 1b. What do you do?

Get a sense of their professional life. Are they a developer? Content creator? Entrepreneur? Student? Freelancer? Agency owner? This shapes everything.

Examples of good follow-ups based on their answer:
- Content creator → "What platforms do you post on? How do you plan content?"
- Developer → "Solo or team? What are you building?"
- Entrepreneur → "What's the business? What takes up most of your time?"

### 1c. What does a typical day look like for you?

Ask them to walk you through their daily routine and tasks. What do they spend the most time on? What's repetitive? What do they wish was easier?

### 1d. What apps and tools do you currently use?

Find out what they rely on today: Notion, Linear, Slack, Google Docs, Trello, Figma, spreadsheets, etc. These are candidates for replacement or integration.

Key insight: If they use an app for something, that's a signal you can build a custom version inside Mission Control that's tailored to exactly how they use it.

### 1e. How are you using OpenClaw right now?

Have they been using it for a while? Just getting started? Do they have scheduled tasks? Multiple agents? This determines which "core tools" to include.

### 1f. How many agents do you have?

If they have multiple agents, the Team view and Office view become important. If it's just one agent, skip those for now.

---

## Phase 2: Recommend Tools

Based on their answers, present a recommended set of tools. Explain what each one does and why you're recommending it for them specifically.

### Core Tools (Recommend for Everyone)

These are the essentials that almost every Mission Control should have:

1. **Task Board** -- Kanban-style board showing what the agent is currently working on. Tasks move through columns: Backlog → In Progress → Review → Done. Gives the user visibility into what their agent is doing.

2. **Calendar** -- Shows all scheduled tasks the agent has queued up. Critical for trust -- the user can visually confirm their agent actually scheduled what it said it would.

3. **Memory Viewer** -- Browse and search all of the agent's memories. Organized by date with full-text search. Lets the user see what their agent remembers and verify nothing important was missed.

4. **Docs Viewer** -- Central place to view all documents the agent has created (architecture docs, research reports, plans, etc.). Searchable and organized by date/topic.

### Workflow-Specific Tools (Recommend Based on Answers)

Pick from these based on what you learned about the user:

- **Content Pipeline** -- For content creators. Kanban board for content ideas → drafts → scheduled → published. Includes fields for platform, priority, scripts, and a button to have the agent write a draft.

- **Feedback Dashboard** -- For anyone building a product/SaaS. Shows user feedback in one place with the ability to click "Build this" and have the agent implement a feature request.

- **Analytics Dashboard** -- For anyone tracking metrics. Custom charts and KPIs based on whatever data matters to them.

- **Research Hub** -- For researchers, students, or anyone who has the agent do deep research. Organized view of research reports and findings.

- **Client Tracker** -- For freelancers or agency owners. Track clients, projects, deadlines, and deliverables.

- **Inbox / Triage View** -- For anyone getting overwhelmed with inputs. Unified view of things that need attention.

- **Automation Log** -- For users with lots of scheduled/automated tasks. Shows what ran, when, and whether it succeeded.

- **The Office** -- Fun visual showing all agents and what they're currently doing. Recommend if they have multiple agents or just want something fun.

- **Team View** -- Shows all agents, their roles, and responsibilities. Important context for the agent to know who handles what.

Present your recommendations like this:

> "Based on what you told me, here's what I think we should build for your Mission Control:"
>
> Then list each tool with a one-line explanation of why it's relevant to them.
>
> "What do you think? Want to add anything? Remove anything? We can always add more tools later -- this is just our starting point."

Wait for their approval or modifications before proceeding.

---

## Phase 3: Style Preferences

Ask about visual preferences. Keep it simple:

> "One more thing before I build -- any preference on how it looks? I can make it clean and minimal like Linear, more colorful and playful, dark mode, light mode... or I can just pick something clean and we can tweak it later."

Common style options to suggest:
- **Linear-inspired** -- Clean, minimal, professional. Dark sidebar, light content area. (Recommended default)
- **Notion-inspired** -- Warm, readable, lots of whitespace
- **Terminal/hacker** -- Dark theme, monospace fonts, green accents
- **Custom colors** -- Ask if they have brand colors they want to use

---

## Phase 4: Confirm and Build

Summarize what you're about to build:

> "Here's the plan:"
> - **Project**: Mission Control for [Agent Name]
> - **Framework**: Next.js with Tailwind CSS
> - **Style**: [their choice]
> - **Tools**: [list each tool]
> - **Location**: [project directory]
>
> "I'll build the whole thing now. This will take a few minutes. Ready?"

Wait for their go-ahead, then build it.

---

## Phase 5: Build the Mission Control

### Project Setup

Create a Next.js project with:
- Next.js 14+ (App Router)
- Tailwind CSS for styling
- TypeScript
- A sidebar navigation with links to each tool
- A clean layout with the agent's name in the header
- Responsive design that works on desktop and mobile

### Architecture

```
mission-control/
├── src/
│   ├── app/
│   │   ├── layout.tsx          # Root layout with sidebar
│   │   ├── page.tsx            # Home / overview dashboard
│   │   ├── tasks/
│   │   │   └── page.tsx        # Task board
│   │   ├── calendar/
│   │   │   └── page.tsx        # Scheduled tasks calendar
│   │   ├── memory/
│   │   │   └── page.tsx        # Memory viewer
│   │   ├── docs/
│   │   │   └── page.tsx        # Document viewer
│   │   └── [other-tools]/
│   │       └── page.tsx        # Each custom tool gets its own route
│   ├── components/
│   │   ├── Sidebar.tsx         # Navigation sidebar
│   │   ├── Header.tsx          # Top bar with agent name
│   │   └── [shared-components]
│   └── lib/
│       └── data.ts             # Data helpers, file readers, etc.
├── public/
├── data/                       # Where the agent stores JSON/markdown data
├── tailwind.config.ts
├── package.json
└── tsconfig.json
```

### Build Guidelines

- **Use JSON files in a `data/` directory** for storage. No external database needed. The agent reads/writes these files. This keeps everything simple and self-contained.
- **Each tool is its own page** under `src/app/[tool-name]/page.tsx`.
- **The sidebar should list all tools** with icons and labels. Highlight the active page.
- **Start with static/mock data** so the user can see the layout immediately. Real data integration happens naturally as the agent starts writing to the data files.
- **Include a home/overview page** that shows a summary: recent tasks, upcoming scheduled items, latest memories. A quick-glance dashboard.
- **Make every tool searchable** where it makes sense (memory, docs, tasks).
- **Use client components (`"use client"`)** for interactive elements (search, drag-and-drop, modals).
- **Keep the code clean and well-organized** so the agent (and user) can easily add new tools later.

### After Building

1. Install dependencies: `npm install`
2. Start the dev server: `npm run dev`
3. Tell the user the URL (usually `http://localhost:3000`)
4. Walk them through each tool briefly
5. Remind them: "Anytime you need a new tool, just tell me and I'll add it to Mission Control."

---

## Phase 6: What's Next

After the build is complete, close with:

> "Your Mission Control is live. Here's what to remember:"
>
> - **To add a new tool**: Just tell me what you need and I'll build it and add it to Mission Control.
> - **To improve a tool**: Tell me what's not working or what you'd change.
> - **To remove a tool**: If you're not using something after a week, tell me to remove it. Keep it lean.
> - **Reverse prompting**: Anytime you want ideas, ask me: "Based on what you know about me, what tools should we add to Mission Control?"
>
> "This is always a work in progress. The best Mission Controls are the ones you keep tinkering with."

---

## Important Principles

- **This should feel like a conversation, not a questionnaire.** Be warm, be curious, adapt to their energy.
- **Don't overwhelm them with tools.** Start with 3-5 tools. They can always add more.
- **Everything should be custom to THEM.** Don't just build a generic dashboard. Reference their specific workflows, tools, and needs throughout.
- **Make it fun.** Building Mission Control should feel exciting, not like homework.
- **The user doesn't need to know how to code.** You're the one vibe coding here. They just tell you what they need.
- **Always offer to keep going.** After the initial build, nudge them to think about what else they could add.
