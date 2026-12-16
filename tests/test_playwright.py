from playwright.sync_api import Page, expect


def test_verifyPageUrl(page: Page):

    page.goto("https://www.google.com") #passed URL

    myurl=page.url
    
    print("Url of the application: ", myurl)

    expect(page).to_have_url("https://www.google.com/")  #expected URL assertion



def test_verifyPageTitle(page: Page):
    page.goto("https://www.google.com") #passed URL

    expect(page).to_have_title("Google")  #expected title assertion 

    mytitle=page.title()
    print("Title of the page: ",  mytitle) #print the title of the page

    