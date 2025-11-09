import re

def parse_invoice_text(text):
    patterns = {
        "amount": r"(Total Amount|Amount Due|Total)\s*[:\-]?\s*\$?([0-9,]+\.?\d*)",
        "date": r"(Date|Invoice Date)\s*[:\-]?\s*([0-9]{2}/[0-9]{2}/[0-9]{4})",
        "vendor": r"(Vendor|Billed By|From)\s*[:\-]?\s*(.+)"
    }
    data = {}
    for key, pat in patterns.items():
        match = re.search(pat, text, re.IGNORECASE)
        if match:
            data[key] = match.group(2)
    return data