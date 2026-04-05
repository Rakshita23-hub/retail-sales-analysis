import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
print("Base dir:", BASE_DIR)
DB_PATH = os.path.join(BASE_DIR, 'database', 'retail.db')
OUTPUT_PATH = os.path.join(BASE_DIR, 'output', 'graphs')

print("Saving graphs to:", OUTPUT_PATH)

# Create folder if not exists
os.makedirs(OUTPUT_PATH, exist_ok=True)

# Connect DB
conn = sqlite3.connect(DB_PATH)

# -------------------------------
# 1. Monthly Sales Graph
# -------------------------------
monthly_query = """
SELECT Month, SUM(tran_amount) AS monthly_sales
FROM transactions
GROUP BY Month
ORDER BY Month
"""

monthly_df = pd.read_sql(monthly_query, conn)

plt.figure()
plt.plot(monthly_df['Month'], monthly_df['monthly_sales'], marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid()

plt.savefig(os.path.join(OUTPUT_PATH, 'monthly_sales.png'))
plt.close()

# -------------------------------
# 2. Top Customers Graph
# -------------------------------
top_query = """
SELECT customer_id, SUM(tran_amount) AS total_spent
FROM transactions
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10
"""

top_df = pd.read_sql(top_query, conn)

plt.figure()
plt.barh(top_df['customer_id'], top_df['total_spent'])
plt.title('Top 10 Customers')
plt.xlabel('Revenue')
plt.ylabel('Customer')
plt.gca().invert_yaxis()

plt.savefig(os.path.join(OUTPUT_PATH, 'top_customers.png'))
plt.close()

# -------------------------------
# 3. Yearly Sales Graph
# -------------------------------
yearly_query = """
SELECT Year, SUM(tran_amount) AS yearly_sales
FROM transactions
GROUP BY Year
ORDER BY Year
"""

yearly_df = pd.read_sql(yearly_query, conn)

plt.figure()
plt.bar(yearly_df['Year'], yearly_df['yearly_sales'])
plt.title('Yearly Sales Trend')
plt.xlabel('Year')
plt.ylabel('Sales')

plt.savefig(os.path.join(OUTPUT_PATH, 'yearly_sales.png'))
plt.close()

# Close DB
conn.close()

print("✅ Graphs generated and saved in output/graphs/")