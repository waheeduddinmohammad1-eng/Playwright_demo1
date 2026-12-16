from playwright.sync_api import sync_playwright, expect
from pages.login_page import LoginPage


def test_successful_login():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("file:///D:/Projects/Playwright_demo1/test_app/login.html")

        login_page = LoginPage(page)

        login_page.login(
            "admin",
            "Password123",
            "UAT"
        )

        expect(login_page.message).to_have_text("Login Successful")

        browser.close()