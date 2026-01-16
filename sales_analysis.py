# ==============================
# STEP 1: Import Required Libraries
# ==============================
import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# STEP 2: Load the Dataset
# ==============================
df = pd.read_excel("sales_data.xlsx")

# ==============================
# STEP 3: Add OrderDate Column (for Time Series Analysis)
# ==============================
df['OrderDate'] = pd.date_range(
    start='2023-01-01',
    periods=len(df),
    freq='D'
)

df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# ==============================
# STEP 4: Monthly Sales Trend (Line Chart)
# ==============================
df['Month'] = df['OrderDate'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.close()

# ==============================
# STEP 5: Quarterly Sales Trend (Line Chart)
# ==============================
df['Quarter'] = df['OrderDate'].dt.to_period('Q')

quarterly_sales = df.groupby('Quarter')['Sales'].sum()

plt.figure()
quarterly_sales.plot()
plt.title("Quarterly Sales Trend")
plt.xlabel("Quarter")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("quarterly_sales_trend.png")
plt.close()

# ==============================
# STEP 6: Sales by Category (Bar Chart)
# ==============================
category_sales = df.groupby('Category')['Sales'].sum()

plt.figure()
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("category_sales_bar.png")
plt.close()

# ==============================
# STEP 7: Sales Share by Ship Mode (Pie Chart)
# ==============================
shipmode_sales = df.groupby('ShipMode')['Sales'].sum()

plt.figure()
shipmode_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Share by Ship Mode")
plt.ylabel("")
plt.tight_layout()
plt.savefig("shipmode_sales_pie.png")
plt.close()

# ==============================
# STEP 8: Export Summary Report
# ==============================
summary = f"""
SALES DATA ANALYSIS SUMMARY

Total Orders: {len(df)}
Total Sales: {df['Sales'].sum():.2f}
Total Profit: {df['Profit'].sum():.2f}

Top Category by Sales:
{category_sales.idxmax()} ({category_sales.max():.2f})

Most Used Ship Mode:
{shipmode_sales.idxmax()}
"""

with open("sales_summary.txt", "w") as file:
    file.write(summary)

print("Project completed successfully!")
print("Charts saved as PNG files.")
print("Summary exported as sales_summary.txt")
