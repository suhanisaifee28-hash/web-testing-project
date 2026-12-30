import pytest
from playwright.sync_api import Page

# Demo login shown publicly on the practice site's login page
PASSWORD = "secret_sauce"


def login(page: Page, username: str, password: str = PASSWORD):
    page.goto("/")
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()


@pytest.fixture
def shop(page: Page) -> Page:
    """A page already logged in as a normal user."""
    login(page, "standard_user")
    return page
