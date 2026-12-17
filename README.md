# HCLTech SDET Bronze Badge Capstone

A Selenium WebDriver and Pytest automation project for the Guru99 Bank demo
application. The framework uses Page Object Model classes, explicit waits,
OpenPyXL for Excel-based login data, and `python-dotenv` for runtime settings.

## Project structure

```text
GURU99-SDET-Capstone/
├── config/
│   └── settings.py              # Validated values loaded from .env
├── pages/
│   ├── base_page.py             # Shared explicit-wait helpers
│   ├── login_page.py            # Login page locators and actions
│   └── manager_page.py          # Manager page locators and checks
├── tests/
│   ├── test_login.py            # TC-1, TC-2, TC-3
│   └── test_manager.py          # TC-4, TC-5
├── utilities/
│   └── excel_reader.py          # Reusable OpenPyXL credential reader
├── test_data/
│   ├── credentials_template.xlsx # Empty workbook template (create locally)
│   └── credentials.xlsx         # Your local credentials; ignored by Git
├── conftest.py                  # Browser, page, and login fixtures
├── pytest.ini
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup

1. Use Python 3.10 or later and install Google Chrome or Microsoft Edge.
   Selenium Manager will attempt to obtain a compatible driver when the
   configured browser starts; network access may be required.
2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install project dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env`. Set `BROWSER` to `chrome` or `edge`; the
   application URL and both expected page titles are read from this file.
5. Generate your own demo credentials using the Guru99 demo site's access
   instructions. Do not commit credentials. Copy
   `test_data/credentials_template.xlsx` to `test_data/credentials.xlsx` and
   enter the generated values in the first worksheet under the `User ID` and
   `Password` headers. The workbook is excluded by `.gitignore`.

The credential workbook is deliberately not populated with fabricated or
hard-coded credentials. If the workbook exists but has no data row, tests
requiring authentication (TC-3 through TC-5) are reported as skipped with an
instruction to populate it. Invalid or incomplete rows are reported as errors.

## Run tests

Run all cases:

```powershell
python -m pytest
```

Run only the login-page checks, which do not need credentials:

```powershell
python -m pytest tests/test_login.py -k "tc1 or tc2"
```

Run in headless mode by setting `HEADLESS=true` in `.env`. Set
`EXPLICIT_WAIT_SECONDS` to a positive integer to adjust explicit-wait timeouts.

## Test cases

| ID | Validation |
| --- | --- |
| TC-1 | Login page title equals `LOGIN_PAGE_TITLE`. |
| TC-2 | LOGIN and RESET buttons, UserID and Password fields are visible. |
| TC-3 | Excel credentials log in and reach the configured manager page. |
| TC-4 | Manager page title equals `MANAGER_PAGE_TITLE`. |
| TC-5 | Manager and New Customer navigation links are visible. |

TC-3, TC-4, and TC-5 each perform their own login using a reusable fixture, so
they can run independently under Pytest.
