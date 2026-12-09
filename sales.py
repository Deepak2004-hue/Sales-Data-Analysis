import pandas as pd
import matplotlib.pyplot as plt

file = 'big_sales_data.csv'
df = pd.read_csv(file)

print("Pehle shape:", df.shape)
print(df.head())

#--Cleaning--
#1-Extra space erase
df['Customer_Name'] = df['Customer_Name'].str.strip()
df['City'] = df['City'].str.strip().str.title()
df['Product'] = df['Product'].str.strip()
df['Category'] = df['Category'].str.strip().str.title()

#2--Empty name fill
df['Customer_Name'] = df['Customer_Name'].fillna('Unknown')
df['City'] = df['City'].fillna('Unknown')

#3--Duplicate erase
df = df.drop_duplicates(subset=['Order_ID'])

#4--Quantity and Price change into number
df['Quantity'] = pd.to_numeric(df['Quantity'],errors='coerce').fillna(1)
df['Unit_Price'] = pd.to_numeric(df['Unit_Price'],errors='coerce')
df['Discount_Pct'] = pd.to_numeric(df['Discount_Pct'],errors='coerce').fillna(0)
df = df.dropna(subset=['Unit_Price'])

#5--Total Sales make
df['Total_Sales'] = df['Quantity'] * df['Unit_Price'] * (1-df['Discount_Pct']/100)

#6--Make Date into date
df['Order_Date'] = pd.to_datetime(df['Order_Date'],errors='coerce')

print("Saaf ke baad shape:", df.shape)
print(df.isnull().sum())

#7--Clean file save 
df.to_csv('clean_sales_csv', index=False)
print("clean_sales.csv completed!")

#--Analysis  +  Charts---
#Chart-1--Product Wise Sale

plt.figure(figsize=(10,5))
df.groupby('Product')['Total_Sales'].sum().sort_values().plot(kind='barh', color='orange')
plt.title('Product Wise Total Sale')
plt.xlabel('Total Sales')
plt.ticklabel_format(style='plain', axis='x')
plt.tight_layout()
plt.savefig('product_chart.png')
plt.show()

#Chart-2--City Wise Sale-

plt.figure(figsize=(8,8))
df.groupby('City')['Total_Sales'].sum().plot(kind='pie', autopct = '%1.1f%%')
plt.title('City Wise Total Sales %')
plt.ylabel('')
plt.tight_layout()
plt.savefig('city_char.png')
plt.show()

#Chart-3--Category Wise Sales-

plt.figure(figsize=(8,5))
df.groupby('Category')['Total_Sales'].sum().plot(kind='bar', color = 'green')
plt.title('Category Wise Sale')
plt.xticks(rotation = 0)
plt.ticklabel_format(style='plain',axis='y')
plt.tight_layout()
plt.savefig('category_chart.png')
plt.show()

print('All 3 chart completed!')
