from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
            executable_path=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            headless=False
        )
    
        

    page = browser.new_page()
    page.goto("https://www.google.com")

    print("Page title:", page.title())

    browser.close()