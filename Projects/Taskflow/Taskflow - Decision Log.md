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

## Feature Menu picks built one section at a time
- **Date:** 2026-11-29
- **Decision:** I picked my last-round features from the Taskflow Feature Menu (https://claude.ai/artifact/7Jb6ramfqVxUGGbXKsDavk). They're built one section at a time, in menu order, and each section starts only when I say so. Before they're built:
  - Install as an app and Phone sync need my OK after a walkthrough.
  - Phone layout needs an interactive phone prototype of the whole app.
  - Sounds need a playable Sound Menu.
- **Why:** I want to check each section before the next starts, and to see the phone and sound designs before they go in.
- **Source:** Claude Code chat, 2026-11-29.
- **Status:** Current

## Smart quick add replaces Quick add
- **Date:** 2026-11-29
- **Decision:** The Dashboard's Quick add is now Smart quick add. It reads dates, times, "due …" or "by …", #project, !priority and @place, and shows them as chips before Enter. × on a chip keeps those words in the name, and the ✨ Smart chip turns the whole thing off. It also works in ⌘K and in a new task's title, but only while the task is new, so older titles never change.
- **Why:** one box that does both is simpler than switching between two, and plain typing still works the same.
- **Source:** Claude Code chat, 2026-11-29.
- **Status:** Current

## Backups go only to this Mac; the app stays open to my phone
- **Date:** 2026-11-29
- **Decision:** `taskflow_server.py` hands out and saves backups only when the connection really comes from this Mac. It checks the connecting address, which can't be faked. Other devices on the Wi‑Fi can still open the app. The server was not locked to this Mac entirely.
- **Why:** the old check trusted a name any device could fake, so anyone on my Wi‑Fi could have downloaded my backups. Locking the whole server would have stopped me using Taskflow on my phone.
- **Source:** Claude Code chat, 2026-11-29. Tested through the Mac's Wi‑Fi address: the app loads, but backups are refused.
- **Status:** Current

## View animations and project bands are complete
- **Date:** 2026-11-29
- **Decision:**
  - Each Dashboard view tile plays its picked hover picture, with Play all hidden behind "Views". No picture ever touches text.
  - Project colour bands start in the icon colour and fade lighter in Light mode or darker in Dark mode. A project's tasks use the same band.
  - Both are finished.
- **Why:** I called both complete after the last round of changes.
- **Source:** Claude Code chat, 2026-11-28 to 2026-11-29.
- **Status:** Current

## Dashboard project lists follow Execution Order
- **Date:** 2026-11-29
- **Decision:** The Dashboard's Projects section and Quick add's project menu list projects in Execution Order's order first, then the rest in the Projects view's order (pinned first). "— No project" is first in the Quick add menu. The Projects section still shows up to 5 started projects.
- **Why:** that's the order I actually work in.
- **Source:** Claude Code chat, 2026-11-29.
- **Status:** Current

## On the go is the last Feature Menu section
- **Date:** 2026-11-29
- **Decision:** Small touches (Shortcut sheet, Upcoming repeats, Sounds, Automatic carry-over) was built before On the go. On the go (Install as an app, Phone layout, Phone sync) comes after everything else.
- **Why:** I want the phone work to be the final section. Small touches didn't depend on it.
- **Source:** Claude Code chat, 2026-11-29.
- **Status:** Current

## Calendar feed and backup check stay on this Mac
- **Date:** 2026-11-29
- **Decision:** The calendar feed (`/calendar.ics`) and the backup check go through the same lock as backups, so only this Mac can read them. The app itself still opens on my phone over Wi‑Fi. Whether the feed should also reach my phone or Google Calendar is still my call.
- **Why:** the feed holds my task names and dates. A phone version needs a secret link on the Wi‑Fi, and Google Calendar needs a public link. Both send data beyond the Mac.
- **Source:** Claude Code chat, 2026-11-29. Tested over Wi‑Fi: the feed is refused while the app still loads.
- **Status:** Current

## Saved views keep placed tasks until I leave
- **Date:** 2026-11-30
- **Decision:** In every saved view, a task the view has shown stays in it until I go to another view, even after a change means it no longer matches. It also stays through a layout switch or a trip to the task's page. It resets when I leave or change the view's filters.
- **Why:** when I drop a task into "Needs scheduling" on the Planner, I want to keep adjusting its time instead of watching it disappear.
- **Source:** Claude Code chat, 2026-11-30.
- **Status:** Current

## Settings pop-up and one header order
- **Date:** 2026-11-30
- **Decision:**
  - Dark mode, Motion, Sounds and the data tools (counts, backup check, Export, Import, Reset) moved into a **Settings pop-up** opened from the bottom of the side menu.
  - Every view's header orders its buttons the same way: view options, then Filter · Sort · Save view, then export or clean-up, then ＋ New last. Titles never get squeezed; buttons wrap evenly instead.
- **Why:** I wanted the side menu and the headers to look organized. A pop-up is quicker than a full page, and it keeps my place.
- **Source:** Claude Code chat, 2026-11-30.
- **Status:** Current

## "Default" colour is White
- **Date:** 2026-11-30
- **Decision:** The icon colour once called Default is now **White**, and a White icon gives a White project band. In Dark mode White icons are pure white; in Light mode they use the text colour so they still show.
- **Why:** the colour picker said Default while the band said Gray for the same choice.
- **Source:** Claude Code chat, 2026-11-30.
- **Status:** Current

## Estimate alert counts from In Progress
- **Date:** 2026-11-30
- **Decision:** Estimates are typed freely (like 45m, 1h 20m or 1:15). When a task has been In Progress for its estimate, counted from the last time it went In Progress, Taskflow plays a sound and shows a card with Done, +15 min and +30 min, plus a desktop notification if allowed.
- **Why:** I want to know when I've spent the time I planned on a task.
- **Source:** Claude Code chat, 2026-11-30.
- **Status:** Current

## Tasks view: option A rows with E's drawer
- **Date:** 2026-12-01
- **Decision:** The Tasks table is replaced with airy rows from the Tasks Redesign Menu (https://claude.ai/artifact/McVehSpUT6tGMbX1fCri1j).
  - Each row has the name on top and soft chips underneath for Status, Priority, Project, Do Date and step, plus any property I filter by. Empty properties stay hidden.
  - The ▸ drawer (option E) holds the rest.
  - The number turns into a select box. A round tick sets Done and the row stays in place.
  - A quick add bar at the top works like the Dashboard's.
  - Saved views use the same rows. Completed keeps its table.
- **Why:** I didn't like the table's grid and borders. I compared a one-line layout with lined-up chips against two lines in real screenshots and picked two lines.
- **Source:** Claude Code chat, 2026-12-01.
- **Status:** Current

## Library top layout and project page order
- **Date:** 2026-12-01
- **Decision:** An open list or note uses option C · Cover + toolbar from the Library Top Layouts mockup (https://claude.ai/artifact/XL1ftH1xXyejSQEFYJqcsE): a chips row under the name and one rounded toolbar. On project pages, the Library section sits above Tasks.
- **Why:** one tidy toolbar instead of loose rows of buttons, and linked notes and lists are the reference I want first on a project.
- **Source:** Claude Code chat, 2026-12-01.
- **Status:** Current

## Tags describe how I'll do a task
- **Date:** 2026-11-30
- **Decision:** I use seven tags: Research, AI session, Reach out, Money, Eversite, Quick and Deep work. Projects say what a task is part of, Places say where, and Tags say how. There are no Errands or Phone call tags, because Places and Reach out already cover them. "Calls to make" uses the Reach out tag, and "Quick wins" uses the Quick tag.
- **Why:** batching similar work without keeping track of the same thing in two places.
- **Source:** Claude Code chat, 2026-11-30.
- **Status:** Current

## Page versions are backed up to this Mac
- **Date:** 2026-12-01
- **Decision:** Saved versions of my task, project and note pages are backed up by `taskflow_server.py` to `Taskflow/backups/<host>/versions.json`, plus one dated copy a day (the newest 14 kept). They're kept apart from the 10-minute data snapshots, and they come back on their own if browser storage is wiped. Only this Mac can read them, like the other backups.
- **Why:** versions live in their own browser storage, so without this a wiped browser would have lost them even though my pages came back. Keeping them out of the snapshots stops 200 snapshots from each carrying megabytes of old text.
- **Source:** Claude Code chat, 2026-12-01. Tested in the test copy: versions were removed from the browser and came back from the backup.
- **Status:** Current

## The editor toolbar is always shown, and Document mode has no block handles
- **Date:** 2026-12-01
- **Decision:**
  - The body editor's toolbar always shows in its own pinned row above the text. It no longer appears only while I'm editing, and it never covers the Expand all, Aa, Copy, History, Comments and ? buttons.
  - Insert, Layout, Review, Table and View are the last things to fold into ⋯.
  - Document mode hides the ⋮⋮ and + block handles, so it reads like a Word page. Right-click still opens the block menu.
- **Why:** the floating toolbar hid the page's tools row, and showing and hiding it felt unreliable. Document mode should look like a document, not blocks.
- **Source:** Claude Code chat, 2026-12-01. These replace my interview answers ("show the toolbar while I'm editing", "keep handles on hover").
- **Status:** Current

## Document mode types like Pages or Word
- **Date:** 2026-12-01
- **Decision:** In Document mode I type the way I would in Pages or Word, and it becomes ordinary blocks in the normal view.
  - **Typing:** /, @, [[ and : just type, with no pop-up menus. Only Word's own shortcuts work: - or * for bullets, 1. for numbers, --- for a line.
  - **Looks:** toggles are always open with no arrows, callouts read as plain paragraphs, and there are no block hints, frames or buttons.
  - **Menus:** Insert ▾ and the style menu offer only word-processor things (no toggles, callouts, columns, bookmarks, embeds or synced blocks).
- **Why:** Document mode should feel like a document, not blocks. The blocks stay underneath, so normal view is unchanged.
- **Source:** Claude Code chat, 2026-12-01.
- **Status:** Current

## One text system, with only the tools that fit each place
- **Date:** 2026-12-01
- **Decision:** Every place I type in Taskflow should work the same way: the same keys, bar, autocorrect and so on. Each place only gets the tools that make sense there. Not every place gets everything; for example, no drawings in a project description.
- **Why:** I want typing to feel the same everywhere without cluttering small places. This corrects how I first worded it ("universal bodies"). The details, per place, come from my Body Views Interview answers.
- **Source:** Claude Code chat, 2026-12-01.
- **Status:** Current

## Body views: one kind of item set everywhere, built in six steps
- **Date:** 2026-12-02
- **Decision:** I took all 15 recommendations on the Body Views Options page:
  - **Items:** one kind of item set everywhere. A view block in any page holds items, and Library lists get the same look tabs.
  - **Looks and cards:** cards look like the Tasks view.
  - **Real tasks:** they come in one at a time, and default board columns are tied to statuses.
  - **Dates and the Dashboard:** a block's dates stay off Schedule unless I switch them on. Day lists ask on a morning card. Any block can be pinned to the Dashboard.
  - **Build order:** the text system first, then the views in four steps, each started when I say so.
  - **Fresh start:** nothing is built from my old examples; every view starts empty at its defaults.
- **Why:** the recommendations matched what I described in the interview. I deleted the Disney packing list and finished the tomorrow list, so the examples no longer apply.
- **Source:** Claude Code chat, 2026-12-02. Picks saved in `Taskflow/design/body-views/picks-2026-12-02.md`.
- **Status:** Current

## Phone sync: the Mac keeps the main copy, newest edit wins
- **Date:** 2026-12-02
- **Decision:** `taskflow_server.py` keeps one main copy; the Mac and the phone merge item by item. A phone's first pairing replaces its data with the Mac's (its old data is backed up on the phone first). When both changed the same item, the newest edit wins and the older copy goes to Recently Deleted as "(older copy from a sync)". The Activity log is not synced.
- **Why:** I wanted to add and change things on the phone without losing anything, and the Activity log was too big for the phone to store (it made up about 75% of the data).
- **Source:** Claude Code chat, 2026-12-02. Confirmed working on my real iPhone.
- **Status:** Current

## Startup animation: each line rolls as soon as it has extended
- **Date:** 2026-12-03
- **Decision:** Taskflow plays a startup animation on every open, on the phone and the Mac, always in full: draw-on with straight lines, then each line rolls once as soon as it has finished extending (top barely, middle medium, bottom intense) and lands exactly on the real logo, then the logo zooms and docks into an empty logo spot. The opening sound starts at the roll and follows the Sounds setting.
- **Why:** I chose Draw-on, Wave roll and Zoom and dock from the options page, then asked for this order. Variants with stronger rolls looked "goofy"; the app's own hover ripple in a single pass per line was the keeper.
- **Source:** Claude Code chat, 2026-12-02 to 2026-12-03. Previews in `Taskflow/design/startup-combo*.html`.
- **Status:** Current

## Dark mode is the default theme
- **Date:** 2026-12-03
- **Decision:** Dark mode is the default on the desktop and phone apps, in every future version. The Mac's or phone's own light/dark setting no longer decides; only the theme switch does.
- **Why:** I asked for it, for all future app versions.
- **Source:** Claude Code chat, 2026-12-03.
- **Status:** Current

## Phone changes stay phone-only
- **Date:** 2026-12-03
- **Decision:** Changes made for the phone must not change the Mac layout. They go in rules that only apply on a narrow screen or a touch screen, and I check the Mac layout again before publishing.
- **Why:** I wanted to be sure fixing the mobile app never alters the desktop app.
- **Source:** Claude Code chat, 2026-12-03.
- **Status:** Current

## Phone layouts for Projects, Month, Planner and Timeline
- **Date:** 2026-12-03
- **Decision:** On the phone: Projects as cover cards you scroll up and down (P3); Month as a small month with a day list underneath (M2); Planner one day at a time with a week strip, keeping drag-to-plan (W2); Timeline with no names column and names inside tall two-line bars (T1 and T3 combined).
- **Why:** my picks from the options page. The Mac layouts are unchanged.
- **Source:** Claude Code chat, 2026-12-03. Options page: https://claude.ai/artifact/B53jUoLKcnURUCZjKqULP7.
- **Status:** Current

## Taskflow runs in the cloud, at $0
- **Date:** 2026-12-03
- **Decision:** Taskflow is also hosted on a free Cloudflare setup (a Worker with a small database) at https://taskflow-b01745e3.drew-tasks-2026.workers.dev. The Mac and the iPhone sync through it, so the phone works with the laptop off, and an offline copy opens with no connection. The sync key is kept in `~/.taskflow-cloud-key` on the Mac only. Hosting must stay free; paying $0 to $7 a month is the very last resort.
- **Why:** the phone only worked while the Mac was on and on the same Wi‑Fi, and I wanted to replace the Reminders app too.
- **Source:** Claude Code chat, 2026-12-03. Confirmed working: tasks flow both ways.
- **Status:** Current

## Reminders come from the cloud, and the Mac never falls back to its local server
- **Date:** 2026-12-03
- **Decision:** Push notifications (due dates, do dates, overdue, a morning summary, the weekly review and task reminders) are sent from the cloud, to the iPhone and to the Mac. The phone builds the list and uploads it, so the cloud never reads my tasks. The Mac's own server remembers the cloud link in `backups/_sync/cloud.json`, so any Mac browser joins the cloud instead of quietly syncing with the local server.
- **Why:** I wanted reminders with the laptop off, and I didn't want the Mac and the phone to drift apart by syncing with different servers.
- **Source:** Claude Code chat, 2026-12-03. Confirmed: a test notification arrived on the iPhone and on the Mac.
- **Status:** Current

## Sharing Taskflow: a clean public copy first, no accounts
- **Date:** 2026-12-03
- **Decision:** Friends and family get a separate public copy at https://taskflow-app.drew-tasks-2026.workers.dev. It starts empty, keeps each person's data in their own browser, has no accounts, sync or reminders, and has a welcome screen, a sample project, a Getting started card and a Help & guide page. Personal cloud accounts (so others get sync and push) are built only if I ask. My own copy is unchanged apart from a Help & guide button.
- **Why:** people I showed Taskflow to wanted to use it. This costs nothing and holds nobody else's data.
- **Source:** Claude Code chat, 2026-12-03.
- **Status:** Current

## The demo video is made up, with a natural Mac voice
- **Date:** 2026-12-03
- **Decision:** The tutorial video is a scripted tour on made-up example data, not a recording of my own screen, with the Mac's Ava Premium voice (126 seconds). It is built into both copies and plays from the Watch the demo button. A robotic voice was not acceptable.
- **Why:** I didn't want my own tasks on screen, and I wanted it to sound human.
- **Source:** Claude Code chat, 2026-12-03. Made with `node video/make-video.mjs`.
- **Status:** Current

## Side menu: revealed, not slid
- **Date:** 2026-12-04
- **Decision:** On the desktop the side menu never moves. Closed, it sits under the page; opening slides the page aside to uncover it, and closing slides the page back over it. The page's real width change happens after the slide.
- **Why:** my desktop app is Safari (Add to Dock). Safari didn't draw a menu moving in from off screen until it arrived, and the old version hesitated. I confirmed the new one works.
- **Source:** Claude Code chat, 2026-12-04 (versions 563 to 567).
- **Status:** Current

## A task added to a Completed project asks to reopen it; no swipe back
- **Date:** 2026-12-04
- **Decision:** Adding a task to a Completed project shows a prompt asking whether to take the project out of Completed ("Leave it" stops the prompt for that project until reload). The browser-style swipe back and forward is switched off on the Mac and the phone.
- **Why:** my final-touches list. Completed projects shouldn't quietly collect open tasks, and swipes shouldn't change pages by accident.
- **Source:** Claude Code chat, 2026-12-04 (versions 560 and 561).
- **Status:** Current

## Taskflow is complete; Notion can be deleted
- **Date:** 2026-12-04
- **Decision:** After the final touches (version 567) I call Taskflow complete. Notion was checked: its workspace is empty and on the free plan (nothing is billed), all 8 projects from the November export are in Taskflow, and the one real leftover task ("Contact Mrs. Shelley") is skipped on purpose. It is safe to delete. Keep `app/data.notion-original.js` and `app/source/` as the only Notion archive.
- **Why:** Taskflow was built to replace Notion, and nothing is left there to move.
- **Source:** Claude Code chat, 2026-12-04.
- **Status:** Current

## Each Library folder has its own ＋ New note tile
- **Date:** 2026-12-04
- **Decision:** In Library, every folder in a binder ends with its own ＋ New note tile (or ＋ New list): next to the folder's last note on the Mac, below its notes on the phone. The single tile under the last folder (version 560) is gone. A folded folder shows no tile.
- **Why:** I wanted a tile for Taskflow, Habit Tracker and Obsidian, not one at the bottom. I had read my first request wrongly.
- **Source:** Claude Code chat, 2026-12-04 (version 568). Replaces the binder-level tile from version 560.
- **Status:** Current

## The Mac server runs in the background with nohup
- **Date:** 2026-12-04
- **Decision:** `taskflow_server.py` runs in the background (`nohup python3 taskflow_server.py > ~/Library/Logs/taskflow-server.log 2>&1 &`) so no Terminal window stays open. I do not give Python Full Disk Access, so there is no start-at-login job; I start the server again after a restart.
- **Why:** I didn't want a Terminal window on screen all the time. A background job started by macOS cannot read the Documents folder without that broad permission.
- **Source:** Claude Code chat, 2026-12-04. The unused file `Taskflow/launchd/com.taskflow.server.plist` can be deleted.
- **Status:** Current

## Deletions are remembered and win over later edits
- **Date:** 2026-12-04
- **Decision:** A deleted task, project, list, note, folder, binder or place stays deleted on every device. Each delete is remembered by its id (kept for a year); restoring from Recently Deleted writes a newer marker, and the newest of delete or restore wins. A delete beats an edit of the same item made later on another device (the edited copy is lost). Each device also keeps its own last-agreed copy to merge against. Items inside a list still follow "the newest copy of the whole list wins".
- **Why:** deleted lists and notes were coming back, and then weren't being deleted on the other device. The cloud keeps only 40 saved copies, and a safety step for open tabs put deleted pages back.
- **Source:** Claude Code chat, 2026-12-04 (versions 569 and 571). Not yet confirmed on my real devices.
- **Status:** Current

## sync-taskflow is no longer needed
- **Date:** 2026-12-04
- **Decision:** I no longer use `sync-taskflow` for daily work. App changes go live with the deploy command, my data syncs through the cloud, and the pinned Taskflow artifact is only an optional old copy (it also holds a snapshot of my real tasks).
- **Why:** the cloud copy, the phone and the Mac now stay current without it.
- **Source:** Claude Code chat, 2026-12-04.
- **Status:** Current

## Quick add tasks start as Inbox
- **Date:** 2026-12-04
- **Decision:** A task made from a quick add bar (Dashboard or Tasks, Mac and phone) starts with the status Inbox. Tasks made with ＋ New or from a checklist item still start as Ready.
- **Why:** quick capture should wait in Holding to be sorted, not skip straight to Ready.
- **Source:** Claude Code chat, 2026-12-04 (version 572).
- **Status:** Current

## View tiles play only on a real hover
- **Date:** 2026-12-04
- **Decision:** The animated view tiles on the Dashboard animate and glow only when the mouse really moves onto them (3 pixels or more) or Play all is on, never because the page scrolled under a still pointer.
- **Why:** tiles playing while scrolling was distracting; Safari sends made-up pointer moves after a scroll, so those are ignored.
- **Source:** Claude Code chat, 2026-12-04 (versions 573 and 579). Not yet confirmed in the desktop app.
- **Status:** Current

## A project's icon sits beside its name
- **Date:** 2026-12-04
- **Decision:** Everywhere a project is shown, its icon sits directly left of the first line of its name, even when a long name wraps. On the task page the Project field is a two-column layout with the "✓ Completed" badge under the name.
- **Why:** the icon and name must read as one item.
- **Source:** Claude Code chat, 2026-12-04 (versions 574 to 578).
- **Status:** Current

## ADHD features: build only my picks from the ADHD Menu, with no AI
- **Date:** 2026-12-06
- **Decision:** Taskflow gets the ADHD Menu picks and nothing else: an Ideas shelf ("idea:" in quick add, ⌘K › New idea) with a cool-off before an idea can become a project (7 days, changeable in Settings), an idea count on the Dashboard, and "Make it a project" keeps the idea's note and date. "Done means" on tasks and projects, asked when a task moves to In Progress or opens in Distraction-free, checked once more ("Checked it?") before Done, and a 45-minute Finish sprint at 80% of a checklist. A soft cap on active projects (3, changeable in Settings) with Pause, Finish, Drop or "Go over anyway", and "N of 3 active" on the Dashboard. Estimates corrected from my own Estimates vs actual history. Never miss twice for repeating tasks, a Shutdown card on the Dashboard, and a phone-away nudge. All of it works on the Mac and the phone. No AI features, so no API key.
- **Why:** these come from my [[ADHD Playbook]]: park ideas instead of starting them, make finish lines visible, and limit how much is active at once. The cap is soft because my low duty score means hard rules get worked around.
- **Source:** Claude Code chat, 2026-12-06 (version 580), picks pasted from the Taskflow ADHD Menu.
- **Status:** Current

## Paused projects don't count toward the cap
- **Date:** 2026-12-06
- **Decision:** A project can be paused from its page (or from the cap dialog). Active means not paused, not completed and not a sample. A paused project keeps its tasks and shows "Paused" on the Projects board. Resuming it goes through the cap check.
- **Why:** the cap needs a way to set a project aside without finishing or deleting it. I had 16 open projects when the cap was built.
- **Source:** Claude Code chat, 2026-12-06 (version 580).
- **Status:** Current

## Sync never waits forever, and says when it's stuck
- **Date:** 2026-12-06
- **Decision:** Every cloud request has a time limit, a sync run that never finished stops blocking the next one, and an open dialog only delays taking in the other device's changes, never sending this device's own. When this device's changes haven't reached the cloud for 2 minutes, a "Not synced" button shows in the header with the reason, and clicking it retries.
- **Why:** on 2026-12-06 the Mac and phone silently stopped syncing for hours, and nothing on screen said so. The cause was the cloud database filling up (its old-copy clean-up never ran), now fixed: the cloud deletes old copies before each save and keeps 40.
- **Source:** Claude Code chat, 2026-12-06 (version 581).
- **Status:** Current

## The sprint length lives in Settings › Helpers
- **Date:** 2026-12-06
- **Decision:** Finish sprint length is a number in Settings › Helpers (45 minutes by default, 5 to 180), synced between devices. The section formerly called "ADHD helpers" is now "Helpers".
- **Why:** I asked for a way to edit the sprint time and suggested Helpers; it sits next to the other helper settings and needs no extra buttons on the task page.
- **Source:** Claude Code chat, 2026-12-06 (version 581).
- **Status:** Current

## Attachments are kept on the Mac and in the cloud
- **Date:** 2026-12-06
- **Decision:** Attached files stay in Taskflow/files on the Mac and are also copied to the cloud's file store (Cloudflare KV, free plan), so the phone can open them and attach its own. Files from the phone are capped at 25 MB; bigger files attached on the Mac stay on the Mac only. A file link carries a key for that one file, never the sync key.
- **Why:** I asked for Open and Download to work on both the Mac and the phone; before this, files existed only on the Mac, so the phone could never open them.
- **Source:** Claude Code chat, 2026-12-06 (version 583).
- **Status:** Current

## Dashboard Projects card lists every open project with tasks
- **Date:** 2026-12-12
- **Decision:** The Dashboard's Projects card lists every open project that has tasks (top 5, "All" for the rest). The order is active (not paused) first, then Execution Order, then the Projects view. It no longer skips projects with no finished task yet.
- **Why:** I said the order never changed. With only started projects shown, paused ones with a finished task jumped ahead of projects that come next in Execution Order.
- **Source:** Claude Code chat, 2026-12-12 (version 590).
- **Status:** Current

## Repeated fixes start with questions and a reproduction
- **Date:** 2026-12-12
- **Decision:** When a fix comes back as not working, Claude asks me targeted questions and reproduces the problem before changing code. Desktop bugs are checked against Safari first, because my Mac runs Safari 17 (no page transitions, and it measures CSS zoom differently).
- **Why:** Several v589 fixes were built from code alone and missed the real cause (the title height, the Planner glide-to-now, the Library card toggle, Safari's page copy).
- **Source:** Claude Code chat, 2026-12-12 (version 590).
- **Status:** Current

## No "✓ Saved" pop-up
- **Date:** 2026-12-14
- **Decision:** The "✓ Saved" pop-up next to the bell is removed. Every change still saves automatically within a moment, and the milestone check and tab icon update that ran with it still run after each save.
- **Why:** I asked to drop it if saving didn't depend on it. It was only a display.
- **Source:** Claude Code chat, 2026-12-13/14 (version 593).
- **Status:** Current

## Execution Order keeps my place
- **Date:** 2026-12-14
- **Decision:** In Execution Order the screen moves, not the card: after ↑/↓ or a drag, a project card stays at the same spot on screen (unless that would put it out of view). Dropping on a card's top half places above it, the bottom half below, with a blue line showing which. Add task, linking, opening a task and coming back, and zoom all keep the exact same view.
- **Why:** I kept losing my place while reordering and zooming.
- **Source:** Claude Code chat, 2026-12-13/14 (version 593). Tested in Chrome; not yet in my Safari desktop app.
- **Status:** Current

## The phone opens on the cloud's latest copy
- **Date:** 2026-12-15
- **Decision:** Every time Taskflow opens (or comes back to the front), it pulls the cloud's newest copy by itself. If the phone has no unsent changes, the cloud's copy is used as is. If it does, they are merged item by item, and with no agreed copy to compare against, the cloud wins a clash. Small empty fields the phone adds on load no longer count as edits.
- **Why:** I had to press Settings › "Get the cloud's full copy" every time I opened the phone app. The real cause was a crash in the sync code whenever there was nothing to send (present since about version 582).
- **Source:** Claude Code chat, 2026-12-15 (version 594). Tested with a simulated Mac, phone and cloud; deployed by me 2026-12-15; not yet tried on my real iPhone.
- **Status:** Current

## Templates are edited as a full task page
- **Date:** 2026-12-16
- **Decision:** A template is made and edited on a task page in "template mode": every task field is shown, in the same order as task menus. Leaving the page any way without saving throws the changes away. Templates also keep Waiting On, Done means and Unlocks.
- **Why:** I wanted to see and edit every field when making a template, and to edit existing templates. The old small Save template dialog showed only some fields.
- **Source:** Claude Code chat, 2026-12-16 (version 595). Tested in the test copy.
- **Status:** Current

## Recently Deleted keeps sync copies for 7 days, newest only, and stays small enough for Safari
- **Date:** 2026-12-16
- **Decision:** Older copies that a sync replaces ("(older copy from a sync)") stay in Recently Deleted for 7 days, and only the newest one per item is kept. When a device takes the cloud's copy, it clears old sync copies before saving. If the cloud refuses a smaller copy, the app sends it anyway when no real tasks, pages or projects are missing.
- **Why:** Safari stores only about 2.5 million characters per site. 300 sync copies pushed my data over that, so saves failed silently, and every open on the Mac and iPhone paused sync until I pressed Cancel.
- **Source:** Claude Code chat, 2026-12-16 (versions 595 to 597). Tested with a simulated cloud and Safari's storage limit; deployed by me and confirmed on my real Mac and iPhone the same day.
- **Status:** Current

## Distraction-free gradient: three-colour mesh
- **Date:** 2026-12-17
- **Decision:** Distraction-free uses option C from the gradient catalog: the blue (#2F7DE1) and green (#14A38B) glows plus the blend colour (#2290B6) as a third, all slowly orbiting so the screen gets an even, gentle tint. They stay still when Motion is Reduced or Off.
- **Why:** my pick from six options (Horizon, Aurora, Three-colour mesh, Corner light, Edge frame, Focus breath) in the catalog https://claude.ai/artifact/MVgPVLTQePTD97WSPG3LbA, keeping the current colours.
- **Source:** Claude Code chat, 2026-12-17 (version 603). Tested in the test copy (Chrome); deployed to both sites.
- **Status:** Current

## Places: fixed colours by kind
- **Date:** 2026-12-18
- **Decision:** Locations are always green and Contexts always blue, everywhere a place icon shows. There is no colour picker, and any colour saved earlier is ignored.
- **Why:** when I said "remove the colors" (v604), I meant the option to change them, not the colours themselves.
- **Source:** Claude Code chat, 2026-12-18 (version 605). Tested in the test copy (Chrome); deployed to both sites.
- **Status:** Current

## Execution Order zoom stays; arrows glide into place after it
- **Date:** 2026-12-18
- **Decision:** The v604 zoom (real CSS zoom, everything scaling together) is how zoom works. After a zoom ends, the arrows are redrawn once the zoom has settled and glide into place over about a quarter of a second.
- **Why:** the zoom felt right, but the arrows were left up to 25 px off and had to be readjusted by hand.
- **Source:** Claude Code chat, 2026-12-18 (versions 604 and 605). Tested in the test copy (Chrome); deployed to both sites.
- **Status:** Current

## Insights charts show one light peek
- **Date:** 2026-12-18
- **Decision:** Hovering a chart mark in Insights shows only Insights' own instant light grey peek. The app-wide dark tooltip skips Insights charts.
- **Why:** both used to show, the light one first and then the dark one, which was distracting.
- **Source:** Claude Code chat, 2026-12-18 (version 605). Tested in the test copy (Chrome); deployed to both sites.
- **Status:** Current

## Timed repeating tasks preview in their time slot
- **Date:** 2026-12-18
- **Decision:** The upcoming repeats of a repeating task with a set time sit in their time slot in the Planner, not in All day. On the Timeline, which has day columns, they show as faint diamonds on the task's own row.
- **Why:** a task that happens at the same time every day belongs in that slot.
- **Source:** Claude Code chat, 2026-12-18 (version 605). Tested in the test copy (Chrome, desktop and phone width); deployed to both sites.
- **Status:** Current

## The Taskflow server runs as a login item
- **Date:** 2026-12-20
- **Decision:** A macOS login item (`com.drew.taskflow-server`) runs `taskflow_server.py`, starting at login and restarting it if it stops. Python.app from Apple's command line tools has Full Disk Access so it can read the Taskflow folder in Documents.
- **Why:** started from a Claude Terminal tab, the server stopped whenever the Claude app closed or the Mac restarted, and Taskflow showed "Can't Connect to the Server". This replaces my earlier choice not to grant Python Full Disk Access.
- **Source:** Claude Code chat, 2026-12-20. Checked serving v605 through the login item; a real restart not yet tested.
- **Status:** Current

## Changes deploy automatically
- **Date:** 2026-12-21
- **Decision:** once Claude has built and tested a Taskflow change on the test copy, it deploys both sites (cloud and share) and checks they serve the new version, without asking "Deploy both?" first.
- **Why:** I didn't want to click a button after every change. This also makes the "Make a deploy command button" Someday task unnecessary. Note: the shared copy (taskflow-app) gets every change too, on its users' next open.
- **Source:** Claude Code chat, 2026-12-21 (first used for v615).
- **Update 2026-12-22:** the rule is now also in my global Claude instructions (`~/.claude/CLAUDE.md`, "Taskflow deploys"), so sessions started in other folders follow it. Deploys run in a Terminal tab because the sandbox blocks them.
- **Status:** Current

## Someday review picks
- **Date:** 2026-12-22
- **Decision:** build now: project band soft blend, Wide/Normal setting, Default category (new tasks only), Timeline Day with red overlaps, Execution Order List (arcs on the left) and Projects (same chart, project cards), Timer (floating pill, all four modes, sound + notice + push), Split screen (desktop only, all three ways in, draggable divider), Voice quick add (one Shortcut for Control Center, Siri, Action button and widget; check first; no mic in the app), /taskflow-project skill, Delegate to Claude (Claude column + Send to Claude button; Research, Session or Plan; review column + push + result in notes). Side task nudge later, after a character interview.
- **Why:** my answers in the Someday catalog.
- **Source:** Claude Code chat, 2026-12-22. Built so far: v617–v622.
- **Status:** Current

## Delegated Claude work runs on my Mac
- **Date:** 2026-12-22
- **Decision:** Delegate to Claude does Research, Plan and Claude Code sessions on my Mac with my Claude plan, not in the cloud with an API key.
- **Why:** no extra account or cost, one path for all three, and the data stays private. Tasks sent while the Mac is off wait until it's on; cloud research can be added later.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current

## Project links in the Projects subview come from tasks
- **Date:** 2026-12-22
- **Decision:** in Execution Order › Projects, a project waits on another when one of its open tasks waits on an open task in that project; projects that wait on each other show "(loop)" instead of a backwards arrow.
- **Why:** projects have no Waiting On field of their own; this needs no new data.
- **Source:** Claude Code chat, 2026-12-22 (v621).
- **Status:** Current

## Split screen's right side is a second copy of Taskflow
- **Date:** 2026-12-22
- **Decision:** the right side of Split screen is a second copy of Taskflow in a frame. It shows no side menu, startup animation, Timer pill or reminders, and does no syncing. Its edits reach the left side the way another tab's do, and the left side syncs them.
- **Why:** any page or view works on either side with no new drawing code; one side doing sync, reminders and push means nothing happens twice.
- **Source:** Claude Code chat, 2026-12-22 (v623).
- **Update 2026-12-23:** split screen stays desktop only (off on touch devices at any width, v635), and its menu matches the side menu's icons, colors and order (v635–v638).
- **Status:** Current

## Claude writes into Taskflow through a cloud inbox
- **Date:** 2026-12-22
- **Decision:** Claude never edits the synced data. It leaves small changes (add tasks, add to a task's notes, change a status) in an inbox on the cloud, and the next device that syncs makes them as ordinary edits. Changes can't delete anything, each runs once, and they expire after 7 days.
- **Why:** devices send whole copies, so a direct edit could be undone by the next sync or undo mine; this way the normal sync and merge do the work.
- **Source:** Claude Code chat, 2026-12-22 (v625–626).
- **Status:** Current

## Delegated Sessions may edit files and run commands
- **Date:** 2026-12-22
- **Decision:** a delegated "Session" runs unattended on my Mac and may edit files and run commands. Its instructions still say no deploying, publishing, pushing or messaging; those are left for me.
- **Why:** more useful than edits only (it can test); I chose it over the "edit files only" recommendation.
- **Source:** Claude Code chat, 2026-12-22 (v627).
- **Update 2026-12-23:** Taskflow changes are now the exception to "no deploying". When a delegated Session changes the app, the Mac raises the version, rebuilds both upload folders, runs the checks, deploys both sites and confirms they're live, with no click from me. If a check fails, the session doesn't finish, or Claude holds it back, nothing goes live and the task's notes say why. Publishing, pushing and messaging are still left for me.
- **Update 2026-12-27:** when I send Claude a task, it gets done. A Session may do everything the task itself asks for, also outside its folder, and it can now change this vault. It deploys, publishes, pushes, messages or deletes for good only when the task says to. Payments and passwords stay with me. If something is blocked, it does the rest and names the one step I have to do. Why: the My Cross rename came back undone because Sessions had to stay in their folder.
- **Status:** Current

## Flo: the side task nudge is a robot in the Claude app
- **Date:** 2026-12-22
- **Decision:** the side task nudge is "Flo", a little robot (antenna light) in a band above the Claude app's prompt. It speaks calmly ("While you wait: …") but moves a lot (waves, cheers on Done, shrugs on Skip). It shows once Claude has worked 20 seconds and leaves when Claude finishes. It picks quick tasks (Estimate 15 min or less, most urgent first), then pinned ones, never ✦ Claude, Waiting or Someday. All four extras: Skip remembers for the day, Done counts normally, soft sound, Snooze 1 hour. It's installed for every session.
- **Why:** my picks in the Side task nudge catalog. The Claude app is the only place that reliably knows when Claude is working; short replies shouldn't make it flash.
- **Source:** Claude Code chat, 2026-12-22 (catalog [Side task nudge](https://claude.ai/artifact/KiC5JpvyFBMV3N87DzLL3b)).
- **Status:** Current

## Claude can add Library notes through the inbox
- **Date:** 2026-12-22
- **Decision:** the cloud inbox gained a fourth kind of change, a new Library note (v628), used first for the audit checklist.
- **Why:** I asked for the audit checklist as a note in Taskflow; the inbox could only touch tasks.
- **Source:** Claude Code chat, 2026-12-22 (v628).
- **Status:** Current

## The Lead Deck icon is one color
- **Date:** 2026-12-23
- **Decision:** the Lead Deck icon is a one-color line icon that takes the picked color (v632). My Lead Deck project and its icon stay `#1C2A36`.
- **Why:** the first version (v631) had fixed colors and didn't fit in with the other icons. `#1C2A36` is the color of Lead Deck's top bar.
- **Source:** Claude Code chat, 2026-12-23.
- **Status:** Current

## Very dark icon colors show lighter in dark mode
- **Date:** 2026-12-25
- **Decision:** in dark mode only, Taskflow shows very dark icon colors (v649) and project colors (v650) a bit lighter. The saved color stays as picked.
- **Why:** `#1C2A36` was too faint to see on the dark background.
- **Source:** Claude Code chat, 2026-12-25.
- **Status:** Reversed 2026-12-25 (v655). I liked the dark icons how they were before, so very dark colors show as picked.

## Pin and Send to Claude live in the task page's ⋯ menu
- **Date:** 2026-12-25
- **Decision:** on the task page, Pin and Send to Claude sit in the ⋯ menu under Template (v651), and the top bar shows only ⋯ and Save Task. At Full width every button still shows in the bar.
- **Why:** it's how I drew it in Design Studio. The handoff didn't show the order of the last two, so Claude put Pin first.
- **Source:** Design Studio handoff "Capture Dec 25, 1:48 AM", Claude Code chat, 2026-12-25.
- **Status:** Current

## Workshop: one place to send changes and questions to Claude
- **Decision:** Workshop (v639) is a side menu view on my copy only, built from my catalog picks (the first option on questions 1 to 15) and not from Design Studio. Changes and questions stay apart from each other and from tasks. One session does a whole batch, good changes go live even if one fails, and unclear ones come back to Holding with a question. Finished entries are deleted after 90 days.
- **Why:** I want to stop matching Claude's report to each line and copying lines between sections. Other people shouldn't be able to send changes to an AI.
- **Source:** Claude Code chat, 2026-12-23 (catalog `Taskflow/design/changes-view-catalog.html`).
- **Status:** Current, except the look: see the next entry.

## Workshop's look follows my Design Studio handoff
- **Decision:** Workshop's look (v641) follows my Design Studio handoff "Taskflow Changes view". This replaces "not from Design Studio" in the entry above; what Workshop does stays the same. Where the handoff showed several options, Claude used my saved catalog picks: versions beside the title, and two separate buttons for Finished and History.
- **Why:** I sent the handoff and asked Claude to build from it.
- **Source:** Claude Code chat, 2026-12-24.
- **Status:** Current

## "New version ready" button
- **Decision:** Taskflow shows a "New version ready" button in the top bar ("Update" on the phone) when a newer version is live. One tap saves and reloads. Both sites have it (v642).
- **Why:** Workshop batches go live by themselves, so an open window could stay on an old version without my knowing.
- **Source:** Claude Code chat, 2026-12-24.
- **Status:** Current

## Relay: sending tasks to Claude from Status
- **Decision:** the third tab in Status is called Relay. Equal columns for Delegate, Research, Learning and the next batch; two-line cards; Needs detail and Someday are small tags, not groups. A batch uses one Claude run for each kind of work: Haiku for Quick answers and Plans, Sonnet for Research, Opus for Sessions, with my Effort Optimizer on Auto. The daily limit starts at 300,000 tokens and only warns. Results are a list with a reader.
- **Why:** I want one place to hand tasks to Claude and check what comes back, using as few tokens as possible.
- **Source:** Claude Code chat, 2026-12-24 (catalog `Taskflow/design/claude-subview-catalog.html`).
- **Status:** Current

## Claude runs on the Mac skip connectors
- **Decision:** Delegate and Workshop runs don't load my connectors.
- **Why:** loading them made one tiny question re-read about 1,025,000 tokens instead of 27,000, and those runs couldn't use them anyway.
- **Source:** Claude Code chat, 2026-12-23.
- **Status:** Current

## Workshop notes: a side panel
- **Decision:** Workshop gets a free notes area for loose thoughts, standing notes and testing notes.
  - **Where:** one set of notes, the same on Plan, Check and Reports. A Notes button in the title row opens a panel beside the entries, and it stays open when I change tabs.
  - **What Claude reads:** each note is its own card with a "Claude reads this" switch, off by default. When a batch runs, Claude reads only the notes switched on.
  - **iPhone:** the Notes button opens a sheet over the page.
  - **Not chosen:** a notes row above the entries, two writing boxes, a note on each entry, and links to Library notes.
- **Why:** both stay in view, so I can write while I test, and a loose thought can't be mistaken for a request.
- **Source:** Claude Code chat, 2026-12-25 (catalog `Taskflow/design/workshop-notes/index.html`).
- **Status:** Current (built in v653, 2026-12-25)

## Workshop's second line
- **Decision:** the Now and Next versions sit on the left of the Plan, Check and Reports line, and Finished, History and Notes on the right (v654). This replaces "versions beside the title" in "Workshop's look follows my Design Studio handoff". The Notes button keeps its count. The arrow button beside Send batch is the same height as it. Now and Next line up with the three buttons (v656), not lower as in the design file. Plan, Check and Reports sit higher than that line, between it and the title (v658, from my handoff "Capture Dec 25, 4:00 AM"); this replaces lining them up with the buttons (v657).
- **Why:** I laid it out this way in Design Studio and chose the whole layout, not only the three buttons that were sent.
- **Source:** Claude Code chat, 2026-12-25 (Design Studio handoff "Capture Dec 25, 3:06 AM").
- **Status:** Current (built in v654, 2026-12-25)

## Premium look: looks only
- **Date:** 2026-12-26
- **Decision:** the premium restyle changes only how Taskflow looks. The setup and layout stay as they are.
- **Why:** I don't want to change anything with the setup or layout.
- **Source:** Claude Code chat, 2026-12-26.
- **Status:** Current

## Taskflow's look: Brand light
- **Date:** 2026-12-27
- **Decision:** Taskflow uses the Brand light look, with a matching light mode: near-black (or pale blue-white), with the logo's blue to green along the edges of boxes and the New button. Status and priority labels are a soft tint of their own color. Page title icons get a soft fill of their own color. The glow on titles, icons and the logo stays, and so does JetBrains Mono. Boxes lift, glow and get the spinning color ring under the pointer, as before v664. The Dashboard's small charts have a soft fill.
- **Why:** I picked these on the Taskflow premium finish page. I also picked a quieter hover there, then undid it the same day because I liked the app better before it.
- **Source:** Claude Code chats, 2026-12-27.
- **Status:** Current (built in v664, old hover back in v665, 2026-12-27)

## Research goes to ChatGPT, the rest to Claude
- **Date:** 2026-12-29
- **Decision:**
  - ChatGPT does Workshop's questions, Relay's Quick answer and Research, and Research from a task's own page. Claude does Plan, Session and Workshop's changes. This replaces the parts of the earlier Delegate, Workshop and Relay decisions that gave this work to Claude.
  - ChatGPT models: Luna, Sol and Astra. Quick answer starts on Luna, Research on Sol. Workshop's model is picked when sending. The thinking level is set automatically.
  - If ChatGPT can't do a job, it comes back with the reason. Claude never takes over.
  - The statuses are "✦ AI" and "AI review", with a ChatGPT or Claude tag on the card. Each AI has its own daily limit.
  - For Workshop questions ChatGPT may read the Taskflow folder, Claude's saved memory about Taskflow, and the vault within its current limits (not Eversite Sales Automation).
- **Why:** I want research done by ChatGPT, with planning, sessions and changes left to Claude.
- **Source:** Claude Code chat, 2026-12-29.
- **Status:** Current (built in v669, 2026-12-29)
