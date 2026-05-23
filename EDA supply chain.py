import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# UNIVARIATE ANALYSIS
# ==========================================

print("\nUNIVARIATE ANALYSIS\n")

# Order Status Count
order_status = df['Order Status'].value_counts()

print(order_status)

# Plot
plt.figure(figsize=(10,6))

order_status.plot(kind='bar')

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Count")

plt.show()   



import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# BIVARIATE ANALYSIS
# ==========================================

print("\nBIVARIATE ANALYSIS\n")

# Scatter Plot
plt.figure(figsize=(10,6))

plt.scatter(
    df['Sales'],
    df['Order Profit Per Order']
)

plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# MULTIVARIATE ANALYSIS
# ==========================================

# Group data
multi_analysis = df.groupby(
    ['Market', 'Shipping Mode']
)['Sales'].sum().unstack()

print(multi_analysis)

# Plot
multi_analysis.plot(kind='bar', figsize=(14,7))

plt.title("Market and Shipping Mode vs Sales")
plt.xlabel("Market")
plt.ylabel("Sales")

plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# OUTLIER DETECTION
# ==========================================

plt.figure(figsize=(10,6))

plt.boxplot(df['Sales'])

plt.title("Boxplot for Sales")

plt.ylabel("Sales")

plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# DISTRIBUTION ANALYSIS
# ==========================================

plt.figure(figsize=(10,6))

plt.hist(df['Sales'], bins=30)

plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")

plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# DISCOUNT VS PROFIT ANALYSIS
# ==========================================

plt.figure(figsize=(10,6))

plt.scatter(
    df['Order Item Discount'],
    df['Order Profit Per Order']
)

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# REGION-WISE SALES ANALYSIS
# ==========================================

region_sales = df.groupby('Order Region')['Sales'].sum() \
                 .sort_values(ascending=False)

print(region_sales)

# Plot
plt.figure(figsize=(14,7))

region_sales.plot(kind='bar')

plt.title("Region-wise Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# DELIVERY PERFORMANCE ANALYSIS
# ==========================================

# Compare shipping days
delivery_data = df[
    [
        'Days for shipping (real)',
        'Days for shipment (scheduled)'
    ]
]

print(delivery_data.head())

# Plot
plt.figure(figsize=(10,6))

plt.scatter(
    df['Days for shipment (scheduled)'],
    df['Days for shipping (real)']
)

plt.title("Scheduled Days vs Real Shipping Days")
plt.xlabel("Scheduled Shipping Days")
plt.ylabel("Actual Shipping Days")

plt.show()



import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# TOP CUSTOMERS ANALYSIS
# ==========================================

top_customers = df.groupby(
    'Customer Id'
)['Sales'].sum().sort_values(
    ascending=False
).head(10)

print(top_customers)

# Plot
plt.figure(figsize=(12,6))

top_customers.plot(kind='bar')

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer ID")
plt.ylabel("Sales")

plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# PRODUCT QUANTITY ANALYSIS
# ==========================================

top_quantity = df.groupby(
    'Product Name'
)['Order Item Quantity'].sum().sort_values(
    ascending=False
).head(10)

print(top_quantity)

# Plot
plt.figure(figsize=(12,6))

top_quantity.plot(kind='bar')

plt.title("Top Products by Quantity Sold")
plt.xlabel("Product Name")
plt.ylabel("Quantity Sold")

plt.show()



import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# KPI METRICS
# ==========================================

total_sales = df['Sales'].sum()

total_profit = df['Order Profit Per Order'].sum()

total_orders = df['Order Id'].nunique()

average_sales = df['Sales'].mean()

average_profit = df['Order Profit Per Order'].mean()

late_delivery_percentage = (
    df['Late_delivery_risk'].sum() / len(df)
) * 100

print("\n========== KPI DASHBOARD ==========\n")

print(f"Total Sales: {total_sales}")

print(f"Total Profit: {total_profit}")

print(f"Total Orders: {total_orders}")

print(f"Average Sales: {average_sales}")

print(f"Average Profit: {average_profit}")

print(f"Late Delivery Percentage: {late_delivery_percentage:.2f}%")



import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# CUSTOMER SEGMENT VS PROFIT
# ==========================================

segment_profit = df.groupby(
    'Customer Segment'
)['Order Profit Per Order'].sum().sort_values(
    ascending=False
)

print(segment_profit)

# Plot
plt.figure(figsize=(8,6))

segment_profit.plot(kind='bar')

plt.title("Customer Segment vs Profit")
plt.xlabel("Customer Segment")
plt.ylabel("Profit")

plt.show()   




import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# CATEGORY-WISE DISCOUNT ANALYSIS
# ==========================================

category_discount = df.groupby(
    'Category Name'
)['Order Item Discount'].mean().sort_values(
    ascending=False
)

print(category_discount)

# Plot
plt.figure(figsize=(12,6))

category_discount.plot(kind='bar')

plt.title("Average Discount by Category")
plt.xlabel("Category")
plt.ylabel("Average Discount")

plt.show()  



import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# SHIPPING MODE VS DELIVERY RISK
# ==========================================

shipping_risk = pd.crosstab(
    df['Shipping Mode'],
    df['Late_delivery_risk']
)

print(shipping_risk)

# Plot
shipping_risk.plot(
    kind='bar',
    figsize=(10,6)
)

plt.title("Shipping Mode vs Late Delivery Risk")
plt.xlabel("Shipping Mode")
plt.ylabel("Count")

plt.show()   


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# MARKET VS PROFIT ANALYSIS
# ==========================================

market_profit = df.groupby(
    'Market'
)['Order Profit Per Order'].sum().sort_values(
    ascending=False
)

print(market_profit)

# Plot
plt.figure(figsize=(12,6))

market_profit.plot(kind='bar')

plt.title("Market vs Profit")
plt.xlabel("Market")
plt.ylabel("Profit")

plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# SALES TREND ANALYSIS
# ==========================================

# Convert date column
df['order date (DateOrders)'] = pd.to_datetime(
    df['order date (DateOrders)']
)

# Extract year-month
df['Month'] = df['order date (DateOrders)'].dt.to_period('M')

# Monthly order count
monthly_orders = df.groupby('Month')['Order Id'].count()

print(monthly_orders)

# Plot
plt.figure(figsize=(14,6))

monthly_orders.plot()

plt.title("Monthly Order Trend")
plt.xlabel("Month")
plt.ylabel("Number of Orders")

plt.show() 


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# CUSTOMER SEGMENT VS SHIPPING MODE
# ==========================================

segment_shipping = pd.crosstab(
    df['Customer Segment'],
    df['Shipping Mode']
)

print(segment_shipping)

# Plot
segment_shipping.plot(
    kind='bar',
    figsize=(12,6)
)

plt.title("Customer Segment vs Shipping Mode")
plt.xlabel("Customer Segment")
plt.ylabel("Count")

plt.show()   



import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# STATE-WISE PROFIT ANALYSIS
# ==========================================

state_profit = df.groupby(
    'Order State'
)['Order Profit Per Order'].sum().sort_values(
    ascending=False
).head(15)

print(state_profit)

# Plot
plt.figure(figsize=(14,7))

state_profit.plot(kind='bar')

plt.title("Top 15 States by Profit")
plt.xlabel("State")
plt.ylabel("Profit")

plt.show()  


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# LOSS-MAKING PRODUCTS ANALYSIS
# ==========================================

loss_products = df.groupby(
    'Product Name'
)['Order Profit Per Order'].sum().sort_values(
    ascending=True
).head(10)

print(loss_products)

# Plot
plt.figure(figsize=(12,6))

loss_products.plot(kind='bar')

plt.title("Top 10 Loss-Making Products")
plt.xlabel("Product Name")
plt.ylabel("Profit Loss")

plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    r"C:\Users\DELL\Desktop\New folder\DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Data Cleaning
df.drop('Product Description', axis=1, inplace=True)

df['Customer Lname'] = df['Customer Lname'].fillna('Unknown')

df['Customer Zipcode'] = df['Customer Zipcode'].fillna(0)

df['Order Zipcode'] = df['Order Zipcode'].fillna(0)

# ==========================================
# PRODUCT DEMAND ANALYSIS
# ==========================================

product_demand = df.groupby(
    'Product Name'
)['Order Item Quantity'].sum().sort_values(
    ascending=False
).head(15)

print(product_demand)

# Plot
plt.figure(figsize=(14,7))

product_demand.plot(kind='bar')

plt.title("Top 15 Most Demanded Products")
plt.xlabel("Product Name")
plt.ylabel("Quantity Ordered")

plt.show() 