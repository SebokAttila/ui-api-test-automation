import pytest

from playwright.sync_api import Page


from pages.navigation.navigation_page import NavigationPage


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {**browser_type_launch_args, "headless": False}


@pytest.fixture()
def open_main_page(page : Page):

    navigation_page = NavigationPage(page)
    main_page_url = navigation_page.main_path
    page.goto(main_page_url)

    return page




