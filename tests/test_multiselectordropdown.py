from playwright.sync_api import Page, expect

def test_multi_select_dropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # Select multiple options from the dropdown
    # page.locator("#colors").select_option(["Red", "Green", "Blue"])  # Selecting multiple options by lable
    # page.locator("#colors").select_option(label=["Red", "Green", "Blue"])  # Selecting multiple options by lable

    # page.locator("#colors").select_option(["red", "white", "green"])  # Selecting multiple options by value
    # page.locator("#colors").select_option(index=[4, 2])  # Selecting multiple options by index

    dropdown_options = page.locator("#colors>option")
    expect(dropdown_options).to_have_count(7)  #there are 7 options in the dropdown
 

    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes