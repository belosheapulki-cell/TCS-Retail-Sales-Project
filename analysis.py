import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Fashion_Retail_Sales.csv")

# Convert date column (DD-MM-YYYY format)
df["Date Purchase"] = pd.to_datetime(df["Date Purchase"], dayfirst=True)

# Create Month column
df["Month"] = df["Date Purchase"].dt.month

# -----------------------------
# 1. Monthly Sales Trend
# -----------------------------
monthly_sales = df.groupby("Month")["Purchase Amount (USD)"].sum()

plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales (USD)")
plt.grid(True)
plt.savefig("monthly_sales.png")
plt.show()

# -----------------------------
# 2. Top 10 Items by Sales
# -----------------------------
item_sales = df.groupby("Item Purchased")["Purchase Amount (USD)"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
item_sales.plot(kind="bar")
plt.title("Top 10 Items by Sales")
plt.xlabel("Item Purchased")
plt.ylabel("Total Sales (USD)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_items.png")
plt.show()

# -----------------------------
# 3. Payment Method Distribution
# -----------------------------
payment_sales = df.groupby("Payment Method")["Purchase Amount (USD)"].sum()

plt.figure(figsize=(8,8))
payment_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by Payment Method")
plt.ylabel("")
plt.tight_layout()
plt.savefig("payment_method.png")
plt.show()

print("✅ Charts Created Successfully")