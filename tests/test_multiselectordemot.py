from playwright.sync_api import Page, expect

def test_multiselectordemo(page: Page):
     page.goto("https://testautomationpractice.blogspot.com/")
#   page.locator("#country").select_option(label="India")
#   page.locator("#country").select_option(label="Canada")
#   page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes

     dropdown_options = page.locator("#country>option")
     expect(dropdown_options).to_have_count(10)  # Verify that the dropdown has 10 options

     option_text = [text.strip() for text in dropdown_options.all_text_contents()]

     for option in option_text:
           print(option)

     page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes



