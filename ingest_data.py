
from datetime import date, timedelta

from data_loader import load_economic_data
from database import (
    initialize_database,
    save_observations,
    get_latest_observation_date
)


def main():

    initialize_database()

    series_ids = ["UNRATE", "CPIAUCSL"]

    for series_id in series_ids:

        # Find latest observation already stored
        latest_date = get_latest_observation_date(series_id)

        if latest_date is not None:

            # Re-download recent history to catch revisions
            observation_start = (
                date.fromisoformat(latest_date)
                - timedelta(days=90)
            ).isoformat()

        else:
            # New series: download entire available history
            observation_start = None

        # Request only the relevant observations
        df = load_economic_data(
            series_id,
            observation_start=observation_start
        )

        # Insert new observations and update existing ones
        save_observations(series_id, df)

        print(
            f"Processed {len(df)} observations for {series_id}."
        )


if __name__ == "__main__":
    main()