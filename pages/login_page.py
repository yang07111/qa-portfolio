class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error = page.locator('[data-test="error"]')

    def open(self):
        self.page.goto(
            "https://www.saucedemo.com/",
            wait_until="domcontentloaded",
            timeout=60000,
        )

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()