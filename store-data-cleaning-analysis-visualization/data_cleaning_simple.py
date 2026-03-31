# Data Cleaning Steps — store_sales_dirty.json
# Simple & Beginner Friendly

import pandas as pd
import numpy as np
import json
import re


print(df.shape)       # how many rows and columns
print(df.dtypes)      # what type each column is
print(df.head(5))     # first 5 rows


# ─────────────────────────────────────────
# STEP 2 — See how many values are missing
# ─────────────────────────────────────────

print(df.isnull().sum())


# ─────────────────────────────────────────
# STEP 3 — Replace fake "missing" values with real NaN
#
# Some missing values are hidden as strings like
# "N/A", "NULL", "???", "##ERROR##", "--" etc.
# Replace them all with np.nan so pandas can see them.
# ─────────────────────────────────────────

JUNK = ["", " ", "N/A", "NULL", "nan", "NaN", "null",
        "?", "???", "---", "UNKNOWN", "#REF!", "##ERROR##",
        "none", "None", "undefined", "n/a"]

df = df.replace(JUNK, np.nan)

print(df.isnull().sum())   # missing count goes up — good, these were hidden before


# ─────────────────────────────────────────
# STEP 4 — Fix wrong types in text columns
#
# customer_name, category, order_status, payment_method
# should only contain text (strings).
# Some rows have numbers like 123 or True/False instead.
# Replace those with NaN.
# ─────────────────────────────────────────

text_columns = ["customer_name", "category", "order_status", "payment_method"]

for col in text_columns:
    df[col] = df[col].apply(lambda x: np.nan if not isinstance(x, str) else x)


# ─────────────────────────────────────────
# STEP 5 — Clean the numeric columns
#
# unit_price, quantity, discount_pct, total_revenue
# should be numbers but some values look like:
#   "$466.76"  →  466.76
#   "~57"      →  57
#   "16USD"    →  16
#   "76%"      →  76
# Strip those symbols and convert to float.
# ─────────────────────────────────────────

def clean_number(value):
    if pd.isna(value):
        return np.nan
    s = str(value).strip()
    s = s.replace("$", "")     # remove dollar sign
    s = s.replace("~", "")     # remove tilde
    s = s.replace("%", "")     # remove percent sign
    s = s.replace("USD", "")   # remove USD text
    s = s.strip()
    try:
        return float(s)
    except:
        return np.nan           # anything still not a number → NaN

df["unit_price"]    = df["unit_price"].apply(clean_number)
df["quantity"]      = df["quantity"].apply(clean_number)
df["discount_pct"]  = df["discount_pct"].apply(clean_number)
df["total_revenue"] = df["total_revenue"].apply(clean_number)

print(df[["unit_price", "quantity", "discount_pct", "total_revenue"]].dtypes)
print(df[["unit_price", "quantity", "discount_pct", "total_revenue"]].isnull().sum())


# ─────────────────────────────────────────
# STEP 6 — Clean the date column
#
# order_date should look like "2023-06-15"
# Bad values found: "DD/MM/YYYY", "32/13/2023",
#                   "not a date", "INVALID", "00-00-0000"
# Keep only dates that match YYYY-MM-DD format.
# Replace everything else with NaN, then parse.
# ─────────────────────────────────────────

# Keep only dates that match the pattern YYYY-MM-DD
df["order_date"] = df["order_date"].where(
    df["order_date"].astype(str).str.match(r"^\d{4}-\d{2}-\d{2}$"),
    other=np.nan
)

# Convert text dates to real datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print(df["order_date"].dtype)          # should be datetime64
print(df["order_date"].isnull().sum()) # rows with bad dates


# ─────────────────────────────────────────
# STEP 7 — Remove invalid category values
#
# category, order_status, payment_method should only
# contain known valid values.
# Anything else (leftover junk) becomes NaN.
# ─────────────────────────────────────────

valid_categories = ["Electronics", "Clothing", "Furniture", "Toys",
                    "Sports", "Books", "Grocery", "Cosmetics"]

valid_statuses   = ["Completed", "Pending", "Cancelled",
                    "Refunded", "Processing", "Failed"]

valid_payments   = ["Cash", "Credit Card", "Debit Card",
                    "PayPal", "Gift Card"]

df["category"]       = df["category"].where(df["category"].isin(valid_categories),       np.nan)
df["order_status"]   = df["order_status"].where(df["order_status"].isin(valid_statuses), np.nan)
df["payment_method"] = df["payment_method"].where(df["payment_method"].isin(valid_payments), np.nan)


# ─────────────────────────────────────────
# STEP 8 — Fill in the missing values
#
# Now that everything dirty is NaN, fill the gaps.
#   Numeric columns  → fill with median
#   Category columns → fill with most common value (mode)
#   Dates            → fill with most common date
#   Names            → fill with "Unknown"
# ─────────────────────────────────────────

# Numeric — fill with median
df["unit_price"]    = df["unit_price"].fillna(df["unit_price"].median())
df["quantity"]      = df["quantity"].fillna(df["quantity"].median())
df["discount_pct"]  = df["discount_pct"].fillna(0)
df["total_revenue"] = df["total_revenue"].fillna(df["total_revenue"].median())

# Dates — fill with most common date
df["order_date"] = df["order_date"].fillna(df["order_date"].mode()[0])

# Categories — fill with most common value
df["category"]       = df["category"].fillna(df["category"].mode()[0])
df["order_status"]   = df["order_status"].fillna(df["order_status"].mode()[0])
df["payment_method"] = df["payment_method"].fillna(df["payment_method"].mode()[0])

# Names — fill with placeholder
df["customer_name"] = df["customer_name"].fillna("Unknown Customer")

# Check — all should be 0 now
print(df.isnull().sum())


# ─────────────────────────────────────────
# STEP 9 — Set correct data types
#
# Tell pandas what each column actually is.
# ─────────────────────────────────────────

df["quantity"]      = df["quantity"].astype(int)
df["unit_price"]    = df["unit_price"].astype(float)
df["discount_pct"]  = df["discount_pct"].astype(float)
df["total_revenue"] = df["total_revenue"].astype(float)

print(df.dtypes)


# ─────────────────────────────────────────
# STEP 10 — Remove duplicate rows
# ─────────────────────────────────────────

print("Duplicates before:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)

print("Duplicates after:", df.duplicated().sum())
print("Rows remaining:", len(df))


# ─────────────────────────────────────────
# STEP 11 — Check for outliers in numeric columns
#
# Use IQR method:
# Any value too far above Q3 or too far below Q1
# is considered an outlier.
# We clip (cap) them instead of deleting rows.
# ─────────────────────────────────────────

for col in ["unit_price", "quantity", "discount_pct", "total_revenue"]:
    Q1  = df[col].quantile(0.25)
    Q3  = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]
    print(f"{col}: {len(outliers)} outliers capped to [{lower:.1f} – {upper:.1f}]")

    df[col] = df[col].clip(lower=lower, upper=upper)


# ─────────────────────────────────────────
# STEP 12 — Final check
# ─────────────────────────────────────────

print("\n===== CLEAN DATA SUMMARY =====")
print(f"Rows           : {len(df)}")
print(f"Columns        : {len(df.columns)}")
print(f"Missing values : {df.isnull().sum().sum()}")
print(f"Date range     : {df['order_date'].min().date()} to {df['order_date'].max().date()}")
print(f"Total revenue  : ${df['total_revenue'].sum():,.2f}")
print("\n", df.dtypes)
print("\n", df.describe().round(2))


# ─────────────────────────────────────────
# STEP 13 — Save the clean data
# ─────────────────────────────────────────

df.to_csv("store_sales_clean.csv", index=False)
print("Saved as store_sales_clean.csv")
