import pandas as pd
import random
from faker import Faker
import sqlite3
import os

# Initialize Faker
fake = Faker()

# Number of rows
ROWS = 5000

# Possible values
categories = ["Electronics", "Clothing", "Groceries", "Footwear", "Home Decor"]
payment_methods = ["Credit Card", "Debit Card", "UPI", "Cash", "Net Banking"]
cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Hyderabad", "Pune"]
genders = ["Male", "Female"]

# Directory
save_dir = r"C:\Users\singh\OneDrive\Desktop\Customer_trend\customer_shopping.csv"
os.makedirs(save_dir, exist_ok=True)

# Database path
db_path = os.path.join(save_dir, "customer_shopping.csv")

# Connect to SQLite
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer_shopping (
    CustomerID INTEGER PRIMARY KEY,
    Gender TEXT,
    Age INTEGER,
    Category TEXT,
    PurchaseAmount INTEGER,
    PaymentMethod TEXT,
    City TEXT,
    PurchaseDate DATE
)
""")

# Insert initial data
for i in range(1, ROWS + 1):
    purchase_date = fake.date_between(start_date="-1y", end_date="today")

    cursor.execute("""
    INSERT INTO customer_shopping
    (CustomerID, Gender, Age, Category, PurchaseAmount, PaymentMethod, City, PurchaseDate)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        i,
        random.choice(genders),
        random.randint(18, 65),
        random.choice(categories),
        random.randint(300, 50000),
        random.choice(payment_methods),
        random.choice(cities),
        purchase_date.strftime("%Y-%m-%d")
    ))

conn.commit()

print("✅ Initial data inserted using SQL")

# ---------------------------------------------
# ✅ ADD NEW ROW ONLY USING SQL QUERY
# ---------------------------------------------

sql_insert_query = """
INSERT INTO customer_shopping
(Gender, Age, Category, PurchaseAmount, PaymentMethod, City, PurchaseDate)
VALUES ('Male', 29, 'Electronics', 45000, 'UPI', 'Pune', '2025-01-01')
"""

cursor.execute(sql_insert_query)
conn.commit()

print("✅ New row added ONLY via SQL query")

# ---------------------------------------------
# Export SQL table to CSV
# ---------------------------------------------

df = pd.read_sql_query("SELECT * FROM customer_shopping", conn)

csv_path = os.path.join(save_dir, "customer_shopping.csv")
df.to_csv(csv_path, index=False)

print("📂 CSV updated from SQL database")
print("📊 Total Rows:", len(df))
print("📅 Date Range:", df["PurchaseDate"].min(), "to", df["PurchaseDate"].max())

# Close connection
conn.close()
