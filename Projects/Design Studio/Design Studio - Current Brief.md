# Design Studio - Current Brief

## Goal
Remove the guesswork between what I picture and what Claude builds. I design precisely, and Claude (or another AI tool) matches it.

**Status: Parts A, B and C are built and live. Part C (handoff) isn't done until it passes the three-design test under "Next milestone".**

## Last reviewed
2026-12-21, 23:05 CT

## Where things are
- **App (private):** https://claude.ai/artifact/6N5aEWAUkghm1e3ThwgJt3
- **Code and full plan:** `~/Claude Code/Design Studio` (`PLAN.md`, `app/`, `tests/`). Not a git repository, so there is no version history of the code. A copy of the app from before Part C is in `backups/app-partB-2026-12-21`.
- **Visual catalog my picks came from:** https://claude.ai/artifact/KUG2bvGeEQC4wU6ttJRUSQ

## What works today
- **Part A, canvas:** frames, shapes, text, pictures, pen, layers, groups, undo, projects and automatic saving. I confirmed saving, pictures, reopening and a second browser in the live app.
- **Part B, precision:** snapping with distance tags, auto layout, exact numbers, saved colors and text styles, components, starter parts (Plain, Taskflow, Taskflow light, Eversite), canvas backgrounds, minimap and hide all panels. Claude tested it on a local copy.
- Library saving to my account is confirmed: my colors, "Circle" component and Plain styles were found there.
- **Part C, handoff:** notes with draggable pins and reference pictures (Note tool, `N`), dictation, strictness tags (must, preferred, optional, open), and a Send panel that lists unclear items, can send only what changed, and has three ways to send: "Have Claude open it", Copy, or Download (zip). Claude tested it on a local copy with stand-ins for my account, uploads, dictation and downloads. Confirmed in the live app: notes with pins, and "Have Claude open it". Two trial designs arrived complete, fresh Claude chats built them, and I said both look right.

## What still needs work
- [ ] Try the rest of Part C in the live app: dictate a note, and use Copy and Download. A second send of "Test design" used one of those two, but the app doesn't record which.
- [ ] Try Copy in another AI tool. Pasting the words and picture together is untested.
- [ ] After refreshing the live app, check that `/` or `\` hides and shows the panels and that the minimap appears. Both were fixed on 2026-12-21 and tested only on a local copy.
- [ ] Try these in the live app: restoring an older version, installing on the Mac, and how smooth dragging 300 objects feels.

## Next milestone
Pass Part C's test: I design and send a Taskflow screen (suggested first), a Design Studio screen and a new app, each pasted into its own new Claude chat. **Done when** Claude builds all three from the handoff alone and I find no wrong sizes, colors or positions in must-have parts.

After that: the startup animation (it gets its own decision catalog) and soft sounds, then the capture button, then motion. The order of later ideas isn't set.

## Known limits
- Dictation works in a Chrome-type browser or the main Claude window, not in the installed app's own window.
- In the pictures sent with a handoff, dashed and dotted borders look slightly different from the app.
- Inter stands in for Eversite's font, Graphik, which is paid.
- Undo only affects the open design, not the library.
- Screen capture from an artifact app is untested. Test it before planning the capture button.

## Rules for Claude
- If an artifact app can't do something, ask me each time.
- Dealbreakers: laggy, loses work, Claude still gets it wrong, looks unpolished.
