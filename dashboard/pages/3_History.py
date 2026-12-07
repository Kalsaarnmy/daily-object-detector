import sys
import os

ROOT_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)
sys.path.append(ROOT_DIR)

import streamlit as st
import sqlite3
import pandas as pd

from database.database import init_database

init_database()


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
