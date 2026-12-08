from playwright.sync_api import Page
from pages.base_page import BasePage


class UISteps(BasePage):

    @staticmethod
    def select_modul_within_provider(page: Page, selector: str, value: str):
        xpath = selector.format(name=f"{value}")
        page.locator(xpath).click()

    @staticmethod
    def navigator_button_page_number(page: Page, selector: str, value: int):
        xpath = selector.format(page_number=value)
        return page.locator(xpath)

    @staticmethod
    def page_title_assert(page: Page, selector: str, value: str):

        xpath = selector.format(name=value)

        xpath = page.locator(xpath)

        if xpath.is_visible():
            return True

        else:
            return False

    @staticmethod
    def fill_field(page: Page, selector: str, value: str, number = None, blur: bool = False):

        if number is not None:
            selector = selector.format(name=number)

        page.locator(selector).click()
        page.locator(selector).fill(value)

        if blur:
            page.locator(selector).blur()

    @staticmethod
    def select_dropdown_value(page: Page, selector: str, value: str):

        selector = selector.format(name=f" {value} ")
        page.locator(selector).click()

    @staticmethod
    def select_radio_button(page: Page, selector: str, value: str):

        if value == "True":
            value = "Igen"

        elif value == "False":
            value = "Nem"

        xpath = selector.format(name=f"{value}")
        page.locator(xpath).click()

    @staticmethod
    def select_provider(page: Page, selector: str, value: str):
        xpath = selector.format(name=value)
        page.locator(xpath).click()