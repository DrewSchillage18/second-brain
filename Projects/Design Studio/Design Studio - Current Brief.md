# Design Studio - Current Brief

## Goal
Remove the guesswork between what I picture and what Claude builds. I design precisely, and Claude (or another AI tool) matches it.

**Status: Parts A, B and C are done and live. Capture part 1 is live too, but not yet tried in the installed Mac app.**

## Last reviewed
2026-12-22, 12:46 CT

## Where things are
- **App (private):** https://claude.ai/artifact/6N5aEWAUkghm1e3ThwgJt3
- **Code and full plan:** `~/Claude Code/Design Studio` (`PLAN.md`, `app/`, `tests/`). Not a git repository, so there is no version history of the code. A copy of the app from before Part C is in `backups/app-partB-2026-12-21`, and one from before capture is in `backups/app-before-capture-2026-12-22`.
- **Capture test (private, separate app):** https://claude.ai/artifact/SMJpJqUytL7R2zdBGtaRZg, code in `tests/capture/`. Installed on my Mac.
- **Visual catalog my picks came from:** https://claude.ai/artifact/KUG2bvGeEQC4wU6ttJRUSQ

## What works today
- **Part A, canvas:** frames, shapes, text, pictures, pen, layers, groups, undo, projects and automatic saving. I confirmed saving, pictures, reopening and a second browser in the live app.
- **Part B, precision:** snapping with distance tags, auto layout, exact numbers, saved colors and text styles, components, starter parts (Plain, Taskflow, Taskflow light, Eversite), canvas backgrounds, minimap and hide all panels. Claude tested it on a local copy.
- Library saving to my account is confirmed: my colors, "Circle" component and Plain styles were found there.
- **Part C, handoff:** notes with draggable pins and reference pictures (Note tool, `N`), dictation, strictness tags (must, preferred, optional, open), and a Send panel that lists unclear items, can send only what changed, and has three ways to send: "Have Claude open it", Copy, or Download (zip). Claude tested it on a local copy with stand-ins for my account, uploads, dictation and downloads. Confirmed in the live app: notes with pins, and "Have Claude open it". Two trial designs arrived complete, fresh Claude chats built them, and I said both look right. A detailed screen, "Taskflow test" (40 objects), also matched, which closed Part C on 2026-12-22.
- **Capture, part 1:** ⌥⇧C, a menu bar icon or the corner-brackets button opens Apple's capture bar. Each screenshot opens as its own design at true size, ready for the usual markup tools. There's an on/off switch. It works only in the installed Mac app. The method worked on my Mac in Capture test; in Design Studio, Claude tested it only with a stand-in Mac.

## What still needs work
- [ ] Try capture in the installed app: quit Capture test (same shortcut), install Design Studio as a Mac app, check that my four designs are there, leave full screen, then take a capture and leave the floating thumbnail alone. Check the size, add an arrow and a note, then try ⌥⇧C from another app. Tell Claude if anything felt slow. (Added 2026-12-22.)
- [ ] Paste a ⌃⇧⌘4 screenshot onto the canvas and check that it comes in at the right size. (Added 2026-12-22.)
- [ ] Capture part 2, not started: an inbox with clean-up of old captures, and blur that permanently changes the picture. Until then, don't send captures that show anything private. (Added 2026-12-22.)
- [ ] In the next live send, check that text in the handoff picture has the right weight. It was too bold; the fix is live but was only checked on a local copy.
- [ ] Try the rest of Part C in the live app: dictate a note, and use Copy and Download. A second send of "Test design" used one of those two, but the app doesn't record which.
- [ ] Try Copy in another AI tool. Pasting the words and picture together is untested.
- [ ] After refreshing the live app, check that `/` or `\` hides and shows the panels and that the minimap appears. Both were fixed on 2026-12-21 and tested only on a local copy.
- [ ] Try these in the live app: restoring an older version, and how smooth dragging 300 objects feels.

## Next milestone
Capture part 1 confirmed in the installed app. **Done when** my four designs show up there and a capture opens at the right size, ready to mark up. Then part 2: the inbox and blur.

After capture: motion. The startup animation (it gets its own decision catalog) and soft sounds are also waiting; when they happen isn't set.

## Known limits
- Dictation works in a Chrome-type browser or the main Claude window, not in the installed app's own window.
- In the pictures sent with a handoff, dashed and dotted borders look slightly different from the app.
- Inter stands in for Eversite's font, Graphik, which is paid.
- Undo only affects the open design, not the library.
- An installed artifact app can't take a screenshot itself: macOS checks `zsh`, not Claude or the app. Don't allow `zsh`. It opens Apple's capture bar instead.
- Claude can't ask for access while the app is in full screen. Leave with ⌃⌘F first. It probably asks again after each app update.
- Dragging the floating thumbnail away seems to stop the screenshot from saving, so the app never gets it.
- For 2 minutes after a capture starts, any new screenshot in the folder opens in Design Studio, even if I canceled the bar.
- Capture on a second monitor isn't confirmed.
- A note clicked onto something inside a group attaches to the whole group. Command-click reaches the item inside.

## Rules for Claude
- If an artifact app can't do something, ask me each time.
- Dealbreakers: laggy, loses work, Claude still gets it wrong, looks unpolished.
