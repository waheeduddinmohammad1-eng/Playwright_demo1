from playwright.sync_api import Page

# class CartPage:
#     def __init__(self, page: Page):
#         self.page = page
#         # CSS selector to select all product name cells in the cart table
#         self.product_names_locator = "#tbodyid tr td:nth-child(2)"

#     def check_product_in_cart(self, product_name):
#         products = self.page.locator(self.product_names_locator)
#         count = products.count()

#         for i in range(count):
#             name = products.nth(i).text_content().strip()
#             print(name)
#             if name == product_name:
#                 return products.nth(i) # returning product

#         return None




from playwright.sync_api import Page, expect


class CartPage:

    def __init__(self, page: Page):
        self.page = page
        self.product_rows = page.locator("#tbodyid tr")

    def check_product_in_cart(self, product_name: str):

        # Find matching product rows
        product_row = self.product_rows.filter(
            has=self.page.get_by_text(
                product_name,
                exact=True
            )
        )

        return product_row
