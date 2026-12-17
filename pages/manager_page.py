"""Page object for the Guru99 Bank manager home screen."""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class ManagerPage(BasePage):
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver: WebDriver, timeout: int) -> None:
        super().__init__(driver, timeout)

    def has_required_navigation(self) -> dict[str, bool]:
        """Check the manager navigation items required by the capstone."""
        return {
            "Manager": self.is_displayed(self.MANAGER_LINK),
            "New Customer": self.is_displayed(self.NEW_CUSTOMER_LINK),
        }
