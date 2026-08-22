import sqlite3
from datetime import datetime
import threading


class DetectionDatabase:


    def __init__(self):

        self.connection = sqlite3.connect(
            "database/detection_history.db",
            check_same_thread=False
        )

        self.lock = threading.Lock()

        self.create_table()



    def create_table(self):

        query = """

        CREATE TABLE IF NOT EXISTS detections(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            object_name TEXT,

            confidence REAL

        )

        """

        with self.lock:

            self.connection.execute(query)

            self.connection.commit()



    def insert_detection(
            self,
            object_name,
            confidence
        ):


        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )


        query = """

        INSERT INTO detections
        (
        timestamp,
        object_name,
        confidence
        )

        VALUES (?,?,?)

        """


        with self.lock:

            self.connection.execute(
                query,
                (
                    timestamp,
                    object_name,
                    confidence
                )
            )

            self.connection.commit()