import allure
from playwright.sync_api import Page

from pages.navigation.navigation_page import NavigationPage


class NavigationSteps:

    def __init__(self, page: Page):

        self.page = page
        self.np = NavigationPage(page)





