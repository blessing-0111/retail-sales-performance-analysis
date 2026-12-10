import pandas as pd

data = {
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10", "2026-01-11", "2026-01-12"],
    "Product": ["Laptop", "Phone", "Mouse", "Keyboard", "Laptop", "Phone", "Mouse", "Keyboard", "Laptop", "Phone", "Mouse", "Keyboard"],
    "Category": ["Electronics", "Electronics", "Accessories", "Accessories", "Electronics", "Electronics", "Accessories", "Accessories", "Electronics", "Electronics", "Accessories", "Accessories"],
    "Region": ["Lagos", "Abuja", "Lagos", "Kano", "Abuja", "Lagos", "Abuja", "Lagos", "Kano", "Kano", "Lagos", "Abuja"],
    "Units_Sold": [2, 3, 5, 4, 1, 4, 8, 6, 2, 2, 10, 5],
    "Unit_Price": [450000, 220000, 8000, 15000, 450000, 220000, 8000, 15000, 450000, 220000, 8000, 15000],
    "Revenue": [900000, 660000, 40000, 60000, 450000, 880000, 64000, 90000, 900000, 440000, 80000, 75000]}

df = pd.DataFrame(data)

print(df)
print("\nDataset Information:")
print(df.info())

print("\nBasic Statistics:")
print(df.describe())

product_revenue = df.groupby("Product")["Revenue"].sum()

print("Revenue by Product:")
print(product_revenue)

region_revenue = df.groupby("Region")["Revenue"].sum()

print("Revenue by Region:")
print(region_revenue)

category_revenue = df.groupby("Category")["Revenue"].sum()

print("Revenue by Category:")
print(category_revenue)

region_units = df.groupby("Region")["Units_Sold"].sum()

print("Units Sold by Region:")
print(region_units)

average_revenue = df["Revenue"].mean()

print("Average Revenue:", average_revenue)
print("Highest Revenue:", df["Revenue"].max())
print("Lowest Revenue:", df["Revenue"].min())

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month_name()

monthly_revenue = df.groupby("Month")["Revenue"].sum()

print("Monthly Revenue:")
print(monthly_revenue)

product_revenue = df.groupby("Product")["Revenue"].sum()

total_revenue = df["Revenue"].sum()

percentage = (product_revenue / total_revenue) * 100

print("Percentage Revenue by Product:")
print(percentage)

print("===== RETAIL SALES PERFORMANCE REPORT =====")

print("\nTotal Revenue:")
print(df["Revenue"].sum())

print("\nTotal Units Sold:")
print(df["Units_Sold"].sum())

print("\nAverage Revenue:")
print(df["Revenue"].mean())

print("\nRevenue by Product:")
print(df.groupby("Product")["Revenue"].sum())

print("\nRevenue by Region:")
print(df.groupby("Region")["Revenue"].sum())

print("Revenue by Category:")
print(df.groupby("Category")["Revenue"].sum())

print("\nUnits Sold by Product:")
print(df.groupby("Product")["Units_Sold"].sum())

average_revenue = df["Revenue"].mean()

above_average = df[df["Revenue"]> average_revenue]

print("Average Revenue:", average_revenue)
print("\nAbove Average Sales:")
print(above_average)

high_value_sales = df[df["Revenue"] >= 500000]

print("High-Value Transaction:")
print(high_value_sales)

print("\nNumber of High-Value Transactions:")
print(len(high_value_sales))