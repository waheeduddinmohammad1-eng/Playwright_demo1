from playwright.sync_api import expect, Page

def test_keyboardactions(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    input1=page.locator("#input1")

    #1 focus on input1
    input1.focus()

    #2. proivide the text in input1
    page.keyboard.insert_text("welcome")

    #3 Ctrl+A
    page.keyboard.press("Control+A")

    #4. Ctrl+C
    page.keyboard.press("Control+C")

    #5. Press Tab key 2 times to navigate/focus on input2
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")

    #6.Ctrl+V  - Past the text inside the 2nd input box - input2
    page.keyboard.press("Control+V")

    #7. Press Tab key 2 times to navigate/focus on input3
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")

    #8. Ctrl+V - Past the text inside the 3rd inputbox - input3
    page.keyboard.press("Control+V")

    input2=page.locator("#input2")
    input3=page.locator("#input2")

    expect(input2).to_have_value("welcome")
    expect(input3).to_have_value("welcome")

    page.wait_for_timeout(5000)

