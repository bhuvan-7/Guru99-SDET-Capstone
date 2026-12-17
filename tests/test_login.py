"""Login page title, controls, and successful-login test cases."""

from config.settings import SETTINGS
from pages.login_page import LoginPage


def test_tc1_login_page_title(login_page: LoginPage) -> None:
    """TC-1: the login page title matches the configured expected title."""
    assert login_page.wait_for_title(SETTINGS.login_page_title)
    assert login_page.title == SETTINGS.login_page_title


def test_tc2_login_page_elements(login_page: LoginPage) -> None:
    """TC-2: LOGIN, RESET, UserID, and Password controls are visible."""
    controls = login_page.has_login_controls()

    assert all(controls.values()), (
        "Expected all login controls to be visible; "
        f"missing or hidden controls: {[name for name, visible in controls.items() if not visible]}"
    )


def test_tc3_successful_login(authenticated_manager_page) -> None:
    """TC-3: valid Excel credentials navigate to the manager page."""
    assert authenticated_manager_page.title == SETTINGS.manager_page_title
