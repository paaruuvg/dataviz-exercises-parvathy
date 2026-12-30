import streamlit as st

st.set_page_config(
    page_title="Superstore | Sales & Profit",
    page_icon="📊",
    layout="wide",
)

pg = st.navigation(
    {
        "Monitor": [
            st.Page(
                "app_pages/overview.py",
                title="How is the business performing?",
                icon=":material/monitoring:",
                default=True,
            )
        ],
        "Diagnose": [
            st.Page(
                "app_pages/products.py",
                title="Which products make and lose money?",
                icon=":material/category:",
            ),
            st.Page(
                "app_pages/discounts.py",
                title="How do discounts affect profit?",
                icon=":material/percent:",
            ),
        ],
    },
    position="top",
)
pg.run()
