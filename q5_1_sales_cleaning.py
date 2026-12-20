# Name: sazia parveen
# Roll Number: RU-25-11319
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", None)

data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                   1011, 1012, 1013, 1014, 1015, 1003, 1010],     # last 2 = duplicates
    "Date":       pd.to_datetime(["2026-01-05", "2026-01-12", "2026-01-18", "2026-02-02",
                                  "2026-02-09", "2026-02-15", "2026-03-01", "2026-03-07",
                                  "2026-03-14", "2026-03-21", "2026-04-02", "2026-04-09",
                                  "2026-04-16", "2026-04-23", "2026-04-30",
                                  "2026-01-18", "2026-03-21"]),
    "Region":     ["North", "South", "East", "West", "North", np.nan, "East", "West",
                   "South", "North", "East", "South", "West", "North", "East",
                   "East", "North"],
    "Category":   ["Electronics", "Furniture", "Electronics", "Clothing", "Furniture",
                   "Clothing", "Electronics", np.nan, "Clothing", "Electronics",
                   "Furniture", "Electronics", "Clothing", "Furniture", "Electronics",
                   "Electronics", "Electronics"],
    "Product":    ["Laptop", "Chair", "Phone", "Jacket", "Desk", "Shirt", "Tablet",
                   "Jeans", "Shoes", "Monitor", "Sofa", "Camera", "Dress", "Shelf",
                   "Speaker", "Phone", "Monitor"],
    "Units_Sold": [5, 12, 8, np.nan, 4, 20, 6, 15, 10, 7, 3, np.nan, 18, 9, 11, 8, 7],
    "Unit_Price": [55000, 3500, 22000, 4500, 12000, 1200, 30000, 2500, np.nan,
                   15000, 28000, 40000, 3200, 6500, 5000, 22000, 15000],
}
df = pd.DataFrame(data)

print("===== RAW DATA =====")
print(df)
print("\nMissing values per column:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---- Cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

print("\n===== CLEANED DATA =====")
print(df)

# ---- Total_Sales via Series arithmetic ----
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# Data alignment demo
s1 = pd.Series([100, 200, 300], index=["a", "b", "c"])
s2 = pd.Series([10, 20, 30], index=["b", "c", "d"])
print("\nSeries alignment (s1 + s2):\n", s1 + s2)

# ---- loc / iloc ----
print("\nloc: Electronics orders with Total_Sales > 100000")
print(df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 100000),
             ["Order_ID", "Product", "Total_Sales"]])
print("\niloc: first 3 rows, columns 0-3")
print(df.iloc[:3, :4])

# ---- Grouped summaries ----
print("\nSummary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\ndescribe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())