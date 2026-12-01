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
| **Test Planning & Analysis** | Mindmap, User Workflows, Test Plan (`TEST_PLAN.md`) | ✅ Completed |
| **Test Case Design & Execution** | Excel, ECP, BVA, Positive/Negative & Exploratory Testing | 🔄 Updating |
| **Bug Tracking** | Jira Scrum Board, Bug Life Cycle | ⏳ In Progress |
| **API Testing** | Postman, Bearer Token Chaining, JS Assertions | ⏳ In Progress |
| **UI Automation Testing** | Python, `pytest-playwright`, POM, DDT, `pytest-html` | ⏳ In Progress |

## Highlights
- **Structured Manual Testing:** System decomposition into 4 feature clusters with visual workflows, detailed test plan, and standardized Excel test case templates.
- **API Validation (Upcoming):** Automated token handling via Postman environment variables and response assertions (status codes, response time, JSON payload validation).
- **Maintainable UI Automation (Upcoming):** Page Object Model (POM) architecture with `pytest-playwright`, parameterized test data, and automated HTML test reports.
