import pandas as pd

df = pd.read_csv("retail-sales-raw.csv")

# Clean data
df = df.drop_duplicates().copy()
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date", "unit_price"])
df["category"] = df["category"].str.strip().str.title()

# Calculate KPIs
df["net_sales"] = (
    df["quantity"] * df["unit_price"]
).where(df["returned"] == 0, 0)

df["cost"] = (
    df["quantity"] * df["unit_cost"]
).where(df["returned"] == 0, 0)

df["gross_profit"] = df["net_sales"] - df["cost"]

# Category analysis
summary = df.groupby("category")[
    ["net_sales", "gross_profit"]
].sum()

summary["margin_pct"] = (
    summary["gross_profit"] / summary["net_sales"] * 100
)

print("Clean rows:", len(df))
print(summary.round(2))
total_sales = df["net_sales"].sum()
total_profit = df["gross_profit"].sum()

# Home: 1% price increase
home_gain = summary.loc["Home", "net_sales"] * 0.01

# Electronics: 1.5% cost reduction
electronics_cost = (
    summary.loc["Electronics", "net_sales"]
    - summary.loc["Electronics", "gross_profit"]
)
electronics_gain = electronics_cost * 0.015

# Accessories: prevent 10% of returns
returned = df[
    (df["category"] == "Accessories")
    & (df["returned"] == 1)
]

recovered_sales = (
    returned["quantity"] * returned["unit_price"]
).sum() * 0.10

recovered_profit = (
    returned["quantity"]
    * (returned["unit_price"] - returned["unit_cost"])
).sum() * 0.10

scenarios = pd.DataFrame([
    {
        "Action": "Home price +1%",
        "Profit impact": home_gain,
        "Sales impact": home_gain
    },
    {
        "Action": "Electronics cost -1.5%",
        "Profit impact": electronics_gain,
        "Sales impact": 0
    },
    {
        "Action": "Accessories returns -10%",
        "Profit impact": recovered_profit,
        "Sales impact": recovered_sales
    }
])

scenarios = scenarios.sort_values(
    "Profit impact", ascending=False
).reset_index(drop=True)

scenarios["Rank"] = scenarios.index + 1

print(scenarios.round(2).to_string(index=False))