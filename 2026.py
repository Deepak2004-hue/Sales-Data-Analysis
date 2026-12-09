import pandas as pd
import random
from datetime import datetime, timedelta

# Bhai mam wale dashboard ke liye ye column chahiye
states = ['Maharashtra', 'Uttar Pradesh', 'Delhi', 'Karnataka', 'Tamil Nadu', 'West Bengal', 'Gujarat']
regions = ['North', 'South', 'West', 'East']
categories = ['Electronics', 'Fashion', 'Accessories']
brands = ['Sony', 'Samsung', 'Nike', 'Apple', 'Boat', 'HP', 'Dell', 'Lenovo']
channels = ['Mobile App', 'Website']
payments = ['Card', 'Cash on Delivery', 'Net Banking', 'UPI']
genders = ['Male', 'Female']

data = []
for i in range(2000):
    order_date = datetime(2025, 10, 1) + timedelta(days=random.randint(0, 180))
    data.append({
        'OrderDate': order_date.strftime('%Y-%m-%d'),
        'State': random.choice(states),
        'Region': random.choice(regions),
        'Gender': random.choice(genders),
        'OrderChannel': random.choice(channels),
        'Category': random.choice(categories),
        'Brand': random.choice(brands),
        'PaymentMethod': random.choice(payments),
        'Sales': random.randint(500, 50000),
        'DeliveryDays': round(random.uniform(2, 8), 2),
        'Rating': round(random.uniform(1, 5), 1),
        'Month': order_date.strftime('%b')
    })

df = pd.DataFrame(data)
df.to_csv('sales_dashboard_2026.csv', index=False)
print("Bhai ho gaya! 2000 row ban gaya")
print(df.head())