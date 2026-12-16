from playwright.sync_api import sync_playwright
from pages.google_page import GooglePage

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://www.google.com")

    google = GooglePage(page)

    google.search("Playwright Python")

    print("Search completed successfully")

    browser.close()