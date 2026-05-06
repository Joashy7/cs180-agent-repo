from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Mapping, Protocol

try:
    import gspread
except ModuleNotFoundError:
    gspread = None


SUCCESS = "success"
EXISTS = "exists"
ERROR = "error"

REQUIRED_MEMBER_KEYS = ("name", "email", "student_id", "major")
EMAIL_HEADER = "Email"
DEFAULT_EMAIL_COLUMN = 2
DEFAULT_SPREADSHEET_NAME = "UCR Club Assistant"
DEFAULT_WORKSHEET_NAME = "Members"


class Worksheet(Protocol):
    def row_values(self, row: int) -> list[Any]:
        ...

    def col_values(self, col: int) -> list[Any]:
        ...

    def append_row(self, values: list[Any]) -> Any:
        ...


def save_member(member_data: Mapping[str, Any]) -> str:
    if not _has_required_member_data(member_data):
        return ERROR

    try:
        worksheet = _get_worksheet()

        if _email_exists(worksheet, str(member_data["email"])):
            return EXISTS

        worksheet.append_row(_member_to_row(member_data))
        return SUCCESS
    except Exception:
        return ERROR


def _has_required_member_data(member_data: Mapping[str, Any]) -> bool:
    if not isinstance(member_data, Mapping):
        return False

    for key in REQUIRED_MEMBER_KEYS:
        value = member_data.get(key)
        if value is None or str(value).strip() == "":
            return False

    return True


def _get_worksheet() -> Worksheet:
    return _get_google_worksheet()


def _get_google_worksheet() -> Worksheet:
    if gspread is None:
        raise ModuleNotFoundError("gspread")

    credentials_path = _service_account_path()
    if not credentials_path.exists():
        raise FileNotFoundError(credentials_path)

    client = gspread.service_account(filename=str(credentials_path))
    spreadsheet = client.open(_spreadsheet_name())
    return spreadsheet.worksheet(_worksheet_name())


def _service_account_path() -> Path:
    project_root = Path(__file__).resolve().parents[2]
    return project_root / "service_account.json"


def _spreadsheet_name() -> str:
    return os.getenv("UCR_CLUB_SPREADSHEET_NAME", DEFAULT_SPREADSHEET_NAME)


def _worksheet_name() -> str:
    return os.getenv("UCR_CLUB_WORKSHEET_NAME", DEFAULT_WORKSHEET_NAME)


def _email_exists(worksheet: Worksheet, email: str) -> bool:
    email_column = _email_column_number(worksheet)
    existing_emails = worksheet.col_values(email_column)
    return _normalize_email(email) in {
        _normalize_email(value)
        for value in existing_emails
        if _normalize_header(value) != _normalize_header(EMAIL_HEADER)
    }


def _email_column_number(worksheet: Worksheet) -> int:
    try:
        headers = worksheet.row_values(1)
    except AttributeError:
        return DEFAULT_EMAIL_COLUMN

    for index, header in enumerate(headers, start=1):
        if _normalize_header(header) == _normalize_header(EMAIL_HEADER):
            return index

    return DEFAULT_EMAIL_COLUMN


def _member_to_row(member_data: Mapping[str, Any]) -> list[Any]:
    return [member_data[key] for key in REQUIRED_MEMBER_KEYS]


def _normalize_email(value: Any) -> str:
    return str(value).strip().lower()


def _normalize_header(value: Any) -> str:
    return str(value).strip().lower()
