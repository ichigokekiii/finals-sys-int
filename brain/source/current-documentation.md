# IT26210 – System Integration and Architecture

## Final Project Documentation: Social Coding Collaboration App

## 1. Objectives

### General Objective

To design and develop a Social Coding Collaboration App that automates
the integration testing and deployment of a shared Python REST API
script through a Jenkins CI/CD pipeline, and broadcasts real-time build
status notifications to a designated Webex Teams room whenever a team
member successfully merges a new feature into the main branch on GitHub.

### Specific Objectives

- **To implement a collaborative Python REST API script** hosted on a
  shared GitHub repository, enabling all team members to contribute
  feature enhancements through branching and pull requests following
  Agile Scrum practices.

- **To configure a Jenkins CI/CD pipeline** that automatically triggers
  a build and runs Python unit tests upon every new commit or pull
  request merge to the main branch, ensuring continuous integration of
  team contributions.

- **To integrate the Webex Teams API** into the Jenkins post-build
  pipeline so that successful or failed deployments are announced in
  real time to a shared team Webex Teams room, identifying the
  contributing team member.

- **To apply Python unit testing** using the unittest framework to
  validate the correctness of each feature added to the REST API script
  before it is merged and deployed through the CI/CD pipeline.

- **To demonstrate effective use of version control** through GitHub by
  maintaining a structured branching strategy, performing code reviews
  via pull requests, and maintaining a detailed commit history that
  reflects each team member's individual contributions throughout the
  Agile sprints.

## 2. Scopes and Limitations

### Scope

This project covers the full development lifecycle of a Social Coding
Collaboration App built around a Python-based REST API script that is
collaboratively maintained by the team through GitHub. The scope
includes:

- **REST API Development:** A Python script using the requests library
  to query at least one public REST API over HTTPS (e.g., the MapQuest
  or ipapi.co API), returning structured JSON responses.

- **GitHub Version Control:** All source code is hosted in a public
  GitHub repository. The team applies Agile Scrum practices including
  sprint planning, a managed product backlog, feature branching, pull
  requests, and peer code review.

- **CI/CD Pipeline (Jenkins):** A Jenkins server monitors the GitHub
  repository and automatically triggers a pipeline upon each commit or
  pull request merge to the main branch. The pipeline runs Python unit
  tests and determines build success or failure.

- **Webex Teams API Integration:** A Webex Teams bot is configured to
  post automated messages to a shared team room, announcing the name of
  the contributing team member and whether their feature deployment
  passed or failed.

- **Python Unit Testing:** Test cases are written using Python's
  built-in unittest module to verify core API functions before they are
  merged into the main codebase.

- **Agile Scrum Methodology:** The team operates across defined sprints
  with designated Scrum roles (Scrum Leader and Recorder), regular
  standups, and a maintained sprint backlog tracked via a Kanban board.

### Limitations

- The application is scoped to a **lab and academic environment** and is
  not hardened for production deployment. It lacks enterprise-grade
  authentication, rate-limit handling, and encrypted secrets management
  beyond basic environment variable usage.

- The Jenkins CI/CD pipeline is configured and hosted on a **local or
  cloud-based lab server** and does not reflect the complexity of a full
  production DevOps infrastructure.

- The project uses **publicly available REST APIs** (e.g., MapQuest,
  ipapi.co) and is therefore subject to their rate limits, uptime, and
  free-tier data constraints. API keys are stored as environment
  variables and not rotated automatically.

- **NETCONF/YANG-based network automation** is outside the scope of this
  particular project, as the chosen topic focuses on software-based
  social coding rather than network device configuration.

- Due to academic time constraints, features such as a graphical user
  interface (GUI), database persistence, and OAuth-based user
  authentication remain in the **product backlog** and were not
  implemented in this iteration.

- The Webex Teams integration is limited to **one-way notification
  broadcasts**; the bot does not parse or respond to incoming messages
  from team members.

## 3. Related Literatures

This section surveys the foundational technologies, frameworks, and
tools that underpin the Social Coding Collaboration App. The review is
organized around four thematic areas: network programmability and SDN,
REST API integration, CI/CD pipelines, and Agile software development
methodology.

### 3.1 Network Programmability and Software-Defined Networking (SDN)

**1. Cisco Systems. (2023). *Network Programmability and Automation
Fundamentals*. Cisco Press.** Cisco's foundational text on network
programmability establishes the case for treating network infrastructure
as software. It introduces the concept of programmable networks—where
configuration and management are handled through code and APIs rather
than manual CLI interaction—forming the theoretical basis for tools like
NETCONF, YANG, and REST-based network controllers that drive modern SDN
deployments (Cisco Systems, 2023).

**2. Open Networking Foundation. (2022). *SDN Architecture Overview*.
ONF Technical Report.** The ONF's architecture report defines the
layered SDN model comprising the application, control, and data planes.
It articulates how separating the control plane from the data plane
allows network behavior to be programmatically defined and modified,
enabling dynamic, intent-based networking. This architecture directly
informs the design philosophy behind REST API-driven automation scripts
like those developed in this project (ONF, 2022).

**3. Stallings, W. (2022). *Foundations of Modern Networking: SDN, NFV,
QoE, IoT, and Cloud*. Pearson Education.** Stallings provides a
comprehensive treatment of modern networking paradigms, with dedicated
chapters on SDN and Network Functions Virtualization (NFV). The text
details how programmable network abstractions reduce operational
complexity and enable organizations to respond more rapidly to changing
traffic demands—a capability central to the automation goals of this
project (Stallings, 2022).

**4. Nadeau, T. D., & Gray, K. (2013). *SDN: Software Defined Networks*.
O'Reilly Media.** Nadeau and Gray's seminal work traces SDN from its
academic origins in OpenFlow to commercial implementations. The authors
examine how centralized control planes enable network-wide visibility
and policy enforcement through APIs, establishing the intellectual
lineage of the programmable network model that motivates REST API-based
network automation scripts (Nadeau & Gray, 2013).

### 3.2 REST APIs and Python Integration

**5. Fielding, R. T. (2000). *Architectural Styles and the Design of
Network-based Software Architectures* \[Doctoral dissertation,
University of California, Irvine\]. UC eScholarship.** Fielding's
dissertation introduced Representational State Transfer (REST) as an
architectural style for distributed hypermedia systems. His six
constraints—statelessness, uniform interface, client-server separation,
cacheability, layered system, and code on demand—define the design
principles that govern all REST API interactions performed by this
project's Python scripts (Fielding, 2000).

**6. Masse, M. (2011). *REST API Design Rulebook*. O'Reilly Media.**
Masse translates Fielding's abstract REST constraints into actionable
design rules for practitioners. The book addresses resource naming
conventions, HTTP method usage, status code selection, and versioning
strategies. These guidelines informed how the team structured API
request functions and interpreted JSON responses from external services
such as MapQuest and ipapi.co (Masse, 2011).

**7. Python Software Foundation. (2024). *Requests: HTTP for Humans —
Requests 2.31.0 Documentation*. Retrieved from
https://docs.python-requests.org/** The official documentation for the
requests library details the methods, session management,
authentication, and error handling used to construct HTTP calls in
Python. The team relied on requests.get() and JSON response parsing
throughout the project's core API query functions (Python Software
Foundation, 2024).

**8. Webex Developer Portal. (2024). *Webex Teams API — Messages
Resource*. Cisco. Retrieved from
https://developer.webex.com/docs/api/v1/messages** Cisco's Webex
developer documentation specifies the REST endpoints, authentication
headers, and payload formats required to send messages to a Webex Teams
room using a bot token. This reference was the primary technical guide
for implementing the notification function that broadcasts Jenkins build
results to the team's Webex room (Webex Developer Portal, 2024).

**9. MapQuest Developer Network. (2024). *Directions API Documentation*.
MapQuest. Retrieved from
https://developer.mapquest.com/documentation/directions-api/** The
MapQuest Directions API documentation defines the query parameters,
endpoint structure, and JSON response schema used in the project's REST
API demonstration module. The API provided routing data that the team's
Python script parsed and displayed, fulfilling the requirement to
integrate a public REST API over HTTPS (MapQuest Developer Network,
2024).

**10. ipapi.co. (2024). *IP Address Geolocation API*. Retrieved from
https://ipapi.co/api/** The ipapi.co documentation describes a
lightweight, unauthenticated JSON API for retrieving geolocation
metadata from an IP address. The team used this API as a secondary data
source, demonstrating that the Python script could integrate with
multiple REST endpoints and parse their differing JSON schemas
(ipapi.co, 2024).

### 3.3 CI/CD Pipelines and DevOps

**11. Jenkins Project. (2024). *Jenkins User Documentation*. Retrieved
from https://www.jenkins.io/doc/** The Jenkins documentation covers
pipeline syntax (Declarative and Scripted), plugin configuration,
webhook-based GitHub integration, and post-build action scripting. The
team's Jenkinsfile was constructed by following the pipeline-as-code
conventions described in this reference, enabling automated test
execution and Webex notification dispatch upon each GitHub commit
(Jenkins Project, 2024).

**12. Kim, G., Humble, J., Debois, P., & Willis, J. (2016). *The DevOps
Handbook: How to Create World-Class Agility, Reliability, and Security
in Technology Organizations*. IT Revolution Press.** The DevOps Handbook
articulates the Three Ways—flow, feedback, and continual learning—that
guide high-performing software delivery organizations. The concept of
automated deployment pipelines as a feedback mechanism directly shaped
the team's approach to CI/CD, where every commit triggers an immediate,
automated response (build, test, notify) that closes the feedback loop
for all collaborators (Kim et al., 2016).

**13. Humble, J., & Farley, D. (2010). *Continuous Delivery: Reliable
Software Releases through Build, Test, and Deployment Automation*.
Addison-Wesley.** Humble and Farley's foundational text on continuous
delivery defines the deployment pipeline as the central mechanism for
moving code from version control to production safely and repeatedly.
Their treatment of automated testing gates, branch strategies, and
artifact management provided the theoretical framework for the team's
Jenkins pipeline design (Humble & Farley, 2010).

**14. GitHub, Inc. (2024). *GitHub Actions Documentation — Understanding
GitHub Actions*. Retrieved from https://docs.github.com/en/actions**
While the project's CI/CD implementation used Jenkins rather than GitHub
Actions, this documentation informed the team's understanding of
event-driven automation in the context of a Git repository. Concepts
such as workflow triggers on push/pull_request events, job dependencies,
and status checks were applied by analogy when configuring Jenkins
webhooks (GitHub, Inc., 2024).

### 3.4 Agile, Scrum, and Software Testing

**15. Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide: The
Definitive Guide to Scrum — The Rules of the Game*. Scrum.org.** The
official Scrum Guide defines the roles (Product Owner, Scrum Master,
Developers), events (Sprint, Sprint Planning, Daily Scrum, Sprint
Review, Retrospective), and artifacts (Product Backlog, Sprint Backlog,
Increment) that constitute the Scrum framework. The team adopted Scrum
roles and sprint ceremonies as described in this guide throughout the
project's Agile lifecycle (Schwaber & Sutherland, 2020).

**16. Cisco Networking Academy. (2023). *DevNet Associate (DEVASC)
200-901 Official Cert Guide*. Cisco Press.** The DEVASC certification
guide provides course-aligned coverage of network programmability,
Python scripting, REST APIs, CI/CD pipelines, and software development
best practices. As the primary academic reference for IT26210, this text
directly informed the project's architectural decisions and the
selection of technologies including NETCONF, Webex Teams API, and
Jenkins (Cisco Networking Academy, 2023).

**17. Percival, H., & Gregory, B. (2020). *Architecture Patterns with
Python: Enabling Test-Driven Development, Domain-Driven Design, and
Event-Driven Microservices*. O'Reilly Media.** Percival and Gregory's
work on Python software architecture reinforced the team's approach to
separating API request logic from notification logic, enabling cleaner
unit testing. Their treatment of dependency injection and service layer
patterns guided how the project's Python modules were structured to
remain independently testable (Percival & Gregory, 2020).

**18. Python Software Foundation. (2024). *unittest — Unit Testing
Framework*. Python 3.12 Documentation. Retrieved from
https://docs.python.org/3/library/unittest.html** The official unittest
documentation specifies the TestCase class, assertion methods, test
discovery conventions, and mock object patterns used to validate the
project's REST API functions. The team wrote test cases following the
Arrange-Act-Assert pattern described here, with Jenkins configured to
execute python -m unittest discover as part of the pipeline build stage
(Python Software Foundation, 2024).

## 4. Implementation

### 4.1 Team Dynamics and Agile Process

The team operated under the Scrum framework across two sprints, each
lasting one week. Roles were assigned at project kickoff and remained
fixed throughout the project lifecycle:

| Role | Member | Responsibilities |
|----|----|----|
| Scrum Leader | ACUESTA, John Constantine | Sprint planning, backlog grooming, stand-up facilitation, merge approvals |
| Lead Developer / API Integration | CENIZA, Emanuel | Python REST API script, Webex Teams bot integration, Jenkinsfile |
| QA Engineer / Recorder | ARANETA, Luis Gabriel | Unit test authoring, CI/CD pipeline testing, meeting notes, documentation |

The team held brief daily stand-ups via Webex Teams messaging, with each
member posting updates using a consistent format: *What did I do
yesterday? What will I do today? Any blockers?* Sprint planning was
conducted at the start of each sprint to populate the sprint backlog
from the product backlog, while sprint retrospectives at each sprint's
end identified process improvements.

The product backlog was maintained on a shared Kanban board with four
columns: **Backlog**, **In Progress**, **In Review**, and **Done**. User
stories were written in the standard format (*As a \[user\], I want to
\[action\] so that \[benefit\]*) and estimated using story points. All
communication outside stand-ups took place in a shared Webex Teams space
dedicated to the project.

### 4.2 System Architecture

The application follows a linear, event-driven pipeline architecture. A
developer pushes code to a feature branch on GitHub, which triggers a
webhook call to the Jenkins server. Jenkins clones the repository,
executes the Python unit tests, and—based on the test outcome—dispatches
a POST request to the Webex Teams API to notify the team.

The high-level component interaction is as follows:

\[Developer Workstation\]\
\|\
git push (feature branch)\
\|\
v\
\[GitHub Repository\]\
- main branch\
- feature/\* branches\
- Pull Request → Merge\
\|\
webhook (HTTP POST)\
v\
\[Jenkins CI Server\]\
- Pull latest code\
- python -m unittest discover\
- Evaluate test results\
\|\
+--\[PASS\]--\> POST /messages (Webex Teams API)\
\| "✅ \[Member B\] deployed feature-x — Build \#12 PASSED"\
\|\
+--\[FAIL\]--\> POST /messages (Webex Teams API)\
"❌ \[Member B\] Build \#12 FAILED — 2 tests failed"

The Python application is structured into three modules:

- **api_client.py** — Contains functions for querying the external REST
  API (MapQuest / ipapi.co) over HTTPS and parsing the JSON response.

- **notifier.py** — Contains the send_webex_message() function, which
  constructs and dispatches a POST request to the Webex Teams Messages
  API using a bot token stored as an environment variable.

- **test_api_client.py** — Contains unittest.TestCase subclasses with
  test methods validating API response structure, status codes, and data
  types.

### 4.3 Development and Version Control

All source code was hosted on a public GitHub repository at
https://github.com/ichigokekiii/sys-ad. The team adopted a
**feature-branch workflow**: each team member creates a branch named
feature/\<short-description\> from the main branch, commits their
changes, and opens a pull request (PR) targeting main.

**Branching Strategy:**

- main — Protected branch; direct pushes are disabled. Merges only via
  approved PR.

- feature/\* — Short-lived branches for individual features or bug
  fixes.

- fix/\* — Branches for critical bug patches raised during sprint
  review.

**Pull Request and Code Review Process:**

1.  The contributing team member opens a PR with a description linking
    to the relevant backlog item.

2.  At least one other team member reviews the diff, leaves inline
    comments on the GitHub PR interface, and requests changes if needed.

3.  Once approved, the Scrum Leader performs the merge to main,
    triggering the Jenkins webhook.

**Commit Convention:** Commit messages follow the pattern \[type\]:
short description (e.g., feat: add MapQuest route parsing, test: add
status code assertion, fix: handle API timeout exception).

Merge conflicts were resolved locally: the team member rebases their
feature branch against the latest main before opening a PR, resolving
conflicts in their local editor before pushing the resolved branch.

### 4.4 Testing and CI/CD Pipeline

**Unit Testing:**

Test cases were written using Python's unittest module. Each function in
api_client.py has at least one corresponding test method in
test_api_client.py. Tests follow the Arrange-Act-Assert (AAA) pattern:

import unittest\
from unittest.mock import patch, MagicMock\
from api_client import get_route_info\
\
class TestGetRouteInfo(unittest.TestCase):\
\
@patch('api_client.requests.get')\
def test_returns_distance_on_success(self, mock_get):\
\# Arrange\
mock_response = MagicMock()\
mock_response.status_code = 200\
mock_response.json.return_value = {\
'route': {'distance': 5.4, 'formattedTime': '00:08:32'}\
}\
mock_get.return_value = mock_response\
\
\# Act\
result = get_route_info('Manila', 'Quezon City')\
\
\# Assert\
self.assertEqual(result\['distance'\], 5.4)\
self.assertIn('formattedTime', result)\
\
if \_\_name\_\_ == '\_\_main\_\_':\
unittest.main()

The unittest.mock.patch decorator was used to avoid live API calls
during testing, ensuring tests run deterministically regardless of
network state.

**Jenkins CI/CD Pipeline (Jenkinsfile):**

The pipeline is defined declaratively in a Jenkinsfile at the repository
root:

pipeline {\
agent any\
environment {\
WEBEX_TOKEN = credentials('webex-bot-token')\
WEBEX_ROOM = credentials('webex-room-id')\
}\
stages {\
stage('Checkout') {\
steps {\
checkout scm\
}\
}\
stage('Install Dependencies') {\
steps {\
sh 'pip install requests --break-system-packages'\
}\
}\
stage('Run Unit Tests') {\
steps {\
sh 'python -m unittest discover -s . -p "test\_\*.py" -v'\
}\
}\
}\
post {\
success {\
sh '''\
curl -X POST https://webexapis.com/v1/messages \\\
-H "Authorization: Bearer \${WEBEX_TOKEN}" \\\
-H "Content-Type: application/json" \\\
-d '{\
"roomId": "'"\${WEBEX_ROOM}"'",\
"text": "✅ Build \#'"\${BUILD_NUMBER}"' PASSED — deployed by
'"\${GIT_COMMITTER_NAME}"'"\
}'\
'''\
}\
failure {\
sh '''\
curl -X POST https://webexapis.com/v1/messages \\\
-H "Authorization: Bearer \${WEBEX_TOKEN}" \\\
-H "Content-Type: application/json" \\\
-d '{\
"roomId": "'"\${WEBEX_ROOM}"'",\
"text": "❌ Build \#'"\${BUILD_NUMBER}"' FAILED — check Jenkins for
details"\
}'\
'''\
}\
}\
}

The Jenkins server was configured with a GitHub webhook pointing to
http://\<jenkins-host\>/github-webhook/. Upon receiving a push or PR
merge event, Jenkins clones the repository, installs dependencies, runs
all unit tests, and posts the result to the team's Webex room. Bot
credentials and room IDs are stored as Jenkins Credentials (not
hardcoded), and injected at runtime via the credentials() binding.

## 5. Conclusion with Recommendation

## 5. Conclusion with Recommendation

### Conclusion

The Social Coding Collaboration App successfully met its primary general
objective: to automate the integration testing and deployment of a
collaboratively developed Python REST API script, and to broadcast
real-time build notifications to the team through the Webex Teams API.
All five specific objectives were achieved within the two-sprint Agile
timeline:

- A Python REST API script integrating the MapQuest and ipapi.co APIs
  was developed collaboratively via GitHub.

- A Jenkins CI/CD pipeline was configured to trigger automated unit test
  execution on every push to the main branch.

- The Webex Teams API bot successfully delivered build result
  announcements, including the contributing team member's identity, to
  the shared team room.

- Python unit tests using the unittest and unittest.mock modules
  validated API response handling deterministically, without live
  network calls.

- The team's GitHub repository reflects an organized branching history,
  pull request trail, and consistent commit conventions demonstrating
  active social coding practices.

The project encountered two notable challenges. The first was
configuring the Jenkins server to receive GitHub webhooks reliably,
particularly when the Jenkins host lacked a publicly accessible IP
address. This was resolved by using ngrok to expose the local Jenkins
instance during development, and by switching to polling as a fallback
strategy. The second challenge was handling API request failures
gracefully in unit tests: early test runs failed inconsistently because
live API calls were made instead of mocked responses. This was resolved
by refactoring the API client module to accept an injectable HTTP
session object, enabling unittest.mock.patch to intercept all outbound
requests cleanly.

From a team dynamics perspective, the Scrum framework provided clear
structure that reduced ambiguity about task ownership. Daily stand-ups
via Webex Teams kept all members aligned without requiring synchronous
video calls, which proved important given scheduling constraints across
the team.

### Recommendations

Based on the sprint retrospectives and the remaining items in the
product backlog, the following improvements are recommended for future
iterations:

1.  **Implement a two-way Webex Teams chatbot.** The current
    implementation is limited to outbound notifications. The next sprint
    should integrate the Webex Teams webhooks API to allow team members
    to query build history, trigger manual pipeline runs, or list open
    pull requests directly from the Webex Teams room.

2.  **Migrate CI/CD to a cloud-hosted Jenkins instance or GitHub
    Actions.** The local Jenkins setup introduced friction during
    development due to webhook exposure challenges. Deploying Jenkins to
    a cloud VM (e.g., AWS EC2 or Google Cloud Compute Engine) or
    migrating the pipeline to GitHub Actions would eliminate this
    overhead and improve reliability.

3.  **Add integration tests and test coverage reporting.** Future
    sprints should introduce integration tests that make live API calls
    against a sandboxed environment, and configure Jenkins to generate a
    test coverage report (via coverage.py) that is archived as a build
    artifact and summarized in the Webex Teams notification.

4.  **Extend the REST API script with additional endpoints and data
    sources.** The current script queries two external APIs. The backlog
    includes integrating the OpenWeatherMap and Open-Meteo APIs to
    broaden the application's utility and provide richer data parsing
    exercises for team members.

5.  **Containerize the application using Docker.** Packaging the Python
    application and its dependencies in a Docker image would ensure
    environment consistency across all team members' development
    machines and the Jenkins build agent, eliminating the class of bugs
    caused by mismatched library versions.

6.  **Introduce role rotation in future sprints.** The current project
    assigned fixed roles throughout. Future Agile cycles should rotate
    the Scrum Leader role across sprints to ensure all team members
    develop project management and coordination skills alongside their
    technical contributions.
