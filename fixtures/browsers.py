import pytest
from playwright.sync_api import Playwright, Page, expect

from pages.authentication.registration_page import RegistrationPage


@pytest.fixture()
def chromium_page(playwright: Playwright) -> Page:
    chromium = playwright.chromium.launch(headless=False)
    context = chromium.new_context()
    return context.new_page()


@pytest.fixture(scope="session")
def initialize_browser_state(playwright: Playwright) -> None:
    chromium = playwright.chromium.launch(headless=False)
    context = chromium.new_context()
    page = context.new_page()

    registration_page = RegistrationPage(page=page)
    registration_page.visit(
        "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration"
    )
    registration_page.registration_view.fill(
        "user.name@gmail.com", "username", "password"
    )
    registration_button = page.get_by_test_id("registration-page-registration-button")
    registration_button.click()
    path = "browser-state.json"
    context.storage_state(path=path)
    chromium.close()


@pytest.fixture()
def chromium_page_with_state(initialize_browser_state, playwright: Playwright) -> Page:
    chromium = playwright.chromium.launch(headless=False)
    context = chromium.new_context(storage_state="browser-state.json")
    yield context.new_page()
    chromium.close()
