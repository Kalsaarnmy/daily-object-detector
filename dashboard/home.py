import sys
import os

ROOT_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)
sys.path.append(ROOT_DIR)

import streamlit as st
import sqlite3
import pandas as pd

from database.database import init_database

init_database()


st.set_page_config(
    page_title="Daily Object Detector AI",
    page_icon="🤖",
    layout="wide"
)



st.title(
    "🤖 Daily Object Detector AI"
)


st.write(
    """
    Real-Time Object Detection System
    using YOLOv8 + OpenCV + SQLite
    """
)



conn = sqlite3.connect(
    "database/detection_history.db"
)



df = pd.read_sql_query(
    """
    SELECT *
    FROM detections
    """,
    conn
)



col1,col2,col3 = st.columns(3)



with col1:

    st.metric(
        "Total Detection",
        len(df)
    )



with col2:

    if len(df)>0:

        obj = (
            df.object_name
            .value_counts()
            .idxmax()
        )

    else:
        obj="-"


    st.metric(
        "Most Detected",
        obj
    )



with col3:

    st.metric(
        "AI Status",
        "ONLINE 🟢"
    )



st.subheader(
    "Object Statistics"
)


if len(df)>0:

    st.bar_chart(
        df.object_name.value_counts()
    )
