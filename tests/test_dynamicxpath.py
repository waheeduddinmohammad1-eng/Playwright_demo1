from playwright.sync_api import Page, expect
import re

# using xpath locator to handle dynamic elements

# def test_handle_dynamic_elements(page: Page):
#     page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

#     for i in range(5):
#         button = page.locator("//button[text()='START' or text()='STOP']")
#         button.click()
#         page.wait_for_timeout(2000)  # Wait for 1 second between clicks

# using css locator to handle dynamic elements

# def test_handle_dynamic_elements_CSS(page: Page):
#     page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

#     for i in range(5):
#         button = page.locator("button[name^='st']")
#         button.click()
#         page.wait_for_timeout(2000)  # Wait for 1 second between clicks


#using playwright locators to handle dynamic elements

def test_handle_dynamic_elements_CSS(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    for i in range(5):
      button=page.get_by_role(role="button", name=re.compile(r'ST.*'))
      button.click()
      page.wait_for_timeout(2000)  # Wait for 1 second between clicks


                     
    