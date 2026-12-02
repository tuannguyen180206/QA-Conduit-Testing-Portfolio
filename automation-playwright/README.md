# UI Automation Testing — RealWorld (Conduit)

Python **Playwright** automation framework structured with **Page Object Model (POM)**, **Data-Driven Testing (DDT)**, **Hybrid API + UI Testing**, and **HTML Reporting (`pytest-html`)**.

## Structure
```text
automation-playwright/
├── pages/                  # Page Object Model classes (BasePage, LoginPage, ArticlePage)
├── tests/                  # Pytest test suites (Login, Article CRUD/XSS, E2E Hybrid)
├── data/                   # External test data & security payloads (test_data.json)
├── reports/                # Generated pytest-html test reports
├── conftest.py             # Shared pytest fixtures & configuration
├── pytest.ini              # Pytest & pytest-html flags
└── requirements.txt        # Python dependencies
```

## Setup & Execution
```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate

# 2. Install dependencies and Playwright browsers
pip install -r requirements.txt
playwright install chromium

# 3. Run the full test suite and generate HTML report
pytest
```

The HTML report is saved to `reports/report.html`.
