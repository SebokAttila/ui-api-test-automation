from pathlib import Path
from playwright.sync_api import Page
from pages.base_page import BasePage

_SELECTORS_PATH = Path(__file__).parent.parent.parent / 'selectors' / 'register' / 'register_page.yml'
_PATHS_PATH = Path(__file__).parent.parent.parent / 'paths' / 'register' / 'register_page.yml'

class RegisterPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        s = RegisterPage.init_selectors(self)
        p = RegisterPage.init_path(self)

        self.register_path = p['register_page_url']

        self.username_field = page.locator(s['username_field'])
        self.password_field = page.locator(s['password_field'])
        self.confirm_password_field = page.locator(s['confirm_password_field'])
        self.submit_button = page.locator(s['submit_button'])

        self.error_message = page.locator(s['error_message'])

    def init_selectors(self):
        s = self._load_selectors(_SELECTORS_PATH)
        return s

    def init_path(self):
        p = self._load_paths(_PATHS_PATH)
        return p












