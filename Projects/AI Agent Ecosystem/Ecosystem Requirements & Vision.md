# Ecosystem Requirements & Vision

What I want the AI Agent Ecosystem to be, and what must be true before it grows. Part of [[AI Agent Ecosystem]]. Open decisions live in [[AI Agent Ecosystem - Current Brief]].

## My notes (2026-12-20, written while reviewing the ChatGPT research)
**Almost definite**
- I want a visual AI agent ecosystem, implemented whatever business model I choose. Whether I sell AI software and equipment to businesses or have an AI agent workforce running an asset automatically, an agent ecosystem helps the workflow run on its own. If I combine both approaches, everything still lives in one ecosystem.
- ChatGPT said "approximately $400/month". I want to make sure the system works before paying a large amount, and I need a statement of what I can expect to pay once there's a final decision.

**Needs discussing**
- Once the ecosystem is set up, add a research agent, and only that at first. Its task: research the best way to make money with AI more deeply than the research already done, with vivid evidence and proof, favouring methods that aren't oversaturated, have a promising margin, the quickest setup, the cheapest startup and monthly costs, and confidence of positive results after a set time. Then we decide.
- Can I clone StarNet to make my own system, or use a similar alternative without its reported problems (scheduling, browser access, provider sign-in, macOS behaviour; the developer says macOS is less tested than Windows)? I like StarNet's visuals but want systems that are mine to customize.
- In one of androoAGI's TikToks the agents held meetings about future plans. Not set on it; just worth raising.
- The whole system should work on mobile and desktop in every way possible.
- Especially at first, there should be a token / usage limit for agents and the ecosystem.

## North star (my diagram, 2026-12-20)
Where the system could eventually go. Not a build plan; the order of work is in [[AI Agent Ecosystem - Current Brief]].
```
Your Custom AI Headquarters
├── Custom Visual Interface
│   ├── Interactive office
│   ├── Agent activity and status
│   ├── Meeting rooms
│   ├── Desktop and mobile dashboards
│   └── Financial and performance monitoring
├── Paperclip — Operational Engine
│   ├── Agent management
│   ├── Task delegation
│   ├── Organizational hierarchy
│   ├── Scheduling
│   ├── Approvals
│   └── Budget management
├── AI Intelligence
│   ├── Claude
│   ├── OpenAI / Codex
│   ├── Gemini
│   └── Local models
└── Business Operations
    ├── Research
    ├── Product development
    ├── Marketing
    ├── Sales
    ├── Automated storefronts
    └── Financial analysis
```
Note: local models aren't practical on my current M2 MacBook with 8 GB of RAM.

## The HQ idea (ChatGPT's proposal)
```
                DREW — OWNER
                     │
            AI BUSINESS HEADQUARTERS
                     │
    ┌────────────────┼────────────────┐
 Research &      AI Solutions      Automated
 Development       Business        Businesses
 Researchers     Developers        Store operators
 Analysts        Sales agents      Marketing agents
 Strategists     QA agents         Product agents
```
Possible shared departments later: finance, QA, security, data analytics, legal/compliance research, infrastructure. **At first the HQ holds exactly one working agent.**

Possible interface sections: Headquarters (visual agents and departments), Agent directory, Command center, Projects, Research library, Meetings, Finances, Usage center (tokens, calls, budgets), Approval center, Activity log, Settings.

**Rule:** the visual HQ shows real execution state. An agent looks busy only if it's actually running a task. No decorative "fake work" animations. Original art and branding (StarNet's art and sprites are not licensed for reuse).

## Mobile and desktop
- Proposed: one responsive web app / PWA, not separate Mac and iPhone apps. Add it to the iPhone home screen; assign tasks, watch activity, pause agents, approve actions, read reports, check spending.
- Agents run on the host (Mac or a server), never on the phone.
- Never expose the system to the public internet unauthenticated. Paperclip documents private access through Tailscale/VPN.

| Hosting | Estimated cost | 24/7 | Remote access |
|---|---|---|---|
| My MacBook | $0 extra | Only while it's on | Possible |
| Dedicated home computer | Hardware cost | Yes | Possible |
| Private virtual server | $5–25/mo | Yes | Yes |
| Bigger cloud server | $30–100+/mo | Yes | Yes |
| Dedicated AI hardware | Large upfront | Yes | Yes |

Proposed path: MacBook first, then secure mobile access, then a cheap private server only if always-on becomes necessary. Hardware only with a demonstrated reason. (Estimates, not quotes.)

## Agent meetings (later, low priority)
| Meeting | Purpose | Frequency |
|---|---|---|
| Daily stand-up | Work done, current blockers | Daily |
| Strategic planning | Direction and opportunities | Weekly |
| Decision review | Challenge a proposed decision | As needed |
| Performance review | Costs, results, waste | Weekly |

Required if built: agenda, max discussion rounds, spending limit, independent first assessments, a concrete decision or deliverable. Example: research agent presents an idea; finance, marketing and technical agents assess it; a critical reviewer challenges it; I get a decision brief with the disagreements.

## Must be proven before adding agents
1. Agents complete assigned tasks.
2. Scheduling works reliably.
3. Failed tasks are detected and reported.
4. Work survives a restart.
5. Duplicate tasks are prevented.
6. Real AI usage is recorded.
7. Budget limits are enforced.
8. Agents can't bypass their permissions.
9. Mobile monitoring works.
10. Research reports have verifiable sources.
11. Research conclusions are actually useful.
12. Agents can be stopped immediately.

"If even one research agent can't operate reliably, adding ten more just multiplies the problems." Don't spend weeks on a pretty HQ before its first employee is useful.

Related: [[Research Agent Plan]], [[Costs & Usage Controls]], [[Platform Options Research]]
