# Retail Sales Analysis Project (Beginner Level)

# --- Step 1: Import Libraries ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set styles for charts
sns.set(style="whitegrid")

# --- Step 2: Load Data ---
# Replace 'Retail_Sales_Cleaned.csv' with your filename
data = pd.read_csv("/content/Retail_Sales_Cleaned.csv")

# --- Step 3: Explore Raw Data ---
print("First 5 rows of the dataset:")
print(data.head())
print("\nSummary info:")
print(data.info())
print("\nMissing values:")
print(data.isnull().sum())

# --- Step 4: Key KPIs ---
# Total Sales
total_sales = data["total_sale"].sum()
# Revenue per Category
revenue_per_category = data.groupby("category")["total_sale"].sum().sort_values(ascending=False)
# Average Order Value
average_order_value = data["total_sale"].mean()

print("\nTotal Sales:", total_sales)
print("Average Order Value:", average_order_value)
print("Revenue per Category:")
print(revenue_per_category)

# KPI Box for Average Order Value
plt.figure(figsize=(6,3))
plt.text(0.5, 0.5, f"Average Order Value:\n₹{average_order_value:,.2f}",
         fontsize=14, ha="center", va="center", bbox=dict(facecolor="lightblue", alpha=0.5))
plt.axis("off")
plt.show()

# --- Step 5: Sales Trends ---
# Convert sale_date to datetime
data["sale_date"] = pd.to_datetime(data["sale_date"])

# Monthly Sales Trend
monthly_sales = data.groupby(data["sale_date"].dt.to_period("M"))["total_sale"].sum()
plt.figure(figsize=(10,5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()

# --- Step 6: Category-wise Sales ---
plt.figure(figsize=(8,5))
sns.barplot(x=revenue_per_category.index, y=revenue_per_category.values)
plt.title("Revenue per Category")
plt.ylabel("Total Sales")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()

# --- Step 7: Seasonality & Patterns ---
# Sales by Day of Week
data["day_of_week"] = data["sale_date"].dt.day_name()
sales_by_day = data.groupby("day_of_week")["total_sale"].sum()

plt.figure(figsize=(8,5))
sales_by_day = sales_by_day.reindex(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
sns.barplot(x=sales_by_day.index, y=sales_by_day.values)
plt.title("Sales by Day of Week")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()

# --- Step 8: Age Distribution of Customers ---
plt.figure(figsize=(8,5))
sns.histplot(data["age"].dropna(), bins=20, kde=True)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()

# --- Explanations (Markdown in Notebook) ---
# 1. Dataset structure and missing values
# 2. KPIs explained: Total Sales, Average Order Value, Revenue per Category
# 3. Trends: Monthly sales patterns
# 4. Seasonality: Weekday sales differences
# 5. Demographics: Age distribution
