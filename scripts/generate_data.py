import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

N = 5000

categories = {
    "Electronics":     ["Smartphone", "Laptop", "Headphones", "Smartwatch", "Tablet"],
    "Clothing":        ["T-Shirt", "Jeans", "Jacket", "Dress", "Sneakers"],
    "Home & Kitchen":  ["Blender", "Cookware Set", "Air Purifier", "LED Lamp", "Vacuum Cleaner"],
    "Books":           ["Fiction Novel", "Self-Help Book", "Textbook", "Comics", "Biography"],
    "Sports":          ["Yoga Mat", "Dumbbells", "Cricket Bat", "Running Shoes", "Cycle Helmet"],
}

regions = ["North", "South", "East", "West", "Central"]
payment_methods = ["Credit Card", "Debit Card", "UPI", "Net Banking", "COD"]
statuses = ["Delivered", "Returned", "Cancelled", "Pending"]
status_weights = [0.75, 0.10, 0.08, 0.07]

base_prices = {
    "Smartphone": 18000, "Laptop": 55000, "Headphones": 3500, "Smartwatch": 8000, "Tablet": 22000,
    "T-Shirt": 499, "Jeans": 1299, "Jacket": 2499, "Dress": 1799, "Sneakers": 2999,
    "Blender": 2200, "Cookware Set": 3800, "Air Purifier": 12000, "LED Lamp": 850, "Vacuum Cleaner": 6500,
    "Fiction Novel": 350, "Self-Help Book": 280, "Textbook": 600, "Comics": 180, "Biography": 320,
    "Yoga Mat": 799, "Dumbbells": 2500, "Cricket Bat": 1800, "Running Shoes": 3200, "Cycle Helmet": 1200,
}

start_date = datetime(2023, 1, 1)
end_date   = datetime(2024, 12, 31)
date_range = (end_date - start_date).days

rows = []
for i in range(1, N + 1):
    cat = random.choice(list(categories.keys()))
    prod = random.choice(categories[cat])
    base = base_prices[prod]
    price = round(base * np.random.uniform(0.85, 1.20), 2)
    qty   = random.choices([1, 2, 3, 4, 5], weights=[50, 25, 12, 8, 5])[0]
    discount_pct = random.choices([0, 5, 10, 15, 20, 25], weights=[30, 20, 20, 15, 10, 5])[0]
    discount_amt = round(price * qty * discount_pct / 100, 2)
    revenue = round(price * qty - discount_amt, 2)
    order_date = start_date + timedelta(days=random.randint(0, date_range))
    region = random.choice(regions)
    payment = random.choice(payment_methods)
    status = random.choices(statuses, weights=status_weights)[0]
    customer_id = f"CUST{random.randint(1000, 3999):04d}"

    rows.append({
        "order_id":       f"ORD{i:05d}",
        "customer_id":    customer_id,
        "order_date":     order_date.strftime("%Y-%m-%d"),
        "category":       cat,
        "product":        prod,
        "region":         region,
        "quantity":       qty,
        "unit_price":     price,
        "discount_pct":   discount_pct,
        "discount_amt":   discount_amt,
        "revenue":        revenue,
        "payment_method": payment,
        "order_status":   status,
    })

df = pd.DataFrame(rows)
df.to_csv("../data/ecommerce_sales.csv", index=False)
print(f"Dataset generated: {len(df)} rows")
print(df.head())
print(df.dtypes)
