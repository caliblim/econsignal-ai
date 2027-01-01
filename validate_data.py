import sqlite3
import pandas as pd

from database import DB_PATH


def validate_monthly_data(series_id):

    # Connect to SQLite
    conn = sqlite3.connect(DB_PATH)

    try:
        query = """
            SELECT observation_date, value
            FROM economic_observations
            WHERE series_id = ?
            ORDER BY observation_date ASC
        """

        df = pd.read_sql_query(
            query,
            conn,
            params=(series_id,),
            parse_dates=["observation_date"]
        )

    finally:
        conn.close()

    if df.empty:
        print(f"No observations found for {series_id}.")
        return

    # Generate every expected month
    expected_dates = pd.date_range(
        start=df["observation_date"].min(),
        end=df["observation_date"].max(),
        freq="MS"
    )

    # Identify dates missing from our database
    actual_dates = pd.DatetimeIndex(df["observation_date"])

    missing_dates = expected_dates.difference(actual_dates)

    print(f"\n--- {series_id} Data Validation ---")
    print(f"Stored observations: {len(df)}")
    print(f"Missing months: {len(missing_dates)}")

    if len(missing_dates) > 0:
        print("Missing observation dates:")
        for missing_date in missing_dates:
            print(missing_date.strftime("%Y-%m"))
    else:
        print("No missing months detected.")


if __name__ == "__main__":
    validate_monthly_data("UNRATE")
    validate_monthly_data("CPIAUCSL")
