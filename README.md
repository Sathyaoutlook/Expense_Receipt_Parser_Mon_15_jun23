# Expense Receipt Parser

A CLI-based Python tool to extract key fields from receipt text such as date, vendor, total, and tax.

## How It Works

- You paste the receipt content (as text) into the CLI.
- The script uses regular expressions to identify:
  - Date
  - Vendor
  - Total amount
  - Tax/VAT

## How to Use

1. Run the program:
## Example input
```
Vendor: Coffee Day
Date: 12/06/2025
Item: Latte - Rs.150.00
VAT: 15.00
Total: 165.00
```