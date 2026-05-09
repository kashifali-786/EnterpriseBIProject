import pandas as pd

# Load processed data
print("Loading processed data...")
df = pd.read_csv('data/processed_sales_data.csv')

# Monthly Sales
print("Monthly Sales")
monthly_sales = df.groupby(df['OrderDate'])['TotalAmount'].sum()
print(monthly_sales)

# Region-wise Sales
print("Region-wise Sales")
region_sales = df.groupby('Region')['TotalAmount'].sum()
print(region_sales)

# Product-wise Sales
print("Top Products")
product_sales = df.groupby('Product')['Quantity'].sum()
print(product_sales)