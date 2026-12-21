# Platform Options Research

> **Update 2026-12-20 evening:** a fresh desk assessment (https://claude.ai/artifact/LZcPYR8ksvhzQoVvnEPVoA) recommended a single agent first and Paperclip later. It found that Paperclip's budgets count subscription usage as $0 and that Paperclip has had 6 critical advisories. It recommended StarNet as a design reference only and dropping OpenClaw. **I chose Paperclip** (see [[AI Agent Ecosystem - Decision Log]]). The table below is the earlier ChatGPT snapshot.

Snapshot from ChatGPT's research on 2026-12-20 (official repos and docs). Part of [[AI Agent Ecosystem]]. **Grades and timelines are ChatGPT's estimates, not test results. No platform is chosen.** Issue reports are other users' reports, not reproduced here; recheck current releases, issues and advisories before any test.

## The options
| Option | Pros | Cons | ChatGPT's provisional grade |
|---|---|---|---|
| **StarNet, stock** | Real visual workspace with animated agents; local-first; distinct agents and personalities; permissions; scheduling and "night shift"; memory; spending records; OpenRouter and Ollama models; fastest visual demo | Less tested on macOS than Windows; desktop-focused; limited remote/mobile; active issues; visuals and state are intertwined | B |
| **StarNet, forked** | My own MIT-licensed copy; can fix scheduling, recovery, mobile, token tracking, UI | Forking doesn't fix bugs, it inherits them; upstream merge work; StarNet's art and brand aren't licensed; a new UI may touch state management | B+ |
| **Paperclip, unchanged + my own UI** | Agent hierarchy, tasks, delegation, budgets, audit, approvals, routines, REST API, responsive web UI, many agent runtimes, bigger community, plugin SDK with custom UI slots | More complex; adapters needed; reported heartbeat, cost and recovery bugs; security and maintenance testing mandatory | **A− (leading)** |
| **From scratch** (reusing frameworks) | Full control; original UI; only the features I need; cost and security designed in; could become a product later | Must build and test scheduling, state, recovery, permissions, budgets, tools, orchestration and auth myself; highest early risk | B− short term, A long-term potential |

ChatGPT's rough effort guesses: StarNet stock 1–3 h setup + 1–2 days config; fork 1–3 weeks to a working version, 3–8 weeks tested; Paperclip 2–5 h setup, 3–7 days visual prototype, 1–3 weeks V1; from scratch 3–7 days prototype, 2–4 weeks V1, 1–3+ months mature.

**Can I clone StarNet?** Yes for the code (MIT). Use the official unmodified app first to evaluate, and fork only if justified. Build original visuals before distributing anything derived from it.

## StarNet
- Repo: https://github.com/androoAGI/starnet — run from source: https://github.com/androoAGI/starnet#run-from-source
- Licence and art notice: https://github.com/androoAGI/starnet/blob/feat/harness-backend/NOTICE.md — code map: https://github.com/androoAGI/starnet/blob/feat/harness-backend/CODE_MAP.md
- Node sidecar + web frontend + Tauri desktop app. Documented localhost web mode on port 8787. OpenRouter (bring your own key) and Ollama local models. The frontend owns some roster state, so replacing the GUI is more than a reskin.
- Issues (https://github.com/androoAGI/starnet/issues) seen 2026-12-20: #218 browser profile deadlock (Dec 12); #217 custom provider 401/402 (Dec 10); #212 phone photo send (Dec 9); #211 conflicting HALT/scheduler states (Dec 5); #204 scheduled watch can't find interactive tools (Nov 27); #203 macOS local uplink / provider save (Nov 26); #198 Apple Silicon signature failure (Nov 20). Some stability fixes have shipped; don't assume all are fixed or still open.
- Never bypass signature verification. Use the right Apple Silicon or Intel build after confirming my Mac.
- About 2.1K stars, 448 forks (adoption signal only).

## Paperclip
- Repo: https://github.com/paperclipai/paperclip — site: https://paperclip.ing/ — docs: https://docs.paperclip.ing/
- Architecture: https://github.com/paperclipai/paperclip/blob/master/docs/start/architecture.md — React/Vite UI, Express/Node REST API, PostgreSQL or embedded PGlite, adapters (Claude Code, Codex, process, HTTP and others). Default port 3100.
- Custom UI without forking: plugin spec https://github.com/paperclipai/paperclip/blob/master/doc/plugins/PLUGIN_SPEC.md and SDK https://github.com/paperclipai/paperclip/blob/master/packages/plugins/sdk/README.md (custom pages, dashboard slots, a bridge). Must prove it can read real status before committing to a custom view.
- Private mobile access: https://github.com/paperclipai/paperclip/blob/master/docs/deploy/tailscale-private-access.md and https://github.com/paperclipai/paperclip/blob/master/docs/deploy/deployment-modes.md . "Local trusted" only on loopback; "authenticated private" for VPN/Tailscale/LAN.
- Costs: https://github.com/paperclipai/paperclip-docs/blob/main/docs/guides/day-to-day/costs.md — organization, agent and project caps; alert at 80%, pause at 100%; in-flight or late-reported usage can overshoot; costs may be reported, estimated or unknown.
- Issues to recheck: #4027 heartbeat without budget policy, #5778 growing context on empty runs, #5225 idle quota usage, #6956 config UI / concurrency / budgets. All issues: https://github.com/paperclipai/paperclip/issues ; security: https://github.com/paperclipai/paperclip/security ; past advisory GHSA-265w-rf2w-cjh4. Use a patched version, least privilege, a separate sandbox and API key.
- About 122.6K stars, 20.5K forks (adoption signal, not proof of fewer bugs).
- NetworkChuck's demo: https://www.youtube.com/watch?v=7RVf25Rg0Mc (sponsored; a technical demo, not proof of a profitable business).

## Other pieces
- OpenClaw: https://github.com/openclaw/openclaw — the third platform ChatGPT wanted in the technical assessment.
- Hermes, Claude Code and Codex as specialized agent runtimes; Make or n8n for predictable integrations; LangGraph persistence for a custom engine: https://docs.langchain.com/oss/python/langgraph/persistence
- Possible from-scratch stack: React/Next.js; Phaser or PixiJS for the visual HQ; Node.js or Python; PostgreSQL or SQLite; LangGraph or PydanticAI; a persistent job queue; OpenRouter plus direct provider APIs.
- Keep it modular so any piece can be swapped. Use plain code where AI adds nothing.

## What the benchmark should cover (proposed)
Same model, tools, inputs and budget on StarNet stock, Paperclip stock and a direct single-agent baseline (to measure platform overhead). Manual triggers, no idle wake-ups, max runs, timeouts, token and tool caps, plus separate provider-side limits. Test: one real research assignment, source integrity, cost per useful result, restart persistence, controlled scheduling, failure recovery, duplicate prevention, stop/pause, remote and mobile access. Also compare architecture, security history, community and development activity, extensibility, API, model support, hosting needs, maintenance, and data ownership and migration.
