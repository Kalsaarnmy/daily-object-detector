import sqlite3


conn = sqlite3.connect(
    "database/detection_history.db"
)


cursor = conn.cursor()


data = cursor.execute(
    "SELECT * FROM detections"
)


for row in data:
    print(row)