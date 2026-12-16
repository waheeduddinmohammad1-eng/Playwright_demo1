from itertools import product

from playwright.sync_api import Page,expect

def test_google_url(page: Page):
    # page.goto("https://demowebshop.tricentis.com/")
    # myur=page.url
    # page.wait_for_timeout(3000)
    # print("The page url is:", myur)
    # expect(page).to_have_url("https://demowebshop.tricentis.com/")

    # page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    # fultext=page.get_by_text("Click the button above to submit your information.")
    # expect(fultext).to_be_visible()

    # partext=page.get_by_text("Click the button above")
    # expect(partext).to_be_visible()

    # page.locator("input[value='standard']").click()
    # page.wait_for_timeout(5000)

    # page.get_by_placeholder("Enter your full name").fill("ABCDEFF")
    # page.get_by_placeholder("Phone number (xxx-xxx-xxxx)").fill("12346789")
    # page.get_by_placeholder("Type your message here...").fill("learning locators")

    # page.wait_for_timeout(5000)

    # page.goto("https://demowebshop.tricentis.com/")
    # store=page.get_by_text("Welcome to our store")
    # print("page url is: ", store)
    # logo=page.get_by_alt_text("Tricentis Demo Web Shop")
    # expect(logo).to_be_visible
    # # page.locator(" Welcome to our store").check
    # # page.locator("input[id='small-searchterms']").fill("phone")
    # # page.locator("#small-searchterms").fill("test")
    # # page.wait_for_timeout(2000)
    # # page.locator(".search-box-text").fill("Tshirts")
    # # page.wait_for_timeout(2000)
    

    # page.locator("input[name='q']").fill("Second Tshirts")
    # page.locator("input[type='submit']").click()

    # page.wait_for_timeout(2000)

    # page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # page.get_by_placeholder("Password").fill("admin123")
    # page.get_by_placeholder("Username").fill("Admin")
    # page.locator(".oxd-button").click()

    # page.wait_for_timeout(2000)
    # Excellent=page.locator("#pollanswers-1")
    # print("Excellent is visible: ", Excellent)
    # expect(Excellent).to_be_visible
    # Excellent.click()

    # page.wait_for_timeout(2000)

    # Good=page.locator("#pollanswers-2")
    # print("Good is visible: ",Good)
    # expect(Good).to_be_visible
    # Good.click()
    # page.wait_for_timeout(2000)

    
    # poor=page.locator("#pollanswers-3")
    # print("poor is visible: ",poor)
    # expect(poor).to_be_visible
    # poor.click()
    # page.wait_for_timeout(2000)

    # bad=page.locator("#pollanswers-4")
    # print("bad is visible: ",bad)
    # expect(bad).to_be_visible
    # bad.click()
    # page.wait_for_timeout(2000)

    # page.goto("https://testautomationpractice.blogspot.com/")
    # dropdown_options=page.locator("#country>option")
    # expect(dropdown_options).to_have_count(10)
    # option_text=[text.strip() for text in dropdown_options.all_text_contents()]
    
    # for option in option_text:
    #     print(option)
    # page.wait_for_timeout(2000)

    
    # page.goto("https://testautomationpractice.blogspot.com/")
    # page.locator("#country").select_option(index=5)
    # # dropdown_options=page.locator("#country>option")
    # page.wait_for_timeout(2000)

#     page.goto("https://demowebshop.tricentis.com/")
#     options=page.locator(".listbox")
#     page.wait_for_timeout(5000)

#  # 5.Count dropdown options
#     items = page.locator("div.listbox ul.list li")
#     print("Total list items:", items.count())
#     all_text = page.locator("div.listbox ul.list li").all_text_contents()

#     for text in all_text:
#         print(text.strip())
    
    # page.goto("https://testautomationpractice.blogspot.com/")
    # items = page.locator("div #broken-links a")
    # print("Total list items:", items.count())
    # all_text = page.locator("div #broken-links a").all_text_contents()
    # for text in all_text:
    #     print(text.strip())




    # page.goto("https://www.google.com")
    # titlename=page.title
    # print("The page title is: ", titlename)
    # expect(page).to_have_title("Google")
    # page.on("dialog", lambda dialog: dialog.accept())
    # page.locator("a.w5hRs:nth-child(2)").click()

    # # page.get_by_text("About").click()
    # page.wait_for_timeout(5000)
    # page.locator(".bsp-button.glue-button.glue-button--tonal[href='https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/?utm_source=about.google&utm_medium=referral&utm_campaign=homepagehero']").click()
    

    page.goto("https://www.demoblaze.com/index.html")
    page.wait_for_timeout(5000)
    myurl=page.url
    tilepage=page.title()
    print("The page title is: ", tilepage)
    print("The page URL is: ", myurl)
    expect(page).to_have_title("STORE")

    # products=page.locator(".list-group a")
    products=page.locator("#tbodyid a")
    products_count=products.count()
    print("Total products count: ", products_count)
    products_text=products.all_text_contents()
    for text in products_text:
        print(text.strip())


    



