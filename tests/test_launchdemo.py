from playwright.sync_api import Page, expect
import time

def test_verify_demoapp(page:Page):
    page.goto("https://demowebshop.tricentis.com/") #passed URL
    page.wait_for_timeout(5000) #5000 milliseconds  = 5 seconds

    logo=page.locator(".header-logo") #assertion for logo visibility
    expect(logo).to_be_visible() #assertion for logo visibility

    msg=page.get_by_alt_text("Tricentis Demo Web Shop")
    print("Message is: ", msg.inner_text()) #print message text
    expect(msg).to_be_visible() #assertion for message visibility

# 3.  # Navigate to Computers > Desktops
    page.get_by_role("link", name="Computers").first.click()
    page.get_by_role("link", name="Desktops").first.click()

    # # Capture all desktop product cards
    products = page.locator(".product-grid .item-box")

    # Get all product names
    all_product_names = products.locator(".product-title a").all_text_contents()

    # Filter products containing the keyword "computer"
    computer_products = [
        name.strip()
        for name in all_product_names
        if "computer" in name.lower()
    ]

    # Verify the count
    computer_count = len(computer_products)
    print("Total products containing 'Computer':", computer_count)

    assert computer_count == 4, (
        f"Expected 4 computer products, but found {computer_count}"
    )

    # 4. Print first product name
    print("First product:", computer_products[0])

    # 5. Print last product name
    print("Last product:", computer_products[-1])

    # 6. Print nth product name (example: 2nd product)
    n = 2
    print(f"{n}nd product:", computer_products[n - 1])

    # 7. Print titles of all matching products
    print("All computer product titles:")
    for name in computer_products:
        print(name)
