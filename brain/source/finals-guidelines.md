# IT26210 Final Deliverable Guidelines (verbatim summary of the instructor's brief)

Source: instructions pasted by John on 2026-12-17. This is the grading authority. When anything in `brain/` disagrees with this file, this file wins.

## Deliverables
1. **Formal documentation**: PDF, 12pt, single-spaced, proper headings, **title page**. Must include the public GitHub repo link.
2. **Video pitch & demo**: 5 to 10 minutes, **all members appear**. MP4 or unlisted YouTube/Vimeo link. Clear audio, legible screen shares. Repo link goes in the video description.
3. **Repository**: public, with a well-written `README.md`.

**Due:** December 17, 2026.

## Documentation sections
1. **Objectives**: one general objective, plus 3 to 5 specific objectives (technical milestones).
2. **Scopes and Limitations**: Scope names the APIs, target devices, UI type (CLI/GUI) and Agile methods. Limitations say what is excluded or left in the backlog.
3. **Related Literatures**: **at least 15 sources**. Must discuss network programmability/SDN, the docs of the APIs used, and the advantages of CI/CD, YANG, or Agile/Scrum.
4. **Implementation**
   - Team dynamics & Agile: how Scrum was used, who the Scrum Leader and Recorder were, sprint planning, backlog.
   - System architecture: a high-level flowchart/diagram of code ↔ external APIs ↔ devices ↔ GitHub.
   - Development & version control: GitHub social coding, branching strategy, merge conflicts, code reviews.
   - Testing & CI/CD: test plan, Python unit tests, and how Jenkins automates testing/deploy on each commit.
5. **Conclusion with Recommendation**: whether objectives were met, technical and interpersonal challenges and how they were solved, next backlog features, and how to scale for enterprise.

## Video segments
1. **Intro & roles**: project name and value proposition. Each member introduced with an explicit role.
2. **How it was made**: Agile journey (meeting cadence, Webex communication). Show the GitHub repo plus the backlog/Kanban on screen.
3. **Implementation breakdown**: **each member explains the part they built**. One specific bug or team issue and its fix.
4. **Live demo**: narrated live run. For CI/CD: **show a live commit to GitHub triggering a Jenkins build**, and show the Webex room receiving the message.
5. **Code glimpse**: a short critical snippet, explained.

## Rubric (weights)
| Component | Weight | "Excellent" means |
|---|---|---|
| Doc: Content & completeness | 15% | Every section detailed; specific objectives; relevant literature; deep reflection |
| Doc: Technical depth & architecture | 15% | Detailed architecture diagrams, full API integration explanation, clear Agile/GitHub workflow |
| Doc: Format & organization | 10% | PDF, headings, title page, flawless grammar |
| Video: Live demo & functionality | 25% | Flawless live walkthrough with undeniable proof of the API + CI/CD working |
| Video: Technical explanation & contributions | 15% | Every member explains their own code; snippets shown |
| Video: Agile process & collaboration | 10% | Visual proof (repo, Kanban/backlog), Scrum roles, sprint workflow, obstacle resolution |
| Video: Presentation & A/V | 10% | Strong intro, legible screens, smooth handoffs |

Video = 60% of the grade. The demo alone = 25%.

## Our raffled topic
**"Social Coding" Collaboration App**: team members push feature enhancements of a basic REST API script to GitHub. Once pushed, a Jenkins CI/CD pipeline tests the code, and the Webex Teams API announces **which team member** successfully deployed a new working feature to the main branch.
