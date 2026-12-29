# Claude Code Mod Changes

My own changes to the mods from Ben AI, made 2026-12-22. Back to [[Reference]].

Source folder: `~/Downloads/token-saving-mods`. **An update from Ben AI that replaces this folder would undo these changes.** After editing, the mod's version number is raised, then `claude plugin marketplace update token-saving-mods` and `claude plugin update <mod>@token-saving-mods` install it.

## Handoff (mod 0.3.1 and skill)
- 0.3.1: fixed rows that kept spinning after a handoff finished. In a chat with no reply yet, it now says to send a message first. Test: `plugins/handoff/hooks/register.test.tsx`.
- Both use the section list in `~/.claude/skills/handoff/SKILL.md`, so editing it changes both. Both run "checkpoint".
- `/handoff` runs the mod (progress bars, buttons, saves to `~/.claude/handoffs/`). Asking in plain words runs the skill, which also re-checks the current state.
- New button **Clear chat and send it**: copies, runs `/clear`, sends the handoff. Tested in a real chat.
- Do not hide the skill from the slash menu (`user-invocable: false`): `/handoff` then showed as "isn't a command" in a new session.

## Mods menu (mod 0.4.0)
- **Open Mods** in the chat's right-click menu works while Claude is busy; typed `/mods` waits until the task ends.
- The Mods row in the pane says so.

## Flo (mod 0.1.1)
- My own mod, not Ben AI's. Source: `~/Documents/Claude/Taskflow/mods/flo`. Install with `claude plugin marketplace update taskflow-mods` and `claude plugin update flo@taskflow-mods`.
- Has a `/mods` switch: `"flo": false` in `~/.claude/mods/switches.json` stops the robot, chime and task lookup. If Flo is already showing, it hides at the next button press or when Claude finishes.

## Status colors (mod 0.1.1)
- My own mod, not Ben AI's. Source: `~/Documents/Claude/Taskflow/mods/status-colors`, installed as `status-colors@status-colors-mods`. Switch in `/mods`.
- After `/taskflow-project` runs in a chat, status names in Claude's replies show in Taskflow's colors. It runs on screen only, so it adds no tokens.
- 0.1.1 added the `/mods` switch. Passed its 3 tests; neither colors nor switch seen in the desktop app yet.

## watch-to-obsidian (skill)
- Turned off in the 2026-12-28 detox and restored the same day, for the YouTube/TikTok video library.
- My own skill: `~/.claude/skills/watch-to-obsidian/SKILL.md`. Changed 2026-12-27: each note ends with a next step (try it, save for later, skip), only useful frames are saved, only claims I might act on are checked, and edits to other notes wait for my OK. Not tried on a video yet.

## taskflow-project (skill)
- My own skill: `~/.claude/skills/taskflow-project/SKILL.md`. It now adds a status reminder line to each new task and lists in chat when to change each status. Not tried on a real project yet.

## Next steps (mod 0.1.0)
- My own mod, not Ben AI's. Source: `~/Documents/Claude/Taskflow/mods/next-steps`, installed as `next-steps@next-steps-mods`. Switch in `/mods`.
- Boxes commands, questions and action sentences at the end of a reply. It finds them by wording, so it can miss some. No tokens per reply.
- Passed its 2 tests. I confirmed it works in the desktop app on 2026-12-23, on one plain chat reply (a cake recipe).

## Cache Clock (mod 0.4.3)
- 0.4.3: after `/clear`, the reply time is saved under the new chat's ID. It used the old chat's ID, so the clock could go missing after a restart and `/keepwarm` said "Nothing to keep warm yet". Test: `plugins/cache-clock/hooks/register.test.tsx`.
- 0.4.2: demo mode's short timer is no longer saved.
- 0.4.1: the clock comes back when a chat reloads.
- Keep warm stays on per chat until `/keepwarm off` or **Stop keeping warm**: my messages no longer stop it, and the 2-hour and 30-ping limits are gone, so it keeps using plan limits.
- It still stops if Cache Clock is hidden or turned off in `/mods`, or after 3 failed pings. New chats start with it off.

## Settings
- `~/.claude/settings.json` has `"fastModePerSessionOptIn": true`: each session starts with fast mode off, and `/fast` turns it on for that session only.

## find-skills (skill from Vercel)
- Only copy: `~/.claude/skills/find-skills`. Added a sandbox section so the search uses the network proxy (`NODE_USE_ENV_PROXY=1`).
- `npx skills update` could overwrite that section or bring back the `~/.agents` copy.

## Sandbox write list (2026-12-28)
- `~/.claude/settings.json` → `sandbox.filesystem.allowWrite` now has the Second Brain `Archive/Vault Intake` folder and `~/Vault Intake`, so drafts can be filed and archived from Claude's shell. The `Reference/Watched Videos` entry was already there.
- Moving a file needs write access to its source folder as well as its destination. `Inbox` is not on the list, so moves out of it are blocked and need Finder.
- Settings are validated as JSON; a session must be restarted to pick up a change.

## Settings file repair (2026-12-28)
- `~/.claude/settings.json` was not valid JSON: a stray path to `Reference/Watch Video Setup.md` sat after the closing brace. Claude Code then ignored the file, so skills and plugins failed in new sessions. The stray line is removed; the broken file is backed up as `~/.claude/settings.json.broken-2026-12-28`.
- A fresh session then listed 22 skills and 4 plugins, and the file parsed. The cause of the stray line is not found yet.

## Checkpoint job (2026-12-28)
- `Jobs/Checkpoint.md` step 10 files ChatGPT drafts from `Vault Intake` into today's Daily Notes without asking, then moves each one to `Archive/Vault Intake`. Each draft is copied into Daily Notes, not deleted. Approved by Drew.
