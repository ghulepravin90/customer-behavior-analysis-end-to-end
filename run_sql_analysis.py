import sqlite3
import csv
import os

db_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Customer_Behavior_Analysis_Project\customer_behavior.db"
csv_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Customer_Behavior_Analysis_Project\cleaned_customer_behavior.csv"

if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Create table
cur.execute("""
CREATE TABLE customer_transactions (
    customer_id TEXT PRIMARY KEY,
    age INTEGER,
    age_group TEXT,
    gender TEXT,
    item_purchased TEXT,
    category TEXT,
    purchase_amount REAL,
    location TEXT,
    size TEXT,
    color TEXT,
    season TEXT,
    review_rating REAL,
    subscription_status TEXT,
    shipping_type TEXT,
    discount_applied TEXT,
    promo_code_used TEXT,
    discount_sensitivity TEXT,
    previous_purchases INTEGER,
    customer_segment TEXT,
    estimated_ltv REAL,
    payment_method TEXT,
    frequency_of_purchases TEXT
);
""")

with open(csv_path, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    to_insert = [tuple(row.values()) for row in reader]

cur.executemany("INSERT INTO customer_transactions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", to_insert)
conn.commit()

print(f"Loaded {len(to_insert)} records into {os.path.basename(db_path)}")

queries = [
    ("1. Purchasing Patterns by Age Group", """
        SELECT age_group,
               COUNT(customer_id) AS customers,
               ROUND(SUM(purchase_amount), 2) AS revenue_usd,
               ROUND(AVG(purchase_amount), 2) AS aov_usd,
               ROUND(AVG(review_rating), 2) AS avg_rating
        FROM customer_transactions
        GROUP BY age_group
        ORDER BY revenue_usd DESC;
    """),

    ("2. Purchasing Patterns by Gender", """
        SELECT gender,
               COUNT(customer_id) AS customers,
               ROUND(SUM(purchase_amount), 2) AS revenue_usd,
               ROUND(AVG(purchase_amount), 2) AS aov_usd,
               ROUND(AVG(previous_purchases), 1) AS avg_prior_purchases
        FROM customer_transactions
        GROUP BY gender
        ORDER BY revenue_usd DESC;
    """),

    ("3. Customer Segmentation by Frequency (Loyal vs Regular vs Occasional)", """
        SELECT customer_segment,
               COUNT(customer_id) AS customers,
               ROUND((COUNT(customer_id) * 100.0) / (SELECT COUNT(*) FROM customer_transactions), 1) AS pct_of_base,
               ROUND(SUM(purchase_amount), 2) AS revenue_usd,
               ROUND(SUM(estimated_ltv), 2) AS total_ltv_usd,
               ROUND(AVG(purchase_amount), 2) AS aov_usd
        FROM customer_transactions
        GROUP BY customer_segment
        ORDER BY total_ltv_usd DESC;
    """),

    ("4. Purchasing Patterns by Discounts & Promo Codes", """
        SELECT discount_applied, promo_code_used,
               COUNT(customer_id) AS orders,
               ROUND(SUM(purchase_amount), 2) AS revenue_usd,
               ROUND(AVG(purchase_amount), 2) AS aov_usd
        FROM customer_transactions
        GROUP BY discount_applied, promo_code_used
        ORDER BY revenue_usd DESC;
    """),

    ("5. Shipping Type Analysis", """
        SELECT shipping_type,
               COUNT(customer_id) AS orders,
               ROUND(SUM(purchase_amount), 2) AS revenue_usd,
               ROUND(AVG(purchase_amount), 2) AS aov_usd
        FROM customer_transactions
        GROUP BY shipping_type
        ORDER BY revenue_usd DESC;
    """)
]

print("=" * 80)
print("CUSTOMER BEHAVIOR ANALYSIS | SQL QUERY OUTPUT")
print("=" * 80)

for title, sql in queries:
    print(f"\n>>> {title}:")
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    header_str = " | ".join(f"{c:<25}" for c in cols)
    print("-" * len(header_str))
    print(header_str)
    print("-" * len(header_str))
    for r in rows:
        print(" | ".join(f"{str(v):<25}" for v in r))

conn.close()
print("\n" + "=" * 80)
