# Plan C: Copy-Paste Guides + Presentation Kit

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax. Every subagent: `model: "sonnet"`, `effort: "low"`. Runs **after Plans A and B** (it embeds the kits and reuses `docs/build_pdf.sh`).

**Goal:** Three PDFs a non-technical person can follow by copy-pasting, top to bottom, to finish everything by 10:00 PM tonight. One for John, one shared by Emanuel and Luis, and one presentation run sheet for the Google Meet recording.

**Architecture:** Guide sources are Markdown in `/Users/jc/finals-sys-int/deliverables/src/`. `build_guides.py` replaces `{{KIT:<member>:<platform>}}` markers with a generated, copy-paste command block built from `kits/<member>/kit.json` and the kit files (heredocs). It writes the expanded Markdown to `deliverables/build/` and calls `/Users/jc/finals-sys-int/social-coding-app/docs/build_pdf.sh` to make `deliverables/*.pdf`. The kit code inside the PDFs is therefore always byte-identical to the verified kits.

**Tech Stack:** Python 3 stdlib, pandoc + Chrome (via `build_pdf.sh`).

**Spec:** `/Users/jc/finals-sys-int/brain/source/finals-guidelines.md` (video segments + rubric), `/Users/jc/finals-sys-int/brain/project.md`, `/Users/jc/finals-sys-int/kits/*/kit.json`, `/Users/jc/finals-sys-int/social-coding-app/docs/jenkins-setup.md` (Jenkins steps: reuse, don't contradict).

## Global Constraints
- **Audience: "even a 5-year-old".** Every step is a numbered action: exactly what to click (with **bold** UI labels in quotes as they appear on screen) or one code block to paste. Each step ends with **"✅ You should see: …"**. No step needs knowledge from outside the guide. Each command block is one paste. Never say "just" or "simply".
- Platform rules:
  - John is on **macOS Terminal**: `python3`, `.venv/bin/python`.
  - Emanuel and Luis are on **Windows + Git Bash**: install **Git for Windows** (git-scm.com, default options) and **Python 3** (python.org, tick **"Add python.exe to PATH"**). Every command runs in **Git Bash**: `python`, `.venv/Scripts/python`. Repos live in `~/social-coding-app`.
- Facts:
  - Repo `https://github.com/ichigokekiii/social-coding-app`.
  - GitHub: John `ichigokekiii`, Emanuel `Leunewashere`, Luis `lg-araneta`.
  - Reviewers (from kit.json): Emanuel→Luis, Luis→John, John→Emanuel.
  - Merge button: **"Squash and merge"** only.
  - Jenkins at `http://localhost:8080` on John's Mac. Credentials `webex-bot-token`, `webex-room-id`.
  - Webex space name: **"Social Coding CI"**. Recording: **Google Meet's Record button** (the team has it).
  - Deadline **10:00 PM**.
- **Secrets:** guides tell people where to paste tokens (Jenkins UI or `export` in their own terminal) and warn **never to commit, screenshot or post them in chat**. No real token values appear anywhere.
- **Idempotent commands:** branch with `git switch -C`, write files with `cat > file <<'KIT_EOF'`, and use `git remote add origin … 2>/dev/null || git remote set-url origin …`. Pasting a block twice must be harmless.
- Order of PR merges: **Emanuel → Luis before recording; John's merges live on camera.**

## Review Focus
1. **A heredoc block breaks when pasted** (tabs, a `KIT_EOF` inside the code, CRLF). `build_guides.py` asserts no kit line equals `KIT_EOF`, and expands tabs.
2. **A Windows path or command in John's Mac guide, or the reverse.** The reviewer checks every block against the platform rules.
3. **A step with no "✅ You should see"**: the reviewer counts the numbered steps against the checkmarks.
4. **The live demo stalls** (Jenkins polls each minute). The run sheet gives the presenter a 60-second filler line and a fallback (Jenkins "Build Now").
5. **A guide asks someone to wait on something nobody started.** Each guide's timeline names who unblocks whom ("wait until John posts 'repo is up' in Messenger").

---

### Task 1: Guide builder

**Files:** Create `/Users/jc/finals-sys-int/deliverables/build_guides.py`, `/Users/jc/finals-sys-int/deliverables/test_build_guides.py`.

**Interfaces (Produces):**
- `kit_block(member: str, platform: str) -> str`. `platform` is `"mac"` or `"windows"`. Returns one fenced `bash` block: `cd <repo>` (mac: `~/finals-sys-int/social-coding-app`, the original repo with its `.venv`; windows: `~/social-coding-app`) → `git switch main` → `git pull` → `git switch -C <branch>` → one `cat > <file> <<'KIT_EOF'` … `KIT_EOF` per kit file → run the tests (`.venv/bin/python` or `.venv/Scripts/python`, `-m unittest discover -s . -p "test_*.py" -v`) → `git add <files>` → `git commit -m "<commit>"` → `git push -u origin <branch>`.
- `expand(text: str) -> str`. Replaces every `{{KIT:<member>:<platform>}}` marker. Unknown markers raise `ValueError`.
- `main() -> int`. Expands every `deliverables/src/*.md` into `deliverables/build/`, then runs `build_pdf.sh` for each → `deliverables/<NAME>.pdf`. Prints one line per PDF. Safe to re-run.

**Tests:** `test_block_has_branch_and_files`, `test_block_uses_windows_python` (`.venv/Scripts/python` present, `.venv/bin` absent), `test_block_uses_mac_python`, `test_file_content_is_verbatim` (the kit file's text appears unchanged inside the block), `test_unknown_marker_raises`, `test_kit_line_equal_to_delimiter_rejected`.

- [x] TDD → commit nothing (the deliverables folder is not a repo). Record results in the report.

### Task 2: `GUIDE-John.md` (macOS) → `GUIDE-John.pdf`

Open with a one-screen **timeline table** (clock times are targets):
| Time | John | Emanuel & Luis |
|---|---|---|
| now–6:45 | Part 1–3 (Webex, MapQuest, Jenkins install) | Install Git + Python (their guide, Part 1) |
| 6:45–7:05 | Part 4 push repo + GitHub settings → Messenger "repo is up" | Accept invite, clone (Part 2) |
| 7:05–7:20 | Part 5 Jenkins job + first ✅ | — |
| 7:20–8:00 | Part 6 review + squash-merge their PRs | Emanuel PR, then Luis PR |
| 8:00–8:20 | Part 7 Kanban + screenshots + deck edits | Rehearse lines |
| 8:20–9:10 | Record (Presentation Guide) incl. **your live PR** | On the Meet |
| 9:10–9:40 | Part 8 upload video, final PR (links + screenshots), rebuild PDF | Review/approve John's final PR |
| 9:40–10:00 | Part 9 submit | — |

Parts:
1. **Webex**: create a bot (developer.webex.com → **"My Webex Apps"** → **"Create a Bot"**), copy the token into a password manager or a note that never gets shared. Create the space **"Social Coding CI"** (web.webex.com works), add Emanuel, Luis and the bot's `@webex.bot` address. Get the roomId with one `curl` block (the token pasted into an `export` line first).
2. **MapQuest**: sign up at developer.mapquest.com → **"Manage Keys"** → copy the key. `export MAPQUEST_KEY=…` goes in `~/.zshrc` with one idempotent block (`grep -q MAPQUEST_KEY ~/.zshrc || echo 'export MAPQUEST_KEY=PASTE_HERE' >> ~/.zshrc`, then the instruction to open the file and paste).
3. **Jenkins install**: as in `docs/jenkins-setup.md` (brew install, services start, unlock password, suggested plugins, admin user, the two Secret-text credentials). Add: System Settings → Battery → **prevent sleeping** while plugged in, during recording.
4. **Push the repo**:
   - git name: `git config --global user.name "John Constantine Acuesta"` and email.
   - Rewrite the existing commits' author: `git rebase -r --root --exec "git commit --amend --no-edit --reset-author"`. Marked: **only before the first push**.
   - Create the **public** repo `social-coding-app` (no README).
   - `git remote add …` (idempotent form), then `git push -u origin main`.
   - Settings → **Collaborators** (add both).
   - Branch protection on `main` (require PR + 1 approval).
   - **General → Pull Requests**: allow squash merging only.
   - Post "repo is up" in Messenger.
5. **Jenkins job**: New Item → Pipeline → Pipeline script from SCM, then **Build Now** → ✅ the Webex space shows "✅ John Constantine Acuesta … PASSED".
6. **Reviewing PRs** (do it for Luis's PR; Emanuel's goes to Luis): open the PR → **"Files changed"** → click the **+** beside a line → write a short comment (suggested comment text given) → **"Review changes"** → **"Approve"** → **"Squash and merge"** → **"Confirm squash and merge"**. Within 1 minute, Jenkins runs and Webex names the author. Tell John to screenshot (Cmd+Shift+4) and save each shot into `~/finals-sys-int/social-coding-app/docs/paper/screenshots/` with the **exact file names** from `docs/paper/screenshots/README.md`.
7. **Kanban**: GitHub → **Projects** → **New project** → **Board**. Rename the columns Backlog / In Progress / In Review / Done. Add items (list the 10 user stories from the paper's sprints table plus the 3 PRs) and link the project to the repo. Screenshot it as `kanban.png`. Then apply the **deck change list** from the Presentation Guide to the existing slides.
8. **After recording**:
   - Upload to YouTube as **Unlisted**, with a description template that includes the repo link.
   - Branch `docs/final-links`. Replace `<VIDEO_LINK>` in `README.md` and `docs/paper/paper.md`, run `bash docs/paper/build.sh`, commit the PDF + screenshots, push, open a PR, have Emanuel approve, squash-merge.
   - Optional ❌ demo (cut first if late): a second Jenkins job on branch `demo/fail` with a deliberately failing test. Screenshot `jenkins-failed-build.png`, then delete the branch.
9. **Submit**: a checklist (the PDF opens, the title page is right, both links work in a private window, the video is 5–10 min with all 3 on camera, the repo shows 3 authors). Attach `docs/paper/IT26210-Final-Documentation.pdf`.
- Include `{{KIT:john:mac}}` in the Presentation Guide's live-demo section only (John pastes it **during the recording**), not in Part 6.

- [x] Write it → build → read the PDF start to finish, checking each step against the Global Constraints.

### Task 3: `GUIDE-Emanuel-and-Luis.md` (Windows + Git Bash) → `GUIDE-Emanuel-and-Luis.pdf`
Parts:
1. **Install**: Git for Windows, Python 3 (tick **Add python.exe to PATH**), open **Git Bash**. ✅ `git --version` and `python --version` both print versions. If `python` opens the Microsoft Store: Settings → **App execution aliases** → turn off both Python aliases.
2. **Join and clone**: accept the GitHub invite email. Set the git name/email (`git config --global user.name "Emanuel R. Ceniza"` / `"Luis Gabriel C. Araneta"`; tell them to pick their line). Put their full name in their GitHub profile. Then `cd ~ && git clone https://github.com/ichigokekiii/social-coding-app.git && cd social-coding-app && python -m venv .venv && .venv/Scripts/python -m pip install -r requirements.txt`. The first push opens a browser sign-in; sign in as yourself.
3. **Emanuel's part** (wait for John's "repo is up"): `{{KIT:emanuel:windows}}`. Then: open the link Git prints → **"Create pull request"** → reviewers ⚙ → `lg-araneta` → create. Post the PR link in Messenger.
4. **Luis's part** (after Emanuel's PR is merged, so Webex shows them in order): first review Emanuel's PR (same click path as John's Part 6, ending in **Squash and merge**). Then `{{KIT:luis:windows}}`, and open a PR with reviewer `ichigokekiii`.
5. **Watch Webex**: ✅ "<your name> … PASSED". If ❌: run the test command shown in your block, read the first `FAIL`, and message John.
6. **What to say on camera** (one card each, about 45 seconds, in plain words, rehearse twice):
   - Emanuel covers `api_client.py`: `get_route_info` builds HTTPS params, `_get_json` turns failures into `ApiError`, the paper's mocked test, `notifier.py`'s POST to `/v1/messages`, and his `directions.py`.
   - Luis covers unittest + `unittest.mock` (no real network in tests), the Jenkinsfile stages, why the notifier never fails the build, and his `validators.py` (rejects empty/identical places, checks IPv4/IPv6).
   - Each card names the exact file and function to show on screen during their part.

- [x] Write it → build → reread from a Windows user's point of view.

### Task 4: `PRESENTATION-GUIDE.md` → `PRESENTATION-GUIDE.pdf`
1. **Before you hit Record (8:15)** checklist:
   - Jenkins running, and the last build green.
   - The Webex space open in a browser tab.
   - Terminal in `~/finals-sys-int/social-coding-app`, font zoomed (Cmd + three times), `echo $MAPQUEST_KEY` non-empty.
   - VS Code/editor at 150% zoom on the files each speaker shows.
   - GitHub tabs: repo, PR list, Kanban.
   - Do Not Disturb on, phones silent, cameras on.
   - Google Meet → **Activities → Recording → Start recording** (the team has Record).
2. **Run sheet table** (time · speaker · what they say, as a short verbatim script · what's on screen · who shares). Target 8:00, hard limits 5:00–10:00:
   - 0:00–1:00 intro + roles (all, in turn)
   - 1:00–2:15 Agile journey (John): 3 sprints, Messenger/Google Chat check-ins, weekly Meet, Kanban + PR list on screen
   - 2:15–3:15 Emanuel's card
   - 3:15–4:15 Luis's card
   - 4:15–4:45 architecture slide (John)
   - 4:45–5:30 obstacle story (John): merge author vs PR author → squash-merge, with before/after
   - 5:30–7:30 **live demo** (John drives, Emanuel narrates Webex):
     - Paste `{{KIT:john:mac}}` and show the tests passing.
     - Open the PR, Emanuel approves on his screen (or says "approved"), squash-merge.
     - Show Jenkins detecting the commit (≤60 s, with the filler line: "While Jenkins polls GitHub — it checks every minute — notice the stages: Checkout, Install, Run Unit Tests…"). Fallback: click **Build Now**.
     - Show Webex receiving "✅ John Constantine Acuesta … PASSED".
     - Run `.venv/bin/python trip_summary.py "Manila" "Quezon City"` live. Fallback if MapQuest errors: show the unit tests and the error handling.
   - 7:30–8:00 recommendations + close (John).
3. **Code glimpse**: which snippet each speaker shows (`_get_json`, `send_webex_message`, the Jenkinsfile `post` block, `format_trip`).
4. **Deck change list** (the team's existing deck; the format is unknown): slide by slide, the title and 3–5 bullets each, about 10 slides: Title, Problem & value, Team & roles, Agile process, Architecture (use `docs/paper/architecture.png`), Social-coding workflow (`workflow.png`), Emanuel's part, Luis's part, Obstacle & fix, Live demo, Recommendations, Thank you + repo link. Mark which existing slides to delete if they describe the old Address Card app.
5. **After Stop recording**: where Meet saves it (the organizer's Google Drive → **Meet Recordings**), how to download the MP4, YouTube **Unlisted** upload, and a description template with the repo link + member roles.
6. **If something breaks while recording**: keep going and narrate the fix, since the rubric rewards handling the obstacle. Re-record only if the demo didn't happen at all.

- [x] Write it → build → time the scripts read aloud (≈130 words/min; total 7–9 min).

### Task 5: Final build
- [x] `python3 deliverables/build_guides.py` → 3 PDFs in `/Users/jc/finals-sys-int/deliverables/`. Open each and confirm the kit blocks render with no wrapping inside heredocs (CSS `pre { white-space: pre }` for guides if needed: pass an extra CSS). Re-run: identical output.
