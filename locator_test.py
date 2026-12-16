from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://www.google.com")

    page.locator("textarea[name='q']").fill("Playwright Python")

    page.keyboard.press("Enter")

    print("Page title:", page.title())

    browser.close()