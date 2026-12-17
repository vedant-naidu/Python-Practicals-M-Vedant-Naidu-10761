# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 5
# Question    : 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

columns = ["Order_ID", "Date", "Region", "Category", "Product",
           "Units_Sold", "Unit_Price"]
data = [
    [1001, "2026-01-05", "North", "Electronics", "Mouse", 10, 500],
    [1002, "2026-01-08", "South", "Stationery", "Notebook", 50, 60],
    [1003, "2026-01-12", "East", "Electronics", "Keyboard", np.nan, 900],
    [1004, "2026-01-15", "West", "Furniture", "Chair", 4, 2500],
    [1005, "2026-01-20", "North", "Stationery", "Pen", 100, 10],
    [1006, "2026-02-02", "South", "Electronics", "Headphones", 8, np.nan],
    [1007, "2026-02-06", np.nan, "Furniture", "Table", 3, 4500],
    [1008, "2026-02-11", "West", "Electronics", "Mouse", 15, 500],
    [1009, "2026-02-18", "North", np.nan, "Chair", 6, 2500],
    [1010, "2026-02-25", "South", "Stationery", "Pen", np.nan, 10],
    [1011, "2026-03-03", "East", "Furniture", "Table", 2, 4500],
    [1012, "2026-03-09", "North", "Electronics", "Keyboard", 7, 900],
    [1013, "2026-03-14", "West", "Stationery", "Notebook", 40, 60],
    [1014, "2026-03-21", "South", "Furniture", "Chair", 5, np.nan],
    [1015, "2026-03-27", "East", "Electronics", "Headphones", 9, 1500],
]
df = pd.DataFrame(data, columns=columns)

# Add 2 duplicate rows
df = pd.concat([df, df.iloc[[1, 7]]], ignore_index=True)
print("Original data:\n", df)
print("\nMissing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# Impute: median for numbers, mode for text
for column in ["Units_Sold", "Unit_Price"]:
    df[column] = df[column].fillna(df[column].median())
for column in ["Region", "Category"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic (aligned on the index)
df["Total_Sales"] = df["Units_Sold"].mul(df["Unit_Price"])
print("\nCleaned data:\n", df)

# Filtering with loc and iloc
print("\nSales above 5000 (loc):\n",
      df.loc[df["Total_Sales"] > 5000, ["Order_ID", "Region", "Product", "Total_Sales"]])
print("\nFirst 5 rows, first 4 columns (iloc):\n", df.iloc[0:5, 0:4])

# Grouped summaries
for column in ["Region", "Category"]:
    print(f"\nSummary by {column}:\n",
          df.groupby(column)["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescriptive statistics:\n", df.describe())