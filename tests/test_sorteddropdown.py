from playwright.sync_api import Page, expect

def test_sorted_dropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

   
    # dropdown_options = page.locator("#animals>option")   #sorted list
    dropdown_options = page.locator("#colors>option")    # unsorted list

    options_text = [text.strip() for text in dropdown_options.all_text_contents()]

    original_list = options_text.copy()  # Create a copy of the original list
    sorted_list = sorted(options_text)    # Sort the original list

    print("Original List:", original_list)
    print("Sorted List:", sorted_list)


    if original_list == sorted_list:
        print("The dropdown is sorted.")
        # assert True  # The dropdown is sorted
    else:
        print("The dropdown is not sorted.")
        # assert False  # The dropdown is not sorted

    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes