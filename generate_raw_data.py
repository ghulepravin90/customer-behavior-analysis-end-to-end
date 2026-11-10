import csv
import random

random.seed(42)

output_file = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Customer_Behavior_Analysis_Project\raw_customer_behavior.csv"

categories_items = {
    "Clothing": ["T-Shirt", "Jeans", "Hoodie", "Jacket", "Sweater", "Dress", "Shorts"],
    "Footwear": ["Sneakers", "Running Shoes", "Boots", "Sandals", "Loafers"],
    "Accessories": ["Backpack", "Sunglasses", "Belt", "Watch", "Scarf", "Hat"],
    "Electronics": ["Headphones", "Smartwatch", "Wireless Charger", "Bluetooth Speaker", "Tablet Case"],
    "Beauty & Grooming": ["Perfume", "Skincare Set", "Moisturizer", "Hair Dryer", "Face Serum"]
}

states = ["California", "New York", "Texas", "Florida", "Illinois", "Washington", "Pennsylvania", "Ohio", "Georgia", "North Carolina", "Colorado", "Arizona"]
seasons = ["Spring", "Summer", "Fall", "Winter"]
shipping_types = ["Standard", "Express", "Next Day Air", "Free Shipping", "2-Day Shipping"]
payment_methods = ["Credit Card", "PayPal", "Apple Pay", "Debit Card", "Venmo", "Cash"]
frequencies = ["Weekly", "Bi-Weekly", "Monthly", "Quarterly", "Annually"]

rows = []
for i in range(1, 1501):
    cust_id = f"CUST-{i:04d}"
    
    # Age with occasional missing value or string anomaly to clean
    if random.random() < 0.03:
        age = "" # Missing
    elif random.random() < 0.01:
        age = " -5 " # Dirty negative value
    else:
        age = str(random.randint(18, 70))
        
    # Inconsistent gender casing (to test python string standardization)
    g_raw = random.choice(["Male", "Female", "male", "female", "MALE", "FEMALE", "Other"])
    
    cat = random.choice(list(categories_items.keys()))
    item = random.choice(categories_items[cat])
    
    # Purchase amount ($15 to $350)
    base_price = {
        "Clothing": random.uniform(25, 140),
        "Footwear": random.uniform(45, 190),
        "Accessories": random.uniform(15, 120),
        "Electronics": random.uniform(35, 290),
        "Beauty & Grooming": random.uniform(20, 110)
    }[cat]
    
    # Occasional formatting issues ($ sign or whitespace)
    if random.random() < 0.04:
        purchase_amt = f" ${base_price:.2f} "
    else:
        purchase_amt = f"{base_price:.2f}"
        
    location = random.choice(states)
    size = random.choice(["S", "M", "L", "XL", "N/A"]) if cat in ["Clothing", "Footwear"] else "N/A"
    color = random.choice(["Black", "White", "Navy", "Gray", "Blue", "Olive", "Red", "Brown"])
    season = random.choice(seasons)
    
    # Review rating 1.0 - 5.0
    rating = round(random.choices([1.0, 2.0, 3.0, 4.0, 5.0], weights=[0.05, 0.08, 0.15, 0.42, 0.30])[0] + random.choice([0.0, 0.2, 0.4, 0.5, 0.7, 0.8]), 1)
    rating = min(max(rating, 1.0), 5.0)
    
    subscription = random.choices(["Yes", "No"], weights=[0.27, 0.73])[0]
    shipping = random.choices(shipping_types, weights=[0.35, 0.22, 0.13, 0.18, 0.12])[0]
    
    discount = random.choices(["Yes", "No"], weights=[0.42, 0.58])[0]
    promo = "Yes" if discount == "Yes" and random.random() < 0.70 else "No"
    
    # Previous purchases (frequency metric): 1 to 50
    # Loyal customers have 20+ purchases
    if random.random() < 0.20:
        prev_purchases = random.randint(25, 50)
    elif random.random() < 0.45:
        prev_purchases = random.randint(8, 24)
    else:
        prev_purchases = random.randint(1, 7)
        
    payment = random.choice(payment_methods)
    freq = random.choice(frequencies)
    
    rows.append({
        "Customer_ID": cust_id,
        "Age": age,
        "Gender": g_raw,
        "Item_Purchased": item,
        "Category": cat,
        "Purchase_Amount": purchase_amt,
        "Location": location,
        "Size": size,
        "Color": color,
        "Season": season,
        "Review_Rating": f"{rating:.1f}",
        "Subscription_Status": subscription,
        "Shipping_Type": shipping,
        "Discount_Applied": discount,
        "Promo_Code_Used": promo,
        "Previous_Purchases": prev_purchases,
        "Payment_Method": payment,
        "Frequency_of_Purchases": freq
    })

fieldnames = list(rows[0].keys())

with open(output_file, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} raw customer records to: {output_file}")
