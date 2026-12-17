# Skill roster for every session and phase

John's standing list, recorded 2026-12-17. Before executing any plan in a session, **post the list of skills you are invoking in chat first** (the rule is in `/CLAUDE.md`).

| Skill | When it fires | Installed? |
|---|---|---|
| `superpowers:using-superpowers` | Every session start | yes |
| `superpowers:writing-plans` | Writing or revising any plan in `docs/plans/` | yes |
| `superpowers:subagent-driven-development` | Executing a plan task-by-task with subagents | yes |
| `mattpocock-skills:writing-for-agents` | Editing `CLAUDE.md`, `brain/`, or any agent-read doc | yes |
| `mattpocock-skills:grilling` | Stress-testing a plan or decision with John (he calls it "grill-me") | yes (as `grilling`) |
| `pstack:poteto-mode` | Requested run mode | **not installed**. Say so, continue without it. |
| `pstack:how` | Requested | **not installed** |
| `pstack:principle-foundational-thinking` | Requested | **not installed** |
| `pstack:principle-exhaust-the-design-space` | Requested | **not installed** |
| `pstack:principle-make-operations-idempotent` | Requested. Apply the principle by hand: setup scripts must be safe to re-run. | **not installed** |
| `/plan` | Requested | **not installed** (no skill by that name) |

Before each session, recheck the installed list. If a missing pstack skill shows up later, start using it and update this table.

Phase-specific extras that fit this project: `superpowers:test-driven-development` (notifier code), `superpowers:verification-before-completion` (before claiming the pipeline works), `anthropic-skills:docx` / `anthropic-skills:pdf` (paper), `humanizer` (paper prose).
