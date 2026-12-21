
import pandas as pd
import os

# ==========================================
# PROJECT: SUPERSTORE SALES DATA ANALYSIS
# ==========================================

# STEP 1: LOAD DATASET

file_path = "Dataset/Superstore_Practice.xlsx"

df = pd.read_excel(file_path, sheet_name="Orders")

print("===================================")
print("SUPERSTORE SALES DATA ANALYSIS")
print("===================================")

print("\nDataset loaded successfully!")

print("\nDataset Shape:")
print(df.shape)


# STEP 2: DATA CLEANING

print("\n========== DATA CLEANING ==========")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check data types
print("\nOriginal Data Types:")
print(df.dtypes)

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\nUpdated Data Types:")
print(df.dtypes)

# Check statistical summary
print("\nStatistical Summary:")
print(df[["Sales", "Quantity", "Discount", "Profit"]].describe())

# Create output folder
os.makedirs("Output", exist_ok=True)

# Save cleaned dataset
df.to_csv("Output/cleaned_superstore.csv", index=False)

print("\nData cleaning completed successfully!")


# STEP 3: SALES ANALYSIS

print("\n========== SALES ANALYSIS ==========")

# Total sales
total_sales = df["Sales"].sum()
print("\nTotal Sales:", round(total_sales, 2))

# Total profit
total_profit = df["Profit"].sum()
print("Total Profit:", round(total_profit, 2))

# Total quantity sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# Average sales
average_sales = df["Sales"].mean()
print("Average Sales:", round(average_sales, 2))

# Unique orders
total_orders = df["Order ID"].nunique()
print("Total Unique Orders:", total_orders)

# Unique customers
total_customers = df["Customer ID"].nunique()
print("Total Customers:", total_customers)


# STEP 4: CATEGORY-WISE SALES

print("\n========== CATEGORY-WISE SALES ==========")

category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales)


# STEP 5: REGION-WISE SALES

print("\n========== REGION-WISE SALES ==========")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)


# STEP 6: TOP 5 CITIES BY SALES

print("\n========== TOP 5 CITIES ==========")

city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(city_sales)


# STEP 7: SAVE ANALYSIS RESULTS

category_sales.to_csv("Output/category_sales.csv")
region_sales.to_csv("Output/region_sales.csv")
city_sales.to_csv("Output/top_5_cities.csv")

# Create summary report
summary = f"""
SUPERSTORE SALES ANALYSIS REPORT

Total Sales: {total_sales:.2f}
Total Profit: {total_profit:.2f}
Total Quantity Sold: {total_quantity}
Average Sales: {average_sales:.2f}
Unique Orders: {total_orders}
Total Customers: {total_customers}

TOP CATEGORY:
{category_sales.idxmax()}

TOP REGION:
{region_sales.idxmax()}

TOP CITY:
{city_sales.index[0]}
"""

with open("Output/summary_report.txt", "w", encoding="utf-8") as file:
    file.write(summary)

print("\n===================================")
print("PROJECT ANALYSIS COMPLETED!")
print("===================================")
print("Check your Output folder for results.")

# ==========================================
# STEP 8: DATA VISUALIZATION
# ==========================================

import matplotlib.pyplot as plt
import seaborn as sns

# Create Charts folder
os.makedirs("Charts", exist_ok=True)

# Chart 1: Category-wise Sales
plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_sales.index,
    y=category_sales.values
)

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("Charts/category_sales.png")
plt.show()


# Chart 2: Region-wise Sales
plt.figure(figsize=(8, 5))

sns.barplot(
    x=region_sales.index,
    y=region_sales.values
)

plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("Charts/region_sales.png")
plt.show()


# Chart 3: Top 5 Cities by Sales
plt.figure(figsize=(9, 5))

sns.barplot(
    x=city_sales.values,
    y=city_sales.index
)

plt.title("Top 5 Cities by Sales")
plt.xlabel("Total Sales")
plt.ylabel("City")
plt.tight_layout()

plt.savefig("Charts/top_5_cities.png")
plt.show()

print("\nAll 3 charts created successfully!")
