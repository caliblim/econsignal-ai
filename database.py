
import sqlite3
from pathlib import Path

# Location of our database file
DB_PATH = Path(__file__).resolve().parent / "data" / "econsignal.db"


def initialize_database():

    # Create the data folder if necessary
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Connect to the SQLite database
    conn = sqlite3.connect(DB_PATH)

    try:
        # Create first table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS economic_observations (
                series_id TEXT NOT NULL,
                observation_date TEXT NOT NULL,
                value REAL NOT NULL,
                PRIMARY KEY (series_id, observation_date)
            )
        """)

        conn.commit()

    finally:
        conn.close()

def save_observations(series_id, df):

    # Make sure the expected column exists
    if series_id not in df.columns:
        raise ValueError(f"Missing column: {series_id}")

    # Prepare observations for SQL
    rows = [
        (
            series_id,
            date.strftime("%Y-%m-%d"),
            float(value)
        )
        for date, value in zip(
            df["observation_date"],
            df[series_id]
        )
    ]

    # Connect to the database
    conn = sqlite3.connect(DB_PATH)

    try:
        conn.executemany("""
            INSERT INTO economic_observations (
                series_id,
                observation_date,
                value
            )
            VALUES (?, ?, ?)
            ON CONFLICT(series_id, observation_date)
            DO UPDATE SET value = excluded.value
        """, rows)

        conn.commit()

    finally:
        conn.close()

def get_latest_observation_date(series_id):

    conn = sqlite3.connect(DB_PATH)

    try:
        result = conn.execute("""
            SELECT MAX(observation_date)
            FROM economic_observations
            WHERE series_id = ?
        """, (series_id,))

        row = result.fetchone()

        return row[0]

    finally:
        conn.close()

if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully.")