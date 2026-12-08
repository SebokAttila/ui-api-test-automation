from playwright.sync_api import Page

from steps.page_oriented_steps.login_steps import LoginSteps

def test_register_valid_user(open_main_page: Page):
    LoginSteps(open_main_page).login_valid_user()

def test_register_empty_username(open_main_page: Page):
    LoginSteps(open_main_page).login_wrong_user()

def test_register_empty_password(open_main_page: Page):
    LoginSteps(open_main_page).login_wrong_password()
