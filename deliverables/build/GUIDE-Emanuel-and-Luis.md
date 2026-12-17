---
title: "Emanuel and Luis - Windows Setup and Feature Guide"
---

# Emanuel and Luis: Windows Setup and Feature Guide

This one PDF is for two people on **Windows**. Look at each heading:

- **Both** means Emanuel and Luis each do it on their own computer.
- **Emanuel only** means only Emanuel does it.
- **Luis only** means only Luis does it.

All commands run in **Git Bash** (a black window you will open in Part 1). Copy a whole block, paste it with a right-click, press **Enter**.

**Easiest route (main path): one script.** John sends you one file: `emanuel-kit.sh` (Emanuel) or `luis-kit.sh` (Luis). Save it in your user folder (the folder Git Bash opens in, `C:\Users\your-name`). When it is your turn, type `bash emanuel-kit.sh` (or `bash luis-kit.sh`) in Git Bash and press **Enter**. The script downloads the project, writes your files, runs the tests, commits and pushes, then prints the link for your pull request. If a step fails, the script prints a line starting with **STOP:** that says what to fix. Fix it and run the same command again: running it twice is safe. The big paste blocks in Parts 3 and 4 are the **fallback**, for when the script cannot run.

**Merge rule (everyone):** the reviewer approves, then the author presses **Squash and merge**. Nobody presses merge on someone else's pull request.

**Secrets rule (Both):** never commit, screenshot or post any token or password in chat.

**Timeline: who unblocks whom**

1. John posts **"repo is up"** in Messenger. Emanuel and Luis wait for it before running their script (Part 3 step 1, Part 4 step 7).
2. Emanuel does Part 3 and posts his PR link in Messenger.
3. Luis reviews and approves Emanuel's PR (Part 4) and messages Emanuel "approved, please merge". Emanuel presses **Squash and merge** (Part 3, last step). Then Luis does his own kit and PR.
4. John reviews and approves Luis's PR. Luis presses **Squash and merge** (Part 4, last step).
5. Everything is done by **10:00 PM**.

---

## Part 1: Install (Both)

1. Open your web browser and go to **git-scm.com**. Click **"Download for Windows"**. Open the downloaded file and click **"Next"** on every screen (keep the default options), then **"Install"**, then **"Finish"**.
   ✅ You should see: the installer closes and **Git Bash** is in your Start menu.

2. Go to **python.org**. Click **"Downloads"**, then the yellow **"Download Python 3"** button. Open the file. On the first screen, **tick the box "Add python.exe to PATH"** (bottom of the window). Then click **"Install Now"**, then **"Close"**.
   ✅ You should see: the words "Setup was successful".

3. Click the Windows **Start** button, type `Git Bash`, press **Enter**.
   ✅ You should see: a black window with a `$` sign.

4. Paste this block into Git Bash and press **Enter**:

```bash
git --version
python --version
```

✅ You should see: two lines, like `git version 2.x.x` and `Python 3.x.x`.

5. If `python` opened the Microsoft Store instead of printing a version, do this: click **Start**, type `Manage app execution aliases`, open it, and turn **off** both switches named **"App Installer python.exe"** and **"App Installer python3.exe"**. Close Git Bash, open it again, and repeat step 4.
   ✅ You should see: `Python 3.x.x` printed and no Microsoft Store window.

---

## Part 2: Join and clone (Both)

1. Open your email and find the invite from GitHub to join **ichigokekiii/social-coding-app**. Click **"View invitation"**, then **"Accept invitation"**.
   ✅ You should see: the repository page `social-coding-app` on GitHub.

2. On GitHub, click your picture (top right) → **"Settings"** → **"Public profile"**. In the **"Name"** box type your full name (Emanuel: `Emanuel R. Ceniza`; Luis: `Luis Gabriel C. Araneta`). Click **"Update profile"**.
   ✅ You should see: the message "Profile updated successfully".

3. **Emanuel only.** Paste this into Git Bash and press **Enter**:

```bash
git config --global user.name "Emanuel R. Ceniza"
git config --global user.email "YOUR-GITHUB-EMAIL@example.com"
```

Replace the email in quotes with YOUR email (the one on your GitHub account) **before** pressing Return. If you already pressed Return, just paste the block again with the right email.

Now check what Git stored:

```bash
git config --global user.name
git config --global user.email
```

✅ You should see: your full name on one line and your real email on the next (not `YOUR-GITHUB-EMAIL@example.com`).

4. **Luis only.** Paste this into Git Bash and press **Enter**:

```bash
git config --global user.name "Luis Gabriel C. Araneta"
git config --global user.email "YOUR-GITHUB-EMAIL@example.com"
```

Replace the email in quotes with YOUR email (the one on your GitHub account) **before** pressing Return. If you already pressed Return, just paste the block again with the right email.

Now check what Git stored:

```bash
git config --global user.name
git config --global user.email
```

✅ You should see: your full name on one line and your real email on the next (not `YOUR-GITHUB-EMAIL@example.com`).

5. **Both. Fallback only.** If you run the script (Part 3 or Part 4), skip steps 5 and 6: the script does them. Otherwise wait until John posts **"repo is up"** in Messenger, then paste this block:

```bash
cd ~
[ -d social-coding-app ] || git clone https://github.com/ichigokekiii/social-coding-app.git
cd social-coding-app
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
```

✅ You should see: the last line says `Successfully installed` (or `Requirement already satisfied`) and the `$` comes back.

6. **Both. Fallback only.** Paste this block to check the folder:

```bash
cd ~/social-coding-app && git status
```

✅ You should see: `On branch main` and `nothing to commit, working tree clean`.

**First push note (Both):** the first time you push, a **browser window opens** asking you to sign in to GitHub. Sign in **as yourself** (Emanuel as `Leunewashere`, Luis as `lg-araneta`) and click **"Authorize"**. Then go back to Git Bash. Do not type your password into Git Bash.

---

## Part 3: Emanuel only: add turn-by-turn directions

Start only after John posted **"repo is up"** and you finished Part 2.

1. **Run the script.** In Git Bash, type this and press **Enter**:

```bash
cd ~ && bash emanuel-kit.sh
```

   ✅ You should see: eight headings `== 1/8 ...` to `== 8/8 ...`, then the tests print `OK`, then the last lines start with `DONE.` and `Open pull request: https://github.com/ichigokekiii/social-coding-app/compare/main...feature/route-directions?expand=1`. If a browser opens for sign-in, sign in as `Leunewashere` and click **"Authorize"**.

   **If it fails:**

   - `No such file`: the script is not in your user folder. Move `emanuel-kit.sh` there and run it again.
   - `$'\r': command not found`: Windows changed the file's line endings. Paste `sed -i 's/\r$//' emanuel-kit.sh`, press **Enter**, then run the script again.
   - `STOP: Git does not know your name or email yet`: paste the two `git config` lines it printed (with your name and your GitHub email), then run the script again.
   - `STOP: Python 3 was not found` or `Git is not installed`: finish Part 1, close Git Bash, open it again, run the script again.
   - `STOP: Could not download the project`: check John posted "repo is up" and you accepted the GitHub invitation (Part 2 step 1).
   - `STOP: The tests failed`: copy the red text and send it to John. Nothing was pushed.
   - `STOP: Push failed`: sign in to GitHub as `Leunewashere` in the browser window, then run the script again.

   **Fallback (only if the script cannot run, or John tells you to).** Paste this whole block instead. It does the same things:

```bash
cd ~/social-coding-app
git switch main
git pull
git switch -C feature/route-directions
cat > directions.py <<'KIT_EOF'
"""Turn-by-turn directions from the MapQuest Directions API."""
import os
import sys

import requests

from api_client import MAPQUEST_URL, ApiError, _get_json


def get_directions(origin, destination, unit="m", session=requests):
    """Return the list of maneuver narratives for a route, in order."""
    params = {"key": os.environ.get("MAPQUEST_KEY", ""),
              "from": origin, "to": destination, "unit": unit}
    data = _get_json(session, MAPQUEST_URL, params=params)
    info = data.get("info") or {}
    status = info.get("statuscode", 0)
    if status != 0:
        messages = info.get("messages") or []
        raise ApiError(f"MapQuest error {status}: {'; '.join(messages) or 'no route found'}")
    legs = (data.get("route") or {}).get("legs")
    steps = [m["narrative"] for leg in legs or []
             for m in leg.get("maneuvers") or [] if "narrative" in m]
    if not steps:
        raise ApiError("No directions found")
    return steps


def main(argv):
    """Command line entry point. Returns the exit code."""
    if len(argv) != 2:
        print('usage: python directions.py "<from>" "<to>"', file=sys.stderr)
        return 1
    try:
        steps = get_directions(argv[0], argv[1])
    except (ApiError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(f"Directions: {argv[0]} -> {argv[1]}")
    for number, narrative in enumerate(steps, 1):
        print(f"{number}. {narrative}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
KIT_EOF
cat > test_directions.py <<'KIT_EOF'
"""Tests for directions.py. The MapQuest API is mocked."""
import io
import os
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import MagicMock, patch

import directions
from api_client import ApiError


def fake_response(payload, status=200):
    response = MagicMock()
    response.status_code = status
    response.json.return_value = payload
    return response


def two_leg_route():
    return {"route": {"legs": [
        {"maneuvers": [{"narrative": "Head north"}, {"narrative": "Turn left"}]},
        {"maneuvers": [{"narrative": "Arrive"}]},
    ]}}


class GetDirectionsTests(unittest.TestCase):
    @patch("requests.get")
    def test_returns_narratives_in_order(self, mock_get):
        mock_get.return_value = fake_response(two_leg_route())
        self.assertEqual(directions.get_directions("A", "B"),
                         ["Head north", "Turn left", "Arrive"])

    @patch.dict(os.environ, {"MAPQUEST_KEY": "abc"})
    @patch("requests.get")
    def test_sends_key_from_env(self, mock_get):
        mock_get.return_value = fake_response(two_leg_route())
        directions.get_directions("A", "B")
        kwargs = mock_get.call_args.kwargs
        self.assertEqual(kwargs["params"]["key"], "abc")
        self.assertEqual(kwargs["timeout"], 10)

    @patch("requests.get")
    def test_missing_legs_raises(self, mock_get):
        mock_get.return_value = fake_response({"route": {}})
        with self.assertRaises(ApiError):
            directions.get_directions("A", "B")

    @patch("requests.get")
    def test_bad_statuscode_raises(self, mock_get):
        mock_get.return_value = fake_response(
            {"info": {"statuscode": 402}, "route": {}})
        with self.assertRaises(ApiError):
            directions.get_directions("A", "B")


class MainTests(unittest.TestCase):
    @patch("directions.get_directions", return_value=["A", "B"])
    def test_main_prints_numbered_steps(self, _mock):
        out = io.StringIO()
        with redirect_stdout(out):
            code = directions.main(["X", "Y"])
        self.assertEqual(code, 0)
        self.assertIn("Directions: X -> Y", out.getvalue())
        self.assertIn("1. A", out.getvalue())
        self.assertIn("2. B", out.getvalue())

    @patch("directions.get_directions", side_effect=ApiError("boom"))
    def test_main_api_error_returns_1(self, _mock):
        err = io.StringIO()
        with redirect_stderr(err):
            code = directions.main(["X", "Y"])
        self.assertEqual(code, 1)
        self.assertIn("Error: boom", err.getvalue())

    def test_main_wrong_arg_count_returns_1(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(directions.main(["only-one"]), 1)
        self.assertIn("usage", err.getvalue())


if __name__ == "__main__":
    unittest.main()
KIT_EOF
.venv/Scripts/python -m unittest discover -s . -p "test_*.py" -v && \
  git add directions.py test_directions.py && \
  (git commit -m "feat: add turn-by-turn directions from MapQuest" \
   || echo "already committed") && \
  git push -f -u origin feature/route-directions
```

   ✅ You should see: the tests print `OK`, then Git prints a long web link that starts with `https://github.com/ichigokekiii/social-coding-app/pull/new/`.

2. Hold **Ctrl** and click the link the script printed (or copy it into your browser).
   ✅ You should see: a GitHub page titled **"Open a pull request"** with your branch `feature/route-directions`. If you see a GitHub 404 instead, you are signed in as the wrong account or have not accepted the invitation: sign in as `Leunewashere`.

3. Click the green **"Create pull request"** button.
   ✅ You should see: your new pull request page with the title "feat: turn-by-turn directions".

4. On the right side, click the gear ⚙ next to **"Reviewers"**, click **`lg-araneta`**, then click anywhere blank to close the list.
   ✅ You should see: `lg-araneta` under **"Reviewers"**.

5. Copy the web address from the top of your browser. Open Messenger and post it, with the words "Emanuel PR ready".
   ✅ You should see: your message in the Messenger chat. Never paste a token there.

6. Wait until Luis posts "approved, please merge" in Messenger. On your PR page, click **"Squash and merge"**, then **"Confirm squash and merge"**.

   ✅ You should see: a purple **"Merged"** label at the top of the PR. About 1 minute later Webex shows "✅ Build PASSED: commit by **Emanuel R. Ceniza** on `origin/main` (build #N)" (the name comes from the GitHub profile Name you set in Part 2 step 2).

---

## Part 4: Luis only: review Emanuel's PR, then add input validation

Start only after Emanuel posts his PR link in Messenger.

1. Open Emanuel's PR link from Messenger in your browser. Make sure you are signed in to GitHub as `lg-araneta`.
   ✅ You should see: the PR titled "feat: turn-by-turn directions" with "Review requested" from you.

2. Click the **"Files changed"** tab.
   ✅ You should see: the files `directions.py` and `test_directions.py` with green lines.

3. Put your mouse on a line number in `directions.py`. A blue **+** appears. Click it and type: `Looks good. Errors become ApiError and tests mock the API.` Click **"Start a review"**.
   ✅ You should see: your comment on the line with a **"Pending"** label.

4. Click the green **"Review changes"** button (top right). Pick **"Approve"**, then click **"Submit review"**.
   ✅ You should see: "approved these changes" with a green check.

5. Do not press merge. Open Messenger and post: `Approved, please merge` with Emanuel's PR link.
   ✅ You should see: your message in the Messenger chat.

6. Wait until Emanuel says he merged. Refresh the PR page, then look at the Webex space **"Social Coding CI"** after about 1 minute.
   ✅ You should see: a purple **"Merged"** label on the PR, and in Webex "✅ Build PASSED: commit by **Emanuel R. Ceniza** on `origin/main` (build #N)".

7. Now your own kit. **Run the script.** In Git Bash, type this and press **Enter**:

```bash
cd ~ && bash luis-kit.sh
```

   ✅ You should see: eight headings `== 1/8 ...` to `== 8/8 ...`, then the tests print `OK`, then the last lines start with `DONE.` and `Open pull request: https://github.com/ichigokekiii/social-coding-app/compare/main...test/input-validation?expand=1`. If a browser opens for sign-in, sign in as `lg-araneta` and click **"Authorize"**.

   **If it fails:**

   - `No such file`: the script is not in your user folder. Move `luis-kit.sh` there and run it again.
   - `$'\r': command not found`: Windows changed the file's line endings. Paste `sed -i 's/\r$//' luis-kit.sh`, press **Enter**, then run the script again.
   - `STOP: Git does not know your name or email yet`: paste the two `git config` lines it printed (with your name and your GitHub email), then run the script again.
   - `STOP: Python 3 was not found` or `Git is not installed`: finish Part 1, close Git Bash, open it again, run the script again.
   - `STOP: Could not download the project`: check John posted "repo is up" and you accepted the GitHub invitation (Part 2 step 1).
   - `STOP: The tests failed`: copy the red text and send it to John. Nothing was pushed.
   - `STOP: Push failed`: sign in to GitHub as `lg-araneta` in the browser window, then run the script again.

   **Fallback (only if the script cannot run, or John tells you to).** Paste this whole block instead. It does the same things:

```bash
cd ~/social-coding-app
git switch main
git pull
git switch -C test/input-validation
cat > validators.py <<'KIT_EOF'
"""Input validation for locations and IP addresses (runs before any API call)."""
import ipaddress
import sys


def validate_locations(origin, destination):
    """Strip both places; reject empty or identical ones."""
    origin, destination = origin.strip(), destination.strip()
    if not origin:
        raise ValueError("Origin is required")
    if not destination:
        raise ValueError("Destination is required")
    if origin.lower() == destination.lower():
        raise ValueError("Origin and destination must be different")
    return origin, destination


def validate_ip(address):
    """Return a normalized IPv4/IPv6 string; empty means your own IP."""
    if address == "":
        return ""
    try:
        return str(ipaddress.ip_address(address.strip()))
    except ValueError:
        raise ValueError(f"Not a valid IPv4 or IPv6 address: {address}") from None


def main(argv):
    """Command line entry point. Returns the exit code."""
    usage = 'usage: validators.py route "<from>" "<to>" | ip "<addr>"'
    try:
        if len(argv) == 3 and argv[0] == "route":
            origin, destination = validate_locations(argv[1], argv[2])
            print(f"OK: {origin} -> {destination}")
        elif len(argv) == 2 and argv[0] == "ip":
            print(f"OK: {validate_ip(argv[1])}")
        else:
            print(usage, file=sys.stderr)
            return 1
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
KIT_EOF
cat > test_validators.py <<'KIT_EOF'
"""Tests for validators.py (no network, no mocks)."""
import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

import validators


class ValidateLocationsTests(unittest.TestCase):
    def test_strips_spaces(self):
        self.assertEqual(validators.validate_locations("  Manila ", " Makati"),
                         ("Manila", "Makati"))

    def test_empty_origin_rejected(self):
        with self.assertRaisesRegex(ValueError, "Origin is required"):
            validators.validate_locations("", "Makati")

    def test_empty_destination_rejected(self):
        with self.assertRaisesRegex(ValueError, "Destination is required"):
            validators.validate_locations("Manila", "   ")

    def test_same_place_rejected(self):
        with self.assertRaisesRegex(ValueError, "must be different"):
            validators.validate_locations("Manila", "manila")


class ValidateIpTests(unittest.TestCase):
    def test_ipv4_ok(self):
        self.assertEqual(validators.validate_ip("8.8.8.8"), "8.8.8.8")

    def test_ipv6_ok(self):
        self.assertEqual(validators.validate_ip("2001:4860:4860::8888"),
                         "2001:4860:4860::8888")

    def test_blank_ip_means_own(self):
        self.assertEqual(validators.validate_ip(""), "")

    def test_bad_ip_rejected(self):
        with self.assertRaises(ValueError):
            validators.validate_ip("999.1.1.1")


class MainTests(unittest.TestCase):
    def test_main_returns_1_on_bad_input(self):
        err = io.StringIO()
        with redirect_stderr(err):
            code = validators.main(["ip", "999.1.1.1"])
        self.assertEqual(code, 1)
        self.assertIn("Error:", err.getvalue())

    def test_main_ok(self):
        out = io.StringIO()
        with redirect_stdout(out):
            code = validators.main(["route", " Manila", "Makati "])
        self.assertEqual(code, 0)
        self.assertIn("OK:", out.getvalue())

    def test_main_usage(self):
        with redirect_stderr(io.StringIO()):
            self.assertEqual(validators.main([]), 1)


if __name__ == "__main__":
    unittest.main()
KIT_EOF
.venv/Scripts/python -m unittest discover -s . -p "test_*.py" -v && \
  git add validators.py test_validators.py && \
  (git commit -m "test: add input validation for locations and IP addresses" \
   || echo "already committed") && \
  git push -f -u origin test/input-validation
```

   ✅ You should see: the tests print `OK`, then Git prints a link that starts with `https://github.com/ichigokekiii/social-coding-app/pull/new/`.

8. Open the link the script printed. Click the green **"Create pull request"** button.
   ✅ You should see: your pull request page titled "test: input validation".

9. On the right, click the gear ⚙ next to **"Reviewers"**, click **`ichigokekiii`**, then click a blank spot.
   ✅ You should see: `ichigokekiii` under **"Reviewers"**.

10. Copy the PR web address and post it in Messenger with the words "Luis PR ready".
    ✅ You should see: your message in the Messenger chat.

11. Wait until John approves your PR and posts in Messenger. Then on your PR page click **"Squash and merge"**, then **"Confirm squash and merge"**.
    ✅ You should see: a purple **"Merged"** label. About 1 minute later Webex shows "✅ Build PASSED: commit by **Luis Gabriel C. Araneta** on `origin/main` (build #N)".

---

## Part 5: Watch Webex (Both)

1. Open **https://web.webex.com** and sign in with the email John added to the space (accept the invite if Webex asks). Open the space **"Social Coding CI"**. About 1 minute after your commit or merge, look for your message.
   ✅ You should see: "✅ Build PASSED: commit by **your full name** on `origin/main` (build #N)" (this is the message with your name and the word PASSED).

2. **If you see "❌ Build FAILED"**, or Jenkins shows a **red X**: in Git Bash, run the test command for your own kit.

   Emanuel:

```bash
cd ~/social-coding-app
.venv/Scripts/python -m unittest test_directions -v 2>&1 | grep -m 3 -A5 "FAIL"
```

Luis:

```bash
cd ~/social-coding-app
.venv/Scripts/python -m unittest test_validators -v 2>&1 | grep -m 3 -A5 "FAIL"
```

✅ You should see: the first `FAIL` line and its message. Send that text to John on Messenger (no tokens). If nothing is printed, tell John "tests pass here, Jenkins shows red X".

3. If Webex shows nothing after 2 minutes, tell John to open Jenkins and press **"Build Now"**.
   ✅ You should see: John answers on Messenger, and a message appears in Webex soon after.

---

## Part 6: What to say on camera (Both)

Each card is about 60 seconds (about 100 words plus short pauses while you point at each file). Say it in plain words. Rehearse twice out loud. Keep the named file open on screen.

### Emanuel's card

**Show on screen:** `api_client.py` (function `get_route_info`, then `_get_json`), `test_api_client.py`, `notifier.py` (function `send_webex_message`), and `directions.py` (function `get_directions`).

> "I will start in `api_client.py`. The function `get_route_info` builds the request for MapQuest over HTTPS, with the key and the two places. It calls `_get_json`, and if the network, the status code or the JSON fails, that turns it into one clear error called `ApiError`. In `test_api_client.py` we test this with a fake response, so no real internet is used. In `notifier.py`, `send_webex_message` sends a POST to `/v1/messages` on Webex. Last, my own file `directions.py` has `get_directions`, which prints each step of the route as a numbered line."

**If they ask you a question:** say "Good question, the answer is in `_get_json`. Every failure becomes an `ApiError`, so the program prints a message instead of crashing." If you do not know, say "I will check that file and tell you."

### Luis's card

**Show on screen:** `test_api_client.py` (the `@patch` lines), `Jenkinsfile` (the three stages and `notify`), `notifier.py` (function `main`), and `validators.py` (functions `validate_locations` and `validate_ip`).

> "Our tests use `unittest`, and `unittest.mock` swaps the real network for a fake one, so tests are fast and need no internet. In the `Jenkinsfile` there are three stages: Checkout, Install, and Run Unit Tests. After them, `notify` tells Webex pass or fail. In `notifier.py`, the function `main` always returns 0, so a Webex problem never turns a good build red. Finally my file `validators.py`: `validate_locations` rejects empty or identical places, and `validate_ip` checks that an address is a real IPv4 or IPv6."

**If they ask you a question:** say "The notifier never fails the build because the build result should only depend on the tests." If you do not know, say "I will check that and get back to you."

---

## Final check (Both)

1. In Git Bash, paste this block:

```bash
cd ~/social-coding-app && git fetch origin && git log origin/main --oneline | head -5
```

✅ You should see: a list of recent commits. Emanuel's and then Luis's feature lines appear once John has merged Luis's PR.
