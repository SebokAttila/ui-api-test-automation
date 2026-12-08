import allure
from playwright.sync_api import Page, expect
from utils.test_user_loader import get_user, User

from pages.login.login_page import LoginPage
from pages.secure.secure_page import SecurePage

class LoginSteps:

    def __init__(self, page: Page):

        self.page = page
        self.lp = LoginPage(page)
        self.sp = SecurePage(page)


    def fill_form(self, user):

        self.page.goto(self.lp.login_path)
        self.lp.username_field.fill(user.username)
        self.lp.password_field.fill(user.password)
        self.lp.submit_button.click()

    @allure.step("Login with valid user")
    def login_valid_user(self):

        self.fill_form(get_user(0))
        expect(self.page).to_have_url(self.sp.secure_path)


    @allure.step("Login with wrong user")
    def login_wrong_user(self):

        self.fill_form(get_user(1))
        expect(self.lp.error_message).to_have_text("Your username is invalid!")


    @allure.step("Login with wrong password")
    def login_wrong_password(self):

        self.fill_form(get_user(4))
        expect(self.lp.error_message).to_have_text("Your password is invalid!")




