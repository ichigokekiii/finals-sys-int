# IT26210 finals workspace

This folder plans and tracks the team's final deliverable. The finals code lives in `social-coding-app/` (new repo, matches the paper). The old Activity 3/4 repo is ichigokekiii/sys-ad. Start every session by reading `brain/README.md`.

## Rules
1. **Skills before execution.** Before executing any plan or plan step, post in chat the list of skills you are invoking (from `brain/skills.md`), each with its purpose. Invoke them, and only then act. If a listed skill isn't installed, say so in that same list.
2. **Subagents: Sonnet 5.5 at low effort, always.** Every Agent call passes `model: "sonnet"` and `effort: "low"`. This overrides the pstack model rule (`~/.claude/rules/pstack-models.md`) for this project. `.claude/settings.json` pins `CLAUDE_CODE_SUBAGENT_MODEL` as a backstop.
3. **Plans live in `docs/plans/`** and use superpowers:writing-plans format. Tick checkboxes as work lands, and update `brain/gap-analysis.md` to match.
4. **Paper ≡ repo.** Every claim in the documentation must match the code in the repo. Verify against the live repo before writing or editing a doc section.
5. **Secrets stay out of git.** Webex tokens and room IDs go in Jenkins Credentials or a git-ignored `.env`. John or the owning member types them, never the agent.
