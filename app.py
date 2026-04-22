import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="MarketWatch Dashboard", layout="wide")

conn = sqlite3.connect("marketwatch.db")

df = pd.read_sql("SELECT * FROM products", conn)

st.title("MarketWatch Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total Products", len(df))
col2.metric("Average Price", round(df["price"].mean(), 2))
col3.metric("Highest Price", round(df["price"].max(), 2))

search = st.text_input("Search Product")

if search:
    df = df[df["title"].str.contains(search, case=False)]

rating = st.selectbox("Filter Rating", ["All"] + sorted(df["rating"].unique().tolist()))

if rating != "All":
    df = df[df["rating"] == rating]

st.dataframe(df, use_container_width=True)

st.subheader("Price Distribution")
st.bar_chart(df["price"])

st.subheader("AI Market Insights")

avg_price = round(df["price"].mean(), 2)
highest_product = df.loc[df["price"].idxmax(), "title"]
lowest_product = df.loc[df["price"].idxmin(), "title"]
top_rating = df["rating"].value_counts().idxmax()

st.info(f"""
Average market price is £{avg_price}.

Highest priced product: {highest_product}

Most common rating: {top_rating}

Recommendation: Keep product pricing near average market range to stay competitive.
""")