class LoginPage:

    def __init__(self, page):
        self.page = page

        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.environment = page.locator("#environment")
        self.remember_me = page.locator("#rememberMe")
        self.login_button = page.locator("#loginButton")
        self.message = page.locator("#message")

    def login(self, username, password, environment):

        self.username.fill(username)

        self.password.fill(password)

        self.environment.select_option(environment)

        self.remember_me.check()

        self.login_button.click()

    def get_message(self):

        return self.message.text_content()