import pandas as pd

# Load data
print("Loading CSV data...")
df = pd.read_csv('data/sales_data.csv')

# Display original data
print("Original Dataset")
print(df)

# Remove null values
print("Removing null values...")
df.dropna(inplace=True)

# Convert date column
print("Converting OrderDate...")
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# Create TotalAmount column
print("Creating TotalAmount column...")
df['TotalAmount'] = df['Quantity'] * df['Price']

# Display processed data
print("Processed Dataset")
print(df)

# Save processed data
output_path = 'data/processed_sales_data.csv'
df.to_csv(output_path, index=False)

print(f"Processed file saved to {output_path}")