---
type: eversite-reference
status: historical
last_verified: 2026-12-07
source:
  - Eversite Resource Inventory (2026-12-07)
---
# Earlier Prompts & Infrastructure

Older versions of the lead system, kept for reference. [[Lead Research Rules]] replaced all of this on 2026-11-20.

## Prompts (Google Docs)
- [Master Lead List Prompt](https://docs.google.com/document/d/1OxuO84dqeMjOZtjE7qNrSc04qVObuQVtSX0zJxoJ7Oo/edit)
- Lead List Generation Master Prompt [2.0](https://docs.google.com/document/d/1YSfH1ynsk1awtOtCOVpgVzK365Lel6OKz6Jiqxl9HnU/edit), [2.1](https://docs.google.com/document/d/16dXkW9_hN-2PDNWMEVIO2NjKxmMFEf6RSSoDNtv0fWI/edit), [2.2](https://docs.google.com/document/d/1qXKQIyXkkT2eBdZ-6vAfLoOfz03aofPYEZZNDI7IP2U/edit), [2.3](https://docs.google.com/document/d/1i842gD4x0iZHojRNHUtK8B8rhB7WUzHB-9kG__wddqM/edit) — 2.3 covers qualified leads, in-person routes and discovery routes.
- Final Lead List Master Prompt [v1.0](https://docs.google.com/document/d/1XfFBmdYbc51Hyc-tZVgKzdwDh_PldcXfnBOQ7q3FhXY/edit), [v1.1](https://docs.google.com/document/d/1Sgh8tXGzoeWhTx9Tc5C-odVJ0JsVDjiPIOS5a6OZhLU/edit) — v1.1 has detailed research and scoring instructions; its research techniques may still help.

## Schemas and inventories
- [Airtable Data Contract v3.0](https://chatgpt.com/library?file_id=libfile_66956201de34819183e443a03fda33c9&account_id=personal) and [JSON schema](https://chatgpt.com/library?file_id=libfile_9ff75cdb0410819197c908f8787eea6a&account_id=personal) — structured payload specs. The audit found the schema copies differ.
- [Stage 0.1 Authoritative Asset Inventory](https://chatgpt.com/library?file_id=libfile_3e6048c736c081919af742e82e49099c&account_id=personal) — 2026-11-08 inventory of prompts, Airtable, Make, Render and validation assets.

## Audits and working state (workspace folder)
- `03-Audit-Outputs/STAGE1_AUDIT_REPORT_2026-11-11.md` — findings and blockers.
- `04-Working-State/Eversite_WORKING_STATE.md` — detailed audit history. Its "offline-only" wording was replaced by the closure record and `GUARDRAILS.md`.
- `01-Source-Evidence/Eversite_Preparation_01_Knowledge_Base_v1.0.3/README.md` — Knowledge Base entry point. The workspace also holds Claude Operating Instructions v1.0.1, Tool Access and Security Plan, Comprehensive Investigation Prompt, Decision and Execution Framework, Step-by-Step Kickoff Procedure, and Acceptance Addendum.
- [Original project build notes](https://chatgpt.com/library?file_id=libfile_04da15b0345881919c3df6b4d6790640&account_id=personal) — working questions, checklist, and a pointer to the old Notion project "Improve Eversite Prospecting Workflow".

## Infrastructure (not known to be running)
- [Private validator repo](https://github.com/DrewSchillage18/eversite-validator) — Python validator, schemas, fixtures.
- Render services `eversite-validator-prod-ds18` and `eversite-validator-test` — current state not checked.
- Make lead import scenario `6948376` and research worker `6949394` — records disagree on the import's modules; a working end-to-end import was never established.