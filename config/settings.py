"""Load runtime settings from the project-level .env file."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")


def _required_setting(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(
            f"Missing required setting {name}. Add it to the project .env file."
        )
    return value


@dataclass(frozen=True)
class Settings:
    base_url: str
    browser: str
    login_page_title: str
    manager_page_title: str
    headless: bool
    explicit_wait_seconds: int
    credentials_file: Path


def load_settings() -> Settings:
    """Read and validate the application and test settings."""
    browser = os.getenv("BROWSER", "chrome").strip().lower()
    if browser not in {"chrome", "edge"}:
        raise ValueError("BROWSER must be either 'chrome' or 'edge'.")

    try:
        wait_seconds = int(os.getenv("EXPLICIT_WAIT_SECONDS", "10"))
    except ValueError as exc:
        raise ValueError("EXPLICIT_WAIT_SECONDS must be an integer.") from exc
    if wait_seconds <= 0:
        raise ValueError("EXPLICIT_WAIT_SECONDS must be greater than zero.")

    headless_value = os.getenv("HEADLESS", "false").strip().lower()
    if headless_value not in {"true", "false"}:
        raise ValueError("HEADLESS must be either 'true' or 'false'.")

    credentials_file = Path(
        os.getenv("CREDENTIALS_FILE", "test_data/credentials.xlsx").strip()
    )
    if not credentials_file.is_absolute():
        credentials_file = PROJECT_ROOT / credentials_file

    return Settings(
        base_url=_required_setting("BASE_URL"),
        browser=browser,
        login_page_title=_required_setting("LOGIN_PAGE_TITLE"),
        manager_page_title=_required_setting("MANAGER_PAGE_TITLE"),
        headless=headless_value == "true",
        explicit_wait_seconds=wait_seconds,
        credentials_file=credentials_file,
    )


SETTINGS = load_settings()
