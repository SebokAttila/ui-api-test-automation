from playwright.sync_api import Page

from steps.page_oriented_steps.register_steps_py import RegisterSteps

def test_register_valid_user(open_main_page: Page):
    RegisterSteps(open_main_page).register_valid_user()

def test_register_empty_username(open_main_page: Page):
    RegisterSteps(open_main_page).register_empty_username()

def test_register_empty_password(open_main_page: Page):
    RegisterSteps(open_main_page).register_empty_password()

def test_register_not_matching_passwords(open_main_page: Page):
    RegisterSteps(open_main_page).register_not_matching_passwords()


