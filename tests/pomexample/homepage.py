from playwright.sync_api import Page,expect

# class HomePage:
#     def __init__(self, page: Page):
#         self.page = page
#         # CSS selector targeting all product links under the product cards
#         self.products_list_locator = "div#tbodyid div.card h4.card-title a"
#         # 'Add to cart' button (exact match using text)
#         self.add_to_cart_button = page.locator('a:has-text("Add to cart")')
#         # Cart link in the top menu
#         self.cart_link = page.locator("#cartur")

#     def add_product_to_cart(self, product_name: str):
#         products = self.page.locator(self.products_list_locator)
#         count = products.count()

#         for i in range(count):
#             name = products.nth(i).text_content().strip()
#             if name == product_name:
#                 products.nth(i).click()
#                 break

#         self.page.on("dialog", lambda dialog: dialog.accept()) # handle dialog
#         self.add_to_cart_button.click()

#     def goto_cart(self):
#         self.cart_link.click()




from playwright.sync_api import Page, expect


class HomePage:

    def __init__(self, page: Page):
        self.page = page
        self.products_list_locator = "div#tbodyid div.card h4.card-title a"
        self.cart_link = page.locator("#cartur")

    def add_product_to_cart(self, product_name: str):

        # Find product on home page
        product = self.page.locator(
            self.products_list_locator,
            has_text=product_name
        )

        expect(product).to_be_visible(timeout=15000)

        # Click product
        product.click()

        # Verify product details page
        expect(self.page.locator("h2.name")).to_have_text(
            product_name,
            timeout=15000
        )

        # Register dialog handler before clicking Add to cart
        self.page.once(
            "dialog",
            lambda dialog: dialog.accept()
        )

        # Click Add to cart
        self.page.get_by_role(
            "link",
            name="Add to cart"
        ).click()

    def goto_cart(self):

        # Navigate to cart
        self.cart_link.click()

        # Verify cart navigation
        expect(self.page).to_have_url(
            "https://www.demoblaze.com/cart.html",
            timeout=15000
        )

