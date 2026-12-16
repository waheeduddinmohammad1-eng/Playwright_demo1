from playwright.sync_api import Page,expect

def test_orangetest(page: Page):
    # page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # page.get_by_placeholder("Username").fill("Admin")
    # page.get_by_placeholder("Password").fill("admin123")
    # page.locator("button.oxd-button").click()
    # page.wait_for_timeout(5000)

    # page.get_by_text("PIM").click
    # page.wait_for_timeout(5000)



    page.goto("https://www.google.com/")
    page.get_by_text("Store").click()
    page.wait_for_timeout(25000)
    def handle_dialog(dialog):
        dialog.accept()

    page.on("dialog",handle_dialog)

    page.wait_for_timeout(5000)

