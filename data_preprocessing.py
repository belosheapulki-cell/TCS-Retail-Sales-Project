import pandas as pd

# Load dataset
df = pd.read_csv("Fashion_Retail_Sales.csv")

# Show first rows
print(df.head())

# Dataset info
print(df.info())

# Null values
print(df.isnull().sum())

# Convert date column
df["Date Purchase"] = pd.to_datetime(df["Date Purchase"])

# Create Month column
df["Month"] = df["Date Purchase"].dt.month

print("Data Ready Successfully")