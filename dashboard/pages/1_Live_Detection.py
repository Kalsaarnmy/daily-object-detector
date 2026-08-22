import sys
import os


# =====================================
# PROJECT ROOT
# =====================================

ROOT_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)

sys.path.append(ROOT_DIR)



# =====================================
# IMPORT
# =====================================

import streamlit as st
import cv2
import time

from collections import Counter


from detector.yolo_detector import YOLODetector
from database.database import DetectionDatabase
from utils.screenshot import save_detection_image



# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Live Detection",
    page_icon="📷",
    layout="wide"
)


st.title(
    "📷 Live YOLOv8 Object Detection"
)


st.caption(
    "Real-Time Daily Object Detector using YOLOv8 + OpenCV"
)



# =====================================
# LOAD SYSTEM
# =====================================

@st.cache_resource
def load_detector():

    return YOLODetector()



@st.cache_resource
def load_database():

    return DetectionDatabase()



detector = load_detector()

database = load_database()



# =====================================
# SESSION STATE
# =====================================

if "camera" not in st.session_state:

    st.session_state.camera = None



if "running" not in st.session_state:

    st.session_state.running = False



if "last_capture" not in st.session_state:

    st.session_state.last_capture = {}



# cooldown screenshot (detik)

SCREENSHOT_COOLDOWN = 5



# =====================================
# BUTTON CONTROL
# =====================================

col1, col2 = st.columns(2)



with col1:

    start = st.button(
        "▶ Start Camera"
    )



with col2:

    stop = st.button(
        "⏹ Stop Camera"
    )



if start:


    st.session_state.camera = cv2.VideoCapture(
        0,
        cv2.CAP_DSHOW
    )


    st.session_state.running = True



if stop:


    st.session_state.running = False


    if st.session_state.camera:

        st.session_state.camera.release()

        st.session_state.camera = None



# =====================================
# DISPLAY AREA
# =====================================

frame_placeholder = st.empty()

status_placeholder = st.empty()

object_placeholder = st.empty()



# =====================================
# MAIN LOOP
# =====================================

if st.session_state.running:


    camera = st.session_state.camera


    previous_time = time.time()



    while st.session_state.running:



        ret, frame = camera.read()



        if not ret:

            st.error(
                "Camera tidak terbaca"
            )

            break



        # =============================
        # YOLO DETECTION
        # =============================

        results, detections = detector.detect(
            frame
        )



        # gambar dengan bounding box

        output = results[0].plot()



        # =============================
        # FPS
        # =============================

        current_time = time.time()


        fps = 1 / (
            current_time - previous_time
        )


        previous_time = current_time



        cv2.putText(

            output,

            f"FPS : {int(fps)}",

            (20,40),

            cv2.FONT_HERSHEY_SIMPLEX,

            1,

            (0,255,0),

            2

        )



        # =============================
        # DATABASE + SCREENSHOT
        # =============================

        for item in detections:



            object_name = item["object"]

            confidence = item["confidence"]



            # save history

            database.insert_detection(

                object_name,

                confidence

            )



            # -------------------------
            # SMART SCREENSHOT
            # -------------------------

            now = time.time()



            last_time = (

                st.session_state
                .last_capture
                .get(
                    object_name,
                    0
                )

            )



            if now - last_time >= SCREENSHOT_COOLDOWN:



                save_detection_image(

                    output,

                    object_name

                )



                st.session_state.last_capture[
                    object_name
                ] = now





        # =============================
        # OBJECT COUNTING
        # =============================

        object_counter = Counter(

            [
                item["object"]
                for item in detections
            ]

        )



        # =============================
        # SHOW CAMERA
        # =============================

        frame_placeholder.image(

            output,

            channels="BGR",

            width="stretch"

        )



        # =============================
        # STATUS
        # =============================

        status_placeholder.success(

            f"""
🟢 AI ONLINE

FPS :
{int(fps)}

Detected :
{len(detections)} objects

"""

        )



        # =============================
        # OBJECT LIST
        # =============================

        with object_placeholder.container():


            st.subheader(
                "🎯 Object Detection"
            )


            if object_counter:


                for obj,total in object_counter.items():


                    st.write(
                        f"✅ {obj} : {total}"
                    )


            else:

                st.write(
                    "No object detected"
                )



        time.sleep(0.03)



else:


    st.info(
        "Klik Start Camera untuk menjalankan AI Detection"
    )