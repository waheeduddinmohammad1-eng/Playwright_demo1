from playwright.sync_api import sync_playwright, expect
from pages.google_page import GooglePage
import re


def test_google_search():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://www.google.com")

        google = GooglePage(page)

        google.search("Playwright Python")

        expect(page).to_have_url(re.compile("Playwright\\+Python"))

        browser.close()