# Design Studio - Current Brief

## Goal
Remove the guesswork between what I picture and what Claude builds. I design precisely, and Claude (or another AI tool) matches it.

**Status: the editor, handoff (Parts A, B and C), capture, motion, the app icon and the startup animation with my logo are done and live. So are the first six features I ranked: Copy in two clear steps, soft sounds, clickable previews, editable captures, 3D scenes, and comparing a build with its design. Claude inside the app is live and I confirmed it works. The iPad version is built and live too, but my iPad (7th generation) can't open it. The iPhone version, for looking and notes, is built from my picks and live, and I confirmed it works on my iPhone (2026-12-25). Everything on my ranked list is now built. The premium look, with a new home screen, is live since 2026-12-25 and I haven't confirmed it yet.**

## Last reviewed
2026-12-25, 13:13 CT

## Where things are
- **App (private):** https://claude.ai/artifact/6N5aEWAUkghm1e3ThwgJt3
- **Code and full plan:** `~/Claude Code/Design Studio` (`PLAN.md`, `app/`, `tests/`). Not a git repository, so there is no version history of the code. `backups/` has a copy of the app from before each big change; the newest is `app-before-premium-2026-12-25`. The live version is `1798201077-72fc`.
- **Premium look choices page (my picks are built):** https://claude.ai/artifact/8TVyuyYYYTug8H8DwjJF9A (`catalogs/premium/`). Home screen options: https://claude.ai/artifact/Jcvfb2odT2rvQjQtsLRQdL, and the picture I approved: https://claude.ai/artifact/E2ajNNwuwQ3jyASnt27RAx (both `catalogs/home/`). The code is `app/look.css`, `app/front.js` (home), `app/settings.js` (drawing and number dragging) and `app/moments.js`.
- **iPhone choices page (my picks are built):** https://claude.ai/artifact/A1H9kPRsKdhadcvUBpXBS3 (`catalogs/iphone/`). The code is `app/phone.js`, the `.phone` styles in `app/style.css`, and the note saving in `app/store.js`.
- **iPad choices page (my picks are built):** https://claude.ai/artifact/GYpLN9b19j5EYCE4T375CW (`catalogs/ipad/`). The code is `app/touch.js`, plus the touch parts of `app/app.js` and `app/style.css`.
- **"What to build next" catalog:** https://claude.ai/artifact/FjsmBxxDmA7Kju7dAhuEUk, code in `catalogs/build-next/`.
- **Soft sounds catalog:** https://claude.ai/artifact/PEtY3xG9hc9k8zPR3DGv2L, code in `catalogs/sounds/`. The app's sounds are in `app/sounds.js`.
- **Clickable previews catalog (picked):** https://claude.ai/artifact/FSgWuSgXJUhhHBES1sbE3k, code in `catalogs/previews/`. In the app they are `app/links.js` and `app/preview.js`.
- **Editable captures choices page (picked):** https://claude.ai/artifact/EUy5DjzUXaqtLX6HcYtBoZ, code in `catalogs/captures/`. In the app it is `app/pieces.js` and the "making a picture editable" part of `app/app.js`.
- **Editable captures test page:** https://claude.ai/artifact/VtWi2kjGgLuXQCAyWzR5C9, code in `tests/pieces/`. It has the first reader, without the later fixes.
- **3D scenes choices page (my picks are built):** https://claude.ai/artifact/HsqiLBnemkdKat1Df1UBKh (`catalogs/scenes/`). The lag test is in `tests/scenes/`.
- **Compare choices page (my picks are built):** https://claude.ai/artifact/XGkPHknxV1F79fvVdSrcu9 (`catalogs/compare/`). The code is in `app/compare.js` and `app/comparing.js`.
- **Claude inside the app choices page (my picks are built):** https://claude.ai/artifact/H6G9DMd43WvKKb6z7trtoa (`catalogs/claude-inside/`). The rules are in `app/ask.js`, and the box, preview and Keep are in `app/asking.js`.
- **Claude inside the app test page (12 of 12 right on 2026-12-24):** https://claude.ai/artifact/LZwoGSzuopLZ1yPjMRyMK2 (`tests/ask/`).
- **Capture test (private, separate app):** https://claude.ai/artifact/SMJpJqUytL7R2zdBGtaRZg, code in `tests/capture/`. Installed on my Mac.
- **Visual catalog my picks came from:** https://claude.ai/artifact/KUG2bvGeEQC4wU6ttJRUSQ
- **Motion catalogs:** movements https://claude.ai/artifact/DfD8zPUnyZQ6BrNPT1NEGB and acting it out https://claude.ai/artifact/H6aSfng5ryAe39Zxypq29c
- **Startup animation:** in the app as `app/startup.js`. The current version, with the logo, came from the speed page https://claude.ai/artifact/PjHxPDH3BvZZW2qAAR6zQA (`previews/logo-startup-speed/`) and the catalog https://claude.ai/artifact/VTuQTEC2DemrE6irGZFTs3 (`catalogs/logo-startup/`). The first version: preview https://claude.ai/artifact/QhYc6Y6GJJpoP76aBGss9p (`previews/startup/`), speed slider https://claude.ai/artifact/ReKHXp865HzzVrye8xupr2 (`previews/startup-speed/`) and the catalog it came from https://claude.ai/artifact/1Y2NxSmEgE8CdBsWy1g96M (`catalogs/startup/`)
- **App icon logo catalog (53 logos):** https://claude.ai/artifact/LdyRNnYdR6gUT2rY97dvLr (`catalogs/logo/`). My pick, K1, is in the app as `app/icon.js`.
- **Logo animation catalog (20 options, picked):** https://claude.ai/artifact/6Nk1efrott4KDqhHmZrBVn (`catalogs/logo-animation/`)

## What works today
- **Part A, canvas:** frames, shapes, text, pictures, pen, layers, groups, undo, projects and automatic saving. I confirmed saving, pictures, reopening, a second browser, restoring an older version and smooth dragging of 320 objects in the live app. Since 2026-12-23, clicking a design's name on the home page renames it (not for Inbox captures or deleted designs).
- **Part B, precision:** snapping with distance tags, auto layout, exact numbers, saved colors and text styles, components, starter parts (Plain, Taskflow, Taskflow light, Eversite), canvas backgrounds, minimap and hide all panels. Claude tested it on a local copy.
- **Soft sounds:** Soft tick for a snap, Small bell for saved (at most once a minute), Rising sweep for sent, Two falling notes for undo, at 70% volume. Turn them off on the home screen, in App options. Silent for redo, the second Copy step, and while dictating. I confirmed them live on 2026-12-23.
- **Clickable previews:** select something, press **Link** (or `K`) and click the screen it opens. **Play**, beside Send, runs the screens in place: R starts again, Esc stops. Each link can be instant, slide or fade, open on top, or go back. Movements play too, and the handoff lists every link. I confirmed them live on 2026-12-23.
- **Editable captures:** press **Make it editable** on any picture, then choose the whole picture or drag a box over one part. Claude turns it into words, boxes and pictures in place, marks what it wasn't sure of, and a Compare slider shows the original. I confirmed it live on 2026-12-23. Since 2026-12-25 a piece can be dragged over anything without being cut off or covered (live, not yet confirmed by me). A moved piece no longer shows the Compare slider; the small screen it came from does. A whole picture made editable still cuts pieces off at its outer edge. Moving an editable part leaves its original spot empty: the pieces are erased from the picture, and the untouched picture stays as a hidden "(original)" layer (live 2026-12-25, not yet confirmed by me). On a photo or gradient, the filled-in spot may look slightly smudged.
- **3D scenes:** press D to draw one, then fill it with screens, shapes, 3D words or .glb files, and set the view and light. Claude gets a picture, numbers and working code. 3D files stay on this Mac. I confirmed them live on 2026-12-23.
- **Compare:** beside Play. Add a screenshot of what Claude built, and the app lists what's wrong, with a slider and hold `F` to flip. Then **Copy fixes** or **Add as notes on my design**. I confirmed it live on 2026-12-24.
- **iPad version (2026-12-24, live, never tried on a real iPad):** one panel that switches between Layers, Library and Details, a swap-sides setting and a hide-everything button; fingers edit until a Pencil touches the screen; an action bar, a touch-and-hold menu and nudge arrows instead of keys. Play, Ask, movement, Send, Compare and 3D work by touch. The Mac version looks and works as before.
- **iPhone version (2026-12-25, live, confirmed by me on my iPhone):** the whole canvas with drag and pinch, and five buttons along the bottom: **Add note** (then tap an object), **Notes**, **Ask** (opinions only), **Play** and **Send**. Notes can have photos, and the note box shows sizes, colors and lettering. The phone can save only notes, never a change to a design. A phone note joins a design that is open on the Mac when I come back to it or make the next change.
- **Claude inside the app (2026-12-24, live and confirmed by me):** select something, press **Ask** in the right panel or `Q`, and say what you want. The change shows outlined with a list; untick what you don't want, then **Keep** or **Put it back**. Asking what looks off gives numbered marks and changes nothing.
- **Projects on the home screen:** tick designs (Shift ticks everything in between) and use **Move to…** to put them in another project or none. **Edit project**, then **Delete project**, deletes a project but keeps its designs under All; restore it from Deleted. I confirmed both live on 2026-12-23.
- **Layers and canvas (2026-12-23, live, not yet confirmed by me):** one button collapses or expands all layers; selecting an object opens its groups in Layers and scrolls to its row; dragging objects or a selection box to an edge scrolls the canvas; **Link arrows** in the right panel's Link section shows every link's arrow. Use ⌘D to copy: ⌥ + drag sends to Claude in the live app.
- **Panels (2026-12-23, live, not yet confirmed by me):** drag the inner edge of the left, right or Send panel to resize it, and double-click the edge to reset. With nothing selected, the right panel lists every key and gesture, with a folding Earlier versions section above. Dragging a layer near the top or bottom of the left panel scrolls the list.
- **Text boxes (2026-12-23, live, not yet confirmed by me):** double-click any text to edit it where I click, even inside groups; or press T and click it; or change the words under Lettering. Dragging a side or corner sets the width and the height follows the words. Dragging the top or bottom sets the height.
- Library saving to my account is confirmed: my colors, "Circle" component and Plain styles were found there.
- **Part C, handoff:** notes with draggable pins and reference pictures (Note tool, `N`), dictation, strictness tags (must, preferred, optional, open), and a Send panel that lists unclear items, can send only what changed, and has three ways to send: "Have Claude open it", Copy, or Download (zip). Claude tested it on a local copy with stand-ins for my account, uploads, dictation and downloads. Confirmed in the live app: notes with pins, and "Have Claude open it". Two trial designs arrived complete, fresh Claude chats built them, and I said both look right. A detailed screen, "Taskflow test" (40 objects), also matched, which closed Part C on 2026-12-22.
- **Capture:** ⌥⇧C, a menu bar icon or the corner-brackets button opens Apple's capture bar. Each screenshot opens at true size, ready to mark up. Captures have an inbox, and blur permanently changes the picture. There's an on/off switch. It works only in the installed Mac app. I confirmed it there on 2026-12-22.
- **Motion:** ready-made movements (appear, leave, react), before and after, a timeline with steps, and "Act it out": I move, turn or resize something by hand and it plays back smoothed. "Play the rest" plays the other movements while I act. Send writes the exact timing, plus keyframes for curved paths. I confirmed each part in the app on 2026-12-22, and a build from Send of "Taskflow test" looks good by eye.
- **Startup animation:** 6 seconds: a little screen is drawn, its pieces gather into the logo while my name is typed over, then the logo and name fly to the top left as the app assembles. If designs are still loading, the light keeps running along the S with "Opening your designs" below. Opening straight to a design, the logo flies to the Home button and fades out. A click or any key skips it. The App options button has On/Off and "Play it now". I said it looks great (2026-12-22).
- **Logo:** K1 "S splits the D" is the Dock icon, which I confirmed looks good. It also sits beside the Design Studio name on the home screen. Clicking it replays the startup, and pointing at the logo or name runs the light along the S once.

## What still needs work
- [x] The "Take a capture" menu stays closed until I click its button, and ⌥⇧C starts a capture. Confirmed 2026-12-22. The shortcut had been off because the app was in full screen, where Claude couldn't ask for access.
- [ ] In the installed app, check that the startup animation doesn't play when the app reloads for an update. (Added 2026-12-22.)
- [x] In Taskflow, "Pick a logo…" and "Match the app icon to the app" are off the open list. Checked 2026-12-23: 9 tasks are open.
- [x] A send with a blurred picture carries only the blurred version, and the original upload is removed from my account once I go back to the home screen. Confirmed 2026-12-22 with one picture in one design.
- [x] A pasted ⌃⇧⌘4 screenshot comes in at the right size. Confirmed 2026-12-22.
- [x] Text in the handoff picture has the right weight. Confirmed 2026-12-22.
- [x] Copy and Download in Send both work. The zip holds `handoff.md` and every picture. Confirmed 2026-12-23.
- [x] Clickable previews are built from my picks and work in the live app. Confirmed 2026-12-23.
- [x] Editable captures: choices page made, my picks pasted, built and live. 2026-12-23.
- [x] **Make it editable** works in the live app, and both editable captures tasks were sent to Taskflow as Done. Confirmed 2026-12-23. I didn't say whether I tried a busy screen, a very large capture or dark mode.
- [x] Deleting projects and moving several designs work in the live app. Confirmed 2026-12-23.
- [x] Pick one per question on the [3D scenes choices page](https://claude.ai/artifact/HsqiLBnemkdKat1Df1UBKh) and paste my answers to Claude. Built from my picks and confirmed live, per `PLAN.md`. (Added and done 2026-12-23.)
- [x] Confirm Compare works in the live app. (Added 2026-12-23, done 2026-12-24.)
- [x] Pick on the [Claude inside the app choices page](https://claude.ai/artifact/H6G9DMd43WvKKb6z7trtoa) and paste my answers to Claude. (Added and done 2026-12-24.)
- [x] Run the [Claude edits test](https://claude.ai/artifact/LZwoGSzuopLZ1yPjMRyMK2) and paste the results to Claude. (Added and done 2026-12-24.)
- [x] Claude builds the rest of Claude inside the app after the test: the box, speaking, recent requests, the preview, the list of changes and Keep. (Added and done 2026-12-24.)
- [x] Claude inside the app works. Confirmed 2026-12-24. The microphone isn't offered in the installed app's window, so the Ask box now says to use the Mac's dictation key.
- [x] Make my picks on the iPhone choices page and paste them into Claude Code. (Added 2026-12-24, done 2026-12-25.)
- [x] Try the iPhone version. I said "it works on my iPhone", and its Taskflow task is Done. (Added and done 2026-12-25.)
- [x] Make my picks on the premium look choices page. Done, built and live 2026-12-25.
- [ ] Try the premium look on my Mac and iPhone: home screen, search, opening and closing a design, the settings drawing, pulling on numbers, dragging, Send, and an empty project. Say if the project cover stacks stutter; Claude couldn't time them. **Pick up here.** (Added 2026-12-25.)
- [ ] Decide whether the New design button stays blue or turns neutral. I asked for blue only on selections and Send. (Added 2026-12-25.)
- [ ] Not checked by eye in the premium look: the new pointers, the startup animation with the new home screen, Reduce motion, and Compare's "Choose pictures" button after it was made neutral. (Added 2026-12-25.)
- [ ] Check that an iPhone note with a photo shows on the same object on my Mac, unless I already did. I confirmed the iPhone app as a whole, not this part by name. (Added 2026-12-25.)
- [x] Accept the Xcode license. The Mac's built-in Python runs again. (2026-12-27)
- [ ] Reload the live app and drag an editable piece over other things in my own design. "Claude" in the 1:02 AM capture should show in full. Claude tested this only in the local copy. (Added 2026-12-25.)
- [ ] Reload the live app, open the 3:06 AM capture and check that the Finished, History and Notes buttons are gone from their original spot. Claude tested this only in the local copy. (Added 2026-12-25.)
- [ ] Try the iPad version when I have an iPad on iPadOS 26.2 or later. Its Taskflow task stays open until then. (Added 2026-12-24.)
- [ ] Try Compare on a real build by Claude, and capture a screenshot from inside it. Neither is tested. (Added 2026-12-24.)
- [ ] Check that clicking objects in "Taskflow Changes view" feels fast in the installed app. Fixed and live 2026-12-23: about 210 ms down to 13 for a click in Layers, timed on a copy with about 2,600 objects. (Added 2026-12-23.)
- [ ] Confirm in the live app: the collapse and expand button, auto-scroll while dragging (speed, and in a big design), the Link arrows switch (now in the Link section), and selection showing in Layers. (Added 2026-12-23.)
- [ ] Confirm in the live app: dragging panel edges, the full shortcuts list, folding Earlier versions, and the left panel scrolling while I drag a layer (is the speed right?). (Added 2026-12-23.)
- [ ] Confirm in the live app: editing text with one double-click, the words box under Lettering, and dragging a text box's corner. Claude didn't test rotated text, text in rows and columns, or the After view. (Added 2026-12-23.)
- [ ] Decide whether I want a tool that adds blank columns or rows in one step, where I choose how many. Claude offered it; for now, draw boxes, select them and press ⇧A. (Added 2026-12-23.)
- [ ] Blur can say it failed after it worked, when a saved design has no contents (`imagesIn` in `store.js`). Seen only in Claude's test browser; not fixed. (Added 2026-12-23.)
- [x] Both clickable previews tasks are off Taskflow's open list, so their change to Done went through. Checked 2026-12-23.
- [ ] Decide whether to remove the snap sound. "Remove snapping sound" is a Someday task in Taskflow. (Added 2026-12-23.)
- [ ] Try the button in Send that copies the message again after **Have Claude open it**. It changed with the two-step Copy and Claude couldn't test it. (Added 2026-12-23.)
- [x] Close the old Taskflow task "Have Claude build the feature I chose". Claude marked it Done when I said to, so it no longer needs deleting. (Added 2026-12-23, done 2026-12-25.)
- [x] Dictating a note works in the live app. Confirmed 2026-12-23.
- [x] A design renamed on the home page keeps its new name after reopening. Confirmed 2026-12-23.
- [x] Copy is now two clear steps, words then picture. Both arrived in Claude and ChatGPT. Confirmed 2026-12-23.
- [x] Copy works in ChatGPT, in two pastes. Confirmed 2026-12-23.
- [x] `/` and `\` hide and show the panels and minimap together. Confirmed 2026-12-23.
- [x] Restoring an older version works, and dragging 320 objects feels very smooth. Confirmed 2026-12-23.

## Next milestone
I confirm the newest changes in the live app on my Mac: dragging editable pieces and finding their old spot empty, panels, Layers and text boxes. First comes the premium look, which is live and waits for me to try it.

## Known limits
- Claude's site needs iPadOS 26.2 or later to open the app on an iPad. My iPad (7th generation) stops at 18. Check a device's model and software version before building for it.
- Claude inside the app takes up to 250 selected objects at a time, works only in Before and can't delete anything. Recent requests stay on the device I made them on.
- Compare doesn't notice a missing shadow and can't read words, only that they look different. It needs a screenshot of the whole screen in the design's proportions.
- Copy needs two pastes in Claude Code and ChatGPT: the words, then **2. Copy the picture**. Both tools keep only the words from a joint paste, so the Send panel now walks through the two steps.
- In a clickable preview, links can't be followed with the keyboard alone, and typing into fields isn't included.
- Dictation works in a Chrome-type browser or the main Claude window, not in the installed app's own window.
- In the pictures sent with a handoff, dashed and dotted borders look slightly different from the app.
- Inter stands in for Eversite's font, Graphik, which is paid.
- Undo only affects the open design, not the library.
- An installed artifact app can't take a screenshot itself: macOS checks `zsh`, not Claude or the app. Don't allow `zsh`. It opens Apple's capture bar instead.
- Claude can't ask for access while the app is in full screen. Leave with ⌃⌘F first. Each app update needs access again, so ⌥⇧C stays off after an update until I leave full screen and click Allow.
- After a blur, the original picture stays in my account until I go back to the home screen while online. It also stays if another design or saved component uses it. The screenshot file on my Mac is never touched.
- Dragging the floating thumbnail away seems to stop the screenshot from saving, so the app never gets it.
- For 2 minutes after a capture starts, any new screenshot in the folder opens in Design Studio, even if I canceled the bar.
- Capture on a second monitor isn't confirmed.
- No startup sound: an artifact app can only play audio after a click.
- Acting it out: things inside a row or column can be turned but not moved or resized, and lines can only be moved.
- A note clicked onto something inside a group attaches to the whole group. Command-click reaches the item inside.

## Rules for Claude
- If an artifact app can't do something, ask me each time.
- Dealbreakers: laggy, loses work, Claude still gets it wrong, looks unpolished.
