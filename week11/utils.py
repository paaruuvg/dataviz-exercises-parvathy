from pathlib import Path
import pandas as pd
import streamlit as st

# Expected project layout:
# project/
#   data/superstore.csv
#   week11/app.py
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "superstore.csv"

US_STATE_CODES = {
    "Alabama":"AL", "Arizona":"AZ", "Arkansas":"AR", "California":"CA",
    "Colorado":"CO", "Connecticut":"CT", "Delaware":"DE", "District of Columbia":"DC",
    "Florida":"FL", "Georgia":"GA", "Idaho":"ID", "Illinois":"IL", "Indiana":"IN",
    "Iowa":"IA", "Kansas":"KS", "Kentucky":"KY", "Louisiana":"LA", "Maine":"ME",
    "Maryland":"MD", "Massachusetts":"MA", "Michigan":"MI", "Minnesota":"MN",
    "Mississippi":"MS", "Missouri":"MO", "Montana":"MT", "Nebraska":"NE",
    "Nevada":"NV", "New Hampshire":"NH", "New Jersey":"NJ", "New Mexico":"NM",
    "New York":"NY", "North Carolina":"NC", "North Dakota":"ND", "Ohio":"OH",
    "Oklahoma":"OK", "Oregon":"OR", "Pennsylvania":"PA", "Rhode Island":"RI",
    "South Carolina":"SC", "South Dakota":"SD", "Tennessee":"TN", "Texas":"TX",
    "Utah":"UT", "Vermont":"VT", "Virginia":"VA", "Washington":"WA",
    "West Virginia":"WV", "Wisconsin":"WI", "Wyoming":"WY",
}

@st.cache_data
def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Could not find {DATA_PATH}. Put superstore.csv in the project's data/ folder."
        )

    df = pd.read_csv(
        DATA_PATH,
        encoding="cp1252",
        parse_dates=["Order Date", "Ship Date"],
        date_format="%m/%d/%Y",
        dtype={"Postal Code": str},
    )
    df.columns = df.columns.str.lower().str.replace(r"[ -]", "_", regex=True)
    df["order_year"] = df["order_date"].dt.year
    df["state_code"] = df["state"].map(US_STATE_CODES)
    return df

def margin(profit, sales):
    return float(profit / sales) if sales else 0.0
