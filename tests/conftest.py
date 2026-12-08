import pytest

from playwright.sync_api import Page, BrowserContext
from pages.navigation.navigation_page import NavigationPage

BLOCKED_DOMAINS = [
    "googlesyndication.com",
    "doubleclick.net",
    "googleadservices.com",
    "adservice.google.com",
    "google-analytics.com",
]

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {**browser_type_launch_args, "headless": False}

@pytest.fixture(autouse=True)
def block_ads(context: BrowserContext):
    def handle(route):
        if any(domain in route.request.url for domain in BLOCKED_DOMAINS):
            route.abort()
        else:
            route.continue_()

    context.route("**/*", handle)
    yield

@pytest.fixture()
def open_main_page(page : Page):

    navigation_page = NavigationPage(page)
    main_page_url = navigation_page.main_path
    page.goto(main_page_url)

    return page




