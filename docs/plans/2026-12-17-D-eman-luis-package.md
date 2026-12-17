# Emanuel + Luis one-script package Implementation Plan

> **For agentic workers:** use superpowers:executing-plans. Steps use checkbox syntax.

**Goal:** Emanuel and Luis each run one script (`emanuel-kit.sh` / `luis-kit.sh`) in Git Bash that writes their kit, tests it, commits and pushes the branch, and prints the PR link.

**Architecture:** `deliverables/build_kit_scripts.py` renders each script from `kits/<member>/kit.json` and the kit files (never hand-copied) into `deliverables/ready-to-send/`. The repo URL is one variable at the top of each script (`KIT_REPO_URL` env override, for tests only).

**Tech Stack:** bash (Git Bash), Python 3 unittest, local bare repo as stand-in origin.

## Global Constraints
- No secrets in any file. Nothing is pushed anywhere. `social-coding-app/` and `kits/` are not touched.
- Scripts: ASCII only, LF only; run from any folder; re-run is harmless.
- Subagents (if any): sonnet, low effort.

## Review Focus
- Empty `git config user.name`/`user.email` -> refuse with the two fix commands.
- Re-run with nothing new to commit -> exit 0, no error.
- `python3` is the Microsoft Store stub -> fall through to `python`, then `py -3`.
- Script file arrives with CRLF -> guide gives the one-line fix.
- Push asks for sign-in -> browser opens; never typed into Git Bash.

### Task 1: Generator (TDD)
- [x] Write `deliverables/test_build_kit_scripts.py` (render checks, `bash -n`, ASCII/LF, no secret words, e2e twice vs bare repo, refusal case)
- [x] Run it, see it fail (module missing)
- [x] Implement `render_script(member: str) -> str` and `main()` in `deliverables/build_kit_scripts.py`
- [x] Run it, see it pass

### Task 2: Message
- [x] Write `deliverables/ready-to-send/MESSAGE-TO-SEND.md`

### Task 3: Guide (after guides-review confirms it is finished with the file)
- [x] Edit `deliverables/src/GUIDE-Emanuel-and-Luis.md`: script route first, paste block as fallback
- [x] `python3 deliverables/build_guides.py`, `python3 deliverables/test_build_guides.py`, render changed pages, check no clipped code line

### Task 4: Report
- [x] File list, test evidence, Windows risks, decisions for John
