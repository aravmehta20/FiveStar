import re
from pathlib import Path

import gspread
from google.oauth2.service_account import Credentials

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CREDS_FILE = PROJECT_ROOT / "google_credentials.json"


def get_sheet(sheet_url, worksheet_name):
    creds = Credentials.from_service_account_file(
        CREDS_FILE,
        scopes=SCOPES
    )

    client = gspread.authorize(creds)
    spreadsheet = client.open_by_url(sheet_url)

    return spreadsheet.worksheet(worksheet_name)


def get_all_rows(sheet_url, worksheet_name):
    sheet = get_sheet(sheet_url, worksheet_name)
    return sheet.get_all_records()


def get_headers(sheet):
    return sheet.row_values(1)


def get_column_index(sheet, column_name):
    headers = get_headers(sheet)

    if column_name not in headers:
        raise ValueError(f"Column '{column_name}' not found. Headers: {headers}")

    return headers.index(column_name) + 1


def get_column_values(sheet_url, worksheet_name, column_name):
    sheet = get_sheet(sheet_url, worksheet_name)
    col_index = get_column_index(sheet, column_name)
    return sheet.col_values(col_index)[1:]


def get_cell_by_column(sheet_url, worksheet_name, row_number, column_name):
    sheet = get_sheet(sheet_url, worksheet_name)
    col_index = get_column_index(sheet, column_name)
    return sheet.cell(row_number, col_index).value


def update_cell_by_column(sheet_url, worksheet_name, row_number, column_name, value):
    sheet = get_sheet(sheet_url, worksheet_name)
    col_index = get_column_index(sheet, column_name)
    sheet.update_cell(row_number, col_index, value)


def append_row(sheet_url, worksheet_name, row_data):
    """
    row_data should be a dict:
    {
        "customer_id": "1",
        "first_name": "John",
        "phone": "+17135551234"
    }
    """
    sheet = get_sheet(sheet_url, worksheet_name)
    headers = get_headers(sheet)

    row = [row_data.get(header, "") for header in headers]
    sheet.append_row(row)


def find_rows_by_column_value(sheet_url, worksheet_name, column_name, target_value):
    sheet = get_sheet(sheet_url, worksheet_name)
    rows = sheet.get_all_records()

    matches = []

    for index, row in enumerate(rows, start=2):
        if str(row.get(column_name, "")).strip() == str(target_value).strip():
            matches.append({
                "row_number": index,
                "data": row
            })

    return matches


def update_row_by_customer_id(sheet_url, worksheet_name, customer_id, updates):
    sheet = get_sheet(sheet_url, worksheet_name)
    rows = sheet.get_all_records()
    headers = get_headers(sheet)

    for index, row in enumerate(rows, start=2):
        if str(row.get("customer_id")) == str(customer_id):
            for column_name, value in updates.items():
                if column_name not in headers:
                    raise ValueError(f"Column '{column_name}' not found.")

                col_index = headers.index(column_name) + 1
                sheet.update_cell(index, col_index, value)

            return True

    return False


def extract_sheet_id(sheet_url):
    match = re.search(r"/d/([a-zA-Z0-9-_]+)", sheet_url)

    if not match:
        raise ValueError("Invalid Google Sheet URL")

    return match.group(1)