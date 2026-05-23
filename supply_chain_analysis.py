# ==========================================
# SUPPLY CHAIN ANALYTICS PROJECT
# ==========================================

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# ==========================================
# BASIC INFORMATION
# ==========================================

print("FIRST 5 ROWS:\n")
print(df.head())

print("\nDATASET SHAPE:\n")
print(df.shape)

print("\nCOLUMN NAMES:\n")
print(df.columns)

print("\nDATASET INFO:\n")
print(df.info())

# ==========================================
# MISSING VALUES BEFORE CLEANING
# ==========================================

print("\nMISSING VALUES BEFORE CLEANING:\n")
print(df.isnull().sum())

# ==========================================
# DATA CLEANING
# ==========================================

# Drop unnecessary column
df.drop('Product Description', axis=1, inplace=True)

# Fill missing values
df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# MISSING VALUES AFTER CLEANING
# ==========================================

print("\nMISSING VALUES AFTER CLEANING:\n")
print(df.isnull().sum())

# ==========================================
# DESCRIPTIVE STATISTICS
# ==========================================

print("\nDESCRIPTIVE STATISTICS:\n")
print(df.describe())

# ==========================================
# TOP 10 PRODUCTS BY SALES
# ==========================================

top_products = df.groupby('Product Name')['Sales'].sum() \
                 .sort_values(ascending=False).head(10)

print("\nTOP 10 PRODUCTS BY SALES:\n")
print(top_products)

# Plot
plt.figure(figsize=(12,6))
top_products.plot(kind='bar')

plt.title("Top 10 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Sales")

plt.show()

# ==========================================
# SHIPPING MODE ANALYSIS
# ==========================================

shipping_mode = df['Shipping Mode'].value_counts()

print("\nSHIPPING MODE ANALYSIS:\n")
print(shipping_mode)

# Plot
plt.figure(figsize=(8,5))
shipping_mode.plot(kind='bar')

plt.title("Shipping Mode Distribution")
plt.xlabel("Shipping Mode")
plt.ylabel("Count")

plt.show()

# ==========================================
# SALES BY MARKET
# ==========================================

market_sales = df.groupby('Market')['Sales'].sum() \
                 .sort_values(ascending=False)

print("\nSALES BY MARKET:\n")
print(market_sales)

# Plot
plt.figure(figsize=(12,6))
market_sales.plot(kind='bar')

plt.title("Sales by Market")
plt.xlabel("Market")
plt.ylabel("Total Sales")

plt.show()

# ==========================================
# LATE DELIVERY RISK ANALYSIS
# ==========================================

late_delivery = df['Late_delivery_risk'].value_counts()

print("\nLATE DELIVERY RISK ANALYSIS:\n")
print(late_delivery)

# Plot
plt.figure(figsize=(6,4))
late_delivery.plot(kind='bar')

plt.title("Late Delivery Risk")
plt.xlabel("Risk")
plt.ylabel("Count")

plt.show()

# ==========================================
# MONTHLY SALES TREND
# ==========================================

df['order date (DateOrders)'] = pd.to_datetime(
    df['order date (DateOrders)']
)

df['Month'] = df['order date (DateOrders)'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Sales'].sum()

print("\nMONTHLY SALES TREND:\n")
print(monthly_sales)

# Plot
plt.figure(figsize=(14,6))
monthly_sales.plot()

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()

# ==========================================
# PROFIT BY CATEGORY
# ==========================================

category_profit = df.groupby('Category Name')['Order Profit Per Order'] \
                    .sum().sort_values(ascending=False)

print("\nPROFIT BY CATEGORY:\n")
print(category_profit)

# Plot
plt.figure(figsize=(12,6))
category_profit.plot(kind='bar')

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

plt.show()

# ==========================================
# CUSTOMER SEGMENT ANALYSIS
# ==========================================

segment_sales = df.groupby('Customer Segment')['Sales'].sum() \
                  .sort_values(ascending=False)

print("\nCUSTOMER SEGMENT SALES:\n")
print(segment_sales)

# Plot
plt.figure(figsize=(8,8))
segment_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Sales Distribution by Customer Segment")
plt.ylabel("")

plt.show()

# ==========================================
# CORRELATION HEATMAP
# ==========================================

numeric_df = df.select_dtypes(include=['int64', 'float64'])

correlation = numeric_df.corr()

plt.figure(figsize=(14,10))

sns.heatmap(correlation, cmap='coolwarm')

plt.title("Correlation Heatmap")

plt.show()

# ========================================== 
# FINAL PROJECT INSIGHTS
# ==========================================

print("\n==========================================")
print("FINAL PROJECT INSIGHTS")
print("==========================================")

print("1. Standard Class is the most used shipping mode.")

print("2. Same Day delivery is least used.")

print("3. Some products generate significantly higher sales.")

print("4. Monthly sales trends show business growth patterns.")

print("5. Customer segments contribute differently to sales.")

print("6. Some orders have high late delivery risk.")

print("7. Correlation heatmap helps identify relationships between variables.")

print("8. Data cleaning was essential before analysis.")

print("\nPROJECT COMPLETED SUCCESSFULLY")    


df.to_csv(
    r"C:\Users\DELL\Desktop\New folder\cleaned_supply_chain_data.csv",
    index=False
)

print("Dataset Saved")