from playwright.sync_api import Page, expect

def test_checkboxes(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

#   #select specific checkbox (sunday)
#     sunday_checkbox = page.get_by_label("Sunday")
#     sunday_checkbox.check()
#     expect(sunday_checkbox).to_be_checked()
#     page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes


# Count number of check boxes
#Step 1: create a list of days
    days = ['Sunday', 'Monday' , 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    checkboxes = []

#   #for day in days:
# #     checkbox = page.get_by_label(day)    
# #     checkboxes.append(checkbox)
# #   
#     checkboxes = [page.get_by_label(day) for day in days]
#     print("Total number of checkboxes:", len(checkboxes))   

# # #3.Select all the checkboxes and assert each checkbox is selected
#     for checkbox in checkboxes:
#         checkbox.check()
#         expect(checkbox).to_be_checked()

#     page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes

# # #4.check last 3 checkboxes
#     for checkbox in checkboxes[-3:]:
#         checkbox.uncheck()
#         expect(checkbox).not_to_be_checked()

#     page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes

# #5. toggle checkboxes
    # for checkbox in checkboxes:
    #     if checkbox.is_checked():
    #         checkbox.uncheck()
    #         expect(checkbox).not_to_be_checked() 
    #     else:
    #         checkbox.check()
    #         expect(checkbox).to_be_checked()
       
    # page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes

# #6. Randomly check checkboxes - check 1,3,6 checkboxes
#     indexes = [1, 3, 6] 

#     for i in indexes:
#         checkboxes[i].check()
#         expect(checkboxes[i]).to_be_checked()

#     page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes

#7.select checkbox based on the value of the checkbox
    weekday="Friday"

    for label in days:
        if label==weekday:
            checkbox=page.get_by_label(label)
            checkbox.check()
            expect(checkbox).to_be_checked()


    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes
