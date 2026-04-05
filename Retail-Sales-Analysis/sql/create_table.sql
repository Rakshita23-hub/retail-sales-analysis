-- Create transactions table
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id TEXT NOT NULL,
    transaction_date DATE,
    transaction_amount REAL,
    year INTEGER,
    month INTEGER
);

-- Create customers table (optional for normalization)
CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY
);