from playwright.sync_api import Page, expect
import time
import re

#1) page.get_by_alt_text()
#2) page.get_by_text()
#3) page.get_by_role()
#4) page.get_by_label()
#5) page.get_by_placeholder()
#6) page.get_by_title()
#7) page.get_by_test_id()

def test_verify_pwlocators(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html") #passed URL

    #time.sleep(5) #seconds  
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds
    
    #1) page.get_by_alt_text()
    logo=page.get_by_alt_text("logo image")
    expect(logo).to_be_visible() #assertion for logo visibility
    
    
    #2) page.get_by_text()
    expect(page.get_by_text("Click the button above to submit your information.")).to_be_visible() #Full text
    expect(page.get_by_text("Click the button above ")).to_be_visible() #partial text
    expect(page.get_by_text(re.compile(".*Click.*")).first).to_be_visible()

    #3) page.get_by_role()
    expect(page.get_by_role(role="heading", name="Navigation")).to_be_visible() #button

    #4) page.get_by_label()
    page.get_by_label("Email Address:").fill("abc@test.com")
    page.get_by_label("Password:").fill("@12345abcd")
    page.get_by_label("Your Age:").fill("25")
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds
    
    #5) page.get_by_placeholder()

    page.get_by_placeholder("Enter your full name").fill("Test User")
    page.get_by_placeholder("Phone number (xxx-xxx-xxxx)").fill("123-456-7890")
    page.get_by_placeholder("Type your message here...").fill("123 Test Street, Test City, Test State, 12345")
    page.get_by_placeholder("Search products...").fill("Test Product")
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds

    #6) page.get_by_title()
    expect(page.get_by_title("Home page link")).to_have_text("Home") #assertion for Home page link text
    expect(page.get_by_title("HyperText Markup Language")).to_have_text("HTML") #assertion for Home page link text

    #7) page.get_by_test_id()
    expect(page.get_by_test_id("profile-name")).to_have_text("John Doe") #assertion for profile name
    expect(page.get_by_test_id("profile-email")).to_have_text("john.doe@example.com") #assertion for profile email
