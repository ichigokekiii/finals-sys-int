# Plan A: Member Feature Kits

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax. Every subagent: `model: "sonnet"`, `effort: "low"`. Run order: **A → B → C** (Plan C embeds these kits).

**Goal:** Write, test and package one small feature per team member, so each member can paste it in, push it from their own GitHub account, and explain it on camera.

**Architecture:** Each feature is a **new module plus its own test file**, so the three PRs never touch the same file and can merge in any order without conflicts. The kits live outside the repo in `/Users/jc/finals-sys-int/kits/<member>/`. Each kit is exactly the files the member will create, plus `kit.json` (branch, commit message, PR text, reviewer). `kits/verify_kits.sh` proves each kit, and all three together, pass the full suite on a fresh copy of the repo.

**Tech Stack:** Python 3 stdlib `unittest` + `unittest.mock`, `requests`; existing `api_client.py` in `/Users/jc/finals-sys-int/social-coding-app`.

**Spec:** `/Users/jc/finals-sys-int/brain/source/finals-guidelines.md` (rubric: each member explains the code they implemented) and `/Users/jc/finals-sys-int/brain/project.md`.

## Global Constraints
- **Do not modify `/Users/jc/finals-sys-int/social-coding-app`**. Kits live only in `/Users/jc/finals-sys-int/kits/`. Tests run against a throwaway copy of the repo.
- Existing interfaces to reuse (from `api_client.py`): `MAPQUEST_URL`, `TIMEOUT` (=10), `class ApiError(Exception)`, `_get_json(session, url, **kwargs)` (raises ApiError on network error, non-200 or bad JSON), `get_route_info(origin, destination, unit="m", session=requests) -> {"distance","formattedTime","fuelUsed","unit"}`. Read `api_client.py` before writing a kit. Reuse its helpers and never copy them.
- **Kit files are ASCII only**, including output strings. Use `->`, never `→`. Teammates run these on Windows, where non-ASCII console output can crash.
- Each kit adds **only new files** and never edits an existing one.
- Test runner: `python -m unittest discover -s . -p "test_*.py" -v`. Tests never open a socket. Patch `requests.get` (global) or the module-level name the code calls.
- Each module has a CLI: `if __name__ == "__main__": sys.exit(main(sys.argv[1:]))`. `main(argv) -> int` returns 0 on success, and on `ApiError`/`ValueError` returns 1 with `Error: <msg>` on stderr. Wrong arg count prints the usage to stderr and returns 1.
- Code is short and readable for students: short docstrings, no classes beyond what is listed.
- Commit messages follow the paper: `feat: ...` / `test: ...`.

## Review Focus
1. **A kit edits a shared file** → a merge conflict live on camera. `verify_kits.sh` applies all three kits together and the suite must pass.
2. **Non-ASCII output** crashes on a Windows console. `verify_kits.sh` fails if any kit file has a byte > 127.
3. **Empty input reaching the API** (`"" "Makati"`) must fail before any HTTP call. Luis's validator test covers it.
4. **MapQuest route with no `legs`/`maneuvers`** → `ApiError`, not `KeyError`. Test in Task 1.
5. **Re-running the verify script** leaves no leftovers and gives the same result (idempotent). It uses a fresh temp dir every run.

---

### Task 1: Emanuel's kit: turn-by-turn directions

**Files:** Create `kits/emanuel/directions.py`, `kits/emanuel/test_directions.py`, `kits/emanuel/kit.json`.

**Interfaces (Produces):**
- `get_directions(origin: str, destination: str, unit: str = "m", session=requests) -> list[str]`. It calls `_get_json(session, MAPQUEST_URL, params={"key": os.environ.get("MAPQUEST_KEY",""), "from": origin, "to": destination, "unit": unit}, timeout=TIMEOUT)` and returns each `route.legs[*].maneuvers[*].narrative` in order. It raises `ApiError("No directions found")` when `route` or `legs` is missing or there are no maneuvers, and `ApiError` when `info.statuscode` is non-zero (treat a missing `info` as 0, same rule as `get_route_info`).
- `main(argv) -> int`. Usage: `python directions.py "<from>" "<to>"`. Prints `Directions: <from> -> <to>` then `1. <narrative>` per step.

**Tests (`test_directions.py`, `@patch("requests.get")`):**
- `test_returns_narratives_in_order`: 2 legs with maneuvers `["Head north", "Turn left"]` and `["Arrive"]` → `["Head north", "Turn left", "Arrive"]`.
- `test_sends_key_from_env`: env `MAPQUEST_KEY=abc` → `params["key"] == "abc"`, `timeout == 10`.
- `test_missing_legs_raises`: `{"route": {}}` → `ApiError`.
- `test_bad_statuscode_raises`: `{"info": {"statuscode": 402}, "route": {}}` → `ApiError`.
- `test_main_prints_numbered_steps`: patch `directions.get_directions` → `["A","B"]`. stdout contains `1. A` and `2. B`, returns 0.
- `test_main_api_error_returns_1`.

**kit.json:** `{"member":"Emanuel","github":"Leunewashere","branch":"feature/route-directions","files":["directions.py","test_directions.py"],"commit":"feat: add turn-by-turn directions from MapQuest","pr_title":"feat: turn-by-turn directions","pr_body":"Adds directions.py: prints each MapQuest maneuver as a numbered step. Tests mock the API.","reviewer":"lg-araneta"}`

- [x] TDD in a scratch copy (`cp -R social-coding-app $TMP/repo`, add the kit files, see the tests fail, implement, see them pass), then copy the final files into `kits/emanuel/`.

### Task 2: Luis's kit: input validation (QA)

**Files:** Create `kits/luis/validators.py`, `kits/luis/test_validators.py`, `kits/luis/kit.json`.

**Interfaces (Produces):**
- `validate_locations(origin: str, destination: str) -> tuple[str, str]`. Strips both. Raises `ValueError("Origin is required")` or `ValueError("Destination is required")` when either is empty after stripping, and `ValueError("Origin and destination must be different")` when they're equal ignoring case. Otherwise returns the stripped pair.
- `validate_ip(address: str) -> str`. `""` returns `""` (means "my own IP"). Otherwise it checks with `ipaddress.ip_address(address.strip())` and returns the normalized string. Invalid input raises `ValueError("Not a valid IPv4 or IPv6 address: <address>")`.
- `main(argv) -> int`. `python validators.py route "<from>" "<to>"` or `python validators.py ip "<addr>"`. Prints `OK: ...` and returns 0, or prints `Error: ...` and returns 1.

**Tests (`test_validators.py`, no mocks needed):**
- `test_strips_spaces`: `("  Manila ", " Makati")` → `("Manila", "Makati")`
- `test_empty_origin_rejected`: `("", "Makati")` → `ValueError` with "Origin is required"
- `test_empty_destination_rejected`
- `test_same_place_rejected`: `("Manila", "manila")`
- `test_ipv4_ok`: `"8.8.8.8"` → `"8.8.8.8"`
- `test_ipv6_ok`: `"2001:4860:4860::8888"` → same
- `test_blank_ip_means_own`: `""` → `""`
- `test_bad_ip_rejected`: `"999.1.1.1"` → `ValueError`
- `test_main_returns_1_on_bad_input`: stderr contains "Error:"

**kit.json:** `{"member":"Luis","github":"lg-araneta","branch":"test/input-validation","files":["validators.py","test_validators.py"],"commit":"test: add input validation for locations and IP addresses","pr_title":"test: input validation","pr_body":"Adds validators.py with tests: empty or identical locations and invalid IPv4/IPv6 are rejected before any API call.","reviewer":"ichigokekiii"}`

- [x] TDD as in Task 1 → copy into `kits/luis/`.

### Task 3: John's kit: trip summary table (the LIVE demo PR)

**Files:** Create `kits/john/trip_summary.py`, `kits/john/test_trip_summary.py`, `kits/john/kit.json`.

**Interfaces (Produces):**
- `format_trip(origin: str, destination: str, miles: dict, km: dict) -> str`. Plain-ASCII table:
  ```
  Trip: Manila -> Quezon City
  +-----------+----------+
  | Distance  | 5.40 mi  |
  |           | 8.69 km  |
  | Time      | 00:08:32 |
  | Fuel used | 0.25 gal |
  +-----------+----------+
  ```
  Distances use 2 decimals. Fuel shows `n/a` when `miles["fuelUsed"]` is None. Column widths may be computed, but the labels and values must appear exactly as shown.
- `summarize(origin: str, destination: str, session=requests) -> str`. Calls `get_route_info(origin, destination, "m", session)` and `get_route_info(origin, destination, "k", session)` (import the name into the module, so tests patch `trip_summary.get_route_info`), then `format_trip`.
- `main(argv) -> int`. Usage: `python trip_summary.py "<from>" "<to>"`.

**Tests (`test_trip_summary.py`):**
- `test_table_has_both_units`: miles `{"distance":5.4,"formattedTime":"00:08:32","fuelUsed":0.25,"unit":"m"}` and km `{"distance":8.69,...,"unit":"k"}` → output contains `Trip: Manila -> Quezon City`, `5.40 mi`, `8.69 km`, `00:08:32`, `0.25 gal`.
- `test_missing_fuel_shows_na`.
- `test_summarize_asks_both_units`: patch `trip_summary.get_route_info`. The calls' unit args are `"m"` and `"k"`.
- `test_main_api_error_returns_1`.
- `test_output_is_ascii`: `format_trip(...).isascii()`.

**kit.json:** `{"member":"John","github":"ichigokekiii","branch":"feature/trip-summary","files":["trip_summary.py","test_trip_summary.py"],"commit":"feat: add trip summary table in miles and kilometers","pr_title":"feat: trip summary table","pr_body":"Adds trip_summary.py: one table with distance in mi and km, time and fuel. Merged live in the video.","reviewer":"Leunewashere"}`

- [x] TDD as in Task 1 → copy into `kits/john/`.

### Task 4: Kit verifier

**Files:** Create `/Users/jc/finals-sys-int/kits/verify_kits.sh`.

**Behaviour:** `bash kits/verify_kits.sh` (safe to re-run):
1. `TMP=$(mktemp -d)`, trap-delete on exit.
2. For each of `emanuel luis john`: copy the repo (without `.git`/`.venv`) to `$TMP/<m>`, copy in that kit's `kit.json["files"]`, and run `/Users/jc/finals-sys-int/social-coding-app/.venv/bin/python -m unittest discover -s . -p "test_*.py"` → must pass.
3. Copy the repo to `$TMP/all`, add all three kits, run the suite → must pass (proves no conflicts).
4. Fail if any kit file holds a non-ASCII byte (`LC_ALL=C grep -nP '[^\x00-\x7F]'`), or a kit file already exists in the repo.
5. Print `ALL KITS OK` and exit 0, otherwise print the failing step and exit 1.

- [x] Write it, then run it. Expected last line: `ALL KITS OK`.
