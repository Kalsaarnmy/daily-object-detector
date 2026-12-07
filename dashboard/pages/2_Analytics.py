import sys
import os


# =====================================
# ROOT PATH
# =====================================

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



# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(

    page_title="Analytics",

    page_icon="📊",

    layout="wide"

)



st.title(
    "📊 AI Analytics Dashboard"
)


st.caption(
    "YOLOv8 Object Detection Analysis"
)



# =====================================
# DATABASE
# =====================================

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



# =====================================
# CHECK DATA
# =====================================

if df.empty:


    st.warning(
        "Belum ada data detection"
    )


    st.stop()



# =====================================
# DATA CLEAN
# =====================================

df["timestamp"] = pd.to_datetime(

    df["timestamp"]

)



# =====================================
# METRICS
# =====================================

col1,col2,col3 = st.columns(3)



with col1:


    st.metric(

        "Total Detection",

        len(df)

    )



with col2:


    most_object = (

        df["object_name"]

        .value_counts()

        .idxmax()

    )


    st.metric(

        "Most Detected",

        most_object

    )



with col3:


    avg_conf = (

        df["confidence"]

        .mean()

    )


    st.metric(

        "Average Confidence",

        f"{avg_conf:.2f}"

    )



# =====================================
# OBJECT DISTRIBUTION
# =====================================

st.divider()


st.subheader(

    "🎯 Object Distribution"

)



object_count = (

    df["object_name"]

    .value_counts()

)



st.bar_chart(

    object_count

)



# =====================================
# CONFIDENCE ANALYSIS
# =====================================


st.subheader(

    "📈 Confidence Analysis"

)



confidence_chart = (

    df[

        [

        "timestamp",

        "confidence"

        ]

    ]

    .set_index(

        "timestamp"

    )

)



st.line_chart(

    confidence_chart

)



# =====================================
# TIMELINE
# =====================================


st.subheader(

    "⏱ Detection Timeline"

)



timeline = (

    df

    .set_index(

        "timestamp"

    )

    .resample(

        "5min"

    )

    .size()

)



st.area_chart(

    timeline

)



# =====================================
# TABLE
# =====================================


st.divider()


st.subheader(

    "📋 Latest Detection"

)



st.dataframe(

    df.head(100),

    width="stretch"

)