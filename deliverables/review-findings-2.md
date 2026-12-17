# Review findings 2 (independent pass)

Method: read `src/*.md` and `build/*.md`, rendered all three PDFs with PyMuPDF (text, widths, page breaks) and looked at pages. Checked kits and `social-coding-app/` read-only. No secrets or real-looking tokens found in any guide or kit (grep for 32+ char strings: only URLs). Merge rule, reviewer pairs, branch names, repo URL, Webex text and deadline are consistent across the three guides and match `kits/*/kit.json` and `notifier.py`.

Page numbers are for the PDFs before the fixes.

| # | Severity | Guide / page | Problem | Fix | Status |
|---|---|---|---|---|---|
| 1 | Important | GUIDE-John p5, step 28 | The history rewrite (`git rebase -r --root`) refuses to run on a dirty tree. Another session is editing `docs/paper/`, so the step could fail with a confusing message mid-evening. | Guard: block prints `STOP: uncommitted changes` if tracked files are modified, otherwise rebases. Added what to do. | Fixed |
| 2 | Important | GUIDE-John p12 steps 69/74-79, PRESENTATION p1 | `screenshots/meet-team.png` and `jenkins-failed-build.png` are grey placeholders that `paper.md` embeds (lines 140, 293). No guide creates meet-team, and the red-build demo was labelled "optional", so the submitted PDF would contain grey boxes while step 69 promises real screenshots. | Added a `meet-team.png` screenshot block to the Presentation checklist (right after Meet starts). Renamed the red-build section to say the paper needs it, added a step-69 note and a step-80 checklist line. | Fixed |
| 3 | Important | GUIDE-Emanuel-and-Luis p2, Part 2 steps 3-4 | The git email placeholder `YOUR-GITHUB-EMAIL@example.com` could be pasted unchanged, and the ✅ ("nothing printed") cannot detect it. | Added a printing check (`git config --global user.name/user.email`) and a ✅ that rejects the placeholder. Tells them to re-paste if they already pressed Return. | Fixed |
| 4 | Important | GUIDE-Emanuel-and-Luis p10, Part 5 | Emanuel and Luis are told to open the Webex space but are never told where to sign in or that the invite uses the email John added. | Added: open web.webex.com, sign in with the email John added, accept the invite. | Fixed |
| 5 | Important | PRESENTATION p3-4 (run sheet) | Table rows split across pages and the "What to say" column was about 20% wide, so a spoken script was cut into 1-3-word lines across two pages. | `src/*.css`: `tr{break-inside:avoid}`, widened column 3 to 48%. | Fixed |
| 6 | Important | GUIDE-John p1 and p3 | The heading "Part 1" was the last line on page 1, and the Part 3 intro was stranded at the bottom of page 3; short code blocks and their text split across pages. | `src/*.css`: `h1,h2,h3{break-after:avoid}`, `pre{break-inside:avoid}` for all three guides. Heading orphan checked gone on re-render. | Fixed |
| 7 | Important | PRESENTATION p5, live demo steps 3-4 | John is not told to go back to the repo tab and refresh (the yellow "Compare & pull request" banner only shows there), and Emanuel is not told he must already be signed in as `Leunewashere` with the PR link. | Added both to steps 3 and 4. | Fixed |
| 8 | Minor | GUIDE-John p1 | "It is about 6:15 PM now" was stale. | Replaced with "start now and keep moving". | Fixed |
| 9 | Minor | GUIDE-John vs GUIDE-Emanuel-and-Luis | John waits for "PR is open" but they post "PR ready". | John's text now says "PR ready". | Fixed |
| 10 | Minor | GUIDE-Emanuel-and-Luis, PRESENTATION intro | Says the Webex name comes from the "git name". A squash merge takes the author name from the GitHub profile Name. Both are set identically, so no user impact. | Emanuel and Luis guide reworded to say GitHub profile Name. PRESENTATION intro still says "git name": left as is, harmless. | Partly fixed |
| 11 | Minor | PRESENTATION checklist says start 8:15 PM, GUIDE-John timeline says record 8:20 to 9:10 | Five-minute mismatch. | None applied. Decide which one you want. | Open |
| 12 | Minor | GUIDE-John | `.venv` in the repo is never created by the guide; Presentation step 10 and the kit block use `.venv/bin/python`. It exists on John's Mac now (checked, `requests` 2.34.2 installed), so no action. | None. | Open |
| 13 | Minor | GUIDE-Emanuel-and-Luis, Part 4 step 7 | Luis waits for Emanuel's merge before starting his own kit. He could prepare it earlier to save time. | None, timeline kept. | Open |
| 14 | Minor | All guides | Long kit blocks (about 100 to 150 lines) must span pages. Indentation survives copy from the PDF (checked with text extraction), but nobody has pasted it on Windows. | None. Suggest one of Emanuel or Luis test-paste a block before the real run. | Open |

Counts: Critical 0, Important 7 (all fixed), Minor 7 (2 fixed, 1 partly, 4 open).

No kit problems found (`kits/` untouched). Needs a human decision: item 11 (recording start time), and whether to run the red-build demo (item 2).
