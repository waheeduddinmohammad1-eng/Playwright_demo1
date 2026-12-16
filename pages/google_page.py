class GooglePage:

    def __init__(self, page):
        self.page = page
        self.search_box = page.locator("textarea[name='q']")

    def search(self, text):
        self.search_box.fill(text)
        self.page.keyboard.press("Enter")