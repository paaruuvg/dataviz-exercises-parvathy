import streamlit as st
from utils import load_data

st.title("How do discounts affect profit?")
st.caption("A comparison of discounted and full-price order lines.")

df = load_data()
years = sorted(df["order_year"].dropna().unique())
year = st.sidebar.selectbox("Order year", years, index=len(years) - 1)
data = df[df["order_year"] == year].copy()
data["discounted"] = data["discount"] > 0

discounted = data[data["discounted"]]
full_price = data[~data["discounted"]]

total_sales = data["sales"].sum()
discounted_sales = discounted["sales"].sum()
discount_share = discounted_sales / total_sales if total_sales else 0

discounted_sales_total = discounted["sales"].sum()
discounted_profit_total = discounted["profit"].sum()
discounted_margin = (
    discounted_profit_total / discounted_sales_total if discounted_sales_total else 0
)

full_sales_total = full_price["sales"].sum()
full_profit_total = full_price["profit"].sum()
full_margin = full_profit_total / full_sales_total if full_sales_total else 0

loss_lines = int((data["profit"] < 0).sum())
margin_gap_pp = (discounted_margin - full_margin) * 100
margin_delta = f"{margin_gap_pp:+.1f} percentage points vs full-price"

k1, k2, k3 = st.columns(3)
k1.metric(
    "Share of sales sold at a discount",
    f"{discount_share:.1%}",
    help="Discounted-line sales divided by all sales.",
    border=True,
)
k2.metric(
    "Margin on discounted lines",
    f"{discounted_margin:.1%}",
    delta=margin_delta,
    delta_color="normal",
    help=f"Full-price line margin: {full_margin:.1%}.",
    border=True,
)
k3.metric(
    "Loss-making order lines",
    f"{loss_lines:,}",
    help="Number of order lines where profit is below zero.",
    border=True,
)
