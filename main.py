print('10.This is the Expense Receipt Parser')

import re

def parse_receipt(receipt_text):
    date_pattern = r'\b(?:\d{1,2}[/-])?\d{1,2}[/-]\d{2,4}\b'
    total_pattern = r'(?:total|amount due|grand total)[^\d]*([\d,]+\.\d{2})'
    tax_pattern = r'(?:tax|vat)[^\d]*([\d,]+\.\d{2})'
    vendor_pattern = r'(?i)(?:from|vendor|shop)[:\s]+(.+)'

    result = {}

    date_match = re.search(date_pattern, receipt_text, re.IGNORECASE)
    total_match = re.search(total_pattern, receipt_text, re.IGNORECASE)
    tax_match = re.search(tax_pattern, receipt_text, re.IGNORECASE)
    vendor_match = re.search(vendor_pattern, receipt_text, re.IGNORECASE)

    result['Date'] = date_match.group(0) if date_match else "Not Found"
    result['Total Amount'] = total_match.group(1) if total_match else "Not Found"
    result['Tax'] = tax_match.group(1) if tax_match else "Not Found"
    result['Vendor'] = vendor_match.group(1).strip() if vendor_match else "Not Found"

    return result

if __name__ == "__main__":
    print("=== Expense Receipt Parser ===\n")
    print("Paste the receipt text below (type 'END' to finish):\n")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == 'END':
            break
        lines.append(line)

    receipt_text = "\n".join(lines)
    parsed = parse_receipt(receipt_text)

    print("\n🧾 Parsed Receipt Data:")
    for key, value in parsed.items():
        print(f"{key}: {value}")

