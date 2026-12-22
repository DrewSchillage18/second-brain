# Design Studio - Current Brief

## Goal
Remove the guesswork between what I picture and what Claude builds. I design precisely, and Claude (or another AI tool) matches it.

**Status: Parts A and B are built and live. Part C (handoff) is next and not started.**

## Last reviewed
2026-12-21, 21:41 CT

## Where things are
- **App (private):** https://claude.ai/artifact/6N5aEWAUkghm1e3ThwgJt3
- **Code and full plan:** `~/Claude Code/Design Studio` (`PLAN.md`, `app/`, `tests/`). Not a git repository, so there is no version history of the code.
- **Visual catalog my picks came from:** https://claude.ai/artifact/KUG2bvGeEQC4wU6ttJRUSQ

## What works today
- **Part A, canvas:** frames, shapes, text, pictures, pen, layers, groups, undo, projects and automatic saving. I confirmed saving, pictures, reopening and a second browser in the live app.
- **Part B, precision:** snapping with distance tags, auto layout, exact numbers, saved colors and text styles, components, starter parts (Plain, Taskflow, Taskflow light, Eversite), canvas backgrounds, minimap and hide all panels. Claude tested it on a local copy.
- Library saving to my account is confirmed: my colors, "Circle" component and Plain styles were found there.

## What still needs work
- [ ] After refreshing the live app, check that `/` or `\` hides and shows the panels and that the minimap appears. Both were fixed on 2026-12-21 and tested only on a local copy.
- [ ] Try these in the live app: restoring an older version, installing on the Mac, and how smooth dragging 300 objects feels.
- [ ] Rename the saved color called "#2866C3" that is now #667893 (the gray-blue one).

## Next milestone
Build Part C: notes, voice, pins, reference images, strictness tags, and Send (copy, download, or Claude opens the design). **Done when** Claude builds three designs from the handoff alone and I find no wrong sizes, colors or positions in must-have parts.

After that: the capture button, then motion. The order of later ideas isn't set.

## Known limits
- Inter stands in for Eversite's font, Graphik, which is paid.
- Undo only affects the open design, not the library.
- Screen capture from an artifact app is untested. Test it before planning the capture button.

## Rules for Claude
- If an artifact app can't do something, ask me each time.
- Dealbreakers: laggy, loses work, Claude still gets it wrong, looks unpolished.
