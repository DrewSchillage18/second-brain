# Plugins, Mods and Skills

My guide to everything I can use in Claude. Last updated 2026-12-23. Back to [[Reference]].

**Jump to:** [[#Quick finder]] · [[#Mods]] · [[#Plugins]] · [[#Skills]] · [[#Connectors]] · [[#Downloaded but not installed]] · [[#Detailed notes]] · [[#Keeping this note current]]

## What the three words mean
- **Skill:** written instructions Claude follows for one kind of job. Start it by typing `/name` or asking in plain words.
- **Mod:** a small program that changes the Claude app itself, such as a panel, a bar or a new command. A mod is installed as a plugin, so the app's Plugins section shows it there too.
- **Plugin:** a package that adds skills, tools or mods. The ones listed under Plugins here are not mods.

**Who made it:** "Mine" sections are ones I made with Claude. A ✏️ means someone else made it and I changed it, so **an update from them can undo my change**.

## Quick finder
| I want to... | Use |
|---|---|
| Move this work to a new chat | `/handoff`, or ask "give me a handoff" |
| Save today's work to this vault | say "checkpoint" |
| Turn a mod on or off | `/mods` |
| See what the mods saved me | `/savings` |
| Stop a chat's cache going cold | `/keepwarm` |
| Choose between designs or features | `/decision-catalog` |
| Plan a project into Taskflow | `/taskflow-project` |
| Watch a video | ask "watch this video" |
| Improve an app or website's design | `frontend-design` |
| Find a new skill | `find-skills` |
| Clean up my Claude setup | `/detox` |
| Be interviewed before a big job | `interview-me` |
| Review code | `/code-review` or `/ponytail-review` |

---

## Mods

### Mine
| Name            | What it does                                                               | How to use                        | Notes                                                                                      |
| --------------- | -------------------------------------------------------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------ |
| `flo`           | A little robot that shows one quick Taskflow side task while Claude works  | Appears by itself                 | Version 0.1.1. Switch in `/mods`. Source: `~/Documents/Claude/Taskflow/mods/flo`           |
| `status-colors` | Colors Taskflow status names in Claude's replies to match the app          | Appears after `/taskflow-project` | Version 0.1.1. Switch in `/mods`. Source: `~/Documents/Claude/Taskflow/mods/status-colors` |
| `next-steps`    | Boxes what I need to do next at the end of Claude's reply, using no tokens | Appears by itself                 | Version 0.1.0. Switch in `/mods`. Source: `~/Documents/Claude/Taskflow/mods/next-steps`    |

### Installed: token-saving mods (Ben AI)
Source folder: `~/Downloads/token-saving-mods`

| Name                    | What it does                                                                                               | How to use                                                            | Notes                                                                            |
| ----------------------- | ---------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `cache-clock` ✏️        | Counts down until the chat's cache goes cold; can keep it warm; offers a handoff when a big chat goes cold | `/cacheclock`, `/keepwarm`, `/keepwarm off`, `/cacheclock show`       | 0.4.3. See [[#Keep warm]]                                                        |
| `handoff` ✏️            | Writes a handoff of the whole chat with progress bars, then copies it or starts a new chat                 | `/handoff`, `/fresh`; offers itself at 250k tokens                    | 0.3.1. See [[#Handoff]]                                                          |
| `mods` ✏️               | A pane listing every mod, with on/off switches                                                             | `/mods`, or right-click the chat and choose Open Mods                 | 0.4.0. Right-click works while Claude is busy; typed `/mods` waits               |
| `efficient-browser-use` | Makes browser tasks cheaper by shrinking screenshots or describing them in words                           | Automatic; `/efficient-browser full` lets one full screenshot through |                                                                                  |
| `effort-optimizer`      | Picks the effort level each prompt needs and offers to switch                                              | `/effort-optimizer`                                                   | Can also switch by itself in auto mode                                           |
| `input-router`          | A cheaper model (Haiku) reads big files and results first and gives Claude short notes                     | Automatic; `/input-router full` lets the next one through whole       |                                                                                  |
| `model-router`          | Sends subagent tasks to a cheaper model when it is confident enough                                        | Automatic                                                             | Never changes the main chat's model. Logs to `~/.claude/mods-logs/savings.jsonl` |
| `research-router`       | Keeps long web research out of the main chat and returns a short brief with sources                        | `/research-router`                                                    |                                                                                  |
| `savings-proof`         | Shows the tokens the other mods saved, today and this chat                                                 | `/savings`                                                            |                                                                                  |

### Installed: more from Ben AI
Source folder: `~/Downloads/benai-mods`

| Name | What it does | How to use | Notes |
|---|---|---|---|
| `brain-dump` | Turns a long, loose prompt into a four-part brief (job, why, guardrails, done means), asking up to three questions | Offers by itself; `/shape` | |
| `chat-inventory` | Side pane listing this chat's to-do list, connectors, context files and skills | `/inventory` | |
| `helper-desk` | Purple to-do progress bar above the prompt, plus one live card per subagent | `/helpers` | |
| `reflect` | When I correct Claude, offers to save the fix as a lasting rule | `/reflect` | |
| `replay-theater` | Steps through the file edits from Claude's last turn, one at a time | `/replay`, or press R | Anthropic's sample mod, packaged by Ben AI |

### Built into Claude
| Name | What it does | How to use | Notes |
|---|---|---|---|
| `easel` | Draws charts in the chat | Ask for a chart | |
| `agents-md` | Loads `AGENTS.md` instruction files (going by its name) | Automatic | Not checked in detail |
| `plugin-authoring` | Lets Claude build and check new mods | Ask for a new mod | |

---
 
## Plugins
| Name | From | What it does | How to use | Notes |
|---|---|---|---|---|
| `ponytail` | Dietrich Gebert | Makes Claude write the smallest code that fully works | On by itself; `/ponytail lite`, `full` or `ultra`; "stop ponytail" | 5.3.3. See [[Ponytail Plugin]] |
| `frontend-design` | Anthropic | Better-looking, less generic interface design | Used automatically for design work |  |
| `claude-code-setup` | Anthropic | Looks at a project and suggests automations (hooks, skills, connectors) | Ask "what should I automate here?" | |
| `watch-video` | Marcin Sufa | Lets Claude watch a video: frames plus transcript, free on my Mac | Ask "watch this video" | See [[Watch Video Setup]] |
| `claude-platform` | Anthropic | Official documentation for building with the Claude API | Used automatically | Shows as a docs connector |

---

## Skills

### Mine
| Name | What it does | How to use | Notes |
|---|---|---|---|
| `handoff` | Writes a careful handoff file in the project folder, then runs checkpoint | Ask "give me a handoff" | Typing `/handoff` runs the mod instead. See [[#Handoff]] |
| `decision-catalog` | Builds a page to compare options, pick, add notes and copy my answers back | `/decision-catalog` plus a topic | See [[Decision Catalog Skill]] |
| `taskflow-project` | Plans a project's tasks with me and sends them into Taskflow with their order, and reminds me when to change each task's status | `/taskflow-project` | |
| `watch-to-obsidian` | Watches a video and saves a note to the vault (my video library) | Send a video link | See [[Watch Video Setup]] |
| `sync-taskflow` | Copies my Taskflow data into the published Taskflow page | `/sync-taskflow` | Only works in sessions in the Taskflow folder |
| `interview-me` | Interviews me one question at a time before work starts | Ask to be interviewed | The app lists it under "My Uploads" |

Moved out on 2026-12-28: `impeccable` is in `~/.claude/detox-backup/2026-12-28/skills/`. Move the folder back to `~/.claude/skills` to restore it. (`watch-to-obsidian` was moved out the same day and restored.)

### Uploaded by me, made by someone else
| Name | What it does | How to use | Notes |
|---|---|---|---|
| `detox` | Audits and cleans up my Claude setup; changes nothing without a tick | `/detox` | Author unknown. See [[#Detox]] |

### Installed
| Name | From | What it does | How to use | Notes |
|---|---|---|---|---|
| `find-skills` ✏️ | Vercel | Searches for and installs new skills | Ask "is there a skill for...?" | I added a network fix; `npx skills update` could overwrite it |

### Come with a plugin
| Name                            | Plugin            | What it does                     |
| ------------------------------- | ----------------- | -------------------------------- |
| `/ponytail-review`              | ponytail          | Reviews a change                 |
| `/ponytail-audit`               | ponytail          | Audits a whole project           |
| `/ponytail-debt`                | ponytail          | Lists the shortcuts left in code |
| `/ponytail-gain`                | ponytail          | Shows measured savings           |
| `/ponytail-help`                | ponytail          | Quick reference                  |
| `claude-automation-recommender` | claude-code-setup | The automation suggestions       |
| `frontend-design`               | frontend-design   | The design guidance              |
| `watch-video`                   | watch-video       | The video watching               |

### From my Claude account (Anthropic)
| Name | What it does |
|---|---|
| `docs` | Documents I can share and comment on |
| `docx` | Word files |
| `pdf` | Reads, fills, merges and makes PDFs |
| `pptx` | PowerPoint files |
| `xlsx` | Excel and CSV files |
| `google-workspace` | Creates and edits Google Docs, Sheets and Slides |
| `deep-research` | Researches many sources and writes a report |
| `skill-creator` | Makes, improves and tests skills |
| `morning` | My morning brief |
| `import-memory` | Brings in memory from another AI assistant |
| `consolidate-memory` | Tidies Claude's memory files |
| `explain-usage` | Shows where a session's tokens went |
| `setup-claude` | Guided setup of plugins and connectors |
| `computer-use` | How Claude controls apps on my Mac |
| `chrome-browser` | How Claude uses my real Chrome |
| `built-in-browser` | How Claude uses the app's own browser |
| `iphone-widget-builder` | Makes iPhone widgets |
| `android-widget-builder` | Makes Android widgets |

### Built into Claude Code
| Name | What it does |
|---|---|
| `/code-review` | Reviews changes for bugs |
| `/simplify` | Cleans up changed code |
| `/security-review` | Checks changes for security problems |
| `/ship` | Commits, pushes, opens a pull request and watches it (only when I type it) |
| `/steward` | Watches an open pull request (only when I type it) |
| `/claude-approvals` | Sets up automatic pull request approval rules |
| `/eval-builder` | Tests and tunes code review on past work |
| `/run` | Starts a project's app to check a change |
| `/init` | Writes a new `CLAUDE.md` for a project |
| `/update-config` | Changes Claude Code settings and hooks |
| `/keybindings-help` | Changes keyboard shortcuts |
| `/fewer-permission-prompts` | Allows safe commands so it asks less |
| `/loop` | Repeats a prompt on a timer |
| `/schedule` | Schedules cloud tasks |
| `/claude-api` | Reference for building with the Claude API |
| `/plugin-authoring` | Builds mods |
| `dataviz` | Guidance for charts and dashboards |

### From the Airtable connector
| Name | What it does |
|---|---|
| `airtable` | Picks the right Airtable approach |
| `airtable-overview` | Explains how Airtable is organized |
| `airtable-filters` | Finds records |
| `airtable-forms` | Intake forms |
| `airtable-interfaces` | Shared screens and dashboards |
| `airtable-automations` | Scheduled or triggered actions |
| `airtable-custom-elements` | Custom visuals |
| `show-airtable-link` | Links to what Claude touched |
| `agent-activity-log` | A log of what Claude did |
| `sales-ops` | Sales and CRM setups |
| `marketing-ops` | Marketing setups |
| `product-ops` | Product and roadmap setups |

---

## Connectors
Links to outside services. They sit next to plugins in the app.

| Name | What it does | State on 2026-12-28 |
|---|---|---|
| Airtable | Bases, records, forms and automations | Connected |
| Make | Automation scenarios | Connected |
| Render | Hosting for websites and services | Turned off 2026-12-28 |
| Claude Docs | Shared documents | Turned off 2026-12-28 |
| Notion | Notion pages | Added, turned off |

---

## Downloaded but not installed
| Name | What it does | Where |
|---|---|---|
| `screen-share` | Hides names, emails, phone numbers and money on screen while recording (`/screen-share`) | `~/Downloads/benai-mods` |

`benai-mods` also holds older copies of `cache-clock`, `handoff` and `mods`; I use the token-saving versions instead. The old `watch` plugin was removed.

---

## Detailed notes

### Handoff
The mod and the skill share a template and both checkpoint, but their instructions weren't fully merged.

| | Mod | Skill |
|---|---|---|
| **How you start it** | Type `/handoff` or `/fresh`, any time. At 250k tokens it also offers a Refresh to press | Ask in plain words, such as "give me a handoff" |
| **Template** | The skill's section list | The same list |
| **Obsidian checkpoint** | Automatic, before writing | Automatic, after writing |
| **Instructions** | Writes from the chat only, leaves out keys and passwords, stays under 2,500 words | Also re-checks the current state and reads the last handoff |
| **Saved in** | `~/.claude/handoffs/` | The project folder |

- Typing `/handoff` runs the mod, not the skill. **For the most careful handoff, ask in plain words.**
- If a checkpoint fails in the mod, the handoff is still written, and the panel says to say "checkpoint" in the new chat.
- The mod has a **Clear chat and send it** button.
- In a chat with no reply yet (just reopened or cleared), it says "Handoff not started yet". Send any message, wait for the reply, then press **Try again**.
- Don't hide the skill from the slash menu: `/handoff` then showed "isn't a command".

### Keep warm
- **"Nothing to keep warm yet":** it works by re-reading Claude's last reply from the cache. In a new chat or right after a restart there is nothing to keep. Send a message, let Claude answer, then turn it on.
- **Stays on** per chat until `/keepwarm off` or **Stop keeping warm**. It used to turn off when I sent a message; that is fixed. It keeps using plan limits, so turn it off in chats I'm done with.
- It still stops if Cache Clock is hidden or turned off in `/mods`, or after 3 failed pings.

### Detox
- **Sessions only:** type `/detox` and say "sessions only". It normally covers five areas, and limiting it to one hasn't been tried.
- **Choose Archive over Delete:** archived sessions can be brought back, deleted ones can't.
- **Full copy installed (2026-12-28):** uploaded again with its scripts, page template and references; matches `~/Documents/Claude/detox`.
- **It misses my mods:** its scan looks for folders in `~/.claude/mods`, but my mods are installed as plugins, so Claude has to add them by hand.

### Other changes I made
See [[Claude Code Mod Changes]] for what an update would undo.

---

## ChatGPT on this Mac (changed 2026-12-27, updated 2026-12-28)
Turned off for the vault pilot: ChatGPT's browser, computer use (both plugins) and Node tool. All local Codex work now runs under the `vault-contributor` permission profile. To undo, copy `config.toml.before-vault-pilot` over `config.toml` and `AGENTS.md.before-vault-pilot` over `AGENTS.md`, both in `~/.codex`.
- 2026-12-28: `~/.codex/AGENTS.md` has a `## Checkpoint` section. It applies to every Codex session on this Mac and tells ChatGPT to write one draft to `~/Vault Intake` by a single file write, with no heredoc, and to stop on any error instead of creating a second file.
- 2026-12-29: Taskflow (v669) also runs Codex by itself, in the background, for research and questions. These runs are read-only and skip `config.toml`; their file limits are set in `Taskflow/tools/tf-delegate.py`. Workshop questions use the `vault-contributor` name with the same vault limits. If those limits change in `config.toml`, change them there too.
- No Codex skill is installed. A skill draft is in `Documents/Codex/2026-12-28/.../second-brain-checkpoint`, unused and not installed.

---

## Keeping this note current
- Every checkpoint runs `Jobs/check_plugin_guide.py`, which lists installed plugins, mods and skills this note doesn't mention, and Claude adds them.
- Run it myself:

```
python3 ~/Library/Mobile\ Documents/iCloud~md~obsidian/Documents/Second\ Brain/Jobs/check_plugin_guide.py
```

- It can't see connectors or things built into Claude. Claude compares those with what the chat lists.
- **For a new row:** put it in the matching table, with the name in `code marks` exactly as installed.
