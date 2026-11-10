import csv
import re
import statistics
import os

raw_csv_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Customer_Behavior_Analysis_Project\raw_customer_behavior.csv"
clean_csv_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Customer_Behavior_Analysis_Project\cleaned_customer_behavior.csv"

print("=" * 80)
print("PYTHON DATA CLEANING & ETL PIPELINE: CUSTOMER BEHAVIOR DATASET")
print("=" * 80)

# Step 1: Read raw records
raw_records = []
with open(raw_csv_path, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        raw_records.append(row)

total_raw = len(raw_records)
print(f"[1] Loaded {total_raw} raw records from {os.path.basename(raw_csv_path)}")

# Step 2: Calculate median age for imputation
valid_ages = []
for r in raw_records:
    val = r["Age"].strip()
    try:
        num = int(val)
        if 18 <= num <= 100:
            valid_ages.append(num)
    except ValueError:
        pass

median_age = int(statistics.median(valid_ages)) if valid_ages else 38
print(f"[2] Calculated median age for imputation: {median_age} years old")

# Step 3: Clean, Transform & Feature Engineer
cleaned_records = []
null_age_count = 0
dirty_price_count = 0

for r in raw_records:
    # 1. Clean Age & create Age_Group
    raw_age = r["Age"].strip()
    try:
        age_clean = int(raw_age)
        if age_clean < 18 or age_clean > 100:
            age_clean = median_age
            null_age_count += 1
    except ValueError:
        age_clean = median_age
        null_age_count += 1
        
    if age_clean <= 25:
        age_group = "18-25 (Gen Z)"
    elif age_clean <= 35:
        age_group = "26-35 (Millennial)"
    elif age_clean <= 50:
        age_group = "36-50 (Gen X)"
    else:
        age_group = "51+ (Senior)"

    # 2. Standardize Gender
    raw_gender = r["Gender"].strip().title()
    if raw_gender in ["Male", "M"]:
        gender = "Male"
    elif raw_gender in ["Female", "F"]:
        gender = "Female"
    else:
        gender = "Other"

    # 3. Clean Purchase Amount (Strip $, spaces)
    raw_amt = r["Purchase_Amount"].strip()
    if "$" in raw_amt or " " in raw_amt:
        dirty_price_count += 1
    amt_clean = float(re.sub(r"[^\d.]", "", raw_amt))
    amt_clean = round(amt_clean, 2)

    # 4. Parse Previous Purchases & Segment Customer by Frequency
    prev_purchases = int(r["Previous_Purchases"])
    if prev_purchases >= 25:
        segment = "Loyal Customers (25+ Purchases)"
    elif prev_purchases >= 8:
        segment = "Regular Customers (8-24 Purchases)"
    else:
        segment = "Occasional / New (1-7 Purchases)"

    # 5. Feature Engineering: Estimated Customer Lifetime Value (LTV)
    est_ltv = round((prev_purchases + 1) * amt_clean, 2)

    # 6. Feature Engineering: Discount Sensitivity
    discount = r["Discount_Applied"].strip().title()
    promo = r["Promo_Code_Used"].strip().title()
    if discount == "Yes" and promo == "Yes":
        discount_sensitivity = "High (Coupon & Promo User)"
    elif discount == "Yes" or promo == "Yes":
        discount_sensitivity = "Moderate (Discount Buyer)"
    else:
        discount_sensitivity = "Low (Full-Price Shopper)"

    cleaned_records.append({
        "Customer_ID": r["Customer_ID"].strip(),
        "Age": age_clean,
        "Age_Group": age_group,
        "Gender": gender,
        "Item_Purchased": r["Item_Purchased"].strip(),
        "Category": r["Category"].strip(),
        "Purchase_Amount": amt_clean,
        "Location": r["Location"].strip(),
        "Size": r["Size"].strip(),
        "Color": r["Color"].strip(),
        "Season": r["Season"].strip(),
        "Review_Rating": float(r["Review_Rating"].strip()),
        "Subscription_Status": r["Subscription_Status"].strip().title(),
        "Shipping_Type": r["Shipping_Type"].strip(),
        "Discount_Applied": discount,
        "Promo_Code_Used": promo,
        "Discount_Sensitivity": discount_sensitivity,
        "Previous_Purchases": prev_purchases,
        "Customer_Segment": segment,
        "Estimated_LTV": est_ltv,
        "Payment_Method": r["Payment_Method"].strip(),
        "Frequency_of_Purchases": r["Frequency_of_Purchases"].strip()
    })

print(f"[3] Cleaned {null_age_count} missing/invalid ages (imputed with {median_age})")
print(f"[4] Fixed {dirty_price_count} unformatted/currency-tagged purchase amounts")
print(f"[5] Engineered new features: 'Age_Group', 'Customer_Segment', 'Discount_Sensitivity', 'Estimated_LTV'")

# Export cleaned data
fieldnames = list(cleaned_records[0].keys())
with open(clean_csv_path, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cleaned_records)

print(f"\n[SUCCESS] Exported {len(cleaned_records)} cleaned records to: {clean_csv_path}")
print("=" * 80)
