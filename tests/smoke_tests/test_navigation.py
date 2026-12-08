from playwright.sync_api import Page

from steps.page_oriented_steps.navigation_steps import NavigationSteps

def test_navigation(open_main_page: Page):

    navigation_steps = NavigationSteps(open_main_page)

    try:

        navigation_steps.navigate_to_examples_page()

        navigation_steps.navigate_to_apps_page()

        navigation_steps.navigate_to_apis_page()

        navigation_steps.navigate_to_assertions_page()

        navigation_steps.navigate_to_reports_page()

        navigation_steps.navigate_to_tools_page()

        navigation_steps.navigate_to_tips_page()

        navigation_steps.navigate_to_test_cases_page()

        navigation_steps.navigate_to_api_testing_page()

        navigation_steps.navigate_to_main_page()

        navigation_steps.navigate_to_about_page()

        navigation_steps.navigate_to_istqb_exams_page()

    finally:

        pass