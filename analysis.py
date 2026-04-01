# ===============================
# 📊 Sales Data Visualization Project
# ===============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# 1. Load Excel File
# -------------------------------
df = pd.read_excel("SuperStore Sales DataSet.xlsx")   # 🔁 change to your file name

print("✅ Data Loaded Successfully")
print(df.head())

# Set style
sns.set()

# -------------------------------
# 2. Basic Info
# -------------------------------
print("\nDataset Info:")
print(df.info())

print("\nSummary:")
print(df.describe())

# -------------------------------
# 3. Total Sales by Category
# -------------------------------
plt.figure()
sns.barplot(x='Category', y='Sales', data=df)
plt.title("Total Sales by Category")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# 4. Sales by Ship Mode
# -------------------------------
plt.figure()
sns.barplot(x='Ship Mode', y='Sales', data=df)
plt.title("Sales by Ship Mode")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# 5. Group data by Payment Mode
# -------------------------------

payment_sales = df.groupby('Payment Mode')['Sales'].sum()

# Plot Pie Chart
import matplotlib.pyplot as plt

plt.figure()
payment_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales by Payment Mode")
plt.ylabel("")  # remove default label
plt.show()

# -------------------------------
# 6. Group data by Region
# -------------------------------

Region_sales = df.groupby('Region')['Sales'].sum()

plt.figure()
Region_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales by Region")
plt.ylabel("")  # remove default label
plt.show()

# -------------------------------
# 7. Group data by Segment
# -------------------------------

Segment_sales = df.groupby('Segment')['Sales'].sum()

plt.figure()
Segment_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales by Segment")
plt.ylabel("")  # remove default label
plt.show()


# -------------------------------
# 8. Monthly Sales Trend
# -------------------------------
# Make sure you have 'Order Date' column
df['Order Date'] = pd.to_datetime(df['Order Date'])

monthly_sales = df.groupby(df['Order Date'].dt.month)['Sales'].sum()

plt.figure()
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()



# -------------------------------
# 9. Top 10 Products by Sales
# -------------------------------
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure()
top_products.plot(kind='bar')
plt.title("Top 10 Products by Sales")
plt.xticks(rotation=45)
plt.show()

print("✅ All Visualizations Completed!")