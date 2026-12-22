# Design Studio - Current Brief

## Goal
Remove the guesswork between what I picture and what Claude builds. I design precisely, and Claude (or another AI tool) matches it.

**Status: Parts A, B and C are done and live. The capture button is next; how it takes a picture is still being tested.**

## Last reviewed
2026-12-22, 02:10 CT

## Where things are
- **App (private):** https://claude.ai/artifact/6N5aEWAUkghm1e3ThwgJt3
- **Code and full plan:** `~/Claude Code/Design Studio` (`PLAN.md`, `app/`, `tests/`). Not a git repository, so there is no version history of the code. A copy of the app from before Part C is in `backups/app-partB-2026-12-21`.
- **Capture test (private, separate app):** https://claude.ai/artifact/SMJpJqUytL7R2zdBGtaRZg, code in `tests/capture/`. Installed on my Mac.
- **Visual catalog my picks came from:** https://claude.ai/artifact/KUG2bvGeEQC4wU6ttJRUSQ

## What works today
- **Part A, canvas:** frames, shapes, text, pictures, pen, layers, groups, undo, projects and automatic saving. I confirmed saving, pictures, reopening and a second browser in the live app.
- **Part B, precision:** snapping with distance tags, auto layout, exact numbers, saved colors and text styles, components, starter parts (Plain, Taskflow, Taskflow light, Eversite), canvas backgrounds, minimap and hide all panels. Claude tested it on a local copy.
- Library saving to my account is confirmed: my colors, "Circle" component and Plain styles were found there.
- **Part C, handoff:** notes with draggable pins and reference pictures (Note tool, `N`), dictation, strictness tags (must, preferred, optional, open), and a Send panel that lists unclear items, can send only what changed, and has three ways to send: "Have Claude open it", Copy, or Download (zip). Claude tested it on a local copy with stand-ins for my account, uploads, dictation and downloads. Confirmed in the live app: notes with pins, and "Have Claude open it". Two trial designs arrived complete, fresh Claude chats built them, and I said both look right. A detailed screen, "Taskflow test" (40 objects), also matched, which closed Part C on 2026-12-22.

## What still needs work
- [ ] Run Capture test: quit and reopen it, click "Open the capture bar", take a picture, then give Claude the copied results and say whether the wait felt too slow. (Added 2026-12-22.)
- [ ] In the next live send, check that text in the handoff picture has the right weight. It was too bold; the fix is live but was only checked on a local copy.
- [ ] Try the rest of Part C in the live app: dictate a note, and use Copy and Download. A second send of "Test design" used one of those two, but the app doesn't record which.
- [ ] Try Copy in another AI tool. Pasting the words and picture together is untested.
- [ ] After refreshing the live app, check that `/` or `\` hides and shows the panels and that the minimap appears. Both were fixed on 2026-12-21 and tested only on a local copy.
- [ ] Try these in the live app: restoring an older version, installing on the Mac, and how smooth dragging 300 objects feels.

## Next milestone
Find a way to capture that works. **Done when** Capture test opens the Mac's capture bar and shows the picture I took. Then Claude plans the real capture button and markup, and asks me before giving Design Studio full access to my Mac. If it fails, the fallback is a separate helper app.

After the capture button: motion. The startup animation (it gets its own decision catalog) and soft sounds are also waiting; when they happen isn't set.

## Known limits
- Dictation works in a Chrome-type browser or the main Claude window, not in the installed app's own window.
- In the pictures sent with a handoff, dashed and dotted borders look slightly different from the app.
- Inter stands in for Eversite's font, Graphik, which is paid.
- Undo only affects the open design, not the library.
- An installed artifact app can't take a screenshot itself: macOS checks `zsh`, not Claude or the app. Don't allow `zsh`.
- A note clicked onto something inside a group attaches to the whole group. Command-click reaches the item inside.

## Rules for Claude
- If an artifact app can't do something, ask me each time.
- Dealbreakers: laggy, loses work, Claude still gets it wrong, looks unpolished.
