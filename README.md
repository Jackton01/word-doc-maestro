# Word Doc Maestro

**Automated document generation from CSV/JSON to Microsoft Word – 85% time reduction, zero formatting errors.**

## Problem
Manually copying data from spreadsheets into Word documents takes hours and introduces typos and inconsistent formatting. Every report, invoice, or order confirmation becomes a repetitive, error‑prone task.

## Solution
This Python script reads structured data (CSV/JSON), maps it to a Word template, and instantly produces professional, ready‑to‑use documents. No manual typing. No copy‑paste. No formatting mistakes.

## How It Works
1. Place your data in `orders.csv` (or any CSV/JSON file).
2. Create a Word template (`template.docx`) with placeholders like `[order_id]`, `[customer_name]`, etc.
3. Run `python maestro.py`
4. Get individual `.docx` files for every row – formatted perfectly, every time.

## Tech Stack
- Python 3
- `python-docx`
- CSV / JSON (extensible)

## Results (from my own workflow)
- **Processing time:** 4 hours → 30 minutes (85% reduction)
- **Error rate:** 15% (manual) → 0% (automated)
- **Reusability:** The same script works for invoices, reports, certificates, or any data‑to‑document task.

## Example
**Input CSV (`orders.csv`):**
```csv
order_id,customer_name,product,quantity,status
12345,Jackton Nyaga,Wireless Headphones,2,Delivered
98765,Alice Wanjiku,Smart Watch,1,In transit
Template (template.docx):

text
Order ID: [order_id]
Customer: [customer_name]
Product: [product]
Status: [status]
Thank you!
Output: order_12345.docx with all placeholders replaced by real data.

Getting Started
bash
git clone https://github.com/Jackton01/word-doc-maestro.git
cd word-doc-maestro
pip install python-docx
python maestro.py
Future Improvements
JSON input support

Deploy as AWS Lambda + API Gateway (serverless automation)

Web front‑end (upload CSV, download generated docs)

License
MIT

Built by Jackton Nyaga – Cloud & AI Engineer
LinkedIn | GitHub

