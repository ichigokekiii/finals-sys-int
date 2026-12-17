---
title: "John - Setup and Scrum Leader Guide"
---

# How to use this guide

You are on a Mac. Every step is one small action: a click, or one code block to paste into **Terminal** (press **Cmd+Space**, type **Terminal**, press **Return**). Do the steps in order. Every step ends with a line that starts with "You should see". If you do not see it, stop and read the Help box under that step.

- Copy a code block, click in Terminal, press **Cmd+V**, press **Return**.
- You can paste a code block a second time if something went wrong. The one exception is the author rewrite in step 28 (it changes history), which you run only once, before the first push.
- **Secrets** (the Webex token, the MapQuest key, Jenkins passwords): paste them only where this guide says. **Never** commit them, screenshot them, or post them in Messenger or Google Chat.
- Clock times below are targets: start now and keep moving. The deadline is **10:00 PM**.

# Timeline

| Time | John | Emanuel and Luis |
|---|---|---|
| now to 6:45 | Parts 1 to 3 (Webex, MapQuest, Jenkins install) | Install Git and Python (their guide, Part 1) |
| 6:45 to 7:05 | Part 4: push the repo and set GitHub settings, then post "repo is up" in Messenger | Wait for "repo is up", accept the invite, clone (their Part 2) |
| 7:05 to 7:20 | Part 5: Jenkins job and the first green build | Open their PRs when ready |
| 7:20 to 8:00 | Part 6: review and approve their PRs (Emanuel first, then Luis). Each author presses Squash and merge after your approval | Emanuel PR first (Luis approves, Emanuel merges), then Luis PR (John approves, Luis merges) |
| 8:00 to 8:20 | Part 7: Kanban, screenshots, slide edits | Rehearse their lines |
| 8:20 to 9:10 | Record with the Presentation Guide, including your live PR | On the Meet |
| 9:10 to 9:40 | Part 8: upload the video, final PR (links and screenshots), rebuild the PDF | Emanuel approves John's final PR; John presses Squash and merge |
| 9:40 to 10:00 | Part 9: submit | Done |

Who unblocks whom:

- Emanuel and Luis cannot clone until **you** post "repo is up" in Messenger (end of Part 4).
- You cannot review a PR until its author posts "PR ready" in Messenger.
- You cannot start Part 8 until the recording is finished.

# Part 1. Webex (bot and space)

**Goal:** a Webex bot that Jenkins uses to post build results, and a space called **Social Coding CI**.

1. Open **https://developer.webex.com** in your browser and sign in with your Webex account.

   ✅ You should see: the Webex for Developers page with your name or picture at the top right.

2. Click your picture, then **"My Webex Apps"**.

   ✅ You should see: a page titled **My Webex Apps** with a **"Create a New App"** button.

3. Click **"Create a New App"**, then **"Create a Bot"**.

   ✅ You should see: a form asking for Bot Name, Bot Username and Icon.

4. Type Bot Name `Social Coding CI Bot`. Type a Bot Username such as `socialcodingci-john` (if it says taken, add numbers). Pick any icon. Type any short description. Click **"Add Bot"**.

   ✅ You should see: a page saying **Congrats!** with a long **Bot's Access Token** and a bot username ending in `@webex.bot`.

5. Click **"Copy"** beside the token. Paste it into a password manager, or a note on your Mac that you never share. Write down the bot username that ends in `@webex.bot`.

   > **WARNING.** Webex shows this token only once. **Never** commit it, screenshot it or paste it in chat. If you lose it, click **"Regenerate Access Token"** on the same page.

   ✅ You should see: the token saved in your private note, and the `@webex.bot` address written down.

6. Open **https://web.webex.com** and sign in. Click the **+** button, then **"Create a space"**.

   ✅ You should see: a box asking for a space name.

7. Type the name `Social Coding CI` and click **"Create"**.

   ✅ You should see: an empty space titled **Social Coding CI**.

8. Click **"Add people"** (or the people icon). Add Emanuel and Luis by their Webex emails. Then add the bot's `@webex.bot` address from step 5. Click **"Add"**.

   ✅ You should see: the space member list showing Emanuel, Luis and the bot.

9. Paste this block into Terminal. It asks for the token and hides what you type. Paste the token when it asks, then press **Return**. The block then prints each space name and its id.

```bash
read -rs "WEBEX_TOKEN?Paste your Webex bot token, then press Return: "
echo
curl -s -H "Authorization: Bearer $WEBEX_TOKEN" https://webexapis.com/v1/rooms \
 | python3 -m json.tool | grep -E '"(id|title)"'
```

✅ You should see: pairs of lines like `"id": "Y2lzY29..."` and `"title": "Social Coding CI"`. The long `id` next to the title **Social Coding CI** is your room ID.

> Help: if nothing prints, the bot is not in the space yet (repeat step 8) or the token was pasted wrong (run the block again).

10. Select the long value on the `"id"` line directly above `"title": "Social Coding CI"` (double-click it, then Cmd+C). Paste it into your private note next to the token and label it "room id".

    ✅ You should see: your private note now holds two things: the bot token and the room id.

# Part 2. MapQuest key

11. Open **https://developer.mapquest.com** and click **"Sign Up"** (or **"Log In"** if you have an account). Finish signing up.

    ✅ You should see: the MapQuest developer dashboard.

12. Click **"Manage Keys"**. Click the key named **Consumer Key** (an app may already be there; if not, click **"Create a New Key"**, name it `social-coding-app`, and save).

    ✅ You should see: a long **Consumer Key** value with a copy button.

13. Click the copy button and paste the key into your private note as "mapquest key".

    ✅ You should see: your note holds three things: token, room id, mapquest key.

14. Paste this block into Terminal. It adds a placeholder line to your shell file only if it is missing, then opens the file in TextEdit.

```bash
grep -q MAPQUEST_KEY ~/.zshrc 2>/dev/null || echo 'export MAPQUEST_KEY=PASTE_HERE' >> ~/.zshrc
open -e ~/.zshrc
```

✅ You should see: a TextEdit window with a line `export MAPQUEST_KEY=PASTE_HERE`.

15. In TextEdit, double-click the word `PASTE_HERE`, press **Cmd+V** to paste your MapQuest key over it, then press **Cmd+S** and close the window.

    ✅ You should see: the line now reads `export MAPQUEST_KEY=` followed by your key, with no spaces, and the window closed.

16. Paste this block into Terminal. It loads the file and checks the key is set without printing it.

```bash
source ~/.zshrc
[ -n "$MAPQUEST_KEY" ] && [ "$MAPQUEST_KEY" != "PASTE_HERE" ] \
  && echo "MAPQUEST_KEY is set" || echo "MAPQUEST_KEY is NOT set"
```

✅ You should see: `MAPQUEST_KEY is set`.

# Part 3. Jenkins install

This follows `docs/jenkins-setup.md` in the repo.

17. Paste this block into Terminal. It installs Jenkins and starts it. It takes a few minutes. If it says Homebrew is missing, install it from **https://brew.sh**, then paste this block again.

```bash
brew install jenkins-lts
brew services restart jenkins-lts
```

✅ You should see: the words `Successfully started jenkins-lts` (or `Successfully restarted`).

18. Open **http://localhost:8080** in your browser. Wait up to one minute and refresh if the page is blank.

    ✅ You should see: a page titled **Unlock Jenkins** asking for an Administrator password.

19. Paste this block into Terminal to print the unlock password. It is a Jenkins password: copy it, but do not share it.

```bash
cat ~/.jenkins/secrets/initialAdminPassword
```

✅ You should see: one line of 32 letters and numbers.

20. Select that line, copy it, paste it into the **Administrator password** box in the browser and click **"Continue"**.

    ✅ You should see: a page titled **Customize Jenkins**.

21. Click **"Install suggested plugins"**. Wait for all the boxes to turn green (a few minutes).

    ✅ You should see: a page titled **Create First Admin User**.

22. Fill in a username, password, full name and email. Write the username and password in your private note. Click **"Save and Continue"**, then **"Save and Finish"**, then **"Start using Jenkins"**.

    ✅ You should see: the Jenkins dashboard with the words **Welcome to Jenkins!**.

23. Click **"Manage Jenkins"** (left side), then **"Credentials"**, then **"System"**, then **"Global credentials (unrestricted)"**, then **"Add Credentials"**.

    ✅ You should see: a form with a **Kind** dropdown.

24. In **Kind** choose **"Secret text"**. In **Secret** paste your Webex bot token (from your private note). In **ID** type exactly `webex-bot-token`. Click **"Create"**.

    ✅ You should see: the credentials list now includes a row with ID `webex-bot-token`.

25. Click **"Add Credentials"** again. **Kind**: **"Secret text"**. **Secret**: your room id from your private note. **ID**: exactly `webex-room-id`. Click **"Create"**.

    ✅ You should see: the list shows both `webex-bot-token` and `webex-room-id`.

26. Open **System Settings**, click **"Battery"**, click **"Options"** and turn on **"Prevent automatic sleeping on power adapter when the display is off"**. Plug in your charger. (Leave this on until you submit.)

    ✅ You should see: the switch is blue and your Mac is plugged in.

# Part 4. Push the repo and set GitHub settings

The paper files (`docs/paper/*`: `paper.md`, `build.sh`, the diagrams and the `screenshots` folder) are already committed on `main`. You do not need to write the paper again. Part 6 and Part 8 only add screenshots and links to it.

> **ALREADY DONE (Claude did steps 27 and 28 for you at about 7:30 PM).** Your git name is now `John Constantine Acuesta`, and all 13 commits in `social-coding-app` carry that name and your GitHub no-reply email. A backup of the old history is the file `~/finals-sys-int/backup-before-author-rewrite.bundle`. **Do not run any author-rewrite command again.** To double-check, paste this and look at the output:

```bash
cd ~/finals-sys-int/social-coding-app
git log --format='%an <%ae>' | sort | uniq -c
```

✅ You should see one line: `13 John Constantine Acuesta <...@users.noreply.github.com>`. Then go on to step 29.

29. Open **https://github.com/new** in your browser. Set Owner to `ichigokekiii`, Repository name to `social-coding-app`, pick **Public**, and leave **Add a README file** unticked. Click **"Create repository"**.

    ✅ You should see: an empty repo page at `github.com/ichigokekiii/social-coding-app` with the words "Quick setup".

30. Paste this block into Terminal. It points your folder at GitHub and uploads `main`. If a GitHub login window pops up, sign in as `ichigokekiii` (use a personal access token as the password if it asks for one; type it only into that window).

```bash
cd ~/finals-sys-int/social-coding-app
git remote add origin https://github.com/ichigokekiii/social-coding-app.git 2>/dev/null \
  || git remote set-url origin https://github.com/ichigokekiii/social-coding-app.git
git push -u origin main
```

✅ You should see: a line ending `branch 'main' set up to track 'origin/main'`.

31. In your browser open **https://github.com/ichigokekiii/social-coding-app** and refresh.

    ✅ You should see: the files `Jenkinsfile`, `README.md`, `api_client.py` and `notifier.py` listed.

32. Click **"Settings"** (top of the repo), then **"Collaborators"** in the left list. Click **"Add people"**, type `Leunewashere`, pick the match, click **"Add ... to this repository"**. Do the same for `lg-araneta`.

    ✅ You should see: both names in the list with the word **Pending invite**.

33. Click **"Branches"** in the left list, then **"Add branch protection rule"** (or **"Add classic branch protection rule"**). In **Branch name pattern** type `main`. Tick **"Require a pull request before merging"**. Under it tick **"Require approvals"** and make sure the number is **1**. Click **"Create"** at the bottom.

    ✅ You should see: a rule listed for `main` in the Branches page.

34. Click **"General"** in the left list. Scroll down to **Pull Requests**. **Untick** **"Allow merge commits"** and **"Allow rebase merging"**. Leave **"Allow squash merging"** ticked.

    ✅ You should see: only **Allow squash merging** is ticked (the others are clear), and the page saved without errors.

35. In your own GitHub profile (click your picture, **"Settings"**, **"Profile"**) check that **Name** says `John Constantine Acuesta`. Fix it and click **"Update profile"** if needed.

    ✅ You should see: your full name in the Name box.

36. Open Messenger and post exactly: `repo is up: https://github.com/ichigokekiii/social-coding-app , please accept the invite and clone`.

    ✅ You should see: your message in the group chat.

# Part 5. Jenkins job and the first green build

37. Go to **http://localhost:8080**. Click **"New Item"**. In **Enter an item name** type `social-coding-app`. Click **"Pipeline"**, then **"OK"**.

    ✅ You should see: a page with tabs General, Triggers, Pipeline.

38. Scroll to **Pipeline**. In **Definition** choose **"Pipeline script from SCM"**. In **SCM** choose **"Git"**. In **Repository URL** type `https://github.com/ichigokekiii/social-coding-app.git`. Set **Branch Specifier** to `*/main`. Set **Script Path** to `Jenkinsfile`. Click **"Save"**.

    ✅ You should see: the job page titled **social-coding-app** with **"Build Now"** on the left.

39. Click **"Build Now"**. Wait one to two minutes, refreshing the page.

    ✅ You should see: build **#1** under Builds with a **green** check (blue or green ball).

    > Help: if it is red, click **#1**, then **"Console Output"**. If it says `python3: command not found` or `git: command not found`, paste `brew install git python@3.12` into Terminal, run `brew services restart jenkins-lts`, wait a minute, and click **"Build Now"** again.

40. Open the **Social Coding CI** space in Webex (browser tab from Part 1).

    ✅ You should see: a bot message `✅ Build PASSED: commit by **John Constantine Acuesta** on `origin/main` (build #N)` with a Jenkins link.

41. Back in Jenkins, click **social-coding-app** at the top, then check **Stage View**.

    ✅ You should see: the columns **Checkout**, **Install** and **Run Unit Tests** in green.

# Part 6. Review and approve their PRs

Do Emanuel's PR first (Luis reviews it), then Luis's PR (you review it). Wait for each author to post "PR ready" in Messenger. If the PR list is empty, go to **https://github.com/ichigokekiii/social-coding-app/pulls** and refresh.

> **Rule.** The reviewer approves. The author presses **"Squash and merge"** after the approval. You never press merge on someone else's PR. Squash and merge makes the commit author the PR author, and Webex names the right person.

42. Open **https://github.com/ichigokekiii/social-coding-app/pulls**. Click Emanuel's PR titled `feat: turn-by-turn directions`.

    ✅ You should see: the PR page with title `feat: turn-by-turn directions` and author `Leunewashere`.

43. Wait for Luis to approve it (Luis is Emanuel's reviewer). Refresh the page.

    ✅ You should see: a green box or line saying **Approved** from `lg-araneta`.

44. Do not press merge. Emanuel presses **"Squash and merge"** himself after Luis tells him it is approved. Wait, then refresh the page.

    ✅ You should see: a purple **Merged** badge at the top of the PR.

45. Within one minute, open the **Social Coding CI** space in Webex.

    ✅ You should see: a new message `✅ Build PASSED: commit by **Emanuel R. Ceniza** on `origin/main``.

    > Help: Jenkins checks GitHub every minute. If nothing came after 2 minutes, open Jenkins and click **"Build Now"**.

46. Open Luis's PR (title `test: input validation`, author `lg-araneta`) from the Pull requests list. Click **"Files changed"**.

    ✅ You should see: a list of changed files with green added lines, including `validators.py` and `test_validators.py`.

47. Hover the line number of any line in `validators.py` and click the blue **+** that appears. Type this comment, then click **"Start a review"**:

    `Nice: rejecting empty and identical locations before the API call saves a network round trip. Could you also add a test for whitespace-only input?`

    ✅ You should see: your comment under the line, marked **Pending**.

48. Click **"Review changes"** (green button, top right). Pick **"Approve"**. Type `Looks good, approving.` in the box. Click **"Submit review"**.

    ✅ You should see: a timeline entry: `ichigokekiii approved these changes`.

49. Save a screenshot for the paper. Click **"Conversation"** so the review comment and the approval are both on screen, then press **Cmd+Shift+4**, drag a box around them, and release. Paste this block into Terminal to move the newest screenshot from your Desktop into the repo with the exact name:

```bash
mkdir -p ~/finals-sys-int/social-coding-app/docs/paper/screenshots
cd ~/finals-sys-int/social-coding-app/docs/paper/screenshots
mv "$(ls -t ~/Desktop/Screenshot*.png | head -1)" pr-review.png
ls -l ~/finals-sys-int/social-coding-app/docs/paper/screenshots/pr-review.png
```

✅ You should see: a line listing `pr-review.png` with a size above 0.

> Take the shot **before** the merge if you can: it must show the comment and the approval. For every screenshot block in this guide: if you pasted it twice, check the screenshot is the right picture before using it (the second paste moves the newest Desktop screenshot).

50. Do not press merge. Message Luis in Messenger: `Approved, please press Squash and merge`. Wait for Luis to merge, then refresh.

    ✅ You should see: a purple **Merged** badge.

51. Within one minute, check the **Social Coding CI** space in Webex.

    ✅ You should see: a message `✅ Build PASSED: commit by **Luis Gabriel C. Araneta** on `origin/main``.

52. Take the Webex screenshot. In the Webex space, scroll so at least two bot messages show. Press **Cmd+Shift+4**, drag a box around them, then paste:

```bash
cd ~/finals-sys-int/social-coding-app/docs/paper/screenshots
mv "$(ls -t ~/Desktop/Screenshot*.png | head -1)" webex-space.png
ls -l ~/finals-sys-int/social-coding-app/docs/paper/screenshots/webex-space.png
```

✅ You should see: `webex-space.png` listed with a size above 0.

> The paper wants a passing and a failing build in this picture. If you do the optional red build in Part 8, retake this screenshot afterwards (same file name) so it shows both.

53. Take the Jenkins screenshot. Open **http://localhost:8080/job/social-coding-app/**, press **Cmd+Shift+4**, drag a box around **Stage View** (all green), then paste:

```bash
cd ~/finals-sys-int/social-coding-app/docs/paper/screenshots
mv "$(ls -t ~/Desktop/Screenshot*.png | head -1)" jenkins-stage-view.png
ls -l ~/finals-sys-int/social-coding-app/docs/paper/screenshots/jenkins-stage-view.png
```

✅ You should see: `jenkins-stage-view.png` listed with a size above 0.

54. Take the commit history screenshot. Open **https://github.com/ichigokekiii/social-coding-app/commits/main**, press **Cmd+Shift+4**, drag a box around the commit list, then paste:

```bash
cd ~/finals-sys-int/social-coding-app/docs/paper/screenshots
mv "$(ls -t ~/Desktop/Screenshot*.png | head -1)" commit-history.png
ls -l ~/finals-sys-int/social-coding-app/docs/paper/screenshots/commit-history.png
```

✅ You should see: `commit-history.png` listed with a size above 0.

> It should show `feat:`, `test:`, `fix:` and `docs:` commits with different names or avatars. Retake it after your own live PR merges during recording if any prefix is still missing.

> **Never screenshot** Jenkins Credentials pages, tokens or the Webex developer page.

# Part 7. Kanban board, slide edits

55. Open **https://github.com/ichigokekiii/social-coding-app**. Click the **"Projects"** tab, then **"New project"**.

    ✅ You should see: a window listing project templates.

    > Help: if there is no Projects tab, go to **Settings**, **General**, **Features** and tick **Projects**.

56. Click **"Board"**, name it `Finals Sprint`, and click **"Create project"**.

    ✅ You should see: a board with columns named **Todo**, **In Progress** and **Done**.

57. Click the **...** at the top of the **Todo** column, then **"Edit details"** (or **"Rename"**). Change the name to `Backlog` and save. Do the same so the columns read, in order: **Backlog**, **In Progress**, **In Review**, **Done**. Add the **In Review** column with the **+** at the right end of the column row, and put it between **In Progress** and **Done** by dragging it.

    ✅ You should see: four columns in the order Backlog, In Progress, In Review, Done.

58. In **Backlog**, click **"+ Add item"** at the bottom, type the title, and press **Return**. Repeat for each of these ten user stories, then use the same approach in **Done** for the first four:

    1. As a traveler I want a route lookup so that I know the distance.
    2. As a traveler I want metric or imperial units so that I read my own units.
    3. As a user I want an IP location lookup so that I know where an address is.
    4. As the team I want unit tests with mocked HTTP so that tests never touch the network.
    5. As the team I want a Webex notifier so that everyone sees build results.
    6. As the team I want a Jenkins pipeline so that every merge is tested.
    7. As a traveler I want turn-by-turn directions so that I can follow each step.
    8. As a traveler I want a trip summary table so that I see miles, km, time and fuel.
    9. As a user I want input validation so that bad input fails before any API call.
    10. As the team I want documentation and a demo video so that the project can be reviewed.

    ✅ You should see: ten cards on the board, with cards 1 to 4 in the **Done** column.

    > If the sprints table in the paper (`docs/paper/paper.md`) words the stories differently, use the paper's wording so both match.

59. Click **"+ Add item"** again and type `#` to pick pull requests. Add the pull request for Emanuel and the one for Luis, then drag them into **Done**. Add your own PR (once you open it during recording) to **In Review**.

    ✅ You should see: the two merged PRs as cards in **Done**.

60. Check the board is linked to the repo: open **https://github.com/ichigokekiii/social-coding-app/projects**.

    ✅ You should see: `Finals Sprint` listed there. If not, open the board, click **"..."** at the top right, then **"Settings"**, then **"Link to repository"** and choose `social-coding-app`.

61. Open the board, press **Cmd+Shift+4**, drag a box around the four columns with cards in more than one column, then paste:

```bash
cd ~/finals-sys-int/social-coding-app/docs/paper/screenshots
mv "$(ls -t ~/Desktop/Screenshot*.png | head -1)" kanban.png
ls -l ~/finals-sys-int/social-coding-app/docs/paper/screenshots/kanban.png
```

✅ You should see: `kanban.png` listed with a size above 0.

62. Open your existing deck (we could not see it, so use the change list) and apply the **deck change list** in the Presentation Guide, slide by slide.

    ✅ You should see: your deck matches the change list in the Presentation Guide.

# Part 8. After recording

> Only start this after the recording ends (about 9:10 PM). If you are late, do steps 63 to 66 and cut the optional red-build demo (step 74).

63. Open **https://studio.youtube.com**. Click **"Create"**, then **"Upload videos"**, and pick the Google Meet recording (from Google Drive, **"My Drive"**, folder **"Meet Recordings"**, download it first if needed).

    ✅ You should see: an upload progress bar and a **Details** form.

64. Set the title to `Social Coding Collaboration App - IT26210 Final Demo`. In **Description** paste the description template from **PRESENTATION-GUIDE.pdf, section 6, step 5** (it is kept in that one place only). Choose **"No, it's not made for kids"**. Click **"Next"** three times. On Visibility choose **"Unlisted"**. Click **"Save"**.

✅ You should see: a window with a video link beginning `https://youtu.be/`.

65. Click **"Copy"** beside the link and click **"Close"**. Open the link in a private window (**Cmd+Shift+N** in Chrome) to check it plays.

    ✅ You should see: the video playing in the private window (processing can take a few minutes; the link already works).

66. Paste this block into Terminal. It asks for the link, and the next steps use it. Paste the YouTube link and press **Return**.

```bash
cd ~/finals-sys-int/social-coding-app
git switch main
git pull origin main
git switch -C docs/final-links
read -r "VIDEO_LINK?Paste the YouTube link, then press Return: "
echo "Link is: $VIDEO_LINK"
```

✅ You should see: `Link is: https://youtu.be/...` and `Switched to a new branch 'docs/final-links'` (or `Reset branch 'docs/final-links'`). Using `-C` means it also works if the branch already exists.

67. Paste this block in the **same Terminal window** as step 66. It swaps the placeholders (including the HTML-escaped `&lt;VIDEO_LINK&gt;` form) for the real links in the README and the paper.

```bash
cd ~/finals-sys-int/social-coding-app
REPO_URL="https://github.com/ichigokekiii/social-coding-app"
sed -i '' \
  -e "s|<VIDEO_LINK>|$VIDEO_LINK|g" -e "s|&lt;VIDEO_LINK&gt;|$VIDEO_LINK|g" \
  -e "s|<GITHUB_REPO_URL>|$REPO_URL|g" -e "s|&lt;GITHUB_REPO_URL&gt;|$REPO_URL|g" \
  README.md docs/paper/paper.md
grep -c -E "VIDEO_LINK|GITHUB_REPO_URL" README.md docs/paper/paper.md
```

✅ You should see: `README.md:0` and `docs/paper/paper.md:0` (zero placeholders left).

68. Paste this block. It rebuilds the paper PDF with the real links and screenshots.

```bash
cd ~/finals-sys-int/social-coding-app
bash docs/paper/build.sh
ls -l docs/paper/IT26210-Final-Documentation.pdf
```

✅ You should see: a line listing `IT26210-Final-Documentation.pdf` with a size above 0 and a time of now.

69. Open the PDF and check the title page, screenshots and links. If you skipped the red-build demo (steps 74 to 78), the failed-build picture is still a grey labelled box: that is the only grey box you may accept.

```bash
open ~/finals-sys-int/social-coding-app/docs/paper/IT26210-Final-Documentation.pdf
```

✅ You should see: the PDF with the UST title page, real screenshots (not grey boxes) and your video link.

70. Paste this block. It commits the PDF, README and screenshots and pushes the branch (a force push, so it also works if this branch name was used before).

```bash
cd ~/finals-sys-int/social-coding-app
git add README.md docs/paper
git commit -m "docs: add final links, screenshots and rebuilt paper" \
  || echo "nothing new to commit"
git push -f -u origin docs/final-links
```

✅ You should see: a line ending `branch 'docs/final-links' set up to track 'origin/docs/final-links'`.

71. Open **https://github.com/ichigokekiii/social-coding-app/pulls**. Click **"New pull request"**, set **base** to `main` and **compare** to `docs/final-links`, then click **"Create pull request"**. Type the title `docs: final links and screenshots`, then click **"Create pull request"** again.

    ✅ You should see: your PR page with the status **Review required** (one approval is needed).

72. In the right column under **Reviewers** click the gear and pick `Leunewashere`. Message Emanuel in Messenger: `Final PR is open, please approve`. Wait for his approval, refresh.

    ✅ You should see: **Approved** from `Leunewashere`, and **"Squash and merge"** is enabled.

73. You are the author of this PR, so you press the button: click **"Squash and merge"**, then **"Confirm squash and merge"**. Then paste this block to sync your folder.

```bash
cd ~/finals-sys-int/social-coding-app
git switch main
git pull origin main
git log --oneline -3
```

✅ You should see: the newest line starts with `docs: final links` (a purple **Merged** badge is also on the PR page).

## Red-build demo (cut this first if you are late; the paper's failed-build picture needs it)

74. Paste this block. It makes a branch with one deliberately failing test and pushes it. It does not touch `main`. **If you stop at any point in this section, run `git switch main` in Terminal** so you are not left on the `demo/fail` branch.

```bash
cd ~/finals-sys-int/social-coding-app
git switch -C demo/fail
cat > test_demo_fail.py <<'KIT_EOF'
import unittest


class DemoFail(unittest.TestCase):
    def test_fails_on_purpose(self):
        self.assertEqual(1, 2)


if __name__ == "__main__":
    unittest.main()
KIT_EOF
git add test_demo_fail.py
git commit -m "test: deliberately failing test for the demo" || echo "already committed"
git push -f -u origin demo/fail
```

✅ You should see: a line ending `branch 'demo/fail' set up to track 'origin/demo/fail'`.

75. In Jenkins click **"New Item"**, name it `social-coding-app-demo-fail`, scroll to **Copy from**, type `social-coding-app` and click **"OK"**. In **Pipeline**, set **Branch Specifier** to `*/demo/fail`. Click **"Save"**, then **"Build Now"**.

    ✅ You should see: build **#1** finishing with a **red** ball. Webex gets a red failure message naming the author.

76. Open build **#1**, click **"Console Output"** so the failing test line shows, press **Cmd+Shift+4**, drag a box around the red result, then paste:

```bash
cd ~/finals-sys-int/social-coding-app/docs/paper/screenshots
mv "$(ls -t ~/Desktop/Screenshot*.png | head -1)" jenkins-failed-build.png
ls -l ~/finals-sys-int/social-coding-app/docs/paper/screenshots/jenkins-failed-build.png
```

✅ You should see: `jenkins-failed-build.png` listed with a size above 0.

77. Retake `webex-space.png` now so it shows both a passing and a failing message (repeat step 52 with the same file name).

    ✅ You should see: the new `webex-space.png` listed with a new time.

78. Paste this block to delete the demo branch and go back to `main`. Then, in Jenkins, open `social-coding-app-demo-fail`, click **"Delete Pipeline"** and confirm.

```bash
cd ~/finals-sys-int/social-coding-app
git switch main
git push origin --delete demo/fail || echo "already deleted"
git branch -D demo/fail || echo "already deleted"
```

✅ You should see: `main` checked out and the branch gone from **https://github.com/ichigokekiii/social-coding-app/branches**.

79. First make sure you are back on `main` (step 78 does this; run `git switch main` if unsure). If you added the red build, redo steps 66 to 73 (new `docs/final-links` branch and PR) so the new screenshots reach the final PDF. If it is already 9:40 PM, skip this and submit what you have.

    ✅ You should see: your new screenshots listed in the merged PR under **Files changed**, or you decided to skip.

# Part 9. Submit

80. Open this checklist and tick every line before submitting. If one fails, fix it first.

    - The PDF opens: `docs/paper/IT26210-Final-Documentation.pdf`.
    - The title page shows Instructor **Mike Victorio**, section **4ITE**, University of Santo Tomas.
    - The GitHub link works in a **private window**: `https://github.com/ichigokekiii/social-coding-app`.
    - The video link works in a **private window** and is **Unlisted**, not Private.
    - The video is **5 to 10 minutes** long and all three of you are on camera.
    - The repo shows **3 authors** at `https://github.com/ichigokekiii/social-coding-app/graphs/contributors`.
    - No token or key appears in the PDF, the README or any screenshot.
    - The pictures in the PDF are real screenshots (no grey labelled boxes, except the failed-build one if you ran out of time).

    ✅ You should see: every line ticked.

81. Open the place your instructor named for submissions and attach `~/finals-sys-int/social-coding-app/docs/paper/IT26210-Final-Documentation.pdf`. To find the file quickly, paste:

```bash
open -R ~/finals-sys-int/social-coding-app/docs/paper/IT26210-Final-Documentation.pdf
```

✅ You should see: a Finder window with the PDF highlighted, then your submission page showing the file attached.

82. Click the submit button on the submission page. Post `submitted` in Messenger.

    ✅ You should see: a confirmation message from the submission page, before **10:00 PM**.
