# Decision Catalog Skill

**What it is:** a Claude skill, `/decision-catalog`, that turns a choice into an interactive page (a Claude artifact) with live animated previews, picks, notes and a "Copy my answers" button. I paste the answers back into the chat and Claude builds from exactly what I picked. It works for designs (looks, layouts, animations) and for other decisions (feature priorities, plans). Built 2026-12-04 from the catalog artifacts made for [[Taskflow]].

**How to use it:** in any Claude session, type `/decision-catalog` and a topic, for example "which layout for the Library page" or "what to build first".

**Where it lives**
- Installed: `~/.claude/skills/decision-catalog` (works in every project).
- Working copy: `~/Documents/Claude/Taskflow/skills-staging/decision-catalog`. Edit this one, then copy it over the installed one:
  `cp -R ~/Documents/Claude/Taskflow/skills-staging/decision-catalog ~/.claude/skills/`
- Test catalog (made-up decision, to see what it does): https://claude.ai/artifact/FabuhvnYgMV29ujSvqHrRd

**What's inside**
- `SKILL.md`: the steps (frame the decision, pick a format, write the options, publish, read the answers back).
- `assets/picker.html`: tick the options you like, or sort them into Now / Next / Later / Skip.
- `assets/interview.html`: questions where you pick one, pick any or write, with a progress bar and notes.
- `assets/variants.html`: three to six complete designs side by side.
- `references/patterns.md`: what worked in the 21 Taskflow catalogs, with animation recipes.

**State (2026-12-04):** all four pages tested in the browser pane with sample data; the test catalog is published. Not yet used on a real decision, and not tested in Safari. The clipboard copy only showed its select-all fallback in the pane.
