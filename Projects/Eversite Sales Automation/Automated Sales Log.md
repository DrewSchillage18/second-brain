---
type: eversite-reference
status: current
last_verified: 2026-12-05
source:
  - LIVE_ROLLOUT_PLAN_VOICE_INBOX.md (read through the final LIVE ACTIVATED section)
  - SALES_LOG_SATURDAY_CHECKLIST.md
  - PROSPECT_MATCHING_SAFEGUARD_PROPOSAL.md
  - "[[Eversite Sales Automation - Current Brief]]"
---
# Automated Sales Log

Records my sales activity from spoken notes. (Finding new businesses is the other half: [[Lead Research Rules]].)

> [!info] Current status
> The live status and what's left are in [[Eversite Sales Automation - Current Brief]] (last checked 2026-12-05). In short: LIVE scenario `6785650` has been active since 2026-11-22, running every 2 hours Monday–Saturday, 8 AM–8 PM Central. No real dictated note has gone through yet.

## How it works
Apple Shortcuts → dictation → review → Quick Look → approve → Airtable Voice Inbox → Make → OpenAI extraction → validation and prospect match → log the activity, or send it to Needs Review.
- It never creates a prospect. Only one clear full-name match writes an activity ([[Eversite Sales Automation - Decision Log]]).

## Where it lives
- Airtable: [LIVE base](https://airtable.com/appTj8rp4bn71Xv2v) · [TEST base](https://airtable.com/appNVDD6RutebsrDC)
- Tables: Voice Inbox, Prospects, Prospecting Activities, Sessions, Follow-Ups, Appointments, Deals, Deal Line Items (plus lead research, evidence and batch tables).
- Make scenarios: LIVE `6785650`, TEST `6856413`, Failure Monitor `6855229`.
- [Voice Inbox Processor blueprint](https://chatgpt.com/library?file_id=libfile_6f42448d2a188191b789dc114f8c71d7&account_id=personal) — a saved export. The rollout plan says which version is deployed.
- Backups: `03-Audit-Outputs/make-backups/` — known-good LIVE and TEST exports, proposed changes, temporary test snapshots.

## Key files (in `~/Documents/ChatGPT/Sales/Eversite-Claude-Code-Workspace`)
- `LIVE_ROLLOUT_PLAN_VOICE_INBOX.md` — the controlled live run, backlog, rollback, schedule and activation. The "PLAN ONLY" label at the top is older than the results added at the end.
- `SALES_LOG_SATURDAY_CHECKLIST.md` — smoke tests: prospect matching, duplicate replay, incomplete notes, search errors, candidate limits.
- `PROSPECT_MATCHING_SAFEGUARD_PROPOSAL.md` — matching design, ambiguity handling, Needs Review behavior.

## Known limits
- iOS keyboard issue when launching Ask for Input from the Home Screen or Control Center.
- The workflow steps were recovered, but no installable Shortcut export has been found.