# Gap analysis: current state vs. rubric (2026-12-17)

> **Update 2026-12-17 (evening):** Paper rewritten and built (docs/paper, 21 pages, 25 refs), kits built, 3 guides built. Still needs humans: accounts/tokens, Jenkins, three PRs, screenshots, video. Details in project.md.

> **Update 2026-12-17:** John chose a NEW repo. Its code is built and tested in `social-coding-app/` (merged into local `main`, not pushed): api_client.py (MapQuest + ipapi.co), notifier.py (Webex), Jenkinsfile, README, docs/jenkins-setup.md. 23 tests pass. That closes most of §A's code gap. Still open: push to GitHub, Webex bot, Jenkins install, each member's own PR, video, and the paper fixes (§B). Section B's 'Repo reality' column now describes the OLD repo. The new repo matches the paper's file names, but the paper's Jenkinsfile listing and repo URL still need updating.

> **Demo risk:** ipapi.co answered HTTP 429 (rate limited) during a live test. Rehearse the demo, and lead with `route` (MapQuest) if ipapi.co keeps answering 429.

Severity: 🔴 grade-killing · 🟠 costs points · 🟡 polish.

## A. The thing being demoed does not exist yet (video = 60%)
- 🔴 **No Jenkinsfile, no Jenkins server, no Webex notifier.** The topic and the 25% demo need: a live commit → a Jenkins build → a Webex message naming the member. None of it is built.
- 🔴 **Social coding proof is missing.** Every commit is by one author, and the only PR is unmerged. The topic is literally "announce which team member deployed". Ceniza and Araneta each need their own branch → PR → review → merge, under their own GitHub accounts.
- 🔴 **No video** exists yet.
- 🟠 No visual Kanban. `tasks.csv` is a backlog file, but the rubric wants a board on screen (GitHub Projects works).

## B. The documentation describes a different codebase (doc = 40%)
The paper's claims do not match the repo. A grader who opens the repo will see the mismatch.
| Paper says | Repo reality |
|---|---|
| `api_client.py`, `notifier.py`, `test_api_client.py` | `app.py`, `ipinfo.py`, `places.py`, `fun.py`, `tests/test_*.py` |
| MapQuest Directions + ipapi.co | ipwho.is → ipapi.co → ipify, OpenFreeMap/MapLibre. No MapQuest. |
| `unittest` + `python -m unittest discover` | **pytest** |
| Jenkinsfile in repo root, ngrok, polling fallback | No Jenkinsfile |
| "Two one-week sprints" | `tasks.csv` shows **3 sprints** |
| Challenge: "refactored to inject an HTTP session" | Tests inject a fake `get`. Partly true. Reword to match. |

Other doc problems:
- 🟠 **No title page** (required). There's a duplicated "5. Conclusion with Recommendation" heading. Code blocks lost their line breaks in the docx.
- 🟠 **Architecture diagram is ASCII text.** Rubric "Excellent" wants a proper diagram. Make a real image (draw.io/Mermaid → PNG).
- 🟠 **Jenkinsfile bug in the paper:** `${GIT_COMMITTER_NAME}` is not set by Jenkins by default, so the message would name nobody. Use `git log -1 --format=%an`. With "Squash and merge", that resolves to the PR author.
- 🟠 **Shaky citations.** Several look invented or mis-attributed:
  - "Cisco Systems (2023) *Network Programmability and Automation Fundamentals*". The real book is by Abuelenain, Doering, Huang, Yuan, et al. (Cisco Press, 2021).
  - "Cisco Networking Academy (2023) *DEVASC 200-901 Official Cert Guide*". The real one is Jackson, Gooley, Iliesiu & Malegaonkar (Cisco Press, 2020).
  - "ONF (2022) *SDN Architecture Overview*". ONF's real reports are TR-502 (2014) and TR-521 (2016).
  - The Requests docs are not authored by the PSF in the way cited. Version 2.31.0 is dated.
  - Verify **every** entry before submitting. Replace MapQuest with the APIs actually used (ipwho.is, ipify, OpenFreeMap/MapLibre, Render).
- 🟡 Lit review has no YANG/NETCONF discussion. That's allowed (the brief says "CI/CD, YANG, **or** Agile"), but one paragraph would strengthen the SDN section.
- 🟡 Screenshots are missing as evidence: Jenkins stage view, Webex room, PR review comments, Kanban.

## C. Repository hygiene
- 🟠 README describes Activity 3 only. It needs: the finals topic, CI/CD + Webex section, team roles, video link, and how to run the tests.
- 🟡 `CONTRIBUTING.md` still says "GITHUB_USERNAME_OF_JOHN" and `git clone [GitHub repository link]`. Fill these in.
- 🟡 `mod6-jenkins` branch is unrelated lab work. Leave it or delete it, but don't demo it.

## Biggest risk
Today is the due date. The critical path is: Webex bot → Jenkins running and reachable → Jenkinsfile + notifier merged → three members' PRs merged with announcements → record the video → fix the paper → PDF. If time is short, cut the doc polish before the demo. The demo is worth 25%, and the rest of the video depends on it.
