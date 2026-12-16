from playwright.sync_api import Page, expect

def test_input_box(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    text_box = page.locator("#name")

    #visibilyt of the element and enable or not
    expect(text_box).to_be_visible()
    expect(text_box).to_be_enabled()


    #check the attribute of the element
    expect(text_box).to_have_attribute("maxlength", "15")

    #get an attribute of the element
    maxlength = text_box.get_attribute("maxlength")
    print("Maxlength attribute value: maxlength")

    #fill the input box and verify the value  
    text_box.fill("Hello, Playwright!")
    
    #get the input value from inputbox

    enteredvalue=text_box_value = text_box.input_value()
    print("Entered value in the input box:", enteredvalue)

    page.wait_for_timeout(5000)  # Wait for 5   seconds to observe the changes
    