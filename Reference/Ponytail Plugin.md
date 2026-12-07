# Ponytail Plugin

**What it is:** a Claude Code plugin ("lazy senior developer" mode). It has Claude write the smallest change that fully solves a coding task and name what it skipped. Source: GitHub `DietrichGebert/ponytail`. Version 5.3.3, installed 2026-12-06.

**Where it's installed**
- User scope (works in every project): installed 2026-12-06 with `claude plugin install ponytail@ponytail --scope user`.
- There's also an older install tied only to the home folder (local scope, enabled in `~/.claude/settings.local.json`). It's harmless and can be left alone.

**Levels** (switch with `/ponytail lite`, `/ponytail full` or `/ponytail ultra`)
- **lite:** builds what I asked, and names a smaller option in one line so I can pick.
- **full** (default): builds the smallest version that fully works, and names what it left out.
- **ultra:** like full, and also pushes back on any part of the request that doesn't seem needed, before building.
- `/ponytail off`, "stop ponytail" or "normal mode" turns it off for the current session only. To turn it off everywhere: `claude plugin disable ponytail@ponytail --scope user`.

**Other commands:** `/ponytail-review` (review a change), `/ponytail-audit` (audit a whole repo), `/ponytail-debt` (list `shortcut:` comments), `/ponytail-gain` (measured savings), `/ponytail-help`.

**Settings** (in `~/.claude/settings.json` under `pluginConfigs`)
- Task board (`ledger`): on. Writes each task's cost, turns, time, tokens and tests to `~/.config/ponytail/band/<project>.csv` on this Mac.
- Send task names: on. This only matters if a webhook is set.
- Webhook URL and token: not set, so nothing leaves this Mac. To set them, run `/plugin configure ponytail@ponytail`. The token is kept in the system keychain.
