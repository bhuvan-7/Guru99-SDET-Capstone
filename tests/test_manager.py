"""Manager home page title and navigation test cases."""

from config.settings import SETTINGS
from pages.manager_page import ManagerPage


def test_tc4_manager_page_title(
    authenticated_manager_page: ManagerPage,
) -> None:
    """TC-4: successful login displays the configured manager page title."""
    assert authenticated_manager_page.title == SETTINGS.manager_page_title


def test_tc5_manager_page_elements(
    authenticated_manager_page: ManagerPage,
) -> None:
    """TC-5: the Manager and New Customer links are visible after login."""
    navigation = authenticated_manager_page.has_required_navigation()

    assert all(navigation.values()), (
        "Expected manager navigation links to be visible; "
        f"missing or hidden links: {[name for name, visible in navigation.items() if not visible]}"
    )
