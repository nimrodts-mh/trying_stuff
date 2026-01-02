# pandas_starter.py
#numpy #pandas #ifs
import pandas as pd
import matplotlib.pyplot as plt

# 1) Create a small sample dataset and save to CSV
data = {
    "date": ["2024-01-01","2024-01-02","2024-01-03","2024-01-04","2024-01-05"],
    "store": ["A","A","B","B","A"],
    "product": ["apple","banana","apple","banana","apple"],
    "units": [10, 5, 7, None, 12],  # includes a missing value
    "price": [0.5, 0.2, 0.5, 0.2, 0.5]
}
df = pd.DataFrame(data)
df.to_csv("sample_sales.csv", index=False)

# 2) Read CSV into DataFrame
df = pd.read_csv("sample_sales.csv", parse_dates=["date"])

# 3) Inspecting data
print("=== head ===")
print(df.head())
print("\n=== info ===")
print(df.info())
print("\n=== describe ===")
print(df[["units","price"]].describe())

# 4) Simple selection and boolean indexing
print("\n=== store A rows ===")
print(df[df["store"] == "A"])

# 5) Handling missing data
print("\n=== missing before ===\n", df.isna().sum())
df_clean = df.copy()
df_clean["units"] = df_clean["units"].fillna(0)  # or use df.dropna()
print("=== missing after fillna ===\n", df_clean.isna().sum())

# 6) New columns / calculations
df_clean["revenue"] = df_clean["units"] * df_clean["price"]
print("\n=== with revenue ===\n", df_clean)

# 7) GroupBy and aggregation
sales_by_store = df_clean.groupby("store").agg(
    total_units=("units","sum"),
    total_revenue=("revenue","sum"),
    avg_price=("price","mean")
).reset_index()
print("\n=== sales by store ===\n", sales_by_store)

# 8) Pivot table
pivot = df_clean.pivot_table(index="date", columns="store", values="revenue", aggfunc="sum", fill_value=0)
print("\n=== pivot (date x store revenue) ===\n", pivot)

# 9) Merging data example
other = pd.DataFrame({"store": ["A","B"], "city": ["Xtown","Ycity"]})
merged = pd.merge(df_clean, other, on="store", how="left")
print("\n=== merged sample ===\n", merged)

# 10) Basic plotting (requires matplotlib)
pivot.plot(kind="bar", stacked=False, title="Revenue by date and store")
plt.tight_layout()
plt.savefig("sales_plot.png")
print("\nSaved plot to sales_plot.png")