import allure
from playwright.sync_api import Page, expect
from utils.test_user_loader import get_user

from pages.register.register_page import RegisterPage
from pages.login.login_page import LoginPage


class RegisterSteps:

    def __init__(self, page: Page):

        self.page = page
        self.rp = RegisterPage(page)
        self.login_page = LoginPage(page)

    def fill_form(self, user):
        self.page.goto(self.rp.register_path)
        self.rp.username_field.fill(user.username)
        self.rp.password_field.fill(user.password)
        self.rp.confirm_password_field.fill(user.password_again)
        self.rp.submit_button.click()

    @allure.step("Register valid user")
    def register_valid_user(self):
        self.fill_form(get_user(0))
        try:
            expect(self.page).to_have_url(self.login_page.login_path)
        except AssertionError:
            expect(self.rp.error_message).to_have_text("Username is already taken.")

    @allure.step("Register user with no username")
    def register_empty_username(self):
        self.fill_form(get_user(1))
        expect(self.rp.error_message).to_have_text("All fields are required.")

    @allure.step("Register user with no password")
    def register_empty_password(self):
        self.fill_form(get_user(2))
        expect(self.rp.error_message).to_have_text("All fields are required.")

    @allure.step("Register user with not matching passwords")
    def register_not_matching_passwords(self):
        self.fill_form(get_user(3))
        expect(self.rp.error_message).to_have_text("Passwords do not match.")