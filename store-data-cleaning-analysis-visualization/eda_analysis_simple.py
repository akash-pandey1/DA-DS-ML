# EDA — Analyse Clean Sales Data Step by Step
# Run this AFTER data_cleaning_simple.py

import pandas as pd
import numpy as np

# Load the clean data
df = pd.read_csv("store_sales_clean.csv", parse_dates=["order_date"])


# ─────────────────────────────────────────
# STEP 1 — Get a basic feel for the data
# ─────────────────────────────────────────

print(df.shape)           # how many rows and columns
print(df.dtypes)          # column types
print(df.head(5))         # first 5 rows
print(df.describe())      # min, max, mean, std of numeric columns


# ─────────────────────────────────────────
# STEP 2 — Count unique values per column
#
# Tells you how many distinct values each column has.
# High number = many unique entries (like names)
# Low number  = a few fixed categories (like status)
# ─────────────────────────────────────────

print(df.nunique())

# See the actual unique values for category columns
print(df["category"].unique())
print(df["order_status"].unique())
print(df["payment_method"].unique())


# ─────────────────────────────────────────
# STEP 3 — How many orders per category?
# ─────────────────────────────────────────

print(df["category"].value_counts())

# As percentages
print(df["category"].value_counts(normalize=True).mul(100).round(1))


# ─────────────────────────────────────────
# STEP 4 — How many orders per order status?
# ─────────────────────────────────────────

print(df["order_status"].value_counts())


# ─────────────────────────────────────────
# STEP 5 — How many orders per payment method?
# ─────────────────────────────────────────

print(df["payment_method"].value_counts())


# ─────────────────────────────────────────
# STEP 6 — What is the total and average revenue?
# ─────────────────────────────────────────

print("Total revenue   :", df["total_revenue"].sum().round(2))
print("Average revenue :", df["total_revenue"].mean().round(2))
print("Highest order   :", df["total_revenue"].max())
print("Lowest order    :", df["total_revenue"].min())


# ─────────────────────────────────────────
# STEP 7 — Which category makes the most revenue?
# ─────────────────────────────────────────

revenue_by_category = df.groupby("category")["total_revenue"].sum().sort_values(ascending=False)
print(revenue_by_category)

# Also get average revenue per category
avg_by_category = df.groupby("category")["total_revenue"].mean().round(2).sort_values(ascending=False)
print(avg_by_category)


# ─────────────────────────────────────────
# STEP 8 — Which category has the most orders?
# ─────────────────────────────────────────

orders_by_category = df.groupby("category")["order_id"].count().sort_values(ascending=False)
print(orders_by_category)


# ─────────────────────────────────────────
# STEP 9 — What is the average discount per category?
# ─────────────────────────────────────────

avg_discount = df.groupby("category")["discount_pct"].mean().round(2).sort_values(ascending=False)
print(avg_discount)


# ─────────────────────────────────────────
# STEP 10 — Revenue by order status
#
# How much revenue came from Completed vs Cancelled etc.
# ─────────────────────────────────────────

revenue_by_status = df.groupby("order_status")["total_revenue"].sum().sort_values(ascending=False)
print(revenue_by_status)


# ─────────────────────────────────────────
# STEP 11 — Revenue by payment method
# ─────────────────────────────────────────

revenue_by_payment = df.groupby("payment_method")["total_revenue"].sum().sort_values(ascending=False)
print(revenue_by_payment)


# ─────────────────────────────────────────
# STEP 12 — Monthly revenue trend
#
# How does revenue change month by month?
# ─────────────────────────────────────────

df["year_month"] = df["order_date"].dt.to_period("M")

monthly_revenue = df.groupby("year_month")["total_revenue"].sum()
print(monthly_revenue)

# Which month had the highest revenue?
print("Best month  :", monthly_revenue.idxmax(), "→ $", monthly_revenue.max())
print("Worst month :", monthly_revenue.idxmin(), "→ $", monthly_revenue.min())


# ─────────────────────────────────────────
# STEP 13 — Yearly revenue
# ─────────────────────────────────────────

df["year"] = df["order_date"].dt.year

yearly_revenue = df.groupby("year")["total_revenue"].sum()
print(yearly_revenue)


# ─────────────────────────────────────────
# STEP 14 — Which day of the week has most orders?
# ─────────────────────────────────────────

df["day_of_week"] = df["order_date"].dt.day_name()

orders_by_day = df["day_of_week"].value_counts()
print(orders_by_day)


# ─────────────────────────────────────────
# STEP 15 — Average order quantity per category
# ─────────────────────────────────────────

avg_qty = df.groupby("category")["quantity"].mean().round(2).sort_values(ascending=False)
print(avg_qty)


# ─────────────────────────────────────────
# STEP 16 — Correlation between numeric columns
#
# Tells you if two columns move together.
# Close to  1.0 = strong positive link
# Close to -1.0 = strong negative link
# Close to  0.0 = no link
# ─────────────────────────────────────────

corr = df[["unit_price", "quantity", "discount_pct", "total_revenue"]].corr()
print(corr.round(2))


# ─────────────────────────────────────────
# STEP 17 — Full group summary in one table
#
# For each category: total revenue, avg revenue,
# avg discount, avg quantity, number of orders
# ─────────────────────────────────────────

summary = df.groupby("category").agg(
    total_revenue  = ("total_revenue", "sum"),
    avg_revenue    = ("total_revenue", "mean"),
    avg_discount   = ("discount_pct",  "mean"),
    avg_quantity   = ("quantity",       "mean"),
    num_orders     = ("order_id",       "count")
).round(2).sort_values("total_revenue", ascending=False)

print(summary)


# ─────────────────────────────────────────
# STEP 18 — Find the top 10 highest revenue orders
# ─────────────────────────────────────────

top10 = df.nlargest(10, "total_revenue")[["order_id", "customer_name",
                                           "category", "total_revenue",
                                           "order_status"]]
print(top10)


# ─────────────────────────────────────────
# STEP 19 — Find the bottom 10 lowest revenue orders
# ─────────────────────────────────────────

bottom10 = df.nsmallest(10, "total_revenue")[["order_id", "customer_name",
                                               "category", "total_revenue",
                                               "order_status"]]
print(bottom10)


# ─────────────────────────────────────────
# STEP 20 — How many orders were cancelled or refunded?
# ─────────────────────────────────────────

cancelled = df[df["order_status"] == "Cancelled"]
refunded  = df[df["order_status"] == "Refunded"]

print("Cancelled orders :", len(cancelled))
print("Refunded orders  :", len(refunded))
print("Lost revenue (cancelled) :", cancelled["total_revenue"].sum().round(2))
print("Lost revenue (refunded)  :", refunded["total_revenue"].sum().round(2))


# ─────────────────────────────────────────
# STEP 21 — Revenue lost vs earned
#
# Compare Completed revenue vs Cancelled + Refunded
# ─────────────────────────────────────────

completed_rev  = df[df["order_status"] == "Completed"]["total_revenue"].sum()
cancelled_rev  = df[df["order_status"] == "Cancelled"]["total_revenue"].sum()
refunded_rev   = df[df["order_status"] == "Refunded"]["total_revenue"].sum()

print(f"Earned  (Completed) : ${completed_rev:,.2f}")
print(f"Lost    (Cancelled) : ${cancelled_rev:,.2f}")
print(f"Refunded            : ${refunded_rev:,.2f}")


# ─────────────────────────────────────────
# STEP 22 — Final business summary
# ─────────────────────────────────────────

print("\n======================================")
print("         BUSINESS SUMMARY")
print("======================================")
print(f"Total orders       : {len(df)}")
print(f"Total revenue      : ${df['total_revenue'].sum():,.2f}")
print(f"Average order      : ${df['total_revenue'].mean():,.2f}")
print(f"Best category      : {revenue_by_category.idxmax()}")
print(f"Most used payment  : {df['payment_method'].mode()[0]}")
print(f"Completion rate    : {(df['order_status']=='Completed').mean()*100:.1f}%")
print(f"Cancellation rate  : {(df['order_status']=='Cancelled').mean()*100:.1f}%")
print(f"Avg discount given : {df['discount_pct'].mean():.1f}%")
print(f"Date range         : {df['order_date'].min().date()} → {df['order_date'].max().date()}")
print("======================================")
