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
- **Status:** Current for the schedule. The upgrade trigger is replaced by "Stay on the Make Free plan" (2026-12-09).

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

## Follow-ups link to the activity where they were set
- **Date:** 2026-12-09
- **Decision:** A follow-up links to the activity where it was set (convention A), the same as appointments. Appointment Set Count is `IF({Appointments Booked}, 1, 0)` in LIVE and TEST. The 22 old follow-ups were linked to their prospect's First Interaction activity.
- **Why:** Appointments already work this way, and it keeps the record of where each follow-up came from.
- **Source:** `APPOINTMENT_FOLLOWUP_LINKS_2026-12-09.md`, `ASL_PHASE2_STATUS_2026-12-09.md` in the workspace.
- **Status:** Current

## Stay on the Make Free plan
- **Date:** 2026-12-09
- **Decision:** Stay on Free. My first answer was "until I log more than about 8 notes a week, then Core", but I'd rather not upgrade now and would use Claude instead. What "use Claude" covers (for example, Claude processing notes in place of Make) isn't scoped yet.
- **Why:** Avoid spending money while volume is low. Free-plan limits: Claude can't read Make run errors, and the scenario runs every 120 minutes.
- **Source:** `ASL_QUESTIONS_2026-12-09.md` (Q3) in the workspace.
- **Status:** Current

## Sales Log scope answers (44 questions)
- **Date:** 2026-12-09
- **Decision:**
  - The record deletion automation is dropped; I delete records by hand.
  - Test prospects stay flagged.
  - Voice memos stay transcript only; saving audio waits for Sales Coaching.
  - Follow-up fields stay separate.
  - Google Calendar gets appointments only, on my Eversite calendar, with no attendees. TEST first.
  - Reports live in an Airtable Interface, TEST first, then LIVE after I review.
  - Enterprise products stay custom-quote.
  - The 9 ad-management products are Monthly Recurring.
- **Why:** These are my answers to Claude's questions; each was the simplest option that does the job.
- **Source:** `ASL_QUESTIONS_2026-12-09.md`, `ASL_PHASE2_STATUS_2026-12-09.md` in the workspace.
- **Status:** Current

## Claude writes to Taskflow only when I ask
- **Date:** 2026-12-10
- **Decision:** Claude may add cards and links in Taskflow's cloud copy when I ask in so many words. It reads the newest revision first, then reads it back after saving. I still mark cards Done myself. First use: 3 new Sales Log cards and 4 links (rev 1764 → 1765).
- **Why:** Faster than adding them by hand, and the cloud keeps the last 40 revisions, so a bad save can be undone.
- **Source:** `ASL_ORDER_AUDIT_2026-12-10.md` in the workspace.
- **Status:** Current

## Make Airtable steps need their field list
- **Date:** 2026-12-10
- **Decision:** Every new Airtable step in Make must show its field list (pick Base, then Table, and wait) before values are mapped, in TEST and LIVE.
- **Why:** #61 was saved without it, so Make sent link fields as text. Airtable refused them, and the failed run blocked every later run, because the scenario runs one at a time.
- **Source:** `CARD14_APPT_FOLLOWUP_CREATION_2026-12-09.md` in the workspace.
- **Status:** Current

## Booked appointments aren't follow-ups; undated follow-ups aren't errors
- **Date:** 2026-12-10
- **Decision:**
  - The AI step (#7) treats a booked appointment alone as no follow-up. A follow-up is still created when the note also names one, or when the appointment was only requested.
  - Step #10 no longer sends "follow-up needed, no date" to Needs Review. Those notes create a Needs Scheduling follow-up. In TEST and LIVE.
- **Why:** The old #10 check made card #14's no-date follow-up branch impossible, and it sent a correct appointment note to Needs Review because the AI also flagged a follow-up.
- **Source:** `CARD14_APPT_FOLLOWUP_CREATION_2026-12-09.md` (Step 6) in the workspace.
- **Status:** Current

## Deals are entered by hand, from line items, with 50% commission on one-time fees
- **Date:** 2026-12-11
- **Decision:**
  - I enter deals by hand in Sales / Deals when I give a quote. Make doesn't create deals.
  - Deal Status is the only status field, with these stages: Proposal Sent, Negotiation, Won, Lost, On Hold. Close Result and Objection get hidden, then deleted.
  - Won = signed or first payment. Lost = said no, or no reply for 30 days after my last follow-up. Both set Date Closed, and Lost also needs a Lost Reason. On Hold needs a Follow-Up Date.
  - The money comes from Deal Line Items. Won revenue = first-year value (one-time + 12 months recurring).
  - Estimated Commission = 50% of one-time fees, unless Commission Rate is filled in. Monthly fees don't count.
- **Why:** Prices and services are too important to leave to a voice note. Before this change, the reports read line items while the Won totals read typed amounts, so one or the other would have shown $0. The commission rule is my answer; it matches the "50% setup-fee commission" in [[Eversite Textbook]], but it isn't in writing yet (see [[Active Priorities]]).
- **Source:** `DEALS_OPTIONS_2026-12-11.md` in the workspace.
- **Status:** Current. Formulas changed in TEST (passed) and LIVE (2026-12-11, read back).

## /handoff skill writes handoffs and runs a checkpoint
- **Date:** 2026-12-11
- **Decision:** Typing /handoff writes `HANDOFF_<date>.md` in the layout of `HANDOFF_2026-12-11.md`, then runs a checkpoint automatically. The skill is saved at `~/.claude/skills/handoff/SKILL.md`.
- **Why:** So I don't have to re-explain what a handoff needs every time.
- **Source:** this chat, 2026-12-11.
- **Status:** Current
