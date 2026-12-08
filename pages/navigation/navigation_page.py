from pathlib import Path
from playwright.sync_api import Page
from pages.base_page import BasePage

_SELECTORS_PATH = Path(__file__).parent.parent.parent / 'selectors' / 'navigation' / 'navigation_page.yml'
_PATHS_PATH = Path(__file__).parent.parent.parent / 'paths' / 'navigation' / 'navigation_page.yml'

class NavigationPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        s = NavigationPage.init_selectors(self)
        p = NavigationPage.init_path(self)

        self.main_path = p['main_page_url']

        self.main_page_button = page.locator(s['main_page_button'])

        self.demos_list = page.locator(s['demos_list'])

        self.examples_page_button = page.locator(s['examples_page_button'])
        self.apps_page_button = page.locator(s['apps_page_button'])
        self.apis_page_button = page.locator(s['apis_page_button'])
        self.assertions_page_button = page.locator(s['assertions_page_button'])
        self.reports_page_button = page.locator(s['reports_page_button'])

        self.tools_page_button = page.locator(s['tools_page_button'])
        self.tips_page_button = page.locator(s['tips_page_button'])
        self.test_cases_page_button = page.locator(s['test_cases_page_button'])
        self.api_testing_page_button = page.locator(s['api_testing_page_button'])
        self.about_page_button = page.locator(s['about_page_button'])

        self.istqb_exams_button = page.locator(s['istqb_exams_button'])

    def init_selectors(self):
        s = self._load_selectors(_SELECTORS_PATH)
        return s

    def init_path(self):
        p = self._load_paths(_PATHS_PATH)
        return p

    def navigate(self, ):
        self.page.goto(str(self.init_path()))