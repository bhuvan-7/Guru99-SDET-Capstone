"""Shared Selenium behavior for page objects."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Common explicit-wait helpers used by application page objects."""

    def __init__(self, driver: WebDriver, timeout: int) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @property
    def title(self) -> str:
        return self.driver.title

    def wait_for_title(self, expected_title: str) -> bool:
        """Wait until the browser title exactly matches the expected title."""
        try:
            self.wait.until(EC.title_is(expected_title))
            return True
        except TimeoutException:
            return False

    def is_displayed(self, locator: tuple[str, str]) -> bool:
        """Return whether the element becomes visible before the timeout."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
