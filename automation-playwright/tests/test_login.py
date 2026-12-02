import json
from pathlib import Path
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

DATA_FILE = Path(__file__).parent.parent / "data" / "test_data.json"
INVALID_LOGINS = json.loads(DATA_FILE.read_text(encoding="utf-8"))["invalid_logins"]


@pytest.mark.parametrize("case", INVALID_LOGINS, ids=lambda c: c["case_id"])
def test_invalid_login_ddt(page: Page, base_url: str, case: dict) -> None:
    """Data-Driven negative login test using Page Object Model."""
    login_page = LoginPage(page, base_url)
    login_page.goto()
    login_page.login(case["email"], case["password"])
    expect(login_page.error_messages).to_contain_text(case["expected_error"])
