from playwright.sync_api import Page, expect

def test_radiobutton(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    male_radio=page.locator("#male")

    #visibility of the element and enable or not
    expect(male_radio).to_be_visible()
    expect(male_radio).to_be_enabled()  

    #male radio button shuld not be checked by default
    expect(male_radio).not_to_be_checked()

    #sekect the male radio button and verify it is checked
    male_radio.check()

    #male radio button should be checked after selecting it
    expect(male_radio).to_be_checked()

    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes