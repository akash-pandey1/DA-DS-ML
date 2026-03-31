# Visualization Steps — Store Sales Data
# Using Seaborn and Matplotlib
# Run this AFTER data_cleaning_simple.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ── Load clean data ───────────────────────────────────────────────
df = pd.read_csv("store_sales_clean.csv", parse_dates=["order_date"])
df["year"]        = df["order_date"].dt.year
df["month"]       = df["order_date"].dt.month_name()
df["month_num"]   = df["order_date"].dt.month
df["day_of_week"] = df["order_date"].dt.day_name()
df["year_month"]  = df["order_date"].dt.to_period("M").astype(str)

# ── Global style ──────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.dpi"]      = 120
plt.rcParams["axes.titlesize"]  = 13
plt.rcParams["axes.labelsize"]  = 11


# ═════════════════════════════════════════════════════════════════
# STEP 1 — Distribution of Total Revenue (Histogram)
#
# Shows the spread of order values.
# Are most orders small or large?
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 5))
sns.histplot(df["total_revenue"], bins=30, kde=True, color="steelblue")
plt.title("Step 1 — Distribution of Total Revenue")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("plot_01_revenue_distribution.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 2 — Distribution of Unit Price (Histogram)
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 5))
sns.histplot(df["unit_price"], bins=30, kde=True, color="coral")
plt.title("Step 2 — Distribution of Unit Price")
plt.xlabel("Unit Price ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("plot_02_unit_price_distribution.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 3 — Distribution of Quantity Ordered (Histogram)
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 5))
sns.histplot(df["quantity"], bins=20, kde=True, color="mediumseagreen")
plt.title("Step 3 — Distribution of Quantity Ordered")
plt.xlabel("Quantity")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("plot_03_quantity_distribution.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 4 — All Numeric Columns Side by Side (Box Plots)
#
# Box plots show median, spread, and outliers at a glance.
# ═════════════════════════════════════════════════════════════════

fig, axes = plt.subplots(1, 4, figsize=(16, 5))
cols  = ["unit_price", "quantity", "discount_pct", "total_revenue"]
colors = ["steelblue", "coral", "mediumseagreen", "mediumpurple"]

for ax, col, color in zip(axes, cols, colors):
    sns.boxplot(y=df[col], ax=ax, color=color)
    ax.set_title(col.replace("_", " ").title())
    ax.set_xlabel("")

plt.suptitle("Step 4 — Box Plots of All Numeric Columns", fontsize=13, y=1.02)
plt.tight_layout()
plt.savefig("plot_04_boxplots.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 5 — Number of Orders per Category (Bar Chart)
# ═════════════════════════════════════════════════════════════════

order_counts = df["category"].value_counts().reset_index()
order_counts.columns = ["category", "count"]

plt.figure(figsize=(10, 5))
sns.barplot(data=order_counts, x="category", y="count", palette="muted")
plt.title("Step 5 — Number of Orders per Category")
plt.xlabel("Category")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("plot_05_orders_per_category.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 6 — Total Revenue per Category (Bar Chart)
# ═════════════════════════════════════════════════════════════════

rev_by_cat = df.groupby("category")["total_revenue"].sum().reset_index()
rev_by_cat = rev_by_cat.sort_values("total_revenue", ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(data=rev_by_cat, x="category", y="total_revenue", palette="Blues_d")
plt.title("Step 6 — Total Revenue per Category")
plt.xlabel("Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("plot_06_revenue_per_category.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 7 — Average Revenue per Category (Bar Chart)
# ═════════════════════════════════════════════════════════════════

avg_by_cat = df.groupby("category")["total_revenue"].mean().reset_index()
avg_by_cat = avg_by_cat.sort_values("total_revenue", ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(data=avg_by_cat, x="category", y="total_revenue", palette="Oranges_d")
plt.title("Step 7 — Average Revenue per Category")
plt.xlabel("Category")
plt.ylabel("Average Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("plot_07_avg_revenue_per_category.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 8 — Order Status Breakdown (Count Plot)
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="order_status",
              order=df["order_status"].value_counts().index,
              palette="Set2")
plt.title("Step 8 — Orders by Status")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("plot_08_order_status.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 9 — Payment Method Breakdown (Count Plot)
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="payment_method",
              order=df["payment_method"].value_counts().index,
              palette="Set3")
plt.title("Step 9 — Orders by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("plot_09_payment_method.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 10 — Revenue by Payment Method (Bar Chart)
# ═════════════════════════════════════════════════════════════════

rev_by_pay = df.groupby("payment_method")["total_revenue"].sum().reset_index()
rev_by_pay = rev_by_pay.sort_values("total_revenue", ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(data=rev_by_pay, x="payment_method", y="total_revenue", palette="Purples_d")
plt.title("Step 10 — Total Revenue by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("plot_10_revenue_by_payment.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 11 — Monthly Revenue Trend (Line Chart)
#
# Shows how revenue grows or drops month by month.
# ═════════════════════════════════════════════════════════════════

monthly = (df.groupby("year_month")["total_revenue"]
             .sum()
             .reset_index()
             .sort_values("year_month"))

plt.figure(figsize=(14, 5))
plt.plot(monthly["year_month"], monthly["total_revenue"],
         marker="o", linewidth=2, color="steelblue")
plt.xticks(rotation=90, fontsize=7)
plt.title("Step 11 — Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("plot_11_monthly_revenue.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 12 — Yearly Revenue (Bar Chart)
# ═════════════════════════════════════════════════════════════════

yearly = df.groupby("year")["total_revenue"].sum().reset_index()

plt.figure(figsize=(8, 5))
sns.barplot(data=yearly, x="year", y="total_revenue", palette="Blues_d")
plt.title("Step 12 — Total Revenue by Year")
plt.xlabel("Year")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("plot_12_yearly_revenue.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 13 — Orders by Day of Week (Bar Chart)
#
# Which day gets the most orders?
# ═════════════════════════════════════════════════════════════════

day_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
day_counts = df["day_of_week"].value_counts().reindex(day_order).reset_index()
day_counts.columns = ["day", "count"]

plt.figure(figsize=(9, 5))
sns.barplot(data=day_counts, x="day", y="count", palette="coolwarm")
plt.title("Step 13 — Orders by Day of the Week")
plt.xlabel("Day")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("plot_13_orders_by_day.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 14 — Revenue by Category and Year (Grouped Bar Chart)
#
# Compare how each category performed across years.
# ═════════════════════════════════════════════════════════════════

cat_year = df.groupby(["year","category"])["total_revenue"].sum().reset_index()

plt.figure(figsize=(12, 6))
sns.barplot(data=cat_year, x="category", y="total_revenue",
            hue="year", palette="tab10")
plt.title("Step 14 — Revenue by Category and Year")
plt.xlabel("Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.legend(title="Year", bbox_to_anchor=(1.01, 1))
plt.tight_layout()
plt.savefig("plot_14_revenue_category_year.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 15 — Revenue Distribution per Category (Box Plot)
#
# Shows the spread of order values inside each category.
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x="category", y="total_revenue", palette="Set2")
plt.title("Step 15 — Revenue Spread per Category")
plt.xlabel("Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("plot_15_revenue_boxplot_category.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 16 — Unit Price vs Total Revenue (Scatter Plot)
#
# Do higher-priced items always bring more revenue?
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="unit_price", y="total_revenue",
                hue="category", alpha=0.7, s=60)
plt.title("Step 16 — Unit Price vs Total Revenue")
plt.xlabel("Unit Price ($)")
plt.ylabel("Total Revenue ($)")
plt.legend(bbox_to_anchor=(1.01, 1), title="Category")
plt.tight_layout()
plt.savefig("plot_16_price_vs_revenue.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 17 — Quantity vs Total Revenue (Scatter Plot)
#
# Do bigger quantities always lead to more revenue?
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="quantity", y="total_revenue",
                hue="category", alpha=0.7, s=60)
plt.title("Step 17 — Quantity vs Total Revenue")
plt.xlabel("Quantity")
plt.ylabel("Total Revenue ($)")
plt.legend(bbox_to_anchor=(1.01, 1), title="Category")
plt.tight_layout()
plt.savefig("plot_17_quantity_vs_revenue.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 18 — Discount % vs Total Revenue (Scatter Plot)
#
# Does giving a bigger discount reduce revenue?
# ═════════════════════════════════════════════════════════════════

plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="discount_pct", y="total_revenue",
                hue="order_status", alpha=0.7, s=60)
plt.title("Step 18 — Discount % vs Total Revenue")
plt.xlabel("Discount (%)")
plt.ylabel("Total Revenue ($)")
plt.legend(bbox_to_anchor=(1.01, 1), title="Status")
plt.tight_layout()
plt.savefig("plot_18_discount_vs_revenue.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 19 — Correlation Heatmap
#
# Shows how strongly each numeric column is
# related to every other numeric column.
# ═════════════════════════════════════════════════════════════════

corr = df[["unit_price","quantity","discount_pct","total_revenue"]].corr()

plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            vmin=-1, vmax=1, linewidths=0.5, square=True)
plt.title("Step 19 — Correlation Heatmap")
plt.tight_layout()
plt.savefig("plot_19_correlation_heatmap.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 20 — Average Discount per Category (Bar Chart)
# ═════════════════════════════════════════════════════════════════

avg_disc = df.groupby("category")["discount_pct"].mean().reset_index()
avg_disc = avg_disc.sort_values("discount_pct", ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(data=avg_disc, x="category", y="discount_pct", palette="Reds_d")
plt.title("Step 20 — Average Discount % per Category")
plt.xlabel("Category")
plt.ylabel("Average Discount (%)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("plot_20_avg_discount_category.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 21 — Revenue Heatmap: Category × Order Status
#
# Which category + status combination earns the most?
# ═════════════════════════════════════════════════════════════════

pivot = df.pivot_table(values="total_revenue",
                       index="order_status",
                       columns="category",
                       aggfunc="sum",
                       fill_value=0)

plt.figure(figsize=(12, 5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu", linewidths=0.5)
plt.title("Step 21 — Revenue Heatmap: Category × Order Status")
plt.tight_layout()
plt.savefig("plot_21_heatmap_category_status.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 22 — Revenue Heatmap: Payment Method × Order Status
# ═════════════════════════════════════════════════════════════════

pivot2 = df.pivot_table(values="total_revenue",
                        index="order_status",
                        columns="payment_method",
                        aggfunc="sum",
                        fill_value=0)

plt.figure(figsize=(10, 5))
sns.heatmap(pivot2, annot=True, fmt=".0f", cmap="Blues", linewidths=0.5)
plt.title("Step 22 — Revenue Heatmap: Payment × Order Status")
plt.tight_layout()
plt.savefig("plot_22_heatmap_payment_status.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 23 — Pair Plot of All Numeric Columns
#
# Shows relationship between every pair of numeric columns
# at once. Diagonal = distribution. Others = scatter.
# ═════════════════════════════════════════════════════════════════

sns.pairplot(df[["unit_price","quantity","discount_pct","total_revenue","category"]],
             hue="category", plot_kws={"alpha": 0.5}, height=2.5)
plt.suptitle("Step 23 — Pair Plot of Numeric Columns", y=1.01)
plt.savefig("plot_23_pairplot.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 24 — Revenue by Month Name (Bar Chart)
#
# Which month of the year consistently earns the most?
# ═════════════════════════════════════════════════════════════════

month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]

monthly_avg = df.groupby("month")["total_revenue"].sum().reindex(month_order).reset_index()
monthly_avg.columns = ["month","total_revenue"]

plt.figure(figsize=(12, 5))
sns.barplot(data=monthly_avg, x="month", y="total_revenue", palette="coolwarm")
plt.title("Step 24 — Total Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plot_24_revenue_by_month.png")
plt.show()


# ═════════════════════════════════════════════════════════════════
# STEP 25 — Category Share of Total Orders (Pie Chart)
# ═════════════════════════════════════════════════════════════════

cat_counts = df["category"].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(cat_counts.values,
        labels=cat_counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=sns.color_palette("Set2", len(cat_counts)))
plt.title("Step 25 — Share of Orders by Category")
plt.tight_layout()
plt.savefig("plot_25_category_pie.png")
plt.show()

print("\nAll 25 plots saved as PNG files.")
