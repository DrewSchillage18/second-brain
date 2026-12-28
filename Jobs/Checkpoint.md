# Checkpoint

**When to run:** when I say "checkpoint", at the end of a work session, or before a long conversation is cleared.

## Read first
- Today's note in [[Daily Notes]], if it already exists.
- [[Active Priorities]].

## Steps
1. Check the actual date and time on the computer. Don't assume them; a conversation can stay open overnight.
2. Open `Daily Notes/YYYY-MM-DD.md` for today. If it doesn't exist, create it from [[Daily Note]].
3. Under `## Entries`, add `### HH:MM — <short title>` with these four parts:
   - **What Got Done:** what was finished.
   - **Still In Progress:** what's left, and where to pick it up.
   - **Decisions Made:** decisions and why.
   - **Notes Touched:** wiki links to every note created or changed.
4. Add one bullet to `## Index` at the top: `HH:MM — <one sentence>`.
5. If this is a new day, add the day to the Contents list in [[Daily Notes]].
6. Update open items where they live. Project items go in that project's Current Brief. Everything else goes in [[Active Priorities]]. Add a project to the Projects list there when it gets a Current Brief.
7. Give anything new a proper home too, not just a daily note entry. Update the relevant note (such as a project's Current Brief or Decision Log), or create one in the right folder and add it to that folder's index.
8. Keep [[Plugins, Mods and Skills]] current: run `python3 "$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/Second Brain/Jobs/check_plugin_guide.py"` and add a row for anything it lists. Also add any connector or skill in this chat's lists that the note lacks, and update rows for anything installed, changed or removed in this chat. Do this even if the rest of the checkpoint is already covered. If nothing is new, change nothing.
9. Read back what you changed to confirm it saved, then reply with the entry you wrote.
10. **File any pending ChatGPT checkpoint.** Check `Vault Intake/` for files named `* Checkpoint.md` with `source_ai: ChatGPT` in the header. Drew has approved filing these without asking first, so file each one as below, then report. For each one:
    - Check that its sections are complete. If one is missing, say so in the entry instead of guessing.
    - Copy its "What Got Done", "Still In Progress", "Decisions Made" and "Notes Touched" into today's `## Entries` as a `### HH:MM — <title>` entry, marked as coming from ChatGPT. Use the time from the draft's heading.
    - Apply the changes listed under "For the administrator", after checking each one against the vault's rules.
    - Add the entry's `## Index` bullet as in step 4.
    - Move the draft to `Archive/Vault Intake/` once filed. Don't delete it. If that folder doesn't exist, create it with an index note named `Vault Intake.md` and add it to `Vault Index.md`.
    - Report any draft that couldn't be filed, and why.

## Lessons
<!-- When I correct how a checkpoint was done, add the lesson here so it's right next time. -->
