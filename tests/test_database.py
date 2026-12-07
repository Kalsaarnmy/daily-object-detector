import sqlite3

import pandas as pd

from database.database import init_database


def test_init_database_creates_table_on_fresh_clone(tmp_path):
    db_file = tmp_path / "detection_history.db"

    init_database(str(db_file))

    conn = sqlite3.connect(db_file)
    df = pd.read_sql_query("SELECT * FROM detections", conn)
    conn.close()

    assert df.empty
    assert list(df.columns) == ["id", "timestamp", "object_name", "confidence"]


def test_init_database_keeps_existing_rows(tmp_path):
    db_file = tmp_path / "detection_history.db"
    init_database(str(db_file))

    conn = sqlite3.connect(db_file)
    conn.execute(
        "INSERT INTO detections (timestamp, object_name, confidence) VALUES (?,?,?)",
        ("2026-01-01 00:00:00", "cup", 0.8),
    )
    conn.commit()
    conn.close()

    init_database(str(db_file))  # calling again must not wipe data

    conn = sqlite3.connect(db_file)
    count = conn.execute("SELECT COUNT(*) FROM detections").fetchone()[0]
    conn.close()
    assert count == 1
