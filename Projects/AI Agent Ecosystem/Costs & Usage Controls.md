# Costs & Usage Controls

Draft limits and cost estimates for [[AI Agent Ecosystem]]. **All numbers are ChatGPT's planning estimates from 2026-12-20, not measured costs and not spending authorization.** Nothing has been spent. Verify current provider pricing before budgeting. The final cost statement comes after the architecture is chosen (see [[AI Agent Ecosystem - Decision Log]]).

**Rule:** raise the budget because existing agents proved their value, never just because agents were added.

## Draft V1 controls (suggested starting points)
| Control | Draft setting |
|---|---|
| Total experiment budget | $30 |
| Max daily agent spend | $3 |
| Max spend per unapproved task | $2 |
| Agents | 1 |
| Concurrent tasks | 1 |
| Max runtime per task | 45 min |
| Automatic retries | 2 |
| Automatic subagents | Off |
| Premium models | Need my approval |
| Spending alerts | 50%, 80%, 90% |
| Budget used up | Stop new work |
| Emergency stop button | Required |

The handoff separately suggests $15–30 combined API spend for 1–2 days of platform testing. $2/task and $3/day may be too tight for a real test; agree on realistic limits first.

Enforce caps outside the agent's prompt as well: provider-side limits or prepaid credit, max output, time, retries, search/tool calls, concurrency, daily runs. Paperclip alerts at 80% and pauses at 100%, but in-flight or late-reported usage can overshoot.

## What the usage dashboard should track
Input, output and cached tokens; model, tool and search calls; cost by agent, project and task; cost of failed tasks; average cost per completed task; remaining budget. Mark each cost as measured, estimated or unknown.

## Model routing (proposed)
| Task | Model |
|---|---|
| Categorizing, extracting structured data, routine summaries | Cheap model |
| Research synthesis | Mid-tier |
| Challenging business assumptions, reviewing big decisions | Advanced reasoning model |
| Simple repetitive operations | Plain code, no AI |

## Phase estimates (ChatGPT, unverified)
| Phase | Estimate |
|---|---|
| 1. Technical validation | $5–30 total (open-source $0, MacBook $0, API credits $5–20, research tools $0–10) |
| 2. One productive research agent | $10–65/mo (models $10–30, search $0–15, optional hosting $0–20) |
| 3. Operating business ecosystem | $25–210/mo |
| 4. Larger autonomous operations | $80–450+/mo |

Other figures from the handoff: light use $5–25/mo, moderate $25–75/mo, one research agent $10–50/mo; from-scratch development $20–150+ excluding labour; private VPS $5–25/mo. These exclude my time, existing subscriptions, and business costs like ads or inventory.

## Cost formula and a warning
- Model cost = input tokens × input rate + output tokens × output rate + cache and tool fees, per the provider's pricing unit. Record real receipts when available.
- Idle wake-ups add up: waking every 5 minutes = 288 wakes a day. At an illustrative $0.02 each that's $5.76/day, about $173 per 30 days, for doing nothing. Avoid idle wakes.
- Example: OpenAI listed standard web search at $10 per 1,000 calls plus content tokens when checked; verify at https://platform.openai.com/pricing before budgeting.
