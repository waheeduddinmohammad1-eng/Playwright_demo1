from playwright.sync_api import Page, expect
import time
import re

def test_verify_mypracticelocators(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html") #passed URL
    
    #time.sleep(5) #seconds
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds

    logo=page.get_by_alt_text("logo image")
    expect(logo).to_be_visible() #assertion for logo visibility

def test_verify_pageUrl(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html") #passed URL

    myurl= page.url
    print("Current page URL is: ", myurl) #print current page URL    
    expect(page).to_have_url("https://testautomationpractice.blogspot.com/p/playwrightpractice.html") #assertion for page URL

def test_verify_pageTitle(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html") #passed URL

    mytitle= page.title()
    print("Current page title is: ", mytitle) #print current page title
    # expect(page).to_have_title("Playwright Practice") #assertion for page title
    #expect(page).to_have_title("Playwright Practice") #assertion for page title
    expect(page).to_have_title("Automation Testing Practice: PlaywrightPractice")   
    # expect(page).to_have_title(re.compile(".*Playwright.*")) #assertion for page title with regex




def test_verify_orangeLogin(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login") #passed URL

    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds

    dish=page.get_by_role(role="heading", name="Dashboard")
    print("Dashboard heading is: ", dish.inner_text()) #print dashboard heading text
    expect(dish).to_be_visible() #assertion for dashboard heading visibility
    expect(dish).to_have_text("Dashboard") #assertion for dashboard heading text

    #expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index") #assertion for page URL after login
"""
def test_verify_orangeLogout(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login") #passed URL

    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds
    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index") #assertion for page URL after login

    page.get_by_role("button", name="Profile").click()
    page.wait_for_timeout(2000) #2000 milliseconds  = 2 seconds
    page.get_by_role("link", name="Logout").click()
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds
    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login") #assertion for page URL after logout
    """