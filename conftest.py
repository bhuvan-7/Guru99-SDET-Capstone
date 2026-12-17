"""Shared browser and page-object fixtures for the test suite."""

import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import SETTINGS
from pages.login_page import LoginPage
from pages.manager_page import ManagerPage
from utilities.excel_reader import ExcelReader


@pytest.fixture
def driver() -> WebDriver:
    """Start the configured browser and always close it after the test."""
    options = (
        webdriver.ChromeOptions()
        if SETTINGS.browser == "chrome"
        else webdriver.EdgeOptions()
    )
    if SETTINGS.headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")

    browser_driver = (
        webdriver.Chrome(options=options)
        if SETTINGS.browser == "chrome"
        else webdriver.Edge(options=options)
    )
    browser_driver.implicitly_wait(0)
    yield browser_driver
    browser_driver.quit()


@pytest.fixture
def login_page(driver: WebDriver) -> LoginPage:
    """Open and return the login page object."""
    page = LoginPage(driver, SETTINGS.explicit_wait_seconds, SETTINGS.base_url)
    page.open()
    return page


@pytest.fixture
def authenticated_manager_page(
    driver: WebDriver,
) -> ManagerPage:
    """Log in with the first Excel data row and return the manager page."""
    credentials = ExcelReader.read_credentials(SETTINGS.credentials_file)
    if credentials is None:
        pytest.skip(
            "No credentials are present. Add generated demo-site credentials to "
            f"{SETTINGS.credentials_file} (columns: User ID, Password)."
        )

    login_page = LoginPage(driver, SETTINGS.explicit_wait_seconds, SETTINGS.base_url)
    login_page.open()
    login_page.login(*credentials)

    manager_page = ManagerPage(driver, SETTINGS.explicit_wait_seconds)
    if not manager_page.wait_for_title(SETTINGS.manager_page_title):
        pytest.fail(
            "Login did not reach the manager page. Verify the Excel credentials "
            "and the configured manager page title."
        )
    return manager_page
