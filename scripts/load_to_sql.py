import pandas as pd
from sql_connection import conn, cursor

# Read processed CSV
print("Reading processed CSV...")
df = pd.read_csv('data/processed_sales_data.csv')

# Insert records
for index, row in df.iterrows():
    cursor.execute(
        """
        INSERT INTO Sales
        (OrderId, CustomerName, Region, Product, Category,
        Quantity, Price, OrderDate, TotalAmount)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        row.OrderId,
        row.CustomerName,
        row.Region,
        row.Product,
        row.Category,
        row.Quantity,
        row.Price,
        row.OrderDate,
        row.TotalAmount
    )

conn.commit()
conn.close()

print("Data inserted successfully into SQL Server")