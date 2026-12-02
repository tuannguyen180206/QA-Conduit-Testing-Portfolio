from playwright.sync_api import Locator, Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for Conduit Sign In (/login)."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)
        self.email_input: Locator = page.get_by_placeholder("Email")
        self.password_input: Locator = page.get_by_placeholder("Password")
        self.sign_in_button: Locator = page.get_by_role("button", name="Sign in")
        self.error_messages: Locator = page.locator(".error-messages")

    def goto(self) -> None:
        self.open("/login")

    def login(self, email: str, password: str) -> None:
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.sign_in_button.click()
