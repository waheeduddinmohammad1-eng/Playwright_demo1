from playwright.sync_api import Page, expect
import pytest

@pytest.mark.skip
def test_pagination_table(page: Page):
    page.goto("https://datatables.net/examples/basic_init/zero_configuration.html") 

    has_more_pages = True

    while has_more_pages:
        rows = page.locator('#example tbody tr').all()
        for row in rows:
            print(row.inner_text())
        page.wait_for_timeout(3000)  # Wait for 2 seconds to observe the result

        next_button = page.locator("button[aria-label='Next']")
        is_disabled = next_button.get_attribute("class")    #extract the value of class attribute of the next button

        if "disabled" in is_disabled:
            has_more_pages = False
        else:
            next_button.click()
       
def test_filter_rows(page: Page):
    page.goto("https://datatables.net/examples/basic_init/zero_configuration.html") 
    dropdown = page.locator("#dt-length-0")
    dropdown.select_option(label="25")  # Select 25 rows per page

    rows=page.locator('#example tbody tr')
    print("Number of rows displayed: ", rows.count())  # Print the number of rows displayed
    expect(rows).to_have_count(25)  # Verify that 25 rows are displayed

