import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def load(path="data/sales.csv"):
    return pd.read_csv(path, parse_dates=["order_date"])


def kpis(df):
    return {"orders": len(df), "revenue": df.revenue.sum(), "avg_order_value": df.revenue.mean(),
            "units": int(df.units.sum())}


def monthly_revenue(df):
    m = df.groupby(df.order_date.dt.to_period("M")).revenue.sum().to_frame("revenue")
    m["mom_growth_%"] = m.revenue.pct_change() * 100
    return m


def by_category(df):
    return df.groupby("category").agg(revenue=("revenue", "sum"), orders=("revenue", "size"),
                                      avg_order=("revenue", "mean")).sort_values("revenue", ascending=False)


def by_region(df):
    r = df.groupby("region").revenue.sum().sort_values(ascending=False).to_frame("revenue")
    r["share_%"] = r.revenue / r.revenue.sum() * 100
    return r


def discount_effect(df):
    return df.groupby("discount").agg(orders=("units", "size"), avg_units=("units", "mean"),
                                      avg_revenue=("revenue", "mean"))


def main():
    df = load()
    k, m, c, r, d = kpis(df), monthly_revenue(df), by_category(df), by_region(df), discount_effect(df)
    best, worst = m.revenue.idxmax(), m.revenue.idxmin()
    lines = [f"Orders: {k['orders']}   Units: {k['units']}   Revenue: Rs. {k['revenue']:,.0f}   "
             f"Avg order value: Rs. {k['avg_order_value']:,.0f}", "",
             "== Monthly revenue (Rs.) ==", m.to_string(float_format=lambda v: f"{v:,.1f}"), "",
             "== By category ==", c.to_string(float_format=lambda v: f"{v:,.0f}"), "",
             "== By region ==", r.to_string(float_format=lambda v: f"{v:,.1f}"), "",
             "== Discount vs units per order ==", d.to_string(float_format=lambda v: f"{v:,.2f}"), "",
             f"Best month: {best} (Rs. {m.revenue.max():,.0f}); weakest month: {worst} (Rs. {m.revenue.min():,.0f})",
             f"Top category: {c.index[0]} ({c.revenue.iloc[0] / c.revenue.sum() * 100:.1f}% of revenue)",
             f"Top region: {r.index[0]} ({r['share_%'].iloc[0]:.1f}% of revenue)",
             f"Correlation (discount vs units per order): {df.discount.corr(df.units):.2f}"]
    text = "\n".join(lines)
    open("results/results.txt", "w").write(text + "\n")
    print(text)

    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    ax[0, 0].plot(m.index.astype(str), m.revenue / 1e5, marker="o", color="#4C72B0")
    ax[0, 0].set_title("Monthly revenue (Rs. lakh)"); ax[0, 0].tick_params(axis="x", rotation=45)
    ax[0, 1].barh(c.index[::-1], c.revenue[::-1] / 1e5, color="#55A868")
    ax[0, 1].set_title("Revenue by category (Rs. lakh)")
    ax[1, 0].pie(r.revenue, labels=r.index, autopct="%1.0f%%", startangle=90)
    ax[1, 0].set_title("Revenue share by region")
    ax[1, 1].bar((d.index * 100).astype(int).astype(str) + "%", d.avg_units, color="#C44E52")
    ax[1, 1].set_title("Avg units per order by discount"); ax[1, 1].set_xlabel("Discount")
    plt.tight_layout()
    plt.savefig("results/dashboard.png", dpi=130)


if __name__ == "__main__":
    main()
