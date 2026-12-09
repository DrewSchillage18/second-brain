# Eversite Sales Automation - Current Brief

## Goal
Run the Automated Sales Log and AI-Powered Lead Intelligence every day as part of my normal sales work.

## Last reviewed
2026-12-08 (workspace files, Make and LIVE Airtable read on 12-05; Taskflow read on 12-08; nothing changed)

## Taskflow plan (2026-12-08)
Eight tasks are Done in Taskflow. These 15 new tasks still need to be created and placed in the Execution Order of Improve Eversite Prospecting Workflow and Automated Sales Log (26 existing + 15 new = 41 cards). Items in the order, top to bottom:
1. Phase 1, lead intelligence: Finish the AI-powered lead intelligence system; **new** master prompt formats and files-vs-paste; **new** decide the lead flow; **new** Score Validation formula in Prospects; Add a way to transfer prospects; **new** redo the Nov 30 check and approve leads; **new** close out pilot data and make the first real batch; Have Claude walk me through lead generation; **new** one-page weekly lead-research routine.
2. Phase 2, prove the live log: **new** first real note test; Link Google Calendar to Airtable; ChatGPT walk-through of Make; all activities linked to same prospect; **new** mark or remove test prospects; appointment link vs set date; **new** time zone check; Contact Attempt Number.
3. Phase 3, finish the build: voice memo feature through Follow-Up field option question (17 cards), with **new** Appointment and Follow-Up record creation before Finish Make automations, and **new** build-or-drop decision before the deletion automation.
4. Phase 4, safeguards and test: **new** failure alerts; **new** Needs Review routine; Test the Automated Sales Log; Incorporate reliability checks.
5. Phase 5, sign-off: **new** first-week watch and Make plan decision; **new** end-to-end pass; Completely Finalize the Automated Sales Log.
Not in the order: "Plan and prepare ASL and AIPLIS for tomorrow" (in progress, due 12-09). Existing order already breaks some "waiting on" links; I kept it as is.

## What works today
- **Automated Sales Log (Make scenario "Voice Inbox Processor", LIVE `6785650`, TEST `6856413`):**
  - The matching safeguard passed in TEST. Only one unambiguous full-name match writes an activity. Zero, multiple, short-name and 10+ candidate matches go to Needs Review. It never creates a prospect.
  - LIVE test on 2026-11-22: one activity created, no prospects. The 50-entry October backlog was cleared (47 archived, 2 processed, 1 to Needs Review).
  - LIVE was activated 2026-11-22: every 120 min, Mon–Sat, 09:00–21:00 America/New_York (Make Free plan, 1,000 operations a month).
  - On 2026-12-04, Make showed it active, not paused, 0 failed runs, next run 3 PM ET.
  - Airtable check 2026-12-05: Voice Inbox has 66 records, none New or Failed. The newest is the Nov 22 test note, so no real note has gone through since activation. Prospects is still 45 (newest added Nov 4).
- **AI-Powered Lead Intelligence:** two parts.
  - **Built in Airtable (LIVE base, pilot data from Oct 31 to Nov 9):** Lead Intelligence Sources (7 rules by source and trust tier), Lead Intelligence Tests (5 historic prospects scored, all Research / verify or Hold), Research Evidence (14), Research Maintenance Runs (10 pilot runs, all Needs Review for missing data), Prospecting Batches (3, all Draft and blocked for too few primary leads), Batch Leads, and Eversite Intake Staging (8 test intakes, all Validated and held). Prospects has scoring fields (Eversite Fit, Opportunity, Contactability, Capacity, Logistics, Lead Intelligence Score, Ready for Batch).
  - **No working pipeline:** the Make import step was never built, so nothing has gone from research into Prospects or a batch. On 2026-11-20 I chose the Simplify route instead: Claude researches leads against `READY_RULES.md`, I approve each lead and add it to Prospects myself.
  - 3-lead test done 2026-11-22. Nov 30 draft list: 15 Ready, 5 Hold, 4 Reject (`BATCH_2026-11-30_CALL_LIST_DRAFT.md`). Nothing approved or added to Airtable.

## What still needs work
- **Never confirmed:** my first real dictated note going through LIVE, and the first-week watch. Airtable shows no notes since Nov 22, so the empty Make history is expected.
- Nov 30 batch: final duplicate checks, rechecks, my individual approvals and outreach outcomes aren't recorded, and Nov 30 has passed.
- No installable export of the Apple Shortcut has been found; only the recovered workflow steps.
- Render services and the validator repo haven't been checked since the audit. Only matters if we go back to building the import.
- No daily routine exists yet for the lead side.

## Next milestone
Both tools in everyday use:
1. Done 2026-12-05: Voice Inbox has nothing New or Failed, and Prospects is still 45.
2. Dictate one real note and confirm the activity lands on the right prospect.
3. Choose how leads run day to day: a repeatable Claude research routine with my approval step, or build the import.
4. Stop rules for the Sales Log: turn LIVE off if Make creates a prospect, an activity goes on the wrong prospect, an entry is stuck 15+ minutes, or operations run out early.
Upgrade to a paid Make plan (every 15 min) if notes pass about 7 a day.
