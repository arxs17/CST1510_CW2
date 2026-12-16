"""
pages/1_Data.py - Week 11: look at the data, search it and sort it.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data",page_icon="📋", layout="wide")
require_login()

st.title("Data")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:          # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text)
# slider: keep only the rows inside a range of one number column
number_columns = list(df.select_dtypes("number").columns)
if number_columns:
    range_column = st.selectbox("Filter by number column", number_columns)
    low, high = float(df[range_column].min()), float(df[range_column].max())
    if low < high:
        chosen = st.slider(f"{range_column} range", low, high, (low, high))
        df = df[df[range_column].between(*chosen)]
# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)
st.download_button(
    "⬇️ Download as CSV",
    df.to_csv(index=False).encode("utf-8"),
    file_name="data.csv",
    mime="text/csv",
)
conn.close()