"""Analytics Report & Insights Documentation project."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "retail_sales.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA, parse_dates=["order_date"])
    print("Dataset shape:", df.shape)
    print("\nData types:\n", df.dtypes)
    print("\nMissing values:\n", df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())

    df = df.drop_duplicates().copy()
    for col in ["quantity", "unit_price", "discount_pct"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["order_date", "region", "sales_channel", "product",
                           "category", "quantity", "unit_price", "discount_pct"])
    df = df[(df["quantity"] > 0) & (df["unit_price"] >= 0)]
    df["gross_sales"] = df["quantity"] * df["unit_price"]
    df["net_sales"] = df["gross_sales"] * (1 - df["discount_pct"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)

    print("\nExecutive metrics")
    print("Orders:", df["order_id"].nunique())
    print("Units sold:", int(df["quantity"].sum()))
    print("Net sales:", round(df["net_sales"].sum(), 2))
    print("\nNet sales by category:\n",
          df.groupby("category")["net_sales"].sum().sort_values(ascending=False))
    print("\nNet sales by region:\n",
          df.groupby("region")["net_sales"].sum().sort_values(ascending=False))
    print("\nNet sales by channel:\n",
          df.groupby("sales_channel")["net_sales"].sum().sort_values(ascending=False))

    sns.set_theme(style="whitegrid")
    charts = [
        ("category_sales.png", "Net Sales by Category", "category"),
        ("region_sales.png", "Net Sales by Region", "region"),
        ("channel_sales.png", "Net Sales by Sales Channel", "sales_channel"),
    ]
    for filename, title, group_col in charts:
        summary = df.groupby(group_col)["net_sales"].sum().sort_values(ascending=False)
        plt.figure(figsize=(8, 5))
        summary.plot(kind="bar")
        plt.title(title)
        plt.xlabel(group_col.replace("_", " ").title())
        plt.ylabel("Net sales")
        plt.xticks(rotation=25, ha="right")
        plt.tight_layout()
        plt.savefig(OUT / filename, dpi=150)
        plt.close()

    monthly = df.groupby("month")["net_sales"].sum()
    plt.figure(figsize=(10, 5))
    monthly.plot(marker="o")
    plt.title("Monthly Net Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Net sales")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(OUT / "monthly_sales_trend.png", dpi=150)
    plt.close()
    print(f"\nCharts saved in {OUT}")

if __name__ == "__main__":
    main()
