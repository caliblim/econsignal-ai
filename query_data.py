import sqlite3
import pandas as pd
from database import DB_PATH

def main():

    conn = sqlite3.connect(DB_PATH)

    try:
        query = """
            SELECT series_id, observation_date, value
            FROM economic_observations
            WHERE observation_date BETWEEN '2025-09-01' AND '2025-11-01'
            ORDER BY series_id, observation_date ASC
        """

        df = pd.read_sql_query(
            query,
            conn,
            parse_dates=["observation_date"]
        )

        print("\n--- Combined Economic Observations ---")
        print(df.to_string(index=False))

    finally:
        conn.close()


if __name__ == "__main__":
    main()

