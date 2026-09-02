from playwright.sync_api import Page

from steps.page_oriented_steps.navigation_steps import NavigationSteps

def test_navigation(open_main_page: Page):

    navigation_steps = NavigationSteps(open_main_page)

    try:

        print()

    finally:

        pass


