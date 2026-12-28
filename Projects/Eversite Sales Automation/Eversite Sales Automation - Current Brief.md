# Eversite Sales Automation - Current Brief

## Goal
Run the Automated Sales Log and AI-Powered Lead Intelligence every day as part of my normal sales work.

## Rule for Claude: check Taskflow before naming a next step (temporary)
Added 2026-12-09 at Drew's request. Delete it when the Automated Sales Log project is complete.

Before you tell me the next step, or which tasks are open:
1. Open **Taskflow's Execution Order** (cloud copy: https://taskflow-b01745e3.drew-tasks-2026.workers.dev) and read the current cards. **First check that the copy you're reading is current.** On 2026-12-09, the copy in Claude's browser pane had stopped syncing: it was at revision 1438 while the cloud was at 1571, so every number Claude gave was wrong. Compare the pane's revision (`tms-sync-v1` in local storage) with the cloud's `GET /sync/rev`. If the pane is behind, read the cloud's own copy (`GET /sync`, read only) and number the cards the way Taskflow does: project row by project row, Step 1 top to bottom, then Step 2, and so on. Card numbers move whenever a task is marked Done, so read them fresh each time.
2. Name only tasks that are **unlocked**: every task they wait on is Done. Give the project section and step column as Taskflow shows them.
3. Taskflow wins. The task list in "Taskflow plan" below is the plan from 2026-12-09 and may be out of date. Never name a next step from that list, from this brief's "Next:" lines, or from memory.
4. If you can't open Taskflow, say so and ask me which task is next. Don't guess.

## Last reviewed
2026-12-17, 23:50 CT (checkpoint: first real Lead Deck batch NO Dec 18 sent to LIVE and checked; Batch Lead id bug fixed). Previous: 2026-12-15, 20:05 CT (checkpoint: Wednesday's Hammond–Ponchatoula walk-in route; 21 leads in LIVE Prospects and batched). Latest handoff: `HANDOFF_2026-12-15.md`. Previous: 2026-12-15, 00:23 CT (checkpoint: Lead Intelligence intent tiers added, Baton Rouge intent trial, handoff vault paths fixed). Previous: 2026-12-14, 01:31 CT (checkpoint: reports done and published in LIVE, TEST "Sales Log Reports" retired, first-week watch baseline set; Taskflow rev 2803). Previous: 2026-12-13, 20:58 (date fields Central, HVAC leads batched, reports fixed in TEST). Earlier handoff: `HANDOFF_2026-12-13_3.md` in the workspace. Typing **/handoff** writes a new one and runs a checkpoint.

## Taskflow plan (approved 2026-12-09)
**Done 2026-12-09:** all of this is now in Taskflow through the cloud copy (synced to Mac and iPhone). 40 open cards; links match the approved chart.
**Progress 2026-12-09:** the master prompt formats are approved (`MASTER_PROMPTS.md`). "Finish the AI-powered lead intelligence system" is finished: the checklist is sorted and the Hammond visit test passed (`ROUTE_2026-12-09_HAMMOND_TEST_DRAFT.md`). Both are ready to mark Done. Lead flow decided: keep manual approval (see [[Eversite Sales Automation - Decision Log]]). The manual step-by-step for adding approved leads to Prospects is approved (`ADD_TO_PROSPECTS_STEPS.md`; Evidence Confidence Score 100, recheck in 90 days). "Add a way to transfer prospects" is Done once one real lead goes in with it, during the Nov 30 redo. Score Validation formula field added to LIVE Prospects 2026-12-09 (`fldQYQs4F2xfeCMUF`, valid; shows "Out of range" for a bad score). Nov 30 Baton Rouge redo finished 2026-12-09: duplicates were all Clear, Drew approved 12 leads, and the first one (Superior Group) was added to Prospects and shows Cold-Call Ready. At Drew's explicit request, Claude added the other 11 approved leads to LIVE Prospects the same day, and all show Cold-Call Ready. That was a one-off; the guardrail is unchanged. Pilot data closed out 2026-12-09 (`PILOT_CLOSEOUT_2026-12-09.md`). The first real batch, "Baton Rouge Roofers — Cold Call — Dec 2026", shows Ready for review with 12 leads. Weekly lead research routine approved 2026-12-09 (`WEEKLY_LEAD_ROUTINE.md`): research on Thursday, approval and adding to Airtable on Friday, calls Monday to Wednesday, a 15-minute check on Saturday. Batch size varies by prospecting method, with no fixed target. The walk-in rule is approved and added to `READY_RULES.md`: an office or storefront with posted public hours counts as accepting walk-ins unless it says appointment-only. The Prospecting section of the Execution Order is finished. The end-to-end pass is in the Sales Log section and still waits on "Incorporate reliability checks". Sales Log time zone check done 2026-12-09 (`TIME_ZONE_CHECK_2026-12-09.md`): date-only follow-ups and all appointment dates were saved as midnight New York time, so they showed a day early in Central. Make step #33's two date mappings now read a bare date as Central time. Passed in TEST (12/15 and 12/16 show 12:00am Central), and Drew saved the same change in LIVE (read back; only those two fields changed). Royale Oak's old follow-up was corrected to 10/27. The whole Prospecting project and the time zone card are marked Done in Taskflow (cloud rev 1571). Card "See if the appointment link goes with the appointment set date or date held" was researched 2026-12-09 (`APPOINTMENT_FOLLOWUP_LINKS_2026-12-09.md`) and waits on Drew's decision. Don't take a next step from this paragraph; follow the rule at the top.

Eight tasks are Done in Taskflow. Create the 15 new tasks below, then set each one's **Waiting on** as listed. "Have Claude walk me through the lead generation process" is replaced by the weekly routine: take it out of the order (or cancel it). Result: 40 open cards. Preview drawn by Taskflow's own Execution Order: https://claude.ai/artifact/NVuHduYG3A8GQVEMmd4s2u (files in the workspace, `04-Working-State/execution-order-preview/`).

**Improve Eversite Prospecting Workflow (#1–8)**
- **New** Decide the lead flow: keep manual approval or build the import. Waits on nothing.
- **New** Add the Score Validation formula to Prospects. Waits on nothing.
- **New** Write the master prompt formats and decide paste vs attach. Waits on nothing.
- Existing: Finish the AI-powered lead intelligence system. **Add** wait: master prompt formats.
- Existing: Add a way to transfer prospects. **Add** wait: decide the lead flow (keeps Finish the AI-powered lead intelligence system).
- **New** Redo the Nov 30 Baton Rouge check, then approve leads into Prospects. Waits on: Add a way to transfer prospects; Score Validation formula.
- **New** Close out the pilot data and create the first real batch. Waits on: Nov 30 redo.
- **New** Write the one-page weekly lead research routine. Waits on: close out pilot data.

**Automated Sales Log (#9–40)**
- **New** Dictate one real note from the Shortcut and confirm it lands on the right prospect. Waits on nothing.
- **New** Check the time zone on follow-up and appointment times. Waits on nothing.
- **New** Mark or remove the test prospects. Waits on nothing.
- **New** Decide whether to build or drop the record deletion automation. Waits on nothing.
- **New** Watch the first week against the stop rules and decide if the Free Make plan is enough. Waits on: first real note.
- **New** Write the Needs Review routine and handle the Oct 27–Nov 1 entries. Waits on: first real note.
- **New** Decide and build Appointment and Follow-Up record creation from notes. Waits on: time zone check; See if the appointment link goes with the appointment set date.
- Existing: Finish Make automations. **Add** wait: Appointment and Follow-Up record creation.
- **New** Set up failure alerts (decide whether to activate the Failure Monitor). Waits on: Finish Make automations.
- Existing: Create corresponding record deletion automation. **Add** wait: build-or-drop decision.
- Existing: Test the Automated Sales Log when completely finished. **Add** waits: failure alerts; Needs Review routine.
- **New** Run one full end-to-end pass: research → approve → Prospects → call → dictate → logged. Waits on: close out pilot data (Prospecting); Incorporate reliability checks.
- Existing: Completely Finalize the Automated Sales Log. **Add** waits: first-week watch; end-to-end pass.

Not in the order: "Plan and prepare ASL and AIPLIS for tomorrow" (in progress, due 12-09). New cards have no priority yet. All other existing links stay as they are.

## What works today
- **Automated Sales Log (Make scenario "Voice Inbox Processor", LIVE `6785650`, TEST `6856413`):**
  - The matching safeguard passed in TEST. Only one unambiguous full-name match writes an activity. Zero, multiple, short-name and 10+ candidate matches go to Needs Review. It never creates a prospect.
  - LIVE test on 2026-11-22: one activity created, no prospects. The 50-entry October backlog was cleared (47 archived, 2 processed, 1 to Needs Review).
  - LIVE was activated 2026-11-22: every 120 min, Mon–Sat, 09:00–21:00 America/New_York (Make Free plan, 1,000 operations a month).
  - On 2026-12-04, Make showed it active, not paused, 0 failed runs, next run 3 PM ET.
  - Airtable check 2026-12-05: Voice Inbox has 66 records, none New or Failed. The newest is the Nov 22 test note, so no real note has gone through since activation. Prospects is still 45 (newest added Nov 4).
- **AI-Powered Lead Intelligence:** two parts.
  - **Built in Airtable (LIVE base, pilot data from Oct 31 to Nov 9):** Lead Intelligence Sources (7 rules by source and trust tier), Lead Intelligence Tests (5 historic prospects scored, all Research / verify or Hold), Research Evidence (14), Research Maintenance Runs (10 pilot runs, all Needs Review for missing data), Prospecting Batches (3, all Draft and blocked for too few primary leads), Batch Leads, and Eversite Intake Staging (8 test intakes, all Validated and held). Prospects has scoring fields (Eversite Fit, Opportunity, Contactability, Capacity, Logistics, Lead Intelligence Score, Ready for Batch).
  - **Current status — working since 2026-12-09:** 12 approved Baton Rouge roofers are in LIVE Prospects (Prospects was then 57), all Cold-Call Ready, in the batch "Baton Rouge Roofers — Cold Call — Dec 2026" (`recSAORSdSrCKW7gw`, Ready for review). The weekly routine is approved: `WEEKLY_LEAD_ROUTINE.md`. Route: Claude researches leads against `READY_RULES.md`, I approve each lead, and it goes into Prospects with `ADD_TO_PROSPECTS_STEPS.md`.
  - **History — status as of 2026-11-20 to 2026-11-30 (superseded, don't read as current):** the Make import step was never built, so nothing had gone from research into Prospects or a batch. On 2026-11-20 I chose the Simplify route instead. 3-lead test done 2026-11-22. Nov 30 draft list: 15 Ready, 5 Hold, 4 Reject (`BATCH_2026-11-30_CALL_LIST_DRAFT.md`).
- **Appointments and follow-ups from notes (card #14), LIVE since 2026-12-10, 4:31 PM CT:**
  - A booked appointment creates an Appointment (Scheduled, Needs Confirmation).
  - A follow-up creates a Follow-Up: Scheduled if it has a date, Needs Scheduling if not.
  - A repeat booking when one is already Scheduled creates nothing and adds a "Possible reschedule" note.
  - Passed in TEST with notes 2–5. LIVE matched TEST step by step.
  - LIVE has run with the new steps since 12/10, but run results can't be read on the Free plan.
  - Details: `CARD14_APPT_FOLLOWUP_CREATION_2026-12-09.md`.
- **Failure alerts, ON since 2026-12-11:**
  - Make emails me when a run fails (step A).
  - Failure Monitor 6855229 checks every 2 hours, Mon–Sat 9–9 ET (step B). A note stuck in Processing for 60+ minutes goes to Needs Review, with an alert at the top of Review Notes, and I get the email "Sales Log: a voice note got stuck".
  - Details: `FAILURE_ALERTS.md`.
- **Google Calendar events, LIVE since 2026-12-13 (11:03 AM CT):**
  - A booked appointment from a note also creates an event on my Eversite calendar: 1 hour (all day if there's no time), no attendees, no invites. The event ID is saved in the appointment's new Calendar Event ID field.
  - Passed in TEST after a start-date fix. LIVE was backed up and read back: only the 2 new steps were added.
  - Proven 2026-12-13: a wrong date is caught (TEST); a dead Google sign-in stops every run until I reconnect it, and Make emails me (TEST); a LIVE test appointment put the event on my calendar and saved its ID. Card Done. Details: section C2 of `MAKE_PASTE_STEPS_2026-12-09.md`, `FAILURE_ALERTS.md`.
- **Dictated notes in LIVE, proven 2026-12-13:** a scripted call on test prospect Sentinel Reliability Test Services became a Phone Call activity and a 12/17 follow-up, linked correctly, with nothing extra (`ASL_REMAINING.md`).
- **Reliability checks, Done 2026-12-13:** every Level 1–2 check is built or tested, including my Shortcut cancel test (`ASL_RELIABILITY_CHECKS.md`).
- **Sales Log dates:** since 2026-12-09, a bare follow-up or appointment date is saved as midnight Central (step #33 fix, `TIME_ZONE_CHECK_2026-12-09.md`). Not yet seen on a real LIVE note.

## What still needs work
- **First-week watch (Mon 12/14 to Sat 12/19):** starts with the first scheduled LIVE run, Mon 2026-12-14 at 8 AM Central. Baseline and daily checklist: `FIRST_WEEK_WATCH.md`.
  - 709 of 1,000 Make operations left until 2027-01-07 (about 200 a week); a note uses about 16–18.
  - I OK'd Claude reading LIVE records each evening this week, read only.
  - To confirm Monday: Make history shows no scheduled runs since 12/10, probably because empty checks aren't logged.
  - Also mine: check the OpenAI usage page for what the notes cost.
- **Status as of 2026-12-14, 01:31 (see [[2026-12-14]]):**
  - **Reports: done in LIVE.** The fields and page fixes are in, plus "Won MRR" and "Won one-time revenue", and the booking box is renamed "Avg booking % per activity". Published and read back. TEST "Sales Log Reports" is retired. **The reports card can be marked Done** (I'm marking it).
  - Not checked yet: the numbers on screen, and whether the LIVE "Test Record?" values match the records (Monday check).
  - **Next:** I call the 4 HVAC leads Monday. In the evening I say "Monday check" and Claude checks the run, notes, records and Test Record? values, then fills in the watch log.
  - **Update 2026-12-15, 00:24:** the Monday check hasn't run (Monday's watch row is empty). Do it Tuesday: first say whether the calls happened.
- **Wednesday 12/16 walk-in route, as of 2026-12-15, 20:05 (see [[2026-12-15]]):**
  - 21 Hammond and Ponchatoula stops are in LIVE Prospects (now about 82), all In-Person Ready, in batch "Hammond–Ponchatoula — In-Person — Dec 16 2026" (`recOxoBlyg4rqMJ0S`, Ready for review). Plus Royale Oak as a follow-up stop. Files: `ROUTE_2026-12-16_DRAFT.md`, `PROSPECTS_FIELDS_2026-12-16.md`, `HANDOFF_2026-12-15.md`.
  - **Mine Wednesday:** walk the batch in order, dictate a note after each stop with the exact Prospects name, then set the batch to Completed.
  - **Then Claude (read only):** check the notes and records and fill in `FIRST_WEEK_WATCH.md`.
  - Check: Area "Other" on DePaula, Dileo and Signature Home Lending; 12 records without a decision-maker name; John Davis & Associates may be closed.
  - **Taskflow mismatch (rev 3347):** reliability checks, Finish Make automations and Dictate one real note show Ready again, and reports Waiting, though marked Done 12/13–12/14. I need to say whether I reopened them.
- **Lead Deck, as of 2026-12-17, 23:50 (see [[2026-12-17]]):** the lead-card app (https://claude.ai/artifact/FxETkEw5ghLq2X7twv6kxz; source `lead-deck/index.html`, run steps `LEAD_DECK_RUN.md`).
  - First real batch `no1218` (New Orleans fitness & retail, Fri Dec 18) is in LIVE: Needles & Pins and Atelier Dauphine In-Person Ready; Lovell Up Pilates (Marrero, grade B) is blocked by Airtable's grade-A rule, so the batch preflight reads "Blocked — preflight incomplete".
  - **Mine:** keep Lovell Up on the Dec 18 route or drop it; does Marrero count as New Orleans; should a request's lead count be split across its business types.
  - Lovell Up's confidence is 100 in Airtable but 85 in Lead Deck (not changed).
  - Batch Lead id bug fixed 12/17 but not yet run on claude.ai; check the ids after the next Send.
  - Waiting for my OK: trim redundant plugins and stale memories, add a project CLAUDE.md and archive old handoffs, make a `/lead-batch` skill.
- **Lead Intelligence, as of 2026-12-15, 00:23 (see [[2026-12-15]]):**
  - Intent tiers are in `READY_RULES.md`, `MASTER_PROMPTS.md` (new prompt 3 "Intent search") and `WEEKLY_LEAD_ROUTINE.md`. Which files count: [[Lead Intelligence System - Which Files to Use]].
  - **Mine, every week:** save "need a website / marketing help" posts from Facebook groups, Nextdoor and Reddit and paste them into Thursday's prompt. Claude's searches found none on their own in Baton Rouge (`INTENT_2026-12-14_DRAFT.md`).
  - **Hymel Davis & Petersen** (Tier 2, Ready to call): needs the duplicate check (my OK to read LIVE Prospects), then my approval. Unconfirmed: whether the site's address is the new building.
  - `MASTER_PROMPTS.md` still says DRAFT; change it to approved if that's right.
  - Not reviewed: `AI-Powered Lead Intelligence System.pages` in Downloads (export a PDF if it's worth checking).
- **Status as of 2026-12-09, 23:12:** my 44 answers are applied. Full list in `ASL_PHASE2_STATUS_2026-12-09.md`; 13 cards are ready to mark Done (listed in [[2026-12-09]], 23:12 entry). The follow-up cleanup and the appointment/follow-up link decision are finished.
- **Status as of 2026-12-10, 15:37:** see `HANDOFF_2026-12-10.md` and `ASL_ORDER_AUDIT_2026-12-10.md` in the workspace.
- **Status as of 2026-12-10, 16:51:** card #14 and the Saturday close-out are Done (step 18 in `WEEKLY_LEAD_ROUTINE.md` approved).
- **Status as of 2026-12-11, 16:50:** failure alerts are done and ready to mark Done in Taskflow. Step A was confirmed by me. Step B (Failure Monitor 6855229) is ON, every 2 hours Mon–Sat 9–9 ET, with an email step, and was read back twice with a PASS.
- **Deals card (decided 2026-12-11, `DEALS_OPTIONS_2026-12-11.md`):**
  - The 3 deal formulas passed in TEST: Won Sale Amount and Won Eversite Revenue now come from the first-year value, and Estimated Commission is 50% of one-time fees.
  - **LIVE done 2026-12-11** with my OK. It was backed up first, and the read-back matches TEST.
  - Claude deleted the 2 TEST test records and hid Close Result and Objection in LIVE and TEST (2026-12-11).
  - The "Deal entry" view is built in LIVE and TEST. **The Deals card is Done** (Taskflow rev 1987).
  - On every line item, type Unit One-Time Price, Unit MRR and Billing Frequency; the product defaults don't fill in by themselves.
  - The Lost-deal case isn't tested yet.
- **LIVE has run since 12/10 with card #14,** but run results can't be read on the Free plan. Check Make History for red (failed) runs, then dictate the first real note.
- **TEST leftovers to delete by hand** (checked 2026-12-11 21:30; recCVg4Eo3uYp08P0 is gone): old note 2 recdIURdUvYZxxj8q and its activity reclRPmbwaFMcI4U1.
- **New Taskflow card (2026-12-10, rev 1765): "Finish Airtable cleanup leftovers".** It covers:
  - "Contact Attempt Number (old – delete)" left in LIVE
  - all 7 old fields in TEST
  - the time zone check by hand (the API can't show it)
  - Daily Entry views
  - Brownwood
- **Taskflow tidy-up (mine):**
  - Replace "Finish Make automations"' old checklist (it says Core plan).
  - Add the checklist items from audit section 4.
  - Close "Have Claude walk me through the lead generation process…" and "Plan and prepare ASL and AIPLIS for tomorrow".
- **Later:**
  - Add `SHORTCUT_REFERENCE_SHEET_PHONE.txt` as the Shortcut's first step (card in the order).
  - Face ID lock (Someday).
  - Shortcut cancel test (on the reliability checks card).
- **Prep done 2026-12-12, 00:10 (see [[2026-12-12]]):**
  - Close Result and Objection: nothing in Airtable or Make uses them (Interface pages not checked).
  - Reference sheet and test script now say a vague follow-up date becomes Needs Scheduling.
  - Reliability checks: only my Shortcut cancel test and the calendar check (inside #2) are left.
- **Status as of 2026-12-13, 13:40 (see [[2026-12-13]]):** Google Calendar, reliability checks, Finish Make and Dictate one real note are all Done (Taskflow rev 2425; paired again). Next card: "Run one full end-to-end pass" (unblocked). "Build reports" is also unblocked but shows Waiting.
- **Status as of 2026-12-13, 20:58 (see [[2026-12-13]]):**
  - **Time zones: done.** Claude set every date field's display to America/Chicago (LIVE 40 of 40, TEST 40 of 41; the one left is an "(old – delete)" field). `TIMEZONE_FIX_2026-12-13.md`.
  - **End-to-end pass (In Progress):** 4 Baton Rouge HVAC leads are in LIVE Prospects (now 61), Cold-Call Ready, in batch "Baton Rouge HVAC — Cold Call — Dec 14 2026" (`receWU1nxI5vRwcqU`). I call them Monday 12/14 and dictate; then Claude checks the LIVE records (read only, with OK).
  - **Reports:** done in LIVE 2026-12-14 (see the 01:31 status above). Plan and log: `ANALYTICS_REPORTS_PLAN_2026-12-13.md`.
- **Mine:** delete the 12/18 "Test Plumbing – Appointment" calendar event.
- **Old Google connection 12827025** in Make › Credentials: its sign-in is dead and no test needs it. Delete it.
- **Not yet added (12/10 audit ideas):** empty-note and Airplane Mode Shortcut tests, and a one-time access review. Decide whether they get a card.
- **Vault path: fixed 2026-12-14.** The vault folder is `Second Brain` again, so `~/.claude/CLAUDE.md` is right as is. The /handoff skill now points to the vault instead of the retired `~/Second Brain`.
- Scope what "use Claude instead of upgrading Make" means, if I want it.
- **Nov 30 batch leftovers:**
  - Cribbs, Burks and Anthony's need my check before approval.
  - Is Marcell an existing Eversite customer?
  - Gomez could move from Hold to Ready.
  - The J Reyes number used is (225) 439-0956.
- **Claude's browser pane** has its own Taskflow copy, stuck at revision 1438. Unpair it in Taskflow Settings › Sync, or keep reading the cloud directly.
- No installable export of the Apple Shortcut has been found; only the recovered workflow steps.
- Render services and the validator repo haven't been checked since the audit. Only matters if we go back to building the import.

## Next milestone
Both tools in everyday use:
1. Done 2026-12-05: Voice Inbox has nothing New or Failed, and Prospects is still 45.
2. Done 2026-12-13: a dictated note landed on the right prospect, with its activity and follow-up.
3. Done 2026-12-09: leads run on the weekly routine with my approval step (`WEEKLY_LEAD_ROUTINE.md`).
4. Stop rules for the Sales Log: turn LIVE off if Make creates a prospect, an activity goes on the wrong prospect, an entry is stuck 15+ minutes, or operations run out early.
Staying on the Make Free plan for now (see [[Eversite Sales Automation - Decision Log]], 2026-12-09).
