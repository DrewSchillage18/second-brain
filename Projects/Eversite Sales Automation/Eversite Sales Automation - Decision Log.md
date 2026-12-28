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

## Google Calendar events for booked appointments
- **Date:** 2026-12-13
- **Decision:**
  - A booked appointment also creates an event on my Eversite calendar: 1 hour, or all day when there's no time.
  - The event has no attendees, sends no invites, and its description is the voice note.
  - The event ID is saved in the appointment's Calendar Event ID field.
  - If Google fails, the appointment is still saved and Make's error email alerts me.
  - For this card, I had Claude make the Make edits in TEST and LIVE (Import blueprint in the editor, then a read-back). The standing rule is still that I make LIVE edits unless I ask.
- **Why:** Appointments should be on my calendar without retyping them. The saved ID makes later checks and changes possible.
- **Source:** section C2 of `MAKE_PASTE_STEPS_2026-12-09.md`; `HANDOFF_2026-12-13.md`.
- **Status:** Current. LIVE since 2026-12-13; all 3 checks passed and the card is Done (2026-12-13, 13:40). **Correction:** a dead Google sign-in doesn't just skip the event. Make won't start the run at all, so no note gets processed until I reconnect it. Make's error email is still the alert (tested; it arrived).

## Reliability checks finished; errors-only alerts; scripted tests on the test prospect
- **Date:** 2026-12-13
- **Decision:**
  - Notifications are errors only. I don't get an email when a note processes fine.
  - "Reports agree with records" is checked in the final test card. The Level 3 safeguards wait on a Someday card until the log has run live for a month.
  - Scripted test notes use the flagged test prospect Sentinel Reliability Test Services, never a real prospect.
  - The two Airtable formulas that show times (Voice Inbox Entry Name, Appointments Appointment Date) use Central time. I set the date fields' display to Central by hand.
- **Why:** An email for every note is noise and costs Make operations. A made-up call on a real prospect would land in reports and follow-up reminders. The times were showing in UTC, 6 hours ahead.
- **Source:** `ASL_RELIABILITY_CHECKS.md`, `TIMEZONE_FIX_2026-12-13.md` and `HANDOFF_2026-12-13_2.md` in the workspace.
- **Status:** Current. **Update 2026-12-13, 20:58:** I had Claude set the date fields' display to Central itself (LIVE and TEST) instead of by hand.

## Reports: fix the existing period pages, leave test records out
- **Date:** 2026-12-13
- **Decision:**
  - The Daily, Weekly, Monthly and Annual reports are the existing LIVE interface "Period Performance Reports". We fix it rather than build a new set, and retire TEST "Sales Log Reports" afterwards.
  - Test records are left out with a "Test Record?" rollup (1 or 0, from the prospect's test checkbox) on Activities, Appointments, Deals and Follow-Ups.
  - Daily and Weekly get "Pipeline health": open, due today, due tomorrow and overdue follow-ups, plus Voice Inbox Needs Review, Failed and stuck counts. The Voice Inbox counts keep test notes, because they still need clearing.
  - TEST first, then LIVE, with a backup before each change.
- **Why:** The period pages already cover the right ground. Test notes were inflating every number. The daily and Saturday routines need follow-ups and stuck notes in one place.
- **Source:** `ANALYTICS_REPORTS_PLAN_2026-12-13.md` and `HANDOFF_2026-12-13_3.md` in the workspace.
- **Status:** Current. Done and published in TEST 2026-12-13. **Update 2026-12-14, 01:31:** done and published in LIVE; TEST "Sales Log Reports" retired.
  - The booking box stays an average of each activity's booking %, renamed "Avg booking % per activity". An Airtable dashboard number can't divide one total by another, so for the true rate, divide Attributed bookings by Conversations.
  - Each Deals section adds "Won MRR" and "Won one-time revenue" (Deals rollups, filtered to Won). These replace the revenue numbers on the retired page.
  - The Sessions section stays (step G not chosen).

## Leads who asked for help come first
- **Date:** 2026-12-14
- **Decision:**
  - Every lead gets an intent tier: 1 = publicly asked for website or marketing help in the last 90 days; 2 = a clear recent trigger (new business, new location, rebrand, marketing hire, site down); 3 = good fit with an observed problem. Batches list Tier 1 first.
  - Tier 1 still has to pass every Ready rule. The opener says where I saw the request.
  - Posts I see in Facebook groups, Nextdoor and similar get pasted into the prompt. Claude never logs in to read them.
  - Marketplace requests (Upwork, Thumbtack, Bark) are Hold: platform-only, and nothing gets paid for without asking.
- **Why:** I want to call people who want Eversite's services, so the reason for the call is welcome. A web search test on 2026-12-14 for Baton Rouge and Louisiana found only agencies selling web design, not owners asking for it, so much of Tier 1 has to come from places only I can see.
- **Source:** `READY_RULES.md` ("Intent tiers"), `MASTER_PROMPTS.md` (prompt 3, "Intent search"), `WEEKLY_LEAD_ROUTINE.md` in the workspace.
- **Status:** Current. Not yet tried on a real batch.

## Claude added the Dec 16 walk-in leads to Prospects (one-time exception)
- **Date:** 2026-12-15
- **Decision:**
  - I approved all 21 Hammond–Ponchatoula route stops and asked Claude to add them to LIVE Prospects and build the batch. Claude quoted the guardrail ("only I add leads to Prospects") and I confirmed.
  - The guardrail in `GUARDRAILS.md` stays as written. Each future exception needs my explicit yes.
  - The batch is queued in walking order, not strongest reason first, because it's a route.
  - Gas stations and low-ticket retail are off walk-in routes (I turned down Johnny's Conoco and Land of Sports).
- **Why:** the leads were for a face-to-face day the next morning, and I wanted them in Prospects and batched that night.
- **Source:** `ROUTE_2026-12-16_DRAFT.md`, `PROSPECTS_FIELDS_2026-12-16.md`, `HANDOFF_2026-12-15.md` in the workspace.
- **Status:** Superseded 2026-12-28 (see below). Earlier exceptions: 12/9 (11 Baton Rouge roofers), 12/13 (Test Plumbing and 4 Baton Rouge HVAC leads).

## Claude adds approved leads to Prospects
- **Date:** 2026-12-28
- **Decision:** Once I approve a lead, Claude adds it to Prospects without asking again, after a duplicate check. Leads I send from Lead Deck aren't added twice. A lead I haven't approved is never added.
- **Why:** I want approved leads added without doing it by hand or confirming each exception.
- **Source:** `GUARDRAILS.md` rule 3 in the workspace (rewritten in the detox).
- **Status:** Current. Replaces "I add each lead by hand" in the earlier lead-flow decisions.
