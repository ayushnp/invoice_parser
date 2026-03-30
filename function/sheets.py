import gspread
from google.auth import default
import os

def append_to_sheet(data: dict, filename: str):
    creds, _ = default(scopes=["https://www.googleapis.com/auth/spreadsheets"])
    gc = gspread.authorize(creds)
    sh = gc.open_by_key(os.environ["SHEET_ID"])
    ws = sh.sheet1
    ws.append_row([
        filename,
        data.get("vendor"),
        data.get("invoice_number"),
        data.get("date"),
        data.get("total"),
        data.get("currency"),
        len(data.get("line_items", []))
    ])