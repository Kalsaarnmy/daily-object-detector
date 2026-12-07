import sqlite3
from datetime import datetime
import threading


DB_PATH = "database/detection_history.db"

CREATE_TABLE_QUERY = """
CREATE TABLE IF NOT EXISTS detections(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    object_name TEXT,
    confidence REAL
)
"""


def init_database(db_path=DB_PATH):
    """Create the database file and the detections table if they don't exist.

    Safe to call from any page, so the dashboard works on a fresh clone
    no matter which page is opened first.
    """

    connection = sqlite3.connect(db_path)

    connection.execute(CREATE_TABLE_QUERY)

    connection.commit()

    connection.close()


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