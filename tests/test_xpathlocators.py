
from playwright.sync_api import Page, expect


def test_xpath_locators(page: Page):
    page.goto("https://demowebshop.tricentis.com/")

    # Relative XPath: //tagname[@attribute='value']
    logo = page.locator("//img[@alt='Tricentis Demo Web Shop']")

    # Assertion for logo visibility
    expect(logo).to_be_visible()
