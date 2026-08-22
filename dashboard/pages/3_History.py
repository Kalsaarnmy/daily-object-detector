import streamlit as st
import sqlite3
import pandas as pd


st.title(
    "📜 Detection History"
)



conn = sqlite3.connect(
    "database/detection_history.db"
)



df = pd.read_sql_query(
    """
    SELECT *
    FROM detections
    ORDER BY id DESC
    """,
    conn
)



st.dataframe(
    df,
    use_container_width=True
)
