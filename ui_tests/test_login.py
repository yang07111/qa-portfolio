from pages.login_page import LoginPage

import pytest
from playwright.sync_api import sync_playwright


pytestmark = pytest.mark.ui


def test_open_saucedemo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(
            "https://www.saucedemo.com/",
            wait_until="domcontentloaded",
            timeout=60000,
        )
        assert page.title() == "Swag Labs"
        assert page.get_by_role("button", name="Login").is_visible()
        browser.close()

def test_login_success():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        assert page.url.endswith("/inventory.html")
        browser.close()

def test_login_wrong_password():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "wrong")

        assert login_page.error.is_visible()
        assert "Username and password do not match" in login_page.error.inner_text()
        browser.close()


def test_login_locked_user():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        login_page = LoginPage(page)
        login_page.open()
        login_page.login("locked_out_user", "secret_sauce")

        assert login_page.error.is_visible()
        assert "locked out" in login_page.error.inner_text()
        browser.close()