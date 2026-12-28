import pandas as pd
import streamlit as st
from pandas_datareader import wb

st.set_page_config(page_title="Pakistan Macro Explorer", layout="wide")

INDICATORS = {
    "FP.CPI.TOTL.ZG": "Inflation Rate (%)",
    "NY.GDP.MKTP.KD.ZG": "GDP Growth (%)",
    "SL.UEM.TOTL.ZS": "Unemployment Rate (%)",
}


@st.cache_data
def load_macro_data():
    raw_df = wb.download(
        indicator=list(INDICATORS.keys()),
        country="PAK",
        start=1990,
        end=2025,
    )
    df = raw_df.reset_index().rename(columns={"year": "Year", **INDICATORS})
    df["Year"] = df["Year"].astype(int)
    df = df.drop(columns=["country"]).sort_values("Year").reset_index(drop=True)
    return df.ffill().dropna().round(2)


st.title("Pakistan Macroeconomic & Inflation Explorer")
st.markdown(
    "Interactive analytics dashboard tracking historical CPI inflation, GDP growth, "
    "and unemployment in Pakistan using public World Bank data."
)

df = load_macro_data()

# Sidebar year filter
min_year, max_year = int(df["Year"].min()), int(df["Year"].max())
selected_years = st.sidebar.slider(
    "Select Year Range", min_value=min_year, max_value=max_year, value=(2005, max_year)
)

filtered_df = df[(df["Year"] >= selected_years[0]) & (df["Year"] <= selected_years[1])]

# Top KPI summary metrics
col1, col2, col3 = st.columns(3)
col1.metric("Average Inflation", f"{filtered_df['Inflation Rate (%)'].mean():.2f}%")
col2.metric("Average GDP Growth", f"{filtered_df['GDP Growth (%)'].mean():.2f}%")
col3.metric("Peak Inflation", f"{filtered_df['Inflation Rate (%)'].max():.2f}%")

# Interactive line charts
st.subheader("Historical Macroeconomic Trends")
chart_data = filtered_df.set_index("Year")[
    ["Inflation Rate (%)", "GDP Growth (%)", "Unemployment Rate (%)"]
]
st.line_chart(chart_data)

# Raw data table
st.subheader("Filtered Dataset")
st.dataframe(filtered_df, use_container_width=True)
