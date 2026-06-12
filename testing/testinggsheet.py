import os
import sys
from utilities.emailprotocol import sendEmail

from utilities.gsheetutils import get_all_rows

SHEET_URL = "https://docs.google.com/spreadsheets/d/1Eo_Ef4ujmmxKxrh83_31A-O1-WtvmJuqIDB57zXds9w/"


def main():
    try:
        rows = get_all_rows(
            SHEET_URL,
            "Clients"
        )

        print("\n=== SUCCESS ===")
        print(f"Found {len(rows)} customer(s)\n")

        for row in rows:
            print(row)

    except Exception as e:
        print("\n=== ERROR ===")
        print(type(e).__name__)
        print(e)


if __name__ == "__main__":
    main()