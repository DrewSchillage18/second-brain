# Design Studio - Decision Log

Full details are in `~/Claude Code/Design Studio/PLAN.md`.

## Artifact first, installable as a Mac app
- **Date:** 2026-12-21
- **Decision:** Build Design Studio as a private Claude artifact that can be installed as a Mac app. If something can't be done that way, Claude stops and asks me.
- **Source:** Claude Code interview, `PLAN.md`.
- **Status:** Current

## Build order: editor and handoff, then capture, then motion
- **Date:** 2026-12-21
- **Decision:** The first version is the 2D editor and handoff, in three parts: A (canvas), B (precision), C (handoff). The capture button and motion come after.
- **Why:** Each part can be used and tested before the next starts.
- **Source:** `PLAN.md`.
- **Status:** Current. A, B and C are done. On 2026-12-22 I accepted one detailed screen, "Taskflow test", in place of C's three-design test. Capture and motion are done too (2026-12-22).

## The look
- **Date:** 2026-12-21
- **Decision:** Graphite, dark by default with a light switch, blue `#2F7DE1`, Inter, layers left, settings right, tools at the bottom center, dots by default (grid and plain also available).
- **Source:** My visual catalog picks.
- **Status:** Partly replaced on 2026-12-25 by "Premium look" below: the material, where blue is used and the home screen. The rest still holds.

## Real web elements, no canvas library
- **Date:** 2026-12-21
- **Decision:** Objects are real web elements, not a painted picture. Add a canvas library only if smoothness fails.
- **Why:** Measurements and styles come straight from the design, and auto layout and motion can use what browsers already do.
- **Source:** `PLAN.md`.
- **Status:** Current. On a local copy, 300 objects cost about 1 ms of work per drag movement. On 2026-12-23 I dragged 320 objects in the live app and it felt very smooth.

## Saved styles belong to a project; component copies keep their own content
- **Date:** 2026-12-21
- **Decision:** Each project has its own colors, text styles and components. Updating a component changes every copy, but each copy keeps its own words, pictures, colors and hidden parts.
- **Why:** Per-project styles are in the plan. Claude chose the rule for copies while building Part B.
- **Source:** `PLAN.md` and the Part B build.
- **Status:** Current

## Either slash hides the panels
- **Date:** 2026-12-21
- **Decision:** Both `/` and `\` hide or show all panels, except while typing text or a name.
- **Why:** I pressed `/` and nothing happened; only `\` was set.
- **Source:** Claude Code chat, 2026-12-21.
- **Status:** Current. On 2026-12-23 I confirmed that the minimap should hide and come back with the panels.

## A handoff is written measurements plus pictures
- **Date:** 2026-12-21
- **Decision:** Each send has a text file with exact measurements, plus a picture of each screen. "Have Claude open it" uploads these to the artifact and copies a short message that tells Claude where to find them. A repeat send can include only what changed. Changing a project's default strictness doesn't count as a change.
- **Why:** Exact numbers leave less to guess than a picture alone. When a default change counted, 102 untouched objects were marked as changed. Claude made these choices while building Part C.
- **Source:** Part C build, `PLAN.md`.
- **Status:** Current. "Have Claude open it" is confirmed in the live app (2026-12-21); sending only changes is untested there.

## Capture through the Mac's own screenshot tool
- **Date:** 2026-12-22
- **Decision:** Test a capture button that opens Apple's capture bar and picks up the picture it saves. A separate helper app is the fallback. Don't add `zsh` to Screen Recording. Testing happens in the separate Capture test app; Design Studio gets full access only if I approve it after the test works.
- **Why:** Running the Mac's `screencapture` command from an installed artifact app is refused, because macOS checks `zsh` instead of Claude or the app. Allowing `zsh` could let other commands record my screen. Apple's tool costs one extra click per capture but avoids building a second app.
- **Source:** Capture test runs and the Mac's permission log, 2026-12-22; `PLAN.md`.
- **Status:** Current. Confirmed on my Mac in Capture test on 2026-12-22.

## Capture lives in Design Studio, started by a shortcut or menu bar icon
- **Date:** 2026-12-22
- **Decision:** Build capture into Design Studio and give it full access, instead of a separate small app. Start a capture with ⌥⇧C, the menu bar icon or a button in the app. No floating button.
- **Why:** A capture can open straight onto a canvas, ready to mark up. Claude's documentation describes only one window per app, so Design Studio can't show its editor and a floating button together. A floating button could be added later as a small companion app. Full access lets the app read and change files and run commands, so its code only opens the capture bar and reads new screenshots.
- **Source:** My choices in Claude Code, 2026-12-22; `PLAN.md`.
- **Status:** Current. Confirmed in the installed app on 2026-12-22.

## Motion: ready-made movements, a timeline, then acting it out
- **Date:** 2026-12-22
- **Decision:** Every appear and react movement, with Crisp as the default feel. Before and after has a switch above the canvas. Acting it out records my path, smoothed: grab to start, let go to finish, then Keep or Try again. I can perform slowly and play it faster, and the path shows on the canvas. It covers moving, turning and resizing, and several things one at a time. Reduced motion gets a plain fade.
- **Why:** I picked these after trying live previews of each option.
- **Source:** My picks from the two motion catalogs; `PLAN.md`.
- **Status:** Current. Live and confirmed. Claude added the "Play the rest" button so something can still be acted out by itself.

## Startup animation: my name typed over, under an outline that fills in
- **Date:** 2026-12-22
- **Decision:** A small screen goes from outline to finished, with the canvas dots rippling behind. As the last outline closes, "Drew Schillage" is typed over with "Design Studio" while the D and S stay visible. Then the app assembles. The whole thing lasts 4.2 seconds and plays every time the app opens. A click or any key skips it, there's an off switch in App options, and it can be played again.
- **Why:** My name and Design Studio share the same initials. The first version ran both parts at the same time in 1.4 seconds. After trying previews, I wanted one part after the other, and slower: 2.6, then 3.5, then 4.2 seconds, which I set with a speed slider.
- **Source:** My picks from the startup animation catalog and the previews; `PLAN.md`.
- **Status:** Partly replaced on 2026-12-22 by "The logo plays in the startup" below, which changes the ending and the length. The rest still applies.

## Logo: S splits the D (K1)
- **Date:** 2026-12-22
- **Decision:** K1 is the app icon in the Dock. The same logo sits beside the Design Studio name on the home screen, and clicking it replays the startup animation.
- **Source:** My pick from the 53-logo catalog; `PLAN.md`.
- **Status:** Current. Live, and I confirmed the Dock icon. How it animates is in the next entry.

## The logo plays in the startup, 6 seconds in all
- **Date:** 2026-12-22
- **Decision:** The little screen has the same size and shape as the logo's box. Its pieces gather into the center, and the logo is outlined and colored there while my name is typed, with a light running along the S as the color fills. Then the logo and name fly together to the top left. The light also runs when I point at the logo or name, and while designs load. Opening straight to a design, the logo flies to the Home button and fades out.
- **Why:** I picked each part from live previews, then set 6 seconds with a speed slider (Medium was 4.8). The Home button ending is Claude's suggestion, because the editor has no logo in its corner.
- **Source:** My picks from the logo animation and "Logo in the startup" catalogs and the speed page; `PLAN.md`.
- **Status:** Current. Live, and I said it looks great (2026-12-22).

## The capture menu opens only from its button
- **Date:** 2026-12-22
- **Decision:** "Take a capture" never opens by itself. Capture problems show as a short message or inside the menu.
- **Why:** It opened every time the app opened or reloaded.
- **Source:** Claude Code chat, 2026-12-22.
- **Status:** Current. Live; confirmed 2026-12-22.

## What to build next, ranked
- **Date:** 2026-12-23
- **Decision:** Now: Copy in two clear steps, soft sounds. Next: clickable previews, editable captures, 3D scenes. Later: comparing a build with its design, Claude inside the app, iPad, iPhone for looking and notes (no editing). Features with open design choices get their own catalog before Claude builds them.
- **Why:** I ranked them in the "What to build next" catalog.
- **Source:** My pasted picks; `PLAN.md`.
- **Status:** Current. Both Now features are live and confirmed. The rest are linked tasks in Taskflow.

## Copy is two clear steps
- **Date:** 2026-12-23
- **Decision:** Copy takes only the words, then **2. Copy the picture** takes the picture. A send is recorded once the words are copied.
- **Why:** Claude Code and ChatGPT keep only the words when both are copied together, but the panel said both were copied.
- **Source:** My picks; `PLAN.md`.
- **Status:** Current. Live; confirmed in Claude and ChatGPT 2026-12-23.

## The soft sounds
- **Date:** 2026-12-23
- **Decision:** Snap is Soft tick, saved is Small bell, sent is Rising sweep, undo is Two falling notes, at 70% volume. The bell plays only if it hasn't played in the last minute. An off switch is in App options on the home screen.
- **Why:** I chose them by ear. The app saves by itself after most changes, so a bell on every save would play too often.
- **Source:** My picks from the "Choose the soft sounds" catalog; `PLAN.md`.
- **Status:** Current. Live; confirmed 2026-12-23.

## How clickable previews work
- **Date:** 2026-12-23
- **Decision:** Press Link, then click the screen. A small tag names the screen a linked item opens, and the right panel can change it. The preview plays in place. Each link has its own screen change (instant, slide or fade), and a missed click flashes what's clickable. Extras: go back, open on top, choose the first screen, scroll tall screens, and R to start again.
- **Claude's build choices:** Play sits beside Send, `K` also starts a link and Esc stops the preview. A slide takes 0.3 seconds and a fade 0.2. A screen opened on top is centered, and the one behind isn't dimmed. A Before and After change plays once and stays.
- **Source:** My pasted picks from the clickable previews catalog; `PLAN.md`.
- **Status:** Current. Live; confirmed 2026-12-23.

## How editable captures work
- **Date:** 2026-12-23
- **Decision:** One button, **Make it editable**, then the whole picture or a box dragged over one part. Claude reads only what I choose, once, and the rest stays a picture. It works on any picture and makes words, boxes and pictures. The pieces swap in place, anything Claude wasn't sure of is marked, and the font matches the capture. Extra: a Compare slider.
- **Why:** I wanted the box as an option only if it didn't waste tokens. Reading one part costs less than reading the whole picture.
- **Claude's build choices:** Claude lists the pieces and reads the words; the app measures edges, colors and text size itself, which uses no tokens. Anything cut off at the box's edge stays a picture. A picture alone on the canvas becomes a screen; inside a screen it becomes a group. Blur also reaches the hidden original.
- **Source:** My pasted picks and test results; `PLAN.md`.
- **Status:** Current. Live; confirmed 2026-12-23.
- **Added 2026-12-25:** I asked for editable pieces to drag over anything. Claude's build choices: a moved piece leaves its small screen and goes on top of what it's moved over, words on a button stay on the button, and a whole picture made editable stays a normal screen. Live as `1798182715-4bcc`, not yet confirmed by me.

## Deleting projects and moving designs
- **Date:** 2026-12-23
- **Decision:** I can delete projects, and move one or several designs between them from the home screen.
- **Claude's build choices:** Deleting a project keeps its designs and saved styles, and it can be restored from Deleted. Moving a screenshot out of Inbox also keeps it.
- **Why:** Nothing is lost if I delete a project by mistake.
- **Source:** My request in chat; `PLAN.md`.
- **Status:** Current. Live; confirmed 2026-12-23.

## Layers button, copy shortcut and link arrows
- **Date:** 2026-12-23
- **Decision:** One button collapses and expands all layers, not two. The shortcuts list shows ⌘D to duplicate instead of ⌥ + drag. A Link arrows switch shows every link's arrow. It was in Canvas options, and moved to the Link section of the right panel later the same day at my request.
- **Claude's build choices:** The layers button collapses if any layer is open, otherwise it expands. Link arrows starts off. Auto-scroll covers dragging objects and selection boxes, not resizing, drawing or 3D scenes. Selecting an object with Library open doesn't switch tabs.
- **Why:** ⌥ + drag sends to Claude in the live app, so listing it as Copy was misleading.
- **Source:** My requests in chat; `PLAN.md`.
- **Status:** Current. Live; not yet confirmed by me.

## Resizable panels and the full shortcuts list
- **Date:** 2026-12-23
- **Decision:** I can drag the edges of the panels. With nothing selected, the right panel lists every key, command and shortcut. Earlier versions folds. Dragging a layer scrolls the left panel.
- **Claude's build choices:** Double-clicking an edge resets it. The right panel's old width is its narrowest, and the canvas always keeps room for its toolbar, so nothing is cut off. Earlier versions starts closed and sits above the shortcuts. ⌥ + drag to copy is left out of the list. New shortcuts must be added to `KEYS` in `app/app.js`.
- **Why:** The longer shortcuts list would have pushed Earlier versions far down the panel. ⌥ + drag sends to Claude in the live app.
- **Source:** My requests in chat; `PLAN.md`.
- **Status:** Current. Live; not yet confirmed by me.

## Easier text boxes
- **Date:** 2026-12-23
- **Decision:** Make text boxes easier to change.
- **Claude's build choices:** One double-click edits text at any group depth, with the cursor where I clicked. The words can also be changed under Lettering. A text box's height follows its words when I drag a side or corner; the top and bottom handles, or ⇧, still set the height.
- **Why:** Nested text took a double-click per group, editing began with every word selected, so one key could wipe them, and dragging a corner locked the height, so longer text spilled out.
- **Source:** My request in chat; `PLAN.md`.
- **Status:** Current. Live; not yet confirmed by me.

## How 3D scenes work
- **Date:** 2026-12-23
- **Decision:** A box on the canvas holds screens, solid shapes, 3D files, a phone body and 3D words. Everything can be dragged, with View buttons, snapping in depth and a slow turn in Play. Ready-made light plus a sun I drag, and shiny and glass surfaces. Claude gets a picture, numbers and working code. 3D files stay on this Mac.
- **Source:** My picks on the 3D scenes choices page, and my answer in chat; `PLAN.md`.
- **Status:** Current. Live and confirmed by me on 2026-12-23.

## How comparing a build works
- **Date:** 2026-12-23
- **Decision:** I add a screenshot, or several at once, and can check only one part. A slider and hold to flip show the difference. The app checks each object in my design, and I can mark a mistake as fine. Fixes go out as a list I tick or as notes on my design. Rounds are kept, and I can keep Claude's version.
- **Not wanted:** every other option on the page.
- **Source:** My picks on the Compare choices page; `PLAN.md`.
- **Status:** Current. Live and confirmed by me on 2026-12-24.

## How Claude inside the app works
- **Date:** 2026-12-24
- **Decision:** I ask in a small box beside what I selected, by typing or speaking, and can use a recent request again. I look at the change first, with a list of what changed, and can keep only some of it. Claude may change only what I selected, and never anything I tagged Must-have. I can ask it to tidy and restyle, write and rewrite words, add to a screen, make a whole new screen, or give a second opinion.
- **Not wanted:** every other option on the page, including using only my saved colors and text styles.
- **Claude's build choices:** The app does the measuring for lining up and spacing. Only objects I tagged Must-have myself, and what's inside them, are protected; the project's default setting doesn't count, because it would block almost everything. Locked and hidden objects are off limits too. If a row or column makes neighbors shift, the app says so; a change that would move a Must-have is left out. Claude can't delete anything. One request covers up to 250 selected objects and works only in Before. The last five requests stay on the device I made them on. While Claude works or a change is showing, I can only move around and zoom. A kept change is one undo step.
- **Source:** My picks on the Claude inside the app choices page; `PLAN.md`.
- **Status:** Current. Built and live 2026-12-24, after real Claude got 12 of 12 test requests right. I confirmed it the same day.

## How the iPad version works
- **Date:** 2026-12-24
- **Decision:** One panel that switches, with a swap-sides setting and a hide-everything button. Fingers do everything until a Pencil touches the screen; then the Pencil edits and one finger moves the canvas. Numbers show clear of my finger. A small bar by what I picked, a touch-and-hold menu and nudge arrows replace the keyboard. Play, Ask Claude, movement, Send, Compare and 3D scenes all work by touch.
- **Not wanted:** a two-finger tap to undo, and a corner button to hold. Without that button, I pick several things by dragging a box.
- **Source:** My picks on the iPad choices page; `PLAN.md`.
- **Status:** Current. Built and live 2026-12-24, tested only with made-up touches.

## Leave the iPad version ready, and don't host the app outside Claude
- **Date:** 2026-12-24
- **Decision:** I keep using Design Studio on my Mac. The iPad version stays ready for a newer iPad.
- **Why:** My iPad (7th generation) stops at iPadOS 18, and Claude's site needs 26.2. Hosting it elsewhere would mean rebuilding saving, syncing and signing in, plus a paid API key for Ask Claude, for one older iPad.
- **Status:** Current

## iPhone version: whole canvas, Add note first, and all five extras
- **Date:** 2026-12-25
- **Decision:** A2 the whole canvas. B2 press Add note first, plus change or delete my notes and add a photo. C1 Play, C2 all notes in one list, C3 ask Claude for an opinion, C4 Send, C5 sizes and colors.
- **Not picked, so not built:** open where I left off.
- **How it's built:** the phone saves one note at a time and never a whole design, so nothing touched there can change one. Notes join a design that changed elsewhere instead of making a second copy. The message in Send stays on the phone.
- **Added by Claude:** tapping a note's pin opens it, and for a group the note box offers the item inside it.
- **Source:** My picks on the iPhone choices page; `PLAN.md`.
- **Status:** Current. Built and live 2026-12-25. I confirmed the same day that it works on my iPhone.

## Moved edits leave nothing in the original spot
- **Date:** 2026-12-25
- **Decision:** When I move something I made editable, no copy stays where it was.
- **How it's built (Claude's choice):** the pieces are erased from the picture when they become editable, and the untouched picture is kept as a hidden "(original)" layer for Compare. Older captures are cleaned when I open them. Deleting an editable part doesn't bring the old pieces back; undo does.
- **Source:** My request in Claude Code; `PLAN.md`.
- **Status:** Current. Live 2026-12-25, not yet confirmed by me.

## Premium look: milled graphite, front page home screen, six moments
- **Date:** 2026-12-25
- **Decision:** Milled graphite, blue only for selections and Send, one redrawn icon set and our own pointers. Settings start with a drawing of the object, and any number can be dragged. Lettering stays Inter, set properly. The home screen is Front page, mixed with an always-there search bar, the big color background of my last design, and project covers holding floating stacks, plus a better empty screen. All six moments: Send takes the design apart, designs open out of their card, what I drag lifts, panels step back, light follows the pointer, numbers roll.
- **Why:** I want it to look like it's worth $100,000, for me and people I show it to. It must work on mobile. I saw a picture of the home screen before saying "Build it".
- **How it's built (Claude's choices):** each stack layer draws one screen of a design, because whole very large designs stalled for about 0.4 seconds. "What changed" counts only edits made on that device, and otherwise says when the design last changed. The iPhone can search but not create.
- **Open:** New design is still blue; I decide whether it stays.
- **Source:** My picks and "Build it" in Claude Code; `PLAN.md`.
- **Status:** Current. Live 2026-12-25, not yet confirmed by me.
