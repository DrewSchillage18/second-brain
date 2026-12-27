## Claude owns the vault setup and checkpoints
- **Date:** 2026-12-20
- **Decision:** ChatGPT only wrote the handoff. Claude owns this project's Obsidian setup, checkpoints and continuation. The project lives in `Projects/AI Agent Ecosystem/`.
- **Why:** I told ChatGPT not to create the project in Obsidian. It had briefly made a folder and index note; it moved them to Trash and confirmed they were gone.
- **Source:** [[ChatGPT Handoff 2026-12-20]], "Decisions" and "Checkpoint status".
- **Status:** Current

## A visual agent ecosystem, whatever the business
- **Date:** 2026-12-20
- **Decision:** Build or adopt a visual AI agent ecosystem regardless of business model. One system can hold B2B AI services, automated assets, or both.
- **Why:** Either path benefits from an agent workforce, and keeping everything in one ecosystem keeps the workflow autonomous.
- **Source:** My notes in [[Ecosystem Requirements & Vision]].
- **Status:** Near-final (my words: "almost definite")

## Validate cheaply before paying, and get a cost statement
- **Date:** 2026-12-20
- **Decision:** Prove the system works before paying any large monthly amount. After the architecture is chosen, get a full cost statement: one-time, required monthly, optional monthly, API and search, hosting, light / moderate / heavy usage, maximum authorized spend, hidden costs.
- **Why:** ChatGPT mentioned "about $400/month". That was a scaled-up, multi-agent scenario, not a requirement.
- **Source:** My notes; [[Costs & Usage Controls]].
- **Status:** Near-final

## Ownership, desktop + mobile, and usage limits
- **Date:** 2026-12-20
- **Decision:** I want a system I own and can customize, usable on desktop and mobile, with token and usage limits from the start.
- **Why:** I like StarNet's visuals but want to adapt the system myself and avoid its reported issues (scheduling, browser access, provider sign-in, less-tested macOS). Limits stop runaway costs early.
- **Source:** My notes; [[Platform Options Research]].
- **Status:** Near-final

## Start with one research agent; business model stays open
- **Date:** 2026-12-20
- **Decision:** The first and only agent at first is a research agent. Its job is deeper research into the best AI money-making method (not oversaturated, good margin, quick setup, low startup and monthly costs, evidence it works). The business model is chosen only after reviewing its findings.
- **Why:** Prove one agent produces useful, reliable work before trusting agents with commercial operations or adding more.
- **Source:** My notes (proposed by me, strongly supported by ChatGPT); [[Research Agent Plan]].
- **Status:** Leaning yes; to discuss

## Agent meetings are a later feature
- **Date:** 2026-12-20
- **Decision:** Agent meetings (like in androoAGI's videos and NetworkChuck's Paperclip stand-ups) are not required. If added later, each needs an agenda, independent first assessments, a round limit, a spending limit and a concrete deliverable.
- **Why:** Meetings can burn tokens on agents agreeing with each other without improving decisions.
- **Source:** My notes; [[Ecosystem Requirements & Vision]].
- **Status:** Current (low priority)

## Proposals not yet approved
- **Date:** 2026-12-20
- **Decision:** None of these is decided:
  - Paperclip backend + original visual frontend as the leading architecture.
  - A StarNet vs Paperclip benchmark (plus a single-agent baseline) before committing.
  - Starting on my MacBook, private mobile access later, VPS only if needed.
  - A $15–30 test budget and the draft limits in [[Costs & Usage Controls]].
  - The research agent's scoring weights.
- **Why:** They're ChatGPT's recommendations; its grades and estimates are not tested. Treat them as a starting point to challenge.
- **Source:** [[ChatGPT Handoff 2026-12-20]].
- **Status:** Partly settled 2026-12-20: Paperclip and the $25 cap were chosen (see below). Hosting, mobile access and scoring weights are still open.

## Paperclip is the engine, with a custom UI later
- **Date:** 2026-12-20
- **Decision:** Use Paperclip as the operating engine (agents, tasks, hierarchy, scheduling, approvals, budgets) and build my own visual HQ on top of it later. StarNet is a design reference only. OpenClaw is dropped.
- **Why:** It's what I want long term. The desk assessment recommended a single agent first and Paperclip later; I chose to go straight to Paperclip, but kept a single-agent control run as the bar it must meet.
- **Source:** Desk assessment https://claude.ai/artifact/LZcPYR8ksvhzQoVvnEPVoA; my decision in the Agentic OS project chat.
- **Status:** Current

## $25 total cap, and the control-run rule
- **Date:** 2026-12-20
- **Decision:** Testing has a hard cap of $25 total. A $5 single-agent control run comes first. Paperclip must match its result at no more than 1.5× its cost.
- **Why:** I want proof the system works before paying more, and the control run shows what Paperclip's overhead costs.
- **Source:** The approved install plan, Agentic OS project.
- **Status:** Current

## Accounts and hardware for testing
- **Date:** 2026-12-20
- **Decision:** I use my existing Claude and ChatGPT subscriptions plus a new prepaid Anthropic API key with $10 credit and auto-reload off. Everything runs in a separate `hq` user on my M2 MacBook (8 GB). No local models.
- **Why:** The prepaid key with auto-reload off is the hard stop: Paperclip's budgets count subscription usage as $0. 8 GB of RAM is too little for useful local models. The separate user keeps agents away from my personal files and accounts.
- **Source:** Agentic OS project; Phase 0 setup.
- **Status:** Current

## Taskflow tracks the roadmap; remind me to tick cards
- **Date:** 2026-12-20
- **Decision:** The 13-step roadmap is in Taskflow's Solopreneur Execution Order. Claude reminds me when a card is ready to tick; I tick it myself.
- **Why:** Keeps one live order of work, the same way as my other projects.
- **Source:** My request in the Agentic OS project chat.
- **Status:** Current

## One vault for several AIs, with different permissions
- **Date:** 2026-12-27
- **Decision:** `AGENTS.md` is the one rulebook. Claude administers the vault, ChatGPT drafts from Codex mode into `~/Vault Intake`, and any other AI (including future agents) gets no access until I approve it.
- **Why:** ChatGPT can contribute without Claude passing everything along, and the vault stays mine, not one AI's.
- **Source:** [[Second Brain Multi-AI Handoff 2026-12-27]]; pilot status in [[Active Priorities]].
- **Status:** Current

