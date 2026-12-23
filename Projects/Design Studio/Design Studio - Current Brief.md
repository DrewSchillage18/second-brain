# Design Studio - Current Brief

## Goal
Remove the guesswork between what I picture and what Claude builds. I design precisely, and Claude (or another AI tool) matches it.

**Status: the editor, handoff (Parts A, B and C), capture and motion are done and live. The startup animation is a preview waiting for my OK, and I'm choosing an app icon logo. Neither is in the app yet.**

## Last reviewed
2026-12-22, 19:32 CT

## Where things are
- **App (private):** https://claude.ai/artifact/6N5aEWAUkghm1e3ThwgJt3
- **Code and full plan:** `~/Claude Code/Design Studio` (`PLAN.md`, `app/`, `tests/`). Not a git repository, so there is no version history of the code. `backups/` has a copy of the app from before each big change; the newest is `app-before-act-part-b-2026-12-22`.
- **Capture test (private, separate app):** https://claude.ai/artifact/SMJpJqUytL7R2zdBGtaRZg, code in `tests/capture/`. Installed on my Mac.
- **Visual catalog my picks came from:** https://claude.ai/artifact/KUG2bvGeEQC4wU6ttJRUSQ
- **Motion catalogs:** movements https://claude.ai/artifact/DfD8zPUnyZQ6BrNPT1NEGB and acting it out https://claude.ai/artifact/H6aSfng5ryAe39Zxypq29c
- **Startup animation:** preview https://claude.ai/artifact/QhYc6Y6GJJpoP76aBGss9p (code in `previews/startup/`) and the catalog it came from https://claude.ai/artifact/1Y2NxSmEgE8CdBsWy1g96M (`catalogs/startup/`)
- **App icon logo catalog:** https://claude.ai/artifact/LdyRNnYdR6gUT2rY97dvLr (`catalogs/logo/`)

## What works today
- **Part A, canvas:** frames, shapes, text, pictures, pen, layers, groups, undo, projects and automatic saving. I confirmed saving, pictures, reopening and a second browser in the live app.
- **Part B, precision:** snapping with distance tags, auto layout, exact numbers, saved colors and text styles, components, starter parts (Plain, Taskflow, Taskflow light, Eversite), canvas backgrounds, minimap and hide all panels. Claude tested it on a local copy.
- Library saving to my account is confirmed: my colors, "Circle" component and Plain styles were found there.
- **Part C, handoff:** notes with draggable pins and reference pictures (Note tool, `N`), dictation, strictness tags (must, preferred, optional, open), and a Send panel that lists unclear items, can send only what changed, and has three ways to send: "Have Claude open it", Copy, or Download (zip). Claude tested it on a local copy with stand-ins for my account, uploads, dictation and downloads. Confirmed in the live app: notes with pins, and "Have Claude open it". Two trial designs arrived complete, fresh Claude chats built them, and I said both look right. A detailed screen, "Taskflow test" (40 objects), also matched, which closed Part C on 2026-12-22.
- **Capture:** ⌥⇧C, a menu bar icon or the corner-brackets button opens Apple's capture bar. Each screenshot opens at true size, ready to mark up. Captures have an inbox, and blur permanently changes the picture. There's an on/off switch. It works only in the installed Mac app. I confirmed it there on 2026-12-22.
- **Motion:** ready-made movements (appear, leave, react), before and after, a timeline with steps, and "Act it out": I move, turn or resize something by hand and it plays back smoothed. "Play the rest" plays the other movements while I act. Send writes the exact timing, plus keyframes for curved paths. I confirmed each part in the app on 2026-12-22, and a build from Send of "Taskflow test" looks good by eye.

## What still needs work
- [ ] Watch the startup preview, especially for smoothness, and say what to change. Claude adds it to the app only after I approve it. (Added 2026-12-22.)
- [ ] Pick one logo in the App icon logos catalog and paste my answers into the chat. (Added 2026-12-22.)
- [ ] Say whether the off switch belongs in a new App options button at the top right. Claude chose that spot. (Added 2026-12-22.)
- [ ] Send a design with a blurred picture and check that only the blurred version goes out. Also not confirmed: that the original upload is removed after a blur. (Added 2026-12-22.)
- [ ] Paste a ⌃⇧⌘4 screenshot onto the canvas and check that it comes in at the right size. (Added 2026-12-22.)
- [ ] In the next live send, check that text in the handoff picture has the right weight. It was too bold; the fix is live but was only checked on a local copy.
- [ ] Try the rest of Part C in the live app: dictate a note, and use Copy and Download. A second send of "Test design" used one of those two, but the app doesn't record which.
- [ ] Try Copy in another AI tool. Pasting the words and picture together is untested.
- [ ] After refreshing the live app, check that `/` or `\` hides and shows the panels and that the minimap appears. Both were fixed on 2026-12-21 and tested only on a local copy.
- [ ] Try these in the live app: restoring an older version, and how smooth dragging 300 objects feels.

## Next milestone
The startup animation and the new app icon in the live app, once I approve the preview and pick a logo. Soft sounds come later. Other ideas, in no order: clickable previews, editable captures, comparing a build with its design, Claude helping inside the app, full 3D scenes, iPad and iPhone.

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
- No startup sound: an artifact app can only play audio after a click.
- Acting it out: things inside a row or column can be turned but not moved or resized, and lines can only be moved.
- A note clicked onto something inside a group attaches to the whole group. Command-click reaches the item inside.

## Rules for Claude
- If an artifact app can't do something, ask me each time.
- Dealbreakers: laggy, loses work, Claude still gets it wrong, looks unpolished.
