---
title: "Presentation Guide - Google Meet Recording Run Sheet"
---

# Presentation Guide

**Target length: 9:00. Hard limits: 5:00 to 10:00.** Deadline for everything: 10:00 PM.

Names used in the video: **John Constantine Acuesta** (Scrum Leader), **Emanuel Ceniza** (Lead Developer / API Integration), **Luis Gabriel Araneta** (QA Engineer / Recorder).

John's lines are written in full below. Emanuel and Luis read their own cards in **GUIDE-Emanuel-and-Luis.pdf** (section "What to say on camera").

Webex shows Emanuel's git name **Emanuel R. Ceniza**, while the video and slides use **Emanuel Ceniza**. That is fine: it is the same person.

John is the **Google Meet organizer**: he starts the meeting, starts and stops the recording, and does the upload.

Never show, say or screenshot a token or API key. If one appears on screen, stop and see section 7.

## 1. Before you record checklist (start at 8:20 PM)

1. Open **Google Meet** and start a meeting with all three members. Everyone turns the camera **on**.
   ✅ You should see: three faces in the Meet grid.
2. John: open **Jenkins** at `http://localhost:8080`. Open the job. Look at the last build.
   ✅ You should see: the last build has a **green** check mark.
3. John: open the **Webex** space **"Social Coding CI"** in a browser tab.
   ✅ You should see: the space name at the top and the older bot messages.
4. John: open **Terminal**, paste this block, then press Return.

```
cd ~/finals-sys-int/social-coding-app && echo "key length: ${#MAPQUEST_KEY}"
```

✅ You should see: `key length:` followed by a number bigger than 0. If it shows 0, stop and see section 7 ("MapQuest key is missing").

5. John: press **Cmd and +** three times in Terminal.
   ✅ You should see: the letters are big enough to read from across a room.
6. Everyone who shows code: open VS Code (or your editor) on your file and zoom to **150%** (Cmd and + on Mac, Ctrl and + on Windows).
   ✅ You should see: the code is large and no token or key is on screen.
7. John: open these GitHub tabs: the repo `https://github.com/ichigokekiii/social-coding-app`, its **Pull requests** tab, and the **Projects** (Kanban) board.
   ✅ You should see: three tabs, with cards in the Kanban columns.
8. Everyone: turn on **Do Not Disturb**, silence your phone, close Messenger and email pop-ups.
   ✅ You should see: the Do Not Disturb icon in your menu bar or taskbar.
9. Confirm the order of merges: Emanuel's pull request and Luis's pull request are **already merged** (Emanuel first, then Luis). John's pull request does **not exist yet**: it is created and merged live on camera.
   ✅ You should see: on the **Pull requests** tab, Emanuel's and Luis's PRs are under **Closed**, and John's PR does not exist yet.

   **Do NOT paste the live-demo block (section 3, step 1) before recording.** It creates John's branch and pushes it, so it cannot be rehearsed.

   **Team photo for the paper (John, once, right after step 1):** press **Cmd+Shift+4**, drag a box around the three faces in Meet, then paste this block. The paper's section 4.1 shows this picture; without it that spot is a grey box.

```bash
cd ~/finals-sys-int/social-coding-app/docs/paper/screenshots
mv "$(ls -t ~/Desktop/Screenshot*.png | head -1)" meet-team.png
ls -l meet-team.png
```

   ✅ You should see: `meet-team.png` listed with a size above 0 and a time of now.

10. John (the Meet organizer) clicks **Activities**, then **Recording**, then **Start recording**. The team has the Record button. Wait for everyone to say "ok", then start the intro.
    ✅ You should see: a red **REC** dot at the top left of Meet.

**Backup recorder:** Zoom local recording is installed on John's Mac. Start a Zoom meeting alone, click **Share Screen**, then **Record on this Computer**. Use it only if Meet's Record button fails.

## 2. Run sheet (target 9:00)

Print this page. "Shares" means who shares the screen in Meet. Switch sharing only at the row boundaries.

| Time | Speaker | What to say | On screen | Shares |
|---|---|---|---|---|
| 0:00-1:00 | All, in turn | **John:** "Hello, we are the IT26210 final project team, and this is our Social Coding Collaboration App. Team members push small features to GitHub, Jenkins tests every merge, and Webex tells the team which member shipped a working feature. I am John Constantine Acuesta, the Scrum Leader." **Emanuel:** "I am Emanuel Ceniza, Lead Developer for API integration." **Luis:** "I am Luis Gabriel Araneta, QA Engineer and Recorder." **John:** "Here is how we built it." | Title slide, then all faces | John |
| 1:00-2:15 | John | "We worked in three one-week sprints. Each sprint started with planning on Google Meet, where we pulled stories from the backlog into the sprint. Every weekday we posted a short check-in in our Messenger and Google Chat group: what I did, what I will do, what blocks me. Once a week we held a Meet review. Here is our GitHub Kanban board. Cards move from Backlog to In Progress to Review to Done. And here is the pull request list. Every change in this repo came through a pull request, and nobody merged their own work without a review. Emanuel is reviewed by Luis, Luis by me, and I by Emanuel." | Kanban board tab, then Pull requests tab (Closed list) | John |
| 2:15-3:15 | Emanuel | Read the **Emanuel card** in GUIDE-Emanuel-and-Luis.pdf. Summary: he built `directions.py` for MapQuest directions. He shows `_get_json` and says it handles network errors, bad status codes and bad JSON. | `api_client.py`, `_get_json` | Emanuel |
| 3:15-4:15 | Luis | Read the **Luis card** in GUIDE-Emanuel-and-Luis.pdf. Summary: he built `validators.py` and the tests. He explains that tests never touch the network, because HTTP calls are mocked. | `validators.py` and a passing test run | Luis |
| 4:15-4:45 | John | "This is our architecture. A developer pushes a feature branch and opens a pull request. After a squash merge to main, Jenkins notices the new commit, builds, and runs the unit tests. Then notifier.py posts the result to our Webex room, with the name of the person who made the commit. The API client in the app talks to MapQuest and ipapi.co." | Slide with `architecture.png` | John |
| 4:45-5:30 | John | "Our obstacle: Webex showed the wrong person. When I clicked merge, Jenkins saw the merge commit and Webex named the person who clicked, not the person who wrote the code. The fix was to use Squash and merge only. A squash merge keeps the pull request author as the commit author, so Webex now names the right member. In words: before the fix, the Webex message named the merger. After the fix, it names the author. We also each set our full name in Git so Webex shows real names." | Slide with `workflow.png` (told in words, no screenshot needed) | John |
| 5:30-8:30 | John drives, Emanuel narrates Webex | See section 3 (live demo). It includes a 20-second code glimpse by John after the tests pass: "I built trip_summary.py; format_trip builds this table." | Terminal, `trip_summary.py`, GitHub PR, Jenkins, Webex | John |
| 8:30-9:00 | John | "To recap: we met every objective. Our recommendations are to add a webhook so Jenkins builds instantly, add a deploy stage, and add more API features like traffic and weather. To scale for a company, use a Jenkins agent pool and branch protection. Thank you for watching. Our code is at github.com slash ichigokekiii slash social-coding-app." | Last slide with repo link | John |

John's scripted words: about 520 in total, which is about 4 minutes at 130 words per minute. The demo waits, the Emanuel and Luis cards (about 60 seconds each) and the handoffs fill the rest, so the video lands near 9 minutes, under the 10-minute limit.

## 3. Live demo (5:30-8:30)

**Goal:** show a live commit to GitHub, a Jenkins build, and a Webex message. This part is 25% of the grade, so go slowly.

**Do NOT paste the block in step 1 before recording.** It creates John's branch and pushes it, so you cannot rehearse it. Rehearse the other steps only. (The block uses a force push, so pasting it a second time is safe, but then close the old pull request first.)

1. John: open Terminal (zoomed) and paste the block below. It sets up the repo and John's feature, runs the tests, and only if they pass it commits and pushes.

```bash
cd ~/finals-sys-int/social-coding-app
git switch main
git pull
git switch -C feature/trip-summary
cat > trip_summary.py <<'KIT_EOF'
"""Trip summary: one table with distance in mi and km, time and fuel."""
import sys

import requests

from api_client import ApiError, get_route_info


def format_trip(origin, destination, miles, km):
    """Return a plain-ASCII table for one trip."""
    fuel = miles.get("fuelUsed")
    rows = [("Distance", f"{miles['distance']:.2f} mi"),
            ("", f"{km['distance']:.2f} km"),
            ("Time", miles["formattedTime"]),
            ("Fuel used", "n/a" if fuel is None else f"{fuel:.2f} gal")]
    w1 = max(len(r[0]) for r in rows) + 1
    w2 = max(len(r[1]) for r in rows) + 1
    line = f"+-{'-' * w1}+-{'-' * w2}+"
    out = [f"Trip: {origin} -> {destination}", line]
    out += [f"| {a:<{w1}}| {b:<{w2}}|" for a, b in rows]
    out.append(line)
    return "\n".join(out)


def summarize(origin, destination, session=requests):
    """Fetch the route in miles and km, then format it."""
    miles = get_route_info(origin, destination, "m", session)
    km = get_route_info(origin, destination, "k", session)
    return format_trip(origin, destination, miles, km)


def main(argv):
    """Command line entry point. Returns the exit code."""
    if len(argv) != 2:
        print('usage: python trip_summary.py "<from>" "<to>"', file=sys.stderr)
        return 1
    try:
        print(summarize(argv[0], argv[1]))
    except (ApiError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
KIT_EOF
cat > test_trip_summary.py <<'KIT_EOF'
"""Tests for trip_summary.py (no network)."""
import io
import unittest
from contextlib import redirect_stderr
from unittest import mock

import trip_summary
from api_client import ApiError

MILES = {"distance": 5.4, "formattedTime": "00:08:32", "fuelUsed": 0.25, "unit": "m"}
KM = {"distance": 8.69, "formattedTime": "00:08:32", "fuelUsed": 0.94, "unit": "k"}


class TripSummaryTests(unittest.TestCase):
    def test_table_has_both_units(self):
        out = trip_summary.format_trip("Manila", "Quezon City", MILES, KM)
        for text in ("Trip: Manila -> Quezon City", "5.40 mi", "8.69 km",
                     "00:08:32", "0.25 gal"):
            self.assertIn(text, out)

    def test_missing_fuel_shows_na(self):
        miles = dict(MILES, fuelUsed=None)
        out = trip_summary.format_trip("A", "B", miles, KM)
        self.assertIn("n/a", out)

    def test_summarize_asks_both_units(self):
        with mock.patch("trip_summary.get_route_info",
                        side_effect=[MILES, KM]) as fake:
            out = trip_summary.summarize("A", "B")
        units = [call.args[2] for call in fake.call_args_list]
        self.assertEqual(units, ["m", "k"])
        self.assertIn("5.40 mi", out)

    def test_main_api_error_returns_1(self):
        err = io.StringIO()
        with mock.patch("trip_summary.get_route_info", side_effect=ApiError("boom")), \
                redirect_stderr(err):
            code = trip_summary.main(["A", "B"])
        self.assertEqual(code, 1)
        self.assertIn("Error: boom", err.getvalue())

    def test_output_is_ascii(self):
        self.assertTrue(trip_summary.format_trip("A", "B", MILES, KM).isascii())


if __name__ == "__main__":
    unittest.main()
KIT_EOF
.venv/bin/python -m unittest discover -s . -p "test_*.py" -v && \
  git add trip_summary.py test_trip_summary.py && \
  (git commit -m "feat: add trip summary table in miles and kilometers" \
   || echo "already committed") && \
  git push -f -u origin feature/trip-summary
```

✅ You should see: the unit tests run and end with `OK`, then Git prints a line ending `branch 'feature/trip-summary' set up to track 'origin/feature/trip-summary'`.

2. John: open `trip_summary.py` in the editor for about 20 seconds, show `format_trip`, and say: "I built trip_summary.py; format_trip builds this table."

✅ You should see: `format_trip` on screen in large letters.

3. John says: "All tests pass locally, so I will open the pull request." In the browser, go to the repo tab and refresh it, then click the yellow **Compare & pull request** banner. Check that **base** is `main`. Under **Reviewers** pick `Leunewashere`. Click **Create pull request**.

✅ You should see: the PR page shows `Leunewashere` under **Reviewers**.

4. Emanuel (already signed in to GitHub as `Leunewashere`, with the PR link John pasted into the Meet chat) approves on his own screen (**Review changes**, **Approve**, **Submit review**) and says "approved" into the mic.

✅ You should see: **1 approval** on the PR and a green **Merge pull request** area.

5. John is the author, so he presses the button: click the arrow next to the merge button, choose **Squash and merge**, then **Confirm squash and merge**. Never use the other merge options.

✅ You should see: a purple **Merged** badge.

6. John: switch to the Jenkins tab and click the job. Jenkins polls GitHub once a minute, so the build starts within 60 seconds. Say this filler line while you wait:

> "While Jenkins polls GitHub, which it does every minute, notice the stages: Checkout, Install, Run Unit Tests, and then the post step that sends the Webex message."

✅ You should see: a new build number appear in **Build History** with a blinking circle.

7. **Fallback if nothing starts after 60 seconds:** click **Build Now** and say: "Normally the poll triggers this, so I will start it by hand." Do not stay silent.

✅ You should see: a new build number appear in **Build History**.

8. When the build turns green, John clicks **Console Output** for 5 seconds, then goes back.

✅ You should see: `Finished: SUCCESS` at the bottom.

9. Emanuel narrates the Webex tab: "Here is the Webex space. The bot says the build passed and names the author." John clicks the Webex tab.

✅ You should see: a new message "✅ Build PASSED: commit by **John Constantine Acuesta** on `origin/main` (build #N)" with a Jenkins link. Point at the bold name.

10. John: run the live API call. Paste this block.

```
cd ~/finals-sys-int/social-coding-app
.venv/bin/python trip_summary.py "Manila" "Quezon City"
```

✅ You should see: a table that starts with `Trip: Manila -> Quezon City` and lists Distance in mi and km, Time and Fuel used.

11. **Fallback if MapQuest errors** (a line starting with `Error:`): say "This is our error handling at work: the app shows a clear message instead of crashing." Then paste this block to show the unit tests, which do not use the network.

```
cd ~/finals-sys-int/social-coding-app
.venv/bin/python -m unittest discover -s . -p "test_*.py" -v
```

✅ You should see: a list of test names ending with `OK`.

## 4. Code glimpse (who shows what)

The rubric wants a short critical snippet, explained. Show it for about 20 seconds and say one sentence.

| Who | File | Snippet | One-sentence explanation |
|---|---|---|---|
| Emanuel | `api_client.py` | `_get_json` | "Every API call goes through this one function, so a network error, a bad HTTP status or bad JSON all become one clear error." |
| John | `notifier.py` | `send_webex_message` | "This posts the result to the Webex room with the bot token from Jenkins, and it refuses to run without a token and room ID." |
| John | `Jenkinsfile` | the `post` block | "On success or failure, Jenkins calls notify, and a notify problem can never change the build result." |
| John | `trip_summary.py` | `format_trip` | "This builds the plain table with distance in miles and kilometers, time and fuel, and shows `n/a` if fuel is missing." |
| Luis | `validators.py` | his main validator function | "It checks input before any API call is made." |

## 5. Slide deck change list

Use your existing deck (we could not see it, so use this change list). Make the deck **12 slides** in this order. Edit slides you already have, and add the ones that are missing.

| # | Slide title | Bullets (3 to 5) | Paste |
|---|---|---|---|
| 1 | Title | Social Coding Collaboration App; IT26210 Final Project; names and roles; repo link | none |
| 2 | Problem and value | Teams ship broken code without knowing who or when; our pipeline tests every merge; Webex names who shipped; small, safe, visible changes | none |
| 3 | Team and roles | John Constantine Acuesta: Scrum Leader; Emanuel Ceniza: Lead Developer / API Integration; Luis Gabriel Araneta: QA Engineer / Recorder | none |
| 4 | Agile process | Three one-week sprints; planning and weekly review on Google Meet; daily check-ins in Messenger and Google Chat; GitHub Kanban board | screenshot of the Kanban board |
| 5 | Architecture | Developer to GitHub to Jenkins to unittest to notifier to Webex; api_client to MapQuest and ipapi.co | `social-coding-app/docs/paper/architecture.png` |
| 6 | Social-coding workflow | Feature branch; pull request; one review; **Squash and merge**; Jenkins build | `social-coding-app/docs/paper/workflow.png` |
| 7 | Emanuel's part | MapQuest directions; `_get_json` error handling; reviewed by Luis | none |
| 8 | Luis's part | Input validators; unit tests with mocked HTTP; reviewed by John | none |
| 9 | Obstacle and fix | Problem: Webex named the person who clicked merge; fix: Squash and merge keeps the PR author; before and after (told in words) | none (use the workflow diagram on slide 6) |
| 10 | Live demo | Commit to GitHub; Jenkins builds; Webex message; trip_summary run | none |
| 11 | Recommendations | Webhook for instant builds; deploy stage; more API features; Jenkins agents and branch protection for a company | none |
| 12 | Thank you | Thank you; repo link `https://github.com/ichigokekiii/social-coding-app` | none |

**Delete these old slides:** any slide that describes the previous **Address Card app** (its address fields, contact entries, the old screenshots or the old demo). Delete them all. Keep only the slides in the table above.

✅ You should see: a deck of exactly 12 slides with no mention of the Address Card app. Use Meet's **Present now** to share the deck tab.

## 6. After recording

John is the Meet organizer, so John does all of this.

1. John: click **Activities**, then **Recording**, then **Stop recording**. Click **Stop recording** again in the pop-up.
   ✅ You should see: the red **REC** dot disappears and a message says the recording will be saved to Drive.
2. Wait for an email to John. The file is saved in John's **Google Drive**, then **My Drive**, then **Meet Recordings**. It may take several minutes to appear.
   ✅ You should see: an MP4 named after your meeting in **Meet Recordings**.
3. Right-click the file, click **Download**.
   ✅ You should see: an `.mp4` file in your Downloads folder.
4. Play the MP4 once. Check that every member can be heard, the screen text is readable, and the length is between 5 and 10 minutes.
   ✅ You should see: the video length shown as 5:00 to 10:00.
5. John: upload and publish exactly as in **GUIDE-John.pdf, Part 8, steps 63 to 65** (upload, title, **Unlisted**, copy the link). When the **Description** box appears, paste this text. This is the only copy of the template:

```
Social Coding Collaboration App - IT26210 Final Project
Repo: https://github.com/ichigokekiii/social-coding-app

Team:
- John Constantine Acuesta - Scrum Leader (GitHub: ichigokekiii)
- Emanuel Ceniza - Lead Developer / API Integration (GitHub: Leunewashere)
- Luis Gabriel Araneta - QA Engineer / Recorder (GitHub: lg-araneta)

Pipeline: GitHub pull request -> squash merge
-> Jenkins unit tests -> Webex announcement of the author.
```

✅ You should see: the repo link as a clickable link in the preview and the word **Unlisted** next to the video. John then puts the link in the README and the paper (GUIDE-John.pdf, Part 8, steps 66 to 73).

## 7. If something breaks while recording

- **Keep going and narrate the fix.** The rubric rewards how you handle the obstacle. Say what broke and what you do about it.
- **Jenkins does not start in 60 seconds:** click **Build Now** (section 3, step 7).
- **Build is red:** say "Jenkins caught a failure, and that is what it is for." Open **Console Output**, read the failing line, and show that Webex reports **FAILED**. Fix and re-push only if there is time.
- **Webex message is slow:** wait 10 seconds, then refresh the Webex tab. Meanwhile talk about the `post` block of the Jenkinsfile.
- **MapQuest errors:** use the fallback in section 3, step 11.
- **MapQuest key is missing (`key length: 0`):** John fixes it by editing `~/.zshrc` as in **GUIDE-John.pdf, Part 2, steps 14 to 16** (this keeps the key out of the Terminal history), never in chat, then repeats checklist step 4.
- **A secret shows on screen:** stop recording, rotate the token or key, then record again.
- **Someone's audio drops:** pause, fix it, and say "let me repeat that" so the edit point is clear.
- **Re-record only if the live demo did not happen at all.** A small slip is fine. Keep the video inside 5 to 10 minutes.
- **Meet's Record button fails:** use the Zoom local recording on John's Mac (see the backup note in section 1).
