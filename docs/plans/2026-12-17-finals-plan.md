# Social Coding Collaboration App: Finals Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking. Subagents run on `model: "sonnet"`, `effort: "low"` (see `/CLAUDE.md`).

**Goal:** Build a new repo whose code matches the team's paper (`api_client.py`, `notifier.py`, `test_api_client.py`, `Jenkinsfile`). Then run the social-coding round, fix the paper, and record the video, all by 2026-12-17.

**Architecture:** A Python CLI (`api_client.py`) calls MapQuest Directions and ipapi.co over HTTPS. A merge to `main` makes Jenkins (polling GitHub every minute, plus a webhook if one is reachable) run `python -m unittest discover`, then call `notifier.py`. The notifier posts "✅/❌ <commit author> … build #N" to the team Webex room.

**Tech Stack:** Python 3 stdlib `unittest` + `unittest.mock`, `requests`; Jenkins LTS via Homebrew on John's Mac; Webex Messages API (bot token); GitHub + GitHub Projects.

**Plans A, B, C executed 2026-12-17 ~6:20 PM; Plan D (one-script package for Emanuel and Luis) plus a guide review and paper fixes done ~7:15 PM.** Remaining work is human: follow deliverables/GUIDE-*.pdf. Revised: Task 4 uses the pre-built kits, Task 5 (paper) is done except real screenshots and the video link.

**Execution plans (2026-12-17 evening, run in order with Sonnet):** `2026-12-17-A-member-kits.md` → `2026-12-17-B-paper.md` → `2026-12-17-C-guides-presentation.md`. Humans follow the PDFs in `deliverables/`. Deadline 10:00 PM.

**Spec:** `brain/source/finals-guidelines.md` (rubric), `brain/source/current-documentation.md` §4.2–4.4 (the design the code must match), `brain/gap-analysis.md`.

## Global Constraints
- Local repo path: `/Users/jc/finals-sys-int/social-coding-app` (its own git repo). Proposed GitHub name: `social-coding-app`. John creates the GitHub repo and pushes.
- Module and test names exactly as the paper says: `api_client.py`, `notifier.py`, `test_api_client.py` (plus `test_notifier.py`), all at the repo root.
- Test runner: `python -m unittest discover -s . -p "test_*.py" -v`. Tests never open a socket. They patch `api_client.requests.get` / `notifier.requests.post`.
- The paper's test must pass **verbatim**: `get_route_info('Manila', 'Quezon City')` with a patched `requests.get` returning `{'route': {'distance': 5.4, 'formattedTime': '00:08:32'}}` → `result['distance'] == 5.4` and `'formattedTime' in result`.
- MapQuest: `GET https://www.mapquestapi.com/directions/v2/route` with params `key`, `from`, `to`, `unit` (`m` = miles, `k` = km). The key comes from env `MAPQUEST_KEY`.
- ipapi.co: `GET https://ipapi.co/json/` (own IP) or `https://ipapi.co/<ip>/json/`. A body containing `"error": true` counts as failure.
- Webex: `POST https://webexapis.com/v1/messages`, header `Authorization: Bearer <token>`, JSON `{"roomId": <room>, "markdown": <text>}`.
- Every HTTP call uses `timeout=10`.
- Secrets live only in Jenkins credentials `webex-bot-token` and `webex-room-id` (Secret text) or a git-ignored `.env`.
- Every member change goes branch → PR → one reviewer → **Squash and merge**. That makes the commit author (`git log -1 --format=%an`) the PR author.

## Review Focus
1. **Merge author ≠ feature author.** The notifier must announce `git log -1 --format=%an`, which squash-merge sets to the PR author. Test: `main` uses the author it is given.
2. **Webex down / bad token must not change the build result.** The notifier CLI always exits 0 and prints the error to stderr. Test: `post` raising `requests.RequestException` → `main` returns 0.
3. **Missing `WEBEX_TOKEN`/`WEBEX_ROOM`.** Clear stderr message, exit 0. Test in Task 2.
4. **MapQuest HTTP 200 with a bad location** (no `route`, or `info.statuscode` ≠ 0) → `ApiError`, not `KeyError`. Test in Task 1.
5. **Network failure** (`requests.RequestException`) → `ApiError` with a readable message. The CLI prints it and exits 1. Test in Task 1.

---

### Task 1: REST API client (paper owner: Emanuel Ceniza)

**Files:** Create `api_client.py`, `test_api_client.py`, `requirements.txt` (`requests`), `.gitignore` (`.venv/`, `__pycache__/`, `.env`).

**Interfaces (Produces):**
- `class ApiError(Exception)`
- `get_route_info(origin: str, destination: str, unit: str = "m", session=requests) -> dict`. Returns `{"distance": float, "formattedTime": str, "fuelUsed": float | None, "unit": str}`. Raises `ApiError` on non-200, missing `route`, `info.statuscode` ≠ 0, or `requests.RequestException`. Calls `session.get(URL, params=..., timeout=10)`; the default `session` is the `requests` module, so patching `api_client.requests.get` intercepts it.
- `get_ip_location(ip: str = "", session=requests) -> dict`. Returns `{"ip", "city", "region", "country_name", "latitude", "longitude", "org"}`. Raises `ApiError` on non-200, `"error": true`, or `requests.RequestException`.
- `main(argv: list[str]) -> int`. `route <from> <to> [--metric]` prints distance (mi or km) and time. `ip [address]` prints the location. Returns 0 on success and 1 on `ApiError` (message to stderr). Run from `if __name__ == "__main__": sys.exit(main(sys.argv[1:]))`.

**Tests (`test_api_client.py`, unittest, all `@patch('api_client.requests.get')`):**
- `test_returns_distance_on_success`: the paper's test, verbatim.
- `test_route_sends_key_and_locations`: sets env `MAPQUEST_KEY=abc`. Asserts the call url is the MapQuest URL and params include `key="abc"`, `from="Manila"`, `to="Quezon City"`, `unit="m"`, `timeout=10`.
- `test_route_metric_unit`: `unit="k"` → params `unit="k"`, result `unit == "k"`.
- `test_route_bad_location_raises`: 200 with `{"info": {"statuscode": 402, "messages": ["x"]}}` → `ApiError`.
- `test_route_http_error_raises`: status 403 → `ApiError`.
- `test_route_network_error_raises`: `side_effect=requests.ConnectionError` → `ApiError`.
- `test_ip_location_parses_fields`: payload with city "Manila", country_name "Philippines" → those values returned. URL `https://ipapi.co/8.8.8.8/json/`.
- `test_ip_location_own_ip_url`: `ip=""` → URL `https://ipapi.co/json/`.
- `test_ip_location_error_flag_raises`: `{"error": True, "reason": "RateLimited"}` → `ApiError`.
- `test_main_route_prints_and_returns_0`, `test_main_returns_1_on_api_error` (patch `api_client.get_route_info`, capture stdout/stderr).

- [x] TDD: write tests → run (fail) → implement → `python -m unittest discover -s . -p "test_*.py" -v` all pass → commit `feat: add MapQuest and ipapi.co REST client`.

### Task 2: Webex notifier + Jenkins pipeline + README (paper owners: Emanuel = notifier, Luis = Jenkinsfile/tests)

**Files:** Create `notifier.py`, `test_notifier.py`, `Jenkinsfile`, `README.md`, `docs/jenkins-setup.md`.

**Interfaces (Produces):**
- `build_message(author: str, status: str, build_number: str, branch: str, build_url: str) -> str`. `status` is `"SUCCESS"` (→ "✅ … PASSED") or anything else (→ "❌ … FAILED"). Always contains the author, `#<build_number>`, the branch, and the build URL.
- `send_webex_message(text: str, token: str, room_id: str, session=requests) -> int`. Raises `ValueError` if token or room_id is empty. Posts per the Global Constraints and returns the status code.
- `get_commit_author() -> str`. Runs `git log -1 --format=%an` and returns `"unknown"` on failure.
- `main(argv: list[str], env: dict | None = None, author: str | None = None) -> int`. `argv[0]` is the status. It reads `WEBEX_TOKEN`, `WEBEX_ROOM`, `BUILD_NUMBER`, `GIT_BRANCH`, `BUILD_URL` from `env` (default `os.environ`). **Always returns 0.** Errors go to stderr.

**Tests (`test_notifier.py`):** `test_success_message_names_author_and_passed`, `test_failure_message_says_failed`, `test_send_posts_to_webex` (url, Bearer header, roomId, markdown, timeout=10, returns 200), `test_send_rejects_missing_token`, `test_main_without_env_returns_0` (stderr mentions WEBEX_TOKEN), `test_main_survives_network_error` (post raises `requests.ConnectionError` → returns 0), `test_main_announces_given_author` (patched post receives text containing "Luis").

**Jenkinsfile (declarative):** `triggers { githubPush(); pollSCM('* * * * *') }`. Stages: `Checkout` (`checkout scm`) → `Install` (`python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`) → `Run Unit Tests` (`.venv/bin/python -m unittest discover -s . -p "test_*.py" -v`). `post { success { notify('SUCCESS') } failure { notify('FAILURE') } }`, where notify wraps `withCredentials([string(credentialsId: 'webex-bot-token', variable: 'WEBEX_TOKEN'), string(credentialsId: 'webex-room-id', variable: 'WEBEX_ROOM')]) { sh ".venv/bin/python notifier.py ${status}" }`.

**docs/jenkins-setup.md:** idempotent macOS steps: `brew install jenkins-lts` → `brew services start jenkins-lts` → unlock at http://localhost:8080 → suggested plugins → add the two Secret-text credentials (**John types them**) → New Item "social-coding-app" → Pipeline from SCM (repo URL, `*/main`) → Build Now once, so pollSCM arms. Optional: `brew install ngrok` + GitHub webhook `https://<ngrok>/github-webhook/`.

**README.md:** project name and value proposition, team & roles table, architecture diagram (Mermaid), setup (`python3 -m venv .venv`, `pip install -r requirements.txt`, `export MAPQUEST_KEY=...`), usage examples, run tests, CI/CD + Webex section, branching/commit convention (`feat:`, `test:`, `fix:`, squash-merge), placeholders for the video link and the GitHub URL.

- [x] TDD for the notifier → full suite green → commit `feat: add Webex notifier, Jenkins pipeline and README`.

> Tasks 1–2 done 2026-12-17 on local `main` (not pushed yet) (23 tests pass, reviewed). Next step is Task 3.

### Task 3: Go live (John, by hand)
- [ ] Create the empty public GitHub repo `social-coding-app` and push `main`. Add Ceniza + Araneta as collaborators. Turn on branch protection: PR required, squash merge only.
- [ ] Webex: create the bot at developer.webex.com/my-apps, then a space with all 3 members + the bot. Get the roomId (GET /v1/rooms with the bot token).
- [ ] Jenkins: follow `docs/jenkins-setup.md`. Verify with an empty commit to main → build within ~1 min → ✅ message in Webex.

### Task 4: Social-coding round (each member, on their own account, writes their own small feature)
Each merge must produce a Webex message naming the right person. This is the video's proof footage.
- [ ] **Emanuel** `feature/route-directions` (revised: pre-built kit, `emanuel-kit.sh`): turn-by-turn directions + tests. Reviewer: Luis.
- [ ] **Luis** `test/input-validation` (revised: pre-built kit, `luis-kit.sh`): input validators + tests. Reviewer: John.
- [ ] **John** `feature/trip-summary` (revised: pre-built kit, pasted from GUIDE-John): trip summary table + tests. Reviewer: Emanuel.
- [ ] One deliberately failing PR build (on a branch, never merged) → ❌ message. Screenshot it.
- [ ] GitHub Project board "Finals Sprint" (Backlog / In Progress / In Review / Done) with these items, linked to the PRs.

### Task 5: Paper (John, Luis edits)
- [x] Repo URL → the new repo. Code listings → copy them from the real files. Jenkinsfile listing → the real one (fixes the `GIT_COMMITTER_NAME` bug). Mention squash-merge author logic and pollSCM.
- [x] Title page. Remove the duplicated §5 heading. Restore code line breaks. Real architecture diagram image. Screenshots (Jenkins stage view, Webex room, PR review, Kanban).
- [x] Verify all 18 citations, and fix the bad ones listed in `brain/gap-analysis.md`.
- [x] Conclusion challenges: only ones that really happened.
- [x] Export the PDF at 12pt, single-spaced.

### Task 6: Video (all three), ≈8 min
- [ ] Intro + roles (1:00) → Agile journey + repo/Kanban (1:30) → each member's code (3×1:00) → obstacle (0:45) → **live**: edit, push, PR, squash-merge, Jenkins build, Webex message (2:00) → close (0:30).
- [ ] 1080p, zoomed screens. Upload unlisted to YouTube with the repo link in the description. Add the video link to the README and the paper.

### Task 7: Submission check
- [ ] The PDF has a title page, ≥ 15 sources, and repo + video links. The repo is public with three authors in its history. The video is 5 to 10 min, all members appear, and the links work in a private window.
