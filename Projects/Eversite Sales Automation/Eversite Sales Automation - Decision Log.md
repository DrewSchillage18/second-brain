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

## Weekly lead research routine and walk-in rule
- **Date:** 2026-12-09
- **Decision:** Leads run weekly: research on Thursday, approval and adding to Airtable on Friday, calls Monday to Wednesday, a 15-minute check on Saturday. There's no fixed batch size; it depends on the prospecting method each week. Walk-in rule added to `READY_RULES.md`: an office or storefront with posted public hours counts as accepting walk-ins unless it says appointment-only.
- **Why:** It's the same steps the first real batch went through. Trade businesses never say "walk-ins welcome", so without the rule none could be Ready to visit.
- **Source:** `WEEKLY_LEAD_ROUTINE.md`, `READY_RULES.md` in the workspace.
- **Status:** Current

## Sales Log dates read as Central time
- **Date:** 2026-12-09
- **Decision:** Make step #33 reads a bare follow-up or appointment date as America/Chicago, using two formula mappings, in TEST and LIVE. The Make account's time zone stays America/New_York.
- **Why:** Bare dates were saved as midnight New York, which shows as the day before in Central. Changing the account time zone would also have shifted the LIVE schedule and every runbook start time.
- **Source:** `TIME_ZONE_CHECK_2026-12-09.md` in the workspace; backups in `03-Audit-Outputs/make-backups/`.
- **Status:** Current

## Claude checks Taskflow before naming a next step
- **Date:** 2026-12-09
- **Decision:** Before naming a next step, Claude reads Taskflow's Execution Order from the current cloud copy and names only unlocked cards. This is a temporary rule at the top of the Current Brief, removed when the Sales Log is complete.
- **Why:** Claude twice named the wrong next step: once from the brief's old plan, and once from a stale Taskflow copy in its browser pane.
- **Source:** [[Eversite Sales Automation - Current Brief]].
- **Status:** Current
