import plotly.express as px
import streamlit as st
from utils import load_data

st.title("Which products make and lose money?")
st.caption("Explore category performance, then drill down to sub-categories.")

df = load_data()
years = sorted(df["order_year"].dropna().unique())
year = st.sidebar.selectbox("Order year", years, index=len(years) - 1)
data = df[df["order_year"] == year]

category = (
    data.groupby("category", as_index=False)
    .agg(sales=("sales", "sum"), profit=("profit", "sum"))
)
category["margin"] = category["profit"] / category["sales"].where(category["sales"] != 0)

selected_category = st.selectbox("Choose a category to inspect", sorted(category["category"].unique()))
detail = (
    data[data["category"] == selected_category]
    .groupby("sub_category", as_index=False)
    .agg(sales=("sales", "sum"), profit=("profit", "sum"))
)
detail["margin"] = detail["profit"] / detail["sales"].where(detail["sales"] != 0)
detail = detail.sort_values("profit")

left, right = st.columns(2)
with left:
    fig_cat = px.bar(
        category.sort_values("profit"),
        x="profit", y="category", orientation="h",
        color="profit", color_continuous_scale=["#D97706", "#FFFFFF", "#2563EB"],
        color_continuous_midpoint=0,
        title=f"Profit by category — {year}",
        labels={"profit": "Profit ($)", "category": "Category"},
        template="plotly_white",
    )
    fig_cat.update_layout(title_x=0, coloraxis_showscale=False)
    st.plotly_chart(fig_cat, width="stretch")

with right:
    fig_detail = px.bar(
        detail, x="profit", y="sub_category", orientation="h",
        color="profit", color_continuous_scale=["#D97706", "#FFFFFF", "#2563EB"],
        color_continuous_midpoint=0,
        title=f"{selected_category}: profit by sub-category — {year}",
        labels={"profit": "Profit ($)", "sub_category": "Sub-category"},
        template="plotly_white",
    )
    fig_detail.update_layout(title_x=0, coloraxis_showscale=False)
    st.plotly_chart(fig_detail, width="stretch")

st.dataframe(
    detail[["sub_category", "sales", "profit", "margin"]].style.format(
        {"sales": "${:,.0f}", "profit": "${:,.0f}", "margin": "{:.1%}"}
    ),
    width="stretch",
    hide_index=True,
)
