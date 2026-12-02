import json
from pathlib import Path
import pytest
from playwright.sync_api import Page
from pages.article_page import ArticlePage

DATA_FILE = Path(__file__).parent.parent / "data" / "test_data.json"
SECURITY_PAYLOADS = json.loads(DATA_FILE.read_text(encoding="utf-8"))["security_payloads"]


@pytest.mark.security
@pytest.mark.skip(reason="Template: configure authenticated session fixture before running")
@pytest.mark.parametrize("payload_case", SECURITY_PAYLOADS, ids=lambda c: c["case_id"])
def test_article_xss_payloads_ddt(page: Page, base_url: str, payload_case: dict) -> None:
    """DDT Security QA template: ensure XSS/SQLi payloads never execute JS alerts."""
    dialog_triggered = False

    def handle_dialog(dialog) -> None:
        nonlocal dialog_triggered
        dialog_triggered = True
        dialog.dismiss()

    page.on("dialog", handle_dialog)
    article_page = ArticlePage(page, base_url)
    article_page.goto_editor()
    article_page.create_article(
        title=f"Security Test - {payload_case['name']}",
        about="Automated Security QA",
        body=payload_case["payload"],
        tags=["security"],
    )
    assert not dialog_triggered, f"XSS alert executed for payload: {payload_case['payload']}"
