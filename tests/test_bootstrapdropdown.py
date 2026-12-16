from playwright.sync_api import Page,expect
import pytest

def test_bootstrapdropdown(page: Page):

    #launch the URL
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    #login steps
    page.locator('input[name="username"]').fill("Admin")
    page.locator('input[name="password"]').fill("admin123")
    page.locator('button[type="submit"]').click()   

    page.wait_for_timeout(3000)  # Wait for 5 seconds to observe the changes


    #click on PIM
    page.get_by_text('PIM').click()

    #click on the job title dropdown
    page.locator("form i").nth(2).click()
    page.wait_for_timeout(3000)  # Wait for 5 seconds to observe the changes

    #capture all the options in the dropdown
    options=page.locator("div[role='listbox'] span")
 
    count=options.count()   # get the count of the options in the dropdown
    print("Total options in the dropdown are: ",count)

    expect(options).to_have_count(count)  # assertion counting the options 

    page.wait_for_timeout(3000)  # Wait for 5 seconds to observe the changes

    #print all the options in the dropdown
    print("The options in the dropdown are: ", options.all_text_contents())

    #print all the options in the dropdown using loop
    for i in range(count):
        print(options.nth(i).text_content())

    #select/click on specific option from the dropdown
    for i in range(count):
        text=options.nth(i).inner_text()
        if text=='Finance Manager':
            print("Matching Success: ")
            options.nth(i).click()
            break

    page.wait_for_timeout(3000)  # Wait for 5 seconds to observe the changes

