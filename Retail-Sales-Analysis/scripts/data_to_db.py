import sqlite3
import pandas as pd
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'cleaned_data.csv')
DB_PATH = os.path.join(BASE_DIR, 'database', 'retail.db')

# Load data
df = pd.read_csv(DATA_PATH)

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id TEXT,
    transaction_date TEXT,
    transaction_amount REAL,
    year INTEGER,
    month INTEGER
)
""")

# Insert data
df.to_sql('transactions', conn, if_exists='replace', index=False)

print("✅ Data successfully loaded into database!")

# Close connection
conn.close()