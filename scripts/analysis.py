"""Category and discount-band analysis from data/weekly_sales.csv."""
import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "weekly_sales.csv")
df["Selling Price"] = df["MRP (INR)"] * (1 - df["Discount %"])
df["Revenue"] = df["Selling Price"] * df["Units Sold"]
df["Gross Margin"] = df["Revenue"] - df["Unit Cost (INR)"] * df["Units Sold"]

cat = df.groupby("Category")[["Units Sold", "Revenue", "Gross Margin"]].sum()
cat["Gross Margin %"] = cat["Gross Margin"] / cat["Revenue"] * 100
print(cat.round(1).to_string(), "\n")

band = df.groupby("Discount Band").agg(Rows=("SKU", "size"), AvgUnits=("Units Sold", "mean"),
                                       Revenue=("Revenue", "sum"), Margin=("Gross Margin", "sum"))
band["Margin %"] = band["Margin"] / band["Revenue"] * 100
band["Margin per SKU-week"] = band["Margin"] / band["Rows"]
print(band.round(1).to_string())
