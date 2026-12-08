from pathlib import Path
from playwright.sync_api import Page
from pages.base_page import BasePage

_SELECTORS_PATH = Path(__file__).parent.parent.parent / 'selectors' / 'secure' / 'secure_page.yml'
_PATHS_PATH = Path(__file__).parent.parent.parent / 'paths' / 'secure' / 'secure_page.yml'

class SecurePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        s = SecurePage.init_selectors(self)
        p = SecurePage.init_path(self)

        self.secure_path = p['secure_page_url']

        self.profile_button = page.locator(s['profile_button'])
        self.logout_button = page.locator(s['logout_button'])
        self.error_message = page.locator(s['error_message'])


    def init_selectors(self):
        s = self._load_selectors(_SELECTORS_PATH)
        return s

    def init_path(self):
        p = self._load_paths(_PATHS_PATH)
        return p