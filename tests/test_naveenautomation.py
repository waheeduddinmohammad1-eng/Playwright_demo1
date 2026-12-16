from playwright.sync_api import Page,expect
import pytest
@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "args": ["--start-maximized"]
    }

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "no_viewport": True
    }

def test_demo_practice(page: Page):
    page.goto("https://www.bstackdemo.com/")  
    page.locator(".sort>select").select_option(label="Lowest to highest")
    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes

def test_demo_Login(page: Page):
    page.goto("https://naveenautomationlabs.com/opencart/index.php?route=account/success")
    page.locator("//a[@class='list-group-item'][normalize-space()='Login']").click()
    
    page.locator("//input[@id='input-email']").fill("waheeduddinmohammad1@gmail.com")
    page.locator("//input[@id='input-password']").fill("testpassword123")
    page.locator("//input[@value='Login']").click()
    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes

    page.locator("//a[normalize-space()='View your order history']").click()
    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes
    page.locator("//a[normalize-space()='Continue']").click()
    



def test_demo_registration(page: Page):
    page.goto("https://naveenautomationlabs.com/opencart/index.php?route=account/register")
    page.locator("//a[@class='list-group-item'][normalize-space()='Register']").click()
    page.locator("//input[@id='input-firstname']").fill("John")
    page.locator("//input[@id='input-lastname']").fill("Doe")
    page.locator("//input[@id='input-email']").fill("waheeduddinmohammad2@gmail.com")
    page.locator("//input[@id='input-telephone']").fill("1234567890")
    page.locator("//input[@id='input-password']").fill("testpassword124")
    page.locator("//input[@id='input-confirm']").fill("testpassword124")
    no_radio=page.locator("//input[@value='0']")
    expect(no_radio).to_be_visible()
    expect(no_radio).to_be_enabled()
    no_radio.check()
    page.locator("//input[@name='agree']").check()
    page.locator("//input[@value='Continue']").click()
    page.wait_for_timeout(5000)  # Wait for 5 seconds to observe the changes




    