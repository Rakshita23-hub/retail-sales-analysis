import sqlite3
import pandas as pd
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'database', 'retail.db')

# Connect to DB
conn = sqlite3.connect(DB_PATH)
print("Table Structure:")
print(pd.read_sql("PRAGMA table_info(transactions);", conn))

# Query Examples

print("🔹 Total Revenue")
query1 = "SELECT SUM(tran_amount) AS total_revenue FROM transactions"
print(pd.read_sql(query1, conn))

print("\n🔹 Monthly Sales")
query2 = """
SELECT month, SUM(tran_amount) AS monthly_sales
FROM transactions
GROUP BY month
ORDER BY month
"""
print(pd.read_sql(query2, conn))

print("\n🔹 Top Customers")
query3 = """
SELECT customer_id, SUM(tran_amount) AS total_spent
FROM transactions
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10
"""
print(pd.read_sql(query3, conn))

# Close connection
conn.close()