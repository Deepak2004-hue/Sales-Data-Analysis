import random

# 11 Columns ke headers
headers = "Order_ID,Customer_Name,Gender,City,Region,Product,Category,Quantity,Unit_Price,Discount_Pct,Payment_Mode,Order_Date\n"

customers = [
    ("Rahul Sharma", "Male"), ("Priya Patel", "Female"), ("Amit Verma", "Male"),
    ("Sneha Gupta", "Female"), ("Vikram Singh", "Male"), ("Anjali Nair", "Female"),
    ("Rohit Das", "Male"), ("Neha Kulkarni", "Female"), ("Karan Mehta", "Male"),
    ("Pooja Reddy", "Female"), ("  Rahul Sharma ", "Male"), ("", "Female") # Messy & Missing names
]

cities = [
    ("Mumbai", "West"), (" Delhi ", "North"), ("Bangalore", "South"),
    ("mumbai", "West"), ("Pune", "West"), ("Chennai", "South"),
    ("Kolkata", "East"), ("DELHI", "North"), ("Hyderabad", "South")
]

products = [
    ("Laptop", "Electronics", 55000), ("Mouse", "Accessories", 500),
    ("Keyboard", "Accessories", 1500), ("Monitor", "Electronics", 12000),
    ("Headphones", "Audio", 2000), ("Office Chair", "Furniture", 8500),
    ("Desk Lamp", "Furniture", 1200), ("Webcam", "Accessories", 3000)
]

payments = ["UPI", "Credit Card", "Cash", "Debit Card", "upi", ""]
discounts = ["0", "5", "10", "15", "", "20"]

rows = []
for i in range(1, 101):
    order_id = 1000 + i
    cust, gender = random.choice(customers)
    city, region = random.choice(cities)
    prod, cat, price = random.choice(products)
    
    # Kuch rows mein Quantity aur Date missing chhodna
    qty = random.choice(["1", "2", "3", "4", "5", ""])
    disc = random.choice(discounts)
    pay = random.choice(payments)
    day = random.randint(1, 28)
    date = f"2026-10-{day:02d}" if random.random() > 0.1 else ""
    
    row = f"{order_id},{cust},{gender},{city},{region},{prod},{cat},{qty},{price},{disc},{pay},{date}"
    rows.append(row)

# 5 Duplicate rows add karna practice ke liye
rows.extend(random.sample(rows, 5))

with open("big_sales_data.csv", "w") as file:
    file.write(headers + "\n".join(rows))

print("105 rows (100 + 5 duplicates) aur 12 columns wali 'big_sales_data.csv' ban gayi hai!")
