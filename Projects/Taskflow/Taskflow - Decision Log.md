## Automatic backups built into the Taskflow server

- **Date:** 2026-11-17
- **Decision:** Taskflow backs up its data automatically. One program, `taskflow_server.py`, runs the app and saves backups to `Taskflow/backups/localhost/`. It saves `latest.json` within about 20 seconds of any change, keeps a dated snapshot up to every 10 minutes (newest 200 kept), and restores automatically if browser storage is wiped. Test data on 127.0.0.1 is saved separately so it can't overwrite real data.
- **Why:** Browser storage was wiped and about 16 tasks plus everything in Library (lists, notes, folders, binders) were lost with no copy to restore. I merged the app and the backup into one server so Taskflow can never run without backups.
- **Source:** Claude Code chat "Designing Taskflow" (Nov 17, 2026). A restore was tested by wiping a test tab's storage.
- **Status:** Current

## Motion with a Full / Reduced / Off setting
- **Date:** 2026-11-25
- **Decision:** Taskflow animates (view changes, ticks, counts, drag feedback and more, from the Motion Menu picks), and a Motion setting in the side menu chooses Full, Reduced or Off. If the Mac's Reduce motion setting is on, Full acts like Reduced. Drop highlights (where a dragged card will land) stay on at every level.
- **Why:** I wanted the app to feel modern, calm and polished, with a way to tone it down. Drop highlights are feedback, not decoration.
- **Source:** Claude Code chat, 2026-11-22 to 2026-11-25.
- **Status:** Current

## Project colour follows the project icon
- **Date:** 2026-11-25
- **Decision:** A project's colour (column tint, card edges, cover band, Execution Order row) is taken from its icon's colour automatically, including for new projects. An icon with no colour gives gray. A colour chosen on the project page overrides it; "No colour" turns it off.
- **Why:** I wanted every project coloured without setting each one by hand.
- **Source:** Claude Code chat, 2026-11-25.
- **Status:** Current

## Execution Order: Insert between, Unlocks and row-by-row numbers
- **Date:** 2026-11-28
- **Decision:**
  - "Insert after" is now **Insert between**. It puts the task after the chosen one and before what came next, keeps the task's other links, and shows "Inserted between ✓". Unticking undoes it.
  - A new **Unlocks** field lists the tasks that wait on this one, including those moved by Insert between. Picking one for a task new to the order puts it in Step 1; a task already in a step stays put.
  - After a plain Waiting On pick, Unlocks suggests the next tasks. Suggestions stay until ✕, and dismissed ones come back whenever Waiting On changes.
  - Cards are numbered row by row, one project at a time.
- **Why:** I wanted to connect tasks before others as easily as after them, and to read the order project by project.
- **Source:** Claude Code chat, 2026-11-28.
- **Status:** Current

## Focus button renamed Distraction-free
- **Date:** 2026-11-28
- **Decision:** The task page's Focus button is now called **Distraction-free**. It opens the task with only its title and notes and a Mark Done button.
- **Why:** "Focus" could be mistaken for a button that opens the Focus view.
- **Source:** Claude Code chat, 2026-11-28.
- **Status:** Current

## Final polish from the Polish Menu
- **Date:** 2026-11-28
- **Decision:** Taskflow gets 21 final design details picked from the Taskflow Polish Menu (https://claude.ai/artifact/XEJbGC4wRyCbmaV5Wp6dSk), including the ⌘K command menu. Dashboard view pictures appear only on hover; each animates the whole view once, then loops one part. One picture per view is still to be chosen.
- **Why:** these are the last additions before I call Taskflow's design complete.
- **Source:** Claude Code chat, 2026-11-28.
- **Status:** Current

## Big checkpoints are kept as frozen release copies
- **Date:** 2026-11-25
- **Decision:** At a big checkpoint, the whole app is copied into `Taskflow/releases/<date> <name> (v<version>)/` with a README on how to go back to it. The first is `2026-11-25 motion update (v363)`.
- **Why:** `app/` and the published Artifact both change with every edit, and the backups folder only holds data, so there was no lasting copy of a good version of the app.
- **Source:** Claude Code chat, 2026-11-25.
- **Status:** Current
