from playwright.sync_api import Locator, Page
from pages.base_page import BasePage


class ArticlePage(BasePage):
    """Page Object for Conduit Article Editor (/editor) and Article Detail (/article/{slug})."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)
        self.title_input: Locator = page.get_by_placeholder("Article Title")
        self.about_input: Locator = page.get_by_placeholder("What's this article about?")
        self.body_input: Locator = page.get_by_placeholder("Write your article (in markdown)")
        self.tags_input: Locator = page.get_by_placeholder("Enter tags")
        self.publish_button: Locator = page.get_by_role("button", name="Publish Article")
        self.article_heading: Locator = page.locator(".banner h1")
        self.article_content: Locator = page.locator(".article-content")
        self.delete_button: Locator = page.get_by_role("button", name="Delete Article")

    def goto_editor(self) -> None:
        self.open("/editor")

    def create_article(self, title: str, about: str, body: str, tags: list[str] | None = None) -> None:
        self.title_input.fill(title)
        self.about_input.fill(about)
        self.body_input.fill(body)
        for tag in tags or []:
            self.tags_input.fill(tag)
            self.tags_input.press("Enter")
        self.publish_button.click()
