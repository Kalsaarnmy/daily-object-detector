# 🤖 Daily Object Detector AI

**Real-time everyday-object detection with YOLOv8, logged to SQLite and explored through a Streamlit dashboard.**

[🇮🇩 Baca dalam Bahasa Indonesia](README.id.md)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-111F68)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

![Demo: live detection from the webcam](assets/demo_detection.jpg)

*A frame saved by the app's evidence-screenshot feature: bounding boxes, class labels, confidence scores and a live FPS counter.*

---

## Why I built this

I wanted an end-to-end computer-vision project that goes beyond "run a model on a webcam": the detections are **filtered, counted, stored, visualised and captured as evidence**, so the output can actually be analysed afterwards.

## Features

- **Live webcam detection** using the pretrained YOLOv8 Nano model (COCO classes)
- **Configurable class filter + confidence threshold** (10 everyday objects, confidence ≥ 0.50)
- **Per-frame object counting** shown live in the UI
- **Detection history in SQLite** (timestamp, class, confidence)
- **Smart evidence screenshots**: annotated frames saved per class, with a 5-second cooldown so the folder doesn't flood
- **Multi-page Streamlit dashboard**: live view, analytics, history table
- **FPS overlay** to keep an eye on real-time performance

## Tech stack

| Area | Tools |
|---|---|
| Detection | Ultralytics YOLOv8n (PyTorch) |
| Video I/O | OpenCV |
| Dashboard | Streamlit, pandas |
| Storage | SQLite (`sqlite3`) |
| Testing | pytest |

## How it works

```mermaid
flowchart LR
    A[Webcam] -->|frames| B[OpenCV capture]
    B --> C[YOLOv8n inference]
    C --> D{Filter:<br/>target class AND<br/>confidence ≥ 0.50}
    D -->|kept| E[(SQLite<br/>detection_history.db)]
    D -->|kept| F[Evidence screenshot<br/>5 s cooldown per class]
    D -->|kept| G[Live object counter]
    C -->|annotated frame + FPS| H[Streamlit Live page]
    E --> I[Analytics / History / Home pages]
```

## Project structure

```
daily-object-detector/
├── app_opencv.py              # Standalone OpenCV window version (press q to quit)
├── dashboard/
│   ├── home.py                # Main entry point: summary metrics + bar chart
│   ├── streamlit_app.py       # Alternative single-page overview with CSV export
│   └── pages/
│       ├── 1_Live_Detection.py  # Webcam stream, detection, DB logging, screenshots
│       ├── 2_Analytics.py       # Distribution, confidence trend, timeline
│       ├── 3_History.py         # Full detection table
│       └── 4_Settings.py        # Read-only model/threshold info
├── detector/
│   ├── yolo_detector.py       # YOLO wrapper: inference + filtering
│   └── object_filter.py       # TARGET_OBJECTS and CONFIDENCE_THRESHOLD
├── database/
│   ├── database.py            # SQLite helper (auto-init, thread-safe inserts)
│   └── check_database.py      # Print all stored rows
├── utils/
│   ├── counter.py             # Object counting
│   └── screenshot.py          # Evidence screenshot saver
├── tests/                     # pytest unit tests
├── sample_data/               # Example output (CSV)
├── assets/                    # README images
└── requirements.txt
```

## Getting started

> Developed and tested on **Windows** with **Python 3.14**. A webcam is required for live detection.

```bash
# 1. Clone
git clone https://github.com/Kalsaarnmy/daily-object-detector.git
cd daily-object-detector

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the dashboard (run from the project root)
streamlit run dashboard/home.py
```

The first run downloads `yolov8n.pt` (~6 MB) automatically.

The SQLite database is created automatically on first launch, so any page can be opened first. Press **▶ Start Camera** on the **Live Detection** page to start collecting data.

Prefer a plain OpenCV window without the dashboard?

```bash
python app_opencv.py
```

### Run the tests

```bash
pip install pytest
pytest
```

## Example output

**Database rows** (`sample_data/sample_detections.csv`, a 100-row sample):

```csv
id,timestamp,object_name,confidence
252,2026-08-22 14:45:23,person,0.9102
340,2026-08-22 14:45:27,bottle,0.6015
567,2026-08-22 14:51:48,person,0.8865
```

**Real usage summary** from the author's own run (22 Aug – 3 Nov 2026):

| Metric | Value |
|---|---|
| Logged detections | 15,150 |
| Average confidence | 0.78 |
| Most detected class | `person` (12,536 · 82.7 %) |
| Other classes seen | bottle, cell phone, chair, cup, laptop, handbag |

![Detections per class](assets/object_distribution.png)

## Configuration

| What | Where | Default |
|---|---|---|
| Classes to log | `TARGET_OBJECTS` in `detector/object_filter.py` | person, laptop, cell phone, bottle, backpack, keyboard, mouse, chair, cup, handbag |
| Confidence threshold | `CONFIDENCE_THRESHOLD` in `detector/object_filter.py` | `0.5` |
| Screenshot cooldown | `SCREENSHOT_COOLDOWN` in `dashboard/pages/1_Live_Detection.py` | `5` seconds |
| Model | `detector/yolo_detector.py` | `yolov8n.pt` |

**Database schema**

```sql
CREATE TABLE detections (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp   TEXT,
    object_name TEXT,
    confidence  REAL
);
```

## Design notes & known limitations

I'd rather be upfront about what this project does and doesn't do:

- **The filter applies to logging, counting and screenshots, not to drawing.** The annotated frame shows every box YOLO returns (e.g. the `tv 0.73` and `chair 0.49` in the demo image), but only target classes with confidence ≥ 0.50 are stored.
- **Rows are per-frame detections, not unique objects.** A person standing in view for 10 seconds creates many rows. That's why `person` dominates the sample data. Adding object tracking (e.g. ByteTrack) would give true unique counts.
- **Windows-oriented camera setup:** the dashboard opens the camera with `cv2.CAP_DSHOW`. On Linux/macOS, change that line in `dashboard/pages/1_Live_Detection.py` to `cv2.VideoCapture(0)`.
- **Settings page is informational.** Values are defined in code, not editable in the UI.
- **Performance depends on hardware.** The demo frame runs at ~5 FPS on the author's machine.

## Roadmap

- [ ] Object tracking for unique-object counts
- [ ] Editable settings page (classes, threshold, cooldown)
- [x] Create the database automatically on every page
- [ ] Docker image
- [ ] Export / alert rules (e.g. notify when a class appears)

## Author

**Inanda Kalsa** · GitHub: [@Kalsaarnmy](https://github.com/Kalsaarnmy)

## License

Released under the [MIT License](LICENSE).
