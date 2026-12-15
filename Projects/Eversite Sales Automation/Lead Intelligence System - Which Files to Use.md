---
type: eversite-reference
status: current
last_verified: 2026-12-14
---
# Lead Intelligence System: Which Files to Use

Written 2026-12-14 after Claude read both folders that hold AI-Powered Lead Intelligence material. The files stay where they are; this note only says which ones count.

## Use: the workspace (live system)
`~/Documents/ChatGPT/Sales/Eversite-Claude-Code-Workspace`

This folder runs the system day to day: Claude reads and writes these files, and they carry the live Airtable and Make IDs. Don't copy them into the vault.

- `HANDOFF_2026-12-13_3.md`: latest status and next steps. Start here in a new chat. (Newer status is in [[Eversite Sales Automation - Current Brief]].)
- `GUARDRAILS.md`: what Claude may never do, and what needs my OK.
- `READY_RULES.md`: what makes a lead Ready, Hold or Reject. Summary: [[Lead Research Rules]].
- `MASTER_PROMPTS.md`: the current cold-call and in-person prompts. Replaces every older master prompt.
- `WEEKLY_LEAD_ROUTINE.md`: Thursday research, Friday approval, Monday–Wednesday calls, Saturday check.
- `ADD_TO_PROSPECTS_STEPS.md`: how I add an approved lead to Prospects.
- How the Sales Log is built: `ASL_MAKE_WALKTHROUGH.md`, `ANALYTICS_REPORTS_PLAN_2026-12-13.md`, `TIMEZONE_FIX_2026-12-13.md`. Summary: [[Automated Sales Log]].
- Batches: `BATCH_[date]_CALL_LIST_DRAFT.md` and `PROSPECTS_FIELDS_[date]_….md`, one pair per batch.

## History only: AI, Automations, & Agents (Downloads)
`~/Downloads/AI, Automations, & Agents`

Planning material from late October to November 8, before the 2026-11-20 switch to the Simplify route. See [[Earlier Prompts & Infrastructure]].

- `AI-Powered Lead Intelligence System.pages`: the original design. Claude couldn't extract its text, so it hasn't been reviewed.
- `eversite-remaining-work-audit.md` and `eversite-release-manifest.md` (Nov 8): said the system was not production-ready. Useful history, mostly out of date.
- `Master prompt/`: the Step 4 master prompt, the Step 3 Airtable data contract and schema, and the validator zip. `MASTER_PROMPTS.md` replaced them on 2026-12-09.
- `eversite-research-worker-blueprint.md`, `Suggested ASL Tables & FIelds.pages`, `Automated Sales Log — Make Voice Inbox Processor.rtf`: early build notes.
- The folder also holds files with API keys and tokens (Render validator, research worker, OpenAI for the Sales Log). Never copy those into the vault.
