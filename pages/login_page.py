from conftest import warticket
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.button_login = page.get_by_test_id("btnHeaderLogin") 
        self.email_input = page.get_by_test_id("inputLoginEmail")
        self.password_input = page.get_by_test_id("inputLoginPassword")
        self.submit_button = page.get_by_test_id("btnLoginSubmit")
        self.error_message = page.get_by_test_id("txtLoginError")
        self.login_button = page.get_by_test_id("btnHeaderLogin")
        self.profile_button = page.get_by_test_id("btnHeaderProfile")
        

    def open_login_page(self):
        self.button_login.click()
        expect(self.page.get_by_role("heading", name="Masuk ke WarTicket")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Masuk", exact=True)).to_be_visible()

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_button.click()

    def is_error_visible(self) -> bool:
        return self.error_message.is_visible()

    def is_profile_visible(self) -> bool:
        return self.profile_button.is_visible()
