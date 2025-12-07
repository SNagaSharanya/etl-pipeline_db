import pandas as pd
import sqlite3

# -----------------------------
# 1. EXTRACT
# -----------------------------
df = pd.read_csv("data/sales.csv")

# -----------------------------
# 2. TRANSFORM
# -----------------------------

# Convert date to datetime
df['date'] = pd.to_datetime(df['date'])

# Create new feature: sales_category
df['sales_category'] = df['amount'].apply(lambda x: "High" if x > 500 else "Low")

# Clean column names
df.columns = df.columns.str.lower()

# Summary table
daily_sales = df.groupby('date')['amount'].sum().reset_index()

# -----------------------------
# 3. LOAD
# -----------------------------

# Create SQL connection
conn = sqlite3.connect("database.db")

# Load raw data
df.to_sql("sales_raw", conn, if_exists="replace", index=False)

# Load summary
daily_sales.to_sql("sales_daily_summary", conn, if_exists="replace", index=False)

print("ETL Pipeline Successfully Completed!")
