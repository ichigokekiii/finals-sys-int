# Message for John to paste (Emanuel and Luis)

Attach two things: `GUIDE-Emanuel-and-Luis.pdf`, and each person's own script (`emanuel-kit.sh` for Emanuel, `luis-kit.sh` for Luis). Send the scripts as files, not as pasted text. Tell them to save the script in their user folder (C:\Users\their-name, where Git Bash opens).

---

Hi Emanuel and Luis. Deadline is 10 PM tonight. Everything you must do is prebuilt, so you only run one script each.

**Attached:** the PDF guide, plus your own script file (Emanuel: `emanuel-kit.sh`, Luis: `luis-kit.sh`).

**1. Install first (about 10 minutes, both of you).** Install Git from git-scm.com and Python from python.org (tick "Add python.exe to PATH"). The PDF Part 1 shows each click. Then accept the GitHub email invitation to `ichigokekiii/social-coding-app`.

**2. Tell Git who you are (once).** Open Git Bash and paste these two lines with your own name and your GitHub email:

```
git config --global user.name "YOUR FULL NAME"
git config --global user.email "YOUR-GITHUB-EMAIL"
```

**3. Wait for me to post "repo is up".** Then do your step.

**4. Run your script.** Open Git Bash (it opens in your user folder, where the script must be), then run:

- Emanuel: `bash emanuel-kit.sh`
- Luis: `bash luis-kit.sh`

If a browser opens, sign in to GitHub as yourself (Emanuel: `Leunewashere`, Luis: `lg-araneta`) and click Authorize. The last line of the script prints a link: open it and click "Create pull request".

**Order of work:**
1. Emanuel runs his script, opens his PR, sets `lg-araneta` as Reviewer, posts the PR link here.
2. Luis reviews Emanuel's PR, approves it, and posts "approved, please merge".
3. Emanuel presses **Squash and merge** on his own PR.
4. Luis runs his script, opens his PR, sets `ichigokekiii` (me) as Reviewer, posts the link.
5. I approve. Luis presses **Squash and merge** on his own PR.

**Rule:** the reviewer approves, the author presses Squash and merge. Nobody merges someone else's PR. Never post a token or password here.

**Message me right away if:** a line starts with `STOP:` and the PDF fix does not work, the tests print red text (copy the red text to me), or your PR page shows an error. Also message me when your PR is merged, and I will check Webex for the "Build PASSED" line.

If something fails, fix what the STOP line says and run the script again. It is safe to run it as many times as you like.
