import sys
import pandas as pd
from fpdf import FPDF

data = pd.DataFrame([
    {"Amount": 100.50, "Category": "Food", "Date": "2023-01-01", "Note": "₹500 for milk"},
    {"Amount": 200.00, "Category": "Travel", "Date": "2023-01-02", "Note": "Train to Pune"}
])

pdf = FPDF(orientation="L", unit="mm", format="A4")
pdf.add_page()
pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Smart Expense Visualizer - Export Report", ln=1, align="C")
pdf.ln(5)

total = float(data["Amount"].sum())
pdf.set_font("Arial", "B", 12)
pdf.cell(0, 8, f"Total Expenses: Rs. {total:,.2f}", ln=1)
pdf.cell(0, 8, f"Total Transactions: {len(data)}", ln=1)
pdf.ln(5)

pdf.set_font("Arial", "B", 10)
pdf.set_fill_color(99, 102, 241)
pdf.set_text_color(255, 255, 255)

cols = list(data.columns)
col_width = 270 / len(cols)

# sanitize string
def sanitize_text(text):
    return text.encode('latin-1', 'replace').decode('latin-1')

for col in cols:
    pdf.cell(col_width, 8, sanitize_text(str(col)), border=1, align="C", fill=True)
pdf.ln()

pdf.set_font("Arial", "", 9)
pdf.set_text_color(0, 0, 0)

for idx, row in data.iterrows():
    for col in cols:
        val = row[col]
        if col.lower() == "amount" and isinstance(val, (int, float)):
            text = f"Rs. {val:,.2f}"
        else:
            text = sanitize_text(str(val)[:30])
        pdf.cell(col_width, 7, text, border=1, align="C")
    pdf.ln()

try:
    pdf_output = pdf.output(dest="S").encode("latin-1", "replace")
    print("PDF generation success! Bytes:", len(pdf_output))
except Exception as e:
    print("Error generating PDF:", str(e))
