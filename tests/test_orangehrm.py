from playwright.sync_api import Page, expect

def test_orange_menu(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Login
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()

    page.wait_for_timeout(3000)  # Wait for 3 seconds to ensure the dashboard is fully loaded

    # # Wait for dashboard menu
    # page.locator(".oxd-main-menu")

    # page.wait_for_timeout(3000)  # Wait for 2 seconds to ensure the menu is fully loaded

    # # # Locate menu items
    # menu_items = page.locator(".oxd-main-menu li")

    # # Print count
    # print("\nTotal menu items:", menu_items.count())

    # # Print each menu item
    # for i in range(menu_items.count()):
    #     print(menu_items.nth(i).inner_text())


    # # Wait for dashboard
    # page.locator(".orangehrm-quick-launch")

    # page.wait_for_timeout(3000)  # Wait for 2 seconds to ensure the quick launch is fully loaded

    # # Locate Quick Launch options
    # quick_launch = page.locator(".orangehrm-quick-launch")

    # # Print all text
    # print("\nQuick Launch Options:", quick_launch.locator("button").count())
    # print(quick_launch.inner_text())

    # # Count options
    # print("\nTotal options:", quick_launch.locator("button").count())   

    page.get_by_text("PIM").click()
    page.wait_for_timeout(2000)  # Wait for 3 seconds to ensure the PIM page is fully loaded

    page.locator("//div[6]//div[1]//div[2]//div[1]//div[1]//div[1]").click()

    page.wait_for_timeout(3000)  # Wait for 3 seconds to ensure the dropdown is fully loaded



