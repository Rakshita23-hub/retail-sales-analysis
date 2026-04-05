import pandas as pd
import os
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference, LineChart

# Base path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paths
monthly_sales_path = os.path.join(BASE_DIR, 'output', 'monthly_sales.csv')
top_customers_path = os.path.join(BASE_DIR, 'output', 'top_customers.csv')
yearly_sales_path = os.path.join(BASE_DIR, 'output', 'yearly_sales.csv')
report_path = os.path.join(BASE_DIR, 'reports', 'final_report.xlsx')

# Load data
monthly = pd.read_csv(monthly_sales_path)
top_customers = pd.read_csv(top_customers_path)
yearly = pd.read_csv(yearly_sales_path)

# Write data to Excel
with pd.ExcelWriter(report_path, engine='openpyxl') as writer:
    monthly.to_excel(writer, sheet_name='Monthly Sales', index=False)
    top_customers.to_excel(writer, sheet_name='Top Customers', index=False)
    yearly.to_excel(writer, sheet_name='Yearly Sales', index=False)

# Load workbook
wb = load_workbook(report_path)

# =========================
# 📊 MONTHLY SALES CHART
# =========================
ws = wb['Monthly Sales']

chart = LineChart()
data = Reference(ws, min_col=2, min_row=1, max_row=len(monthly)+1)
categories = Reference(ws, min_col=1, min_row=2, max_row=len(monthly)+1)

chart.add_data(data, titles_from_data=True)
chart.set_categories(categories)
chart.title = "Monthly Sales Trend"

ws.add_chart(chart, "E2")

# =========================
# 📊 TOP CUSTOMERS CHART
# =========================
ws2 = wb['Top Customers']

chart2 = BarChart()
data2 = Reference(ws2, min_col=2, min_row=1, max_row=len(top_customers)+1)
categories2 = Reference(ws2, min_col=1, min_row=2, max_row=len(top_customers)+1)

chart2.add_data(data2, titles_from_data=True)
chart2.set_categories(categories2)
chart2.title = "Top Customers"

ws2.add_chart(chart2, "E2")

# =========================
# 📊 YEARLY SALES CHART
# =========================
ws3 = wb['Yearly Sales']

chart3 = BarChart()
data3 = Reference(ws3, min_col=2, min_row=1, max_row=len(yearly)+1)
categories3 = Reference(ws3, min_col=1, min_row=2, max_row=len(yearly)+1)

chart3.add_data(data3, titles_from_data=True)
chart3.set_categories(categories3)
chart3.title = "Yearly Sales Trend"

ws3.add_chart(chart3, "E2")

# Save file
wb.save(report_path)

print("✅ Report with charts generated!")