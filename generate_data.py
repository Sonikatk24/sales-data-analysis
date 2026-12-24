"""Creates a SYNTHETIC sales dataset (seeded) -> data/sales.csv. Replace with real data of the same columns."""
import numpy as np
import pandas as pd


def generate(n=3000, seed=42):
    rng = np.random.default_rng(seed)
    month_weight = np.array([0.8, 0.8, 0.9, 0.9, 1.0, 0.9, 0.9, 1.0, 1.1, 1.5, 1.6])  # Jan..Nov, festive peak Oct-Nov
    month = rng.choice(np.arange(1, 12), size=n, p=month_weight / month_weight.sum())
    day = rng.integers(1, 29, size=n)
    region = rng.choice(["South", "North", "East", "West"], size=n, p=[0.35, 0.25, 0.15, 0.25])
    category = rng.choice(["Electronics", "Clothing", "Groceries", "Home", "Books"], size=n, p=[0.2, 0.25, 0.3, 0.15, 0.1])
    base_price = {"Electronics": 8000, "Clothing": 1200, "Groceries": 300, "Home": 2500, "Books": 450}
    unit_price = np.array([base_price[c] for c in category]) * rng.uniform(0.7, 1.3, size=n)
    discount = rng.choice([0, 0.05, 0.10, 0.15, 0.20], size=n, p=[0.4, 0.2, 0.2, 0.1, 0.1])
    units = 1 + rng.poisson(1.0 + 6 * discount)
    df = pd.DataFrame({
        "order_date": pd.to_datetime({"year": 2026, "month": month, "day": day}),
        "region": region, "category": category,
        "unit_price": unit_price.round(2), "discount": discount, "units": units,
    })
    df["revenue"] = (df.unit_price * df.units * (1 - df.discount)).round(2)
    return df.sort_values("order_date").reset_index(drop=True)


if __name__ == "__main__":
    generate().to_csv("data/sales.csv", index=False)
    print("Wrote data/sales.csv")
