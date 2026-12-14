import duckdb
import streamlit as st
import pandas as pd
import numpy as np

con = duckdb.connect('northwind.duckdb', read_only=True)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: "TH Sarabun New", "Sarabun", "Tahoma", sans-serif;
        color: #1d4ed8;
    }

    .stApp {
        background: #ffffff;
    }

    h1, h2, h3, p, label, span, div {
        color: #1d4ed8 !important;
    }

    .stDataFrame {
        color: #1d4ed8;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


tables = con.execute("""
    select table_schema as schema,
           table_name as "table",
           table_type as type
    from information_schema.tables
    where table_schema in
        ('raw', 'main_staging', 'main_warehouse')
""").fetchdf()

for row in tables.itertuples(index=False):
    con.execute(
        f'SELECT count(*) as n FROM "{row.schema}"."{row.table}"'
    ).fetchone()

con.close()
    
st.title("Hello world my name is Nopparat ID: 683020249-4")
st.dataframe(
    tables,
    hide_index=True,
    use_container_width=True,
    height=(len(tables) * 35) + 38,
)
