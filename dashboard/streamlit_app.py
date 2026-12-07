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
from datetime import datetime

from database.database import init_database

init_database()


# =========================
# Page Configuration
# =========================

st.set_page_config(
    page_title="Daily Object Detector AI",
    page_icon="",
    layout="wide"
)



# =========================
# Title
# =========================

st.title(
    "Daily Object Detector AI Dashboard"
)

st.write(
    "Real-Time Object Detection Monitoring System using YOLOv8"
)



# =========================
# Database Connection
# =========================

conn = sqlite3.connect(
    "database/detection_history.db"
)



query = """

SELECT *

FROM detections

ORDER BY id DESC

"""


df = pd.read_sql_query(
    query,
    conn
)



# =========================
# Metric Cards
# =========================


col1, col2, col3 = st.columns(3)



with col1:

    st.metric(
        "Total Detection",
        len(df)
    )



with col2:

    if len(df)>0:

        most_detected = (
            df["object_name"]
            .value_counts()
            .idxmax()
        )

    else:
        most_detected = "-"



    st.metric(
        "Most Detected",
        most_detected
    )



with col3:

    if len(df)>0:

        avg_conf = (
            df["confidence"]
            .mean()
        )


    else:

        avg_conf = 0



    st.metric(
        "Average Confidence",
        f"{avg_conf:.2f}"
    )



# =========================
# Chart
# =========================


st.subheader(
    "Object Detection Statistics"
)



if len(df)>0:


    chart = (
        df["object_name"]
        .value_counts()
    )


    st.bar_chart(chart)



# =========================
# History Table
# =========================


st.subheader(
    "Detection History"
)



st.dataframe(
    df,
    use_container_width=True
)



# =========================
# Export CSV
# =========================


st.subheader(
    "⬇ Export Data"
)



csv = df.to_csv(
    index=False
)


st.download_button(

    label="Download CSV",

    data=csv,

    file_name=
    "detection_history.csv",

    mime=
    "text/csv"

)