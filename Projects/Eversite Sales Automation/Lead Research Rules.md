---
type: eversite-reference
status: current
last_verified: 2026-12-14
source:
  - READY_RULES.md (approved 2026-11-20)
  - GUARDRAILS.md
  - 02-Authorization/STAGE1_CLOSURE_RECORD_2026-11-20.md
  - LEAD_WORKFLOW_COMPARISON.md
---
# Lead Research Rules

How a researched business becomes a lead I contact. Files are in `~/Documents/ChatGPT/Sales/Eversite-Claude-Code-Workspace`. `READY_RULES.md` (approved 2026-11-20) replaces the scoring rules in the v1.1 and v2.3 prompts.

## Ready
A lead is Ready only with all three:
1. An active business in the selected market.
2. Evidence of an established operation.
3. A specific, source-backed reason Eversite could help.

Calling and visiting are judged separately:
- **Call:** needs a verified public business number. A main office number counts.
- **Visit:** Hammond only at first; needs a confirmed street address, walk-ins, and a verified stop-by window.
- **Walk-in rule (approved 2026-12-09):** an office or storefront with posted public hours counts as accepting walk-ins unless it says appointment-only.

## Intent tiers (added 2026-12-14)
Leads who asked for help come first. Every lead gets a tier, and batches list them in this order:
1. **Asked for help:** the business publicly asked for a website or marketing help in the last 90 days, and the request still looks open. Needs a link to the post. Posts I paste in from Facebook groups or Nextdoor count; Claude never logs in to read them. Marketplace requests (Upwork, Thumbtack, Bark) are Hold: platform-only.
2. **Clear trigger:** a recent event that makes the need current, such as a new business, new location, rebrand, marketing hire, or a site that's down.
3. **Good fit:** the original standard, an observed problem with no sign they're looking.

A Tier 1 lead still has to pass every Ready rule. The opener says where I saw the request. New prompt: "Intent search" in `MASTER_PROMPTS.md`.

## Duplicate status (separate from Ready)
- Clear, Existing record, or Pending. Only Clear goes on a new outreach list.

## Hold and Reject
- **Hold:** list every missing requirement.
- **Reject:** only with evidence of a disqualifier.

## What every lead comes with
The reason to contact, source links, the date checked, and an opener based on what was observed.

## Guardrails (`GUARDRAILS.md`)
Workspace files (`~/Documents/ChatGPT/Sales/Eversite-Claude-Code-Workspace`): `MASTER_PROMPTS.md`, `READY_RULES.md`, `GUARDRAILS.md`.
- Research stays in staging. I approve and enter each lead myself, and I do all outreach.
- Live accounts and changes need my approval, as the file describes.

## How we got here
- Simplify route, chosen 2026-11-20: AI-assisted public research → my review → manual entry. Seven of the eight pilot Holds lacked a specific reason to call (`LEAD_WORKFLOW_COMPARISON.md`). See [[Eversite Sales Automation - Decision Log]].
- Stage 1 closure, decisions, waivers and unknowns: `02-Authorization/STAGE1_CLOSURE_RECORD_2026-11-20.md`.
- The research techniques in Final Lead List Master Prompt v1.1 may still help under these rules: [[Earlier Prompts & Infrastructure]].
- Who Eversite wants as clients: [[Sales Playbook]] → "Who to target".