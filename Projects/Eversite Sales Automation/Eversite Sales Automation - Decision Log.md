## Never auto-create a prospect
- **Date:** 2026-11-22
- **Decision:** The voice workflow never creates a prospect. Only one unambiguous full-name match writes an activity. Everything else goes to Needs Review.
- **Why:** On Nov 20 the old exact-name search missed "Co." versus "Co" and created a duplicate prospect.
- **Source:** `PROSPECT_MATCHING_SAFEGUARD_PROPOSAL.md` in the workspace.
- **Status:** Current

## Simplify route for lead research
- **Date:** 2026-11-20
- **Decision:** Claude researches leads using `READY_RULES.md` and makes a reviewed list. I approve each lead and add it to Prospects by hand. The validator and import chain is not used.
- **Why:** The import step never existed, repairing the plumbing wouldn't fix the real gap (finding a reason to call), and this has no live-system risk.
- **Source:** `LEAD_WORKFLOW_COMPARISON.md` in the workspace.
- **Status:** Current

## Path B schedule for the Sales Log
- **Date:** 2026-11-22
- **Decision:** LIVE runs every 120 min, Mon–Sat, 09:00–21:00 ET, on the Make Free plan.
- **Why:** The Free plan allows 1,000 operations a month. Move to every 15 min on a paid plan if notes pass about 7 a day or usage passes about 250 operations a week.
- **Source:** `LIVE_ROLLOUT_PLAN_VOICE_INBOX.md` in the workspace.
- **Status:** Current
