import allure
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from pages.navigation.navigation_page import NavigationPage


class NavigationSteps:

    def __init__(self, page: Page):

        self.page = page
        self.np = NavigationPage(page)


    @allure.step("Navigate to main page")
    def navigate_to_main_page(self):

        try:
            self.np.main_page_button.click(timeout=3000)
        except PlaywrightTimeoutError:
            allure.attach("Main page button not clickable, used direct navigation",
                          name="Fallback used",
                          attachment_type=allure.attachment_type.TEXT,
                          )
            self.page.goto(self.np.main_path)

    @allure.step("Navigate to examples page")
    def navigate_to_examples_page(self):

        self.np.demos_list.click()
        self.np.examples_page_button.click()

    @allure.step("Navigate to apps page")
    def navigate_to_apps_page(self):
        self.np.demos_list.click()
        self.np.apps_page_button.click()

    @allure.step("Navigate to apis page")
    def navigate_to_apis_page(self):
        self.np.demos_list.click()
        self.np.apis_page_button.click()

    @allure.step("Navigate to assertions page")
    def navigate_to_assertions_page(self):
        self.np.demos_list.click()
        self.np.assertions_page_button.click()

    @allure.step("Navigate to reports page")
    def navigate_to_reports_page(self):
        self.np.demos_list.click()
        self.np.reports_page_button.click()

    @allure.step("Navigate to tools  page")
    def navigate_to_tools_page(self):
        self.np.tools_page_button.click()

    @allure.step("Navigate to tips page")
    def navigate_to_tips_page(self):
        self.np.tips_page_button.click()

    @allure.step("Navigate to test cases page")
    def navigate_to_test_cases_page(self):
        self.np.test_cases_page_button.click()

    @allure.step("Navigate to api testing page")
    def navigate_to_api_testing_page(self):
        self.np.api_testing_page_button.click()

    @allure.step("Navigate to about page")
    def navigate_to_about_page(self):
        self.np.about_page_button.click()

    @allure.step("Navigate to free ISTQB mock exams page")
    def navigate_to_istqb_exams_page(self):
        self.np.istqb_exams_button.click()



