"""Page object for the Guru99 Bank login screen."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")
    USER_ID_FIELD = (By.NAME, "uid")
    PASSWORD_FIELD = (By.NAME, "password")

    def __init__(self, driver: WebDriver, timeout: int, base_url: str) -> None:
        super().__init__(driver, timeout)
        self.base_url = base_url

    def open(self) -> None:
        self.driver.get(self.base_url)
        self.wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")

    def has_login_controls(self) -> dict[str, bool]:
        """Check visibility of the login buttons and credential fields."""
        return {
            "LOGIN": self.is_displayed(self.LOGIN_BUTTON),
            "RESET": self.is_displayed(self.RESET_BUTTON),
            "UserID": self.is_displayed(self.USER_ID_FIELD),
            "Password": self.is_displayed(self.PASSWORD_FIELD),
        }

    def login(self, user_id: str, password: str) -> None:
        """Enter credentials and submit the login form."""
        self.wait.until(EC.visibility_of_element_located(self.USER_ID_FIELD)).send_keys(
            user_id
        )
        self.wait.until(EC.visibility_of_element_located(self.PASSWORD_FIELD)).send_keys(
            password
        )
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
