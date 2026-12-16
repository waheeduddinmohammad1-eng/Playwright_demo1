from playwright.sync_api import Page,expect

def test_single_select_dropdown(page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #3 ways to select an option from the dropdown
    # page.locator("#country").select_option("India")   #by label
    # page.locator("#country").select_option(label="India")     #by label

    # page.locator("#country").select_option("germany")     #by value
    # page.locator("#country").select_option(value="germany")     #by value

    # page.locator("#country").select_option(index=5)     #by index  #index starts from 0, so index=5 will select the 6th option in the dropdown
    
    #check number of options in the dropdown
    dropdown_options = page.locator("#country>option")
    expect(dropdown_options).to_have_count(10)  #there are 10 options in the dropdown

    options_text=[text.strip() for text in dropdown_options.all_text_contents()]
    print(options_text)

    #print countries using loops
    for option in options_text:
        print(option)



    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes





    # dropdown = page.locator("#country")
    # dropdown.select_option("Fast")
    # expect(dropdown).to_have_value("Fast")
    # page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes