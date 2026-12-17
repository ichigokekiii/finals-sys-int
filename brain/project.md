# Project facts

Facts that live nowhere else. Check the live repo before trusting anything about its contents. These notes were taken on 2026-12-17.

## Course & topic
- IT26210 System Integration and Architecture (DEVASC), final alternative assessment.
- Topic: **"Social Coding" Collaboration App** (topic #10). See `source/finals-guidelines.md`.
- Due **2026-12-17**.

## Team (from the current documentation)
| Member | Role | Likely GitHub (from CONTRIBUTING.md) |
|---|---|---|
| ACUESTA, John Constantine C. | Scrum Leader (merge approvals, backlog) | `ichigokekiii` (repo owner). Confirm. |
| CENIZA, Emanuel R. | Lead Developer / API Integration (REST script, Webex bot, Jenkinsfile) | `Leunewashere`? Confirm. |
| ARANETA, Luis Gabriel C. | QA Engineer / Recorder (tests, pipeline testing, notes, docs) | `lg-araneta` |

## Decision 2026-12-17: NEW repo
John chose a new repo that matches the paper. Local path: `social-coding-app/` (its own git repo, code on local `main`). Proposed GitHub name `social-coding-app`. Not pushed yet. The old repo below stays as Activity 3/4 history and is not the finals repo.

This Mac has no Docker and no ngrok. Jenkins goes in via Homebrew and polls GitHub every minute.

## Old repo: https://github.com/ichigokekiii/sys-ad (public)
What it **actually** contains:
- The **Address Card** Flask app (Project Activity 3, Option 2: IP geolocation). Files: `app.py`, `ipinfo.py` (lookup chain ipwho.is → ipapi.co → ipify), `places.py` (Metro Manila search), `fun.py` (roast/quiz), `templates/`, `static/`, `render.yaml` + `Procfile` (Render deploy, live at address-card.onrender.com).
- Tests use **pytest** with a fake `get` that never opens a socket: `tests/test_app.py`, `test_fun.py`, `test_ipinfo.py`, `test_places.py`.
- `tasks.csv` is the backlog (10 items across 3 sprints). `CONTRIBUTING.md` sets the rule of one branch, one PR, one reviewer per change.
- Branches: `main`, `john/activity4-features` (open PR: typed-address lookup, raw JSON toggle, CSV log), `mod6-jenkins` (Cisco sample_app lab, unrelated).
- Commits: 12, **all by one author** ("Cake"/ichigokekiii). Only **1 PR**, and it was never merged.
- **Missing:** `Jenkinsfile`, any Webex notifier code, Jenkins setup, and commits/PRs by Ceniza and Araneta.

## Current documentation
- File: `/Users/jc/Downloads/IT26210-System-Integration-and-Architecture-2.docx`. Markdown copy: `source/current-documentation.md`.
- All five sections are written, but they describe a project that is **not in the repo**. See `gap-analysis.md`.

## Grilled facts (2026-12-17, 5:30 PM)
- Must finish by **10:00 PM** tonight.
- Title page: Instructor **Mike Victorio**, section **4ITE**, **University of Santo Tomas (UST)**.
- GitHub accounts: John `ichigokekiii`, Emanuel `Leunewashere`, Luis `lg-araneta` (all confirmed).
- Agile: 3 sprints, async check-ins on **Messenger + Google Chat**, weekly Google Meet. The Webex space is for CI notifications.
- Code: Sonnet writes all of it, including each member's feature. Each member pushes their own kit from their own account and explains it. Copy-paste PDF guides: `GUIDE-John.pdf`, `GUIDE-Emanuel-and-Luis.pdf`, `PRESENTATION-GUIDE.pdf`.
- Emanuel and Luis use **Windows** (Git Bash). John uses macOS.
- Video: Google Meet recording (they have Record). The existing slide deck isn't shared with us, so the presentation guide carries a slide-by-slide change list.
- Paper: Markdown in the repo `docs/paper/`, built to PDF with Chrome headless. This Mac has no Word, LibreOffice or LaTeX.
- Cut order: ❌ demo → .docx → extra citation checks. Never cut: the live demo, the 3 PRs, the title page, the PDF, the video.

## Status 2026-12-17 ~6:15 PM (execution by Sonnet finished; fix wave on guides running)
Built, all local and **not pushed**:
- `social-coding-app/` (local `main`, 23 tests): api_client.py, notifier.py, Jenkinsfile, README, docs/jenkins-setup.md, **docs/paper/** (paper.md, build.sh, diagrams, placeholder screenshots, built PDF + docx), docs/build_pdf.sh + print.css toolchain.
- `kits/{emanuel,luis,john}/`: one feature each (directions.py, validators.py, trip_summary.py + tests + kit.json). `kits/verify_kits.sh` proves them (ALL KITS OK). Each member pastes their kit and PRs it from their own account.
- `deliverables/`: GUIDE-John.pdf, GUIDE-Emanuel-and-Luis.pdf, PRESENTATION-GUIDE.pdf. Sources in `deliverables/src/*.md`. Rebuild: `python3 deliverables/build_guides.py`. Kit code inside the guides is generated from `kits/`.
- Merge rule (single): the reviewer approves, the AUTHOR presses Squash and merge. Reviewers: Emanuel->Luis, Luis->John, John->Emanuel.
- Real Webex text: `✅ Build PASSED: commit by **<author>** on origin/main (build #N). <url>`.
Remaining for humans: Webex bot + space, MapQuest key, Jenkins install, push repo, three PRs, screenshots, record Meet, upload, final links PR, rebuild PDF, submit. See GUIDE-John.pdf.

## Status 2026-12-17 ~7:15 PM
Done by sessions (all local, nothing pushed): paper fixes (commit d1ee1e1, 21 pages, 23 tests); independent guide review (`deliverables/review-findings-2.md`: 0 critical, 7 important fixed; recording start set to 8:20 PM; red-build demo kept); Plan D one-script package (`deliverables/ready-to-send/emanuel-kit.sh`, `luis-kit.sh`, `MESSAGE-TO-SEND.md`, guide rewritten to lead with the script). Scripts tested twice each vs a local bare repo; Windows/Git Bash untested. Remaining is human: see GUIDE-John.pdf.
