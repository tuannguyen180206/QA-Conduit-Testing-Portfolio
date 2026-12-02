# TEST PLAN
**Project:** RealWorld (Conduit) — Blogging Web Application  
**Phase:** Manual Testing  
**Author:** Nguyen Anh Tuan  
**Role:** QA/QC Engineer  

---

## 1. Overview
This document defines the manual testing strategy, scope, test environment, risks, and exit criteria for the **RealWorld (Conduit)** web application. The objective is to ensure the quality, reliability, and usability of core user workflows prior to release.

## 2. Test Scope

### 2.1. In-Scope
Testing focuses on the 4 core functional modules of the system:
1. **Authentication & Profile:**
   - User registration (Sign Up).
   - User login and logout (Sign In / Sign Out).
   - Profile and account settings management (Settings).
2. **Article Lifecycle (CRUD):**
   - Create a new article.
   - View article details.
   - Edit an existing article.
   - Delete an article.
3. **User Interactions:**
   - Add and delete comments on articles.
   - Follow and unfollow other users.
   - Favorite and unfavorite articles.
4. **Global Feed & Pagination:**
   - Display article lists (Global Feed, Your Feed).
   - Filter articles by Tag, Author, and Favorited status.
   - Paginate through article lists.

### 2.2. Out-of-Scope
- Performance testing (Load, Stress, and Endurance testing).
- CI/CD integration and UI Automation (planned for Phase 4).
- Mobile application compatibility testing.

---

## 3. Test Strategy
- **Testing Approach:** Black-box Testing.
- **Testing Types:**
  - *Functional Testing:* Verify that all core user workflows behave according to requirements.
  - *UI/UX Testing:* Validate layout consistency, visual rendering, and error/validation messages.
  - *Basic Security QA:* Inject XSS payloads into Markdown input fields (such as the article body) to verify input sanitization and output encoding.
- **Test Design Techniques:** Equivalence Class Partitioning (ECP) and Boundary Value Analysis (BVA).

---

## 4. Test Environment
- **Device:** Laptop.
- **Operating System:** Windows.
- **Browsers:**
  - Google Chrome (Latest version).
  - Mozilla Firefox (Latest version).
- **Screen Resolution:** 1920x1080 (Standard Desktop).

---

## 5. Risks & Mitigations
| Risk | Severity | Mitigation Plan |
| :--- | :---: | :--- |
| **Unstable Test/API Environment** interrupting test execution. | High | Immediately communicate with Dev/DevOps to check server status; switch to test case authoring or test data preparation while waiting. |
| **Blocker/Critical Defects** blocking core login or article creation flows. | High | Log the defect with the highest priority (`Highest`) and tag the responsible developer directly for an immediate hotfix. |
| **Insufficient Test Data** for pagination scenarios (requires >50 articles). | Medium | Use a lightweight API script to seed 50+ articles automatically instead of creating them manually, saving execution time. |

---

## 6. Exit Criteria
The manual testing phase is considered complete when all of the following conditions are met:
- **100%** of in-scope test cases have been designed and reviewed.
- **100%** of planned test cases have been executed in the test environment.
- **0%** `Blocker`, `Critical`, or `High` severity bugs remain in `Open` status.
- All `Medium` and `Low` severity bugs are properly logged in Jira and scheduled for resolution in upcoming sprints.
