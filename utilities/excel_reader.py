"""Read login credentials from the project Excel data file."""

from pathlib import Path

from openpyxl import load_workbook


class ExcelReader:
    """Small, static reader for the credential workbook."""

    @staticmethod
    def read_credentials(file_path: Path) -> tuple[str, str] | None:
        """Return the first populated User ID/Password row, or None if blank.

        The first worksheet must contain headers named ``User ID`` and
        ``Password``. A blank template is valid and returns None.
        """
        if not file_path.is_file():
            raise FileNotFoundError(
                f"Credential workbook not found: {file_path}. "
                "Copy test_data/credentials_template.xlsx to the configured path."
            )

        workbook = load_workbook(file_path, read_only=True, data_only=True)
        try:
            worksheet = workbook.active
            headers = {
                str(cell.value).strip().casefold(): cell.column
                for cell in worksheet[1]
                if cell.value is not None
            }
            user_id_column = headers.get("user id")
            password_column = headers.get("password")
            if user_id_column is None or password_column is None:
                raise ValueError(
                    "The first worksheet must have 'User ID' and 'Password' headers."
                )

            for row in worksheet.iter_rows(min_row=2, values_only=True):
                user_id = row[user_id_column - 1] if len(row) >= user_id_column else None
                password = (
                    row[password_column - 1] if len(row) >= password_column else None
                )
                if user_id is None and password is None:
                    continue
                if not str(user_id or "").strip() or not str(password or "").strip():
                    raise ValueError(
                        "Credential rows must contain both User ID and Password."
                    )
                return str(user_id).strip(), str(password).strip()
            return None
        finally:
            workbook.close()
