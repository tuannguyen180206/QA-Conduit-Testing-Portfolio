from playwright.sync_api import Page


class BasePage:
    """Base Page Object containing common navigation and helper methods."""

    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path: str = "/") -> None:
        self.page.goto(f"{self.base_url}{path}")
