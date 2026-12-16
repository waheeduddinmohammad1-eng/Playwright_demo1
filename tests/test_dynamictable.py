from playwright.sync_api import Page, expect

def test_verify_chrome_cpu_load(page: Page):

    page.goto("https://practice.expandtesting.com/dynamic-table")

    #locating the table
    table = page.locator("table.table tbody")

    #Get all rows from the table
    rows = table.locator('tr').all()

    cpu_load=""
    for row in rows:
        process_name = row.locator("td").nth(0).inner_text()   #browser name
        if process_name=="Chrome":
            cpu_load=row.locator("td:has-text('%')").inner_text()  #cpu load
            print("CPU load for Chrome: ", cpu_load)
            break

    expect(page.locator('#chrome-cpu')).to_contain_text(cpu_load)  # Verify that the CPU load for Chrome is displayed correctly on the page
    page.wait_for_timeout(5000)  # Wait for 2 seconds to observe the result

    
    


    
    # # Navigate to the page that displays CPU load
    # page.goto("http://localhost:8000/cpu-load")

    # # Wait for the CPU load element to be visible
    # cpu_load_element = page.locator("#cpu-load")
    # expect(cpu_load_element).to_be_visible()

    # # Get the CPU load value
    # cpu_load_value = cpu_load_element.inner_text()

    # # Assert that the CPU load value is a valid percentage
    # assert cpu_load_value.endswith("%"), "CPU load value should end with '%'"

    # # Convert the value to a float and check if it's within a reasonable range
    # cpu_load_percentage = float(cpu_load_value.rstrip("%"))
    # assert 0 <= cpu_load_percentage <= 100, "CPU load percentage should be between 0 and 100"