from playwright.sync_api import Page, expect,playwright

def test_videorecording(playwright:playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(
        record_video_dir="videos/",
        record_video_size={"width":1024,"height":768}
        )

    page= context.new_page()
    page.goto("https://www.demoblaze.com/index.html")
    page.locator('#login2').click()
    page.locator('#loginusername').fill("pavanol")
    page.locator('#loginpassword').fill("test@123")
    page.locator("button:has-text('Log in')").click()
    page.wait_for_timeout(5000)

    expect(page.locator('#logout2')).to_be_visible()
    expect(page.locator('#nameofuser')).to_have_text("Welcome pavanol")

    context.close()
    browser.close()

    