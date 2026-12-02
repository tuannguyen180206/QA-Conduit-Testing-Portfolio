# QA & Automation Testing Portfolio — RealWorld (Conduit)

A comprehensive Quality Assurance portfolio covering **Manual Testing**, **API Testing (Postman)**, and **UI Automation Testing (Python Playwright)** performed on the **RealWorld (Conduit)** blogging web application.

## Project Scope
Testing focuses on the core functional modules of the Conduit application:
1. **Authentication & Profile** — Sign up, Sign in, Logout, User Settings & Profile management.
2. **Article Lifecycle (CRUD)** — Create, Read, Update, Delete articles with Markdown support.
3. **User Interactions** — Comments, Favorite/Unfavorite articles, Follow/Unfollow authors.
4. **Global Feed & Navigation** — Global/Personal feeds, Tag filtering, and Pagination.

## Repository Structure

```text
QA-Conduit-Testing-Portfolio/
├── manual-testing/
│   ├── TEST_PLAN.md              # Manual testing strategy, scope, risks & exit criteria
│   ├── diagrams/                 # System Mindmap & Core User Workflows
│   ├── test-cases/               # Functional, UI, Negative & Boundary Test Cases (Excel)
│   └── bug-reports/              # Defect reports exported from Jira
├── postman/                      # API test collection, environment & JS assertions
├── automation-playwright/        # Python Playwright framework (POM, DDT, HTML reports)
└── assets/                       # Screenshots of Jira Board, Postman Runner & HTML Reports
```

## Testing Coverage & Progress

| Area | Tools & Techniques | Status |
| :--- | :--- | :--- |
| **Test Planning & Analysis** | Mindmap, User Workflows, Test Plan ([`TEST_PLAN.md`](manual-testing/TEST_PLAN.md)) | ✅ Completed |
| **Test Case Design & Execution** | Excel ([`Conduit_Test_Cases.xlsx`](manual-testing/test-cases/Conduit_Test_Cases.xlsx)), ECP, BVA, Decision Table, State Transition & XSS Security QA | ✅ Completed |
| **Bug Tracking** | Jira Scrum Board (`TRC-7` – `TRC-15`), Bug Life Cycle ([`Conduit_Jira_Bug_Reports.csv`](manual-testing/bug-reports/Conduit_Jira_Bug_Reports.csv)) | ✅ Completed |
| **API Testing** | Postman, Bearer Token Chaining, JS Assertions | ⏳ In Progress |
| **UI Automation Testing** | Python, `pytest-playwright`, POM, DDT, `pytest-html` | ⏳ In Progress |

## Manual Testing Execution Summary
Tested against **RealWorld (Conduit)** (`https://realworld.app.is/`):

| Module | Scope | Total TCs | Passed | Failed | Skipped |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Module 1** | Authentication & Profile | 19 | 16 | 3 | 0 |
| **Module 2** | Article Lifecycle & Feed | 26 | 24 | 2 | 0 |
| **Module 3** | Interaction & Security (Follow, Favorite, Comment, XSS) | 26 | 24 | 2 | 0 |
| **Module 4** | Global Feed, Your Feed, Tags & Pagination | 25 | 18 | 2 | 5\* |
| **Total** | | **96** | **82** | **9** | **5** |

*\*5 pagination BVA cases (`TC_FED_016`–`019`, `TC_FED_022`) requiring exact database article counts (0, 5, 10, 11, 50) were skipped on the shared public environment.*

### Key Defects Logged in Jira (`TRC-7` – `TRC-15`)
- **High Priority (`TRC-7`, `TRC-9`, `TRC-12`):** Missing minimum password-length validation on Sign Up and Settings (accepts 7-char passwords); Guest clicking Favorite on Global Feed triggers inline `/login` HTML injection inside the article card instead of redirecting.
- **Medium Priority (`TRC-8`, `TRC-10`, `TRC-13`, `TRC-14`):** Missing URL validation on Profile Avatar field causing broken images; whitespace-only Article Title and Comment accepted without trimming; `Your Feed` tab visible to guests with broken inline `/login` swap on click.
- **Low Priority (`TRC-11`, `TRC-15`):** Long unbroken URLs in article body cause horizontal layout overflow; stale `Cache-Control: private, max-age=5` on `/?feed=your` delays unfollow sync for 5 seconds.

## Highlights
- **Structured Manual Testing:** System decomposition into 4 feature clusters with visual workflows, detailed test plan, 96 standardized test cases (ECP, BVA, Decision Table, State Transition, Security XSS), and 9 structured Jira Bug Reports.
- **API Validation (In Progress):** Automated token handling via Postman environment variables and response assertions (status codes, response time, JSON payload validation).
- **Maintainable UI Automation (In Progress):** Page Object Model (POM) architecture with `pytest-playwright`, parameterized test data, and automated HTML test reports.
