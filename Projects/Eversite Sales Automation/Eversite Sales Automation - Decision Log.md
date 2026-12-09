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

## Execution Order for the 15 new tasks
- **Date:** 2026-12-09
- **Decision:** Use the links in the Current Brief's "Taskflow plan" section and the preview chart (40 open cards). The one-page weekly lead research routine replaces "Have Claude walk me through the lead generation process", and the routine does not wait on finalizing the Sales Log.
- **Why:** I approved the chart Claude drew with Taskflow's own Execution Order. Links follow real dependencies, so tasks that can start now sit in Step 1.
- **Source:** [[Eversite Sales Automation - Current Brief]]; preview at https://claude.ai/artifact/NVuHduYG3A8GQVEMmd4s2u.
- **Status:** Current

## Lead flow: keep manual approval
- **Date:** 2026-12-09
- **Decision:** Keep the Simplify route. Claude researches, I approve each lead, and I add approved leads to Prospects myself. No Make import. "Add a way to transfer prospects" becomes a written step-by-step for manual entry. The 10 old import and validator items on the lead-flow card aren't needed.
- **Why:** Manual approval already works and has no live-system risk. It also saves the Free Make plan's operations. Automate only after real batches show which leads convert.
- **Source:** `LEAD_WORKFLOW_COMPARISON.md`, `AI_LEAD_INTELLIGENCE_CHECKLIST_SORT_2026-12-09.md` in the workspace.
- **Status:** Current
