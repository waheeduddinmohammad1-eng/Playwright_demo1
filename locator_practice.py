from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://www.google.com")

    search_box = page.locator("textarea[name='q']")

    search_box.fill("Playwright Python")

    print("Search text entered successfully")

    page.keyboard.press("Enter")

    browser.close()