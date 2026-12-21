# Weekly Review 2026-12-14

Run of the [[Weekly Tidy-up]] on Monday, December 14, 2026 at 14:50 (the Sunday 18:30 run on 2026-12-13 did not leave a review).

## Fixed automatically
- Moved last week's [[Weekly Review 2026-12-06]] from Inbox to [[Archive]] and updated both indexes.
- Nothing else needed fixing. Every folder's index lists all its notes, the Folders list in [[Vault Index]] matches the top-level folders, there are no broken links, and every daily note (2026-11-22 to 2026-12-14) is listed in [[Daily Notes]].

## Needs you
- **The 12/13 tidy-up didn't run.** There is no review for Sunday 2026-12-13. Check that the scheduled task is set up and the Mac was awake at 6:30 PM on Sundays.
- **Backup gap:** the backup log shows 24 failed runs ("backup.sh: No such file or directory") between about 2026-12-13 04:33 and 2026-12-14 14:48, so nothing was saved for roughly 34 hours. It is working again now (see Backup status). If it recurs, the likely cause is iCloud not having `.automation/backup.sh` on disk.
- **Oldest open item is now 3 weeks old:** "Quit and reopen Obsidian, then confirm today's daily note opens automatically" in [[Active Priorities]] has been open since 2026-11-22. Today's daily note exists, so this is probably done: check it off if so.
- **Other open items:** the Claude artifacts cleanup and /decision-catalog items date from 2026-12-04 (10 days); the rest were added 2026-12-05 or later. None is stale yet.
- **Current Briefs:** [[Taskflow - Current Brief]] and [[Eversite Sales Automation - Current Brief]] were both reviewed 2026-12-14. Both are current.
- **Empty note:** [[Eversite Import]] has been empty since 2026-12-10. Delete it in Obsidian if you don't need it.
- The earlier stray `Untitled.canvas` is gone; no Untitled files in the vault now.

## Inbox suggestions
- [[Eversite Import]] (empty): nothing to file. Delete it, or if you plan to paste Eversite info into it, the content belongs in the [[Eversite]] folder (follow [[Add Eversite Content]]).

## Backup status
- Last backup: 2026-12-14 14:48.
- Git status: in step with GitHub (`main...origin/main`). One unsaved change, [[2026-12-14]], which the next hourly run should save.
- Log: the errors described above under Needs you; the latest run (14:48) saved a new version and GitHub is up to date.
