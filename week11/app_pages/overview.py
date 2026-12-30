import pandas as pd
import plotly.express as px
import streamlit as st
from utils import load_data

st.title("How is the business performing?")
st.caption("Sales, profit and customer activity across the Superstore business.")

df = load_data()
years = sorted(df["order_year"].dropna().unique())
latest_year = int(max(years))
year = st.sidebar.selectbox("Order year", years, index=len(years) - 1)
data = df[df["order_year"] == year].copy()

sales = data["sales"].sum()
profit = data["profit"].sum()
margin = profit / sales if sales else 0
orders = data["order_id"].nunique()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Sales", f"${sales:,.0f}", border=True)
c2.metric("Profit", f"${profit:,.0f}", border=True)
c3.metric("Profit margin", f"{margin:.1%}", border=True)
c4.metric("Orders", f"{orders:,}", border=True)

tab_time, tab_where, tab_who = st.tabs(["Over time", "Where", "Who"])

with tab_time:
    monthly = (
        df.groupby([df["order_date"].dt.to_period("M")])
        .agg(sales=("sales", "sum"), profit=("profit", "sum"))
        .reset_index()
    )
    monthly["month"] = monthly["order_date"].astype(str)
    fig = px.line(
        monthly, x="month", y="sales", markers=True,
        title="Monthly sales across all available years",
        labels={"month": "Order month", "sales": "Sales ($)"},
        template="plotly_white",
    )
    fig.update_layout(title_x=0)
    st.plotly_chart(fig, width="stretch")

with tab_where:
    state = (
        data.dropna(subset=["state_code"])
        .groupby(["state", "state_code"], as_index=False)
        .agg(sales=("sales", "sum"), profit=("profit", "sum"))
    )
    state["margin"] = state["profit"] / state["sales"].where(state["sales"] != 0)
    region = (
        data.groupby("region", as_index=False)
        .agg(sales=("sales", "sum"), profit=("profit", "sum"))
    )
    region["margin"] = region["profit"] / region["sales"].where(region["sales"] != 0)
    region = region.sort_values("margin", ascending=True)
    region["performance"] = region["margin"].apply(
        lambda value: "Profit" if value >= 0 else "Loss"
    )

    left, right = st.columns([1.7, 1])

    with left:
        fig_map = px.choropleth(
            state,
            locations="state_code",
            locationmode="USA-states",
            color="margin",
            scope="usa",
            color_continuous_scale=[
                [0.0, "#D97706"],
                [0.5, "#FFFFFF"],
                [1.0, "#2563EB"],
            ],
            color_continuous_midpoint=0,
            hover_name="state",
            hover_data={"sales": ":$,.0f", "profit": ":$,.0f", "margin": ":.1%"},
            labels={"margin": "Profit margin", "sales": "Sales", "profit": "Profit"},
            title=f"Profit margin by state — {year}",
        )
        fig_map.update_layout(title_x=0, margin=dict(l=0, r=0, t=55, b=0))
        st.plotly_chart(fig_map, width="stretch")

    with right:
        fig_region = px.bar(
            region,
            x="margin",
            y="region",
            orientation="h",
            color="performance",
            color_discrete_map={"Profit": "#2563EB", "Loss": "#D97706"},
            title=f"Profit margin by region — {year}",
            labels={"margin": "Profit margin", "region": "Region", "performance": ""},
            template="plotly_white",
        )
        fig_region.add_vline(x=0, line_color="#555", line_width=1)
        fig_region.update_layout(
            title_x=0, showlegend=False, xaxis_tickformat=".0%",
            margin=dict(l=0, r=5, t=55, b=0),
        )
        st.plotly_chart(fig_region, width="stretch")

with tab_who:
    customers = (
        data.groupby("customer_name", as_index=False)
        .agg(sales=("sales", "sum"), profit=("profit", "sum"))
        .sort_values("sales", ascending=False)
        .head(15)
    )
    fig_customers = px.bar(
        customers.sort_values("sales"),
        x="sales", y="customer_name", orientation="h",
        title=f"Top 15 customers by sales — {year}",
        labels={"sales": "Sales ($)", "customer_name": "Customer"},
        template="plotly_white",
    )
    fig_customers.update_layout(title_x=0)
    st.plotly_chart(fig_customers, width="stretch")
