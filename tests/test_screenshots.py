from playwright.sync_api import Page, expect
import time
import datetime


def test_screenshot(page:Page):
    page.goto("https://demowebshop.tricentis.com/")

    #timestamp=str(int(time.time()))
    timestamp=datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    #Page screenshort(partially/visible)
    #page.screenshot(path=f"screenshots/homepage_{timestamp}.png")

    #Full page screenshot
    #page.screenshot(path=f"screenshots/homepage_{timestamp}.png",full_page=True)

    #Element/specific section of the page screenshot
    logo=page.locator("img[alt='Tricentis Demo Web Shop']")
    logo.screenshot(path=f"screenshots/logo_{timestamp}.png")

    #specific section of the page screenshot
    featuredproducts=page.locator(".product-grid.home-page-product-grid")
    featuredproducts.screenshot(path=f"screenshots/featuredproducts_{timestamp}.png")



