import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# STEP 1: CREATE SYNTHETIC DATA
# -------------------------------
np.random.seed(42)

dates = pd.date_range(start="2024-01-01", periods=100)

categories = ["Food", "Travel", "Rent", "Shopping", "Bills", "Entertainment"]
types = ["Expense", "Income"]

data = {
    "Date": np.random.choice(dates, 200),
    "Category": np.random.choice(categories, 200),
    "Amount": np.random.randint(100, 5000, 200),
    "Type": np.random.choice(types, 200, p=[0.8, 0.2])
}

df = pd.DataFrame(data)

# Save raw data
df.to_csv("data/expenses.csv", index=False)

print("✅ Synthetic Data Created")

# -------------------------------
# STEP 2: DATA CLEANING
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'])
df['Category'] = df['Category'].str.title()
df['Type'] = df['Type'].str.title()

df['Month'] = df['Date'].dt.month_name()
df['Weekday'] = df['Date'].dt.day_name()

print("✅ Data Cleaned")

# -------------------------------
# STEP 3: ANALYSIS
# -------------------------------
expense_df = df[df['Type'] == "Expense"]

category_sum = expense_df.groupby("Category")["Amount"].sum()
monthly_sum = expense_df.groupby(df['Date'].dt.month)["Amount"].sum()

print("\n📊 Category-wise Spending:")
print(category_sum)

# -------------------------------
# STEP 4: VISUALIZATION
# -------------------------------

# Bar Chart
plt.figure(figsize=(8,5))
sns.barplot(x=category_sum.index, y=category_sum.values)
plt.title("Category-wise Expense")
plt.xticks(rotation=45)
plt.savefig("outputs/category_bar.png")
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
plt.pie(category_sum, labels=category_sum.index, autopct="%1.1f%%")
plt.title("Expense Distribution")
plt.savefig("outputs/pie_chart.png")
plt.show()

# Monthly Trend
plt.figure(figsize=(8,5))
monthly_sum.plot(marker='o')
plt.title("Monthly Expense Trend")
plt.savefig("outputs/monthly_trend.png")
plt.show()

print("✅ Charts Saved in outputs/")

# -------------------------------
# STEP 5: INSIGHTS
# -------------------------------
highest_category = category_sum.idxmax()

print(f"\n💡 Insight: Highest spending is in {highest_category}")