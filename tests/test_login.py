import re

import pytest
from playwright.sync_api import Page, expect

from conftest import PASSWORD, login


def test_valid_login(page: Page):
    login(page, "standard_user")
    expect(page).to_have_url(re.compile("inventory"))


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("standard_user", "wrong", "do not match"),
        ("locked_out_user", PASSWORD, "locked out"),
        ("", PASSWORD, "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_invalid_login(page: Page, username, password, message):
    login(page, username, password)
    expect(page.locator("[data-test='error']")).to_contain_text(message)
