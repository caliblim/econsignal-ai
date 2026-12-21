# This .py file is responsible for loading economic data from the FRED API and returning it as a pandas DataFrame.

import pandas as pd
import requests # Data, API, and Web Requests
from io import StringIO # For reading CSV data from the API response
import time # Time library for handling delays and retries
import logging # Logging library for error handling and debugging

# Set up logging
logger = logging.getLogger(__name__) # __name__

#### Reminder add notes for this function later
def download_csv(url, max_attempts=3):
    for attempt in range(1, max_attempts + 1):
        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            logger.info("CSV download successful.")
            return response.text
        except requests.exceptions.HTTPError as error:
            status = error.response.status_code
            if status not in [500, 502, 503, 504]:
                raise RuntimeError(
                    f"Non-retryable HTTP error: {status}"
                ) from error
            last_error = error
        except (
            requests.exceptions.ConnectionError,
            requests.exceptions.Timeout
        ) as error:
            last_error = error
        if attempt < max_attempts:
            delay = 2 ** (attempt - 1)
            logger.warning(
                "Download attempt %d/%d failed. Retrying in %d seconds.",
                attempt,
                max_attempts,
                delay
            )
            time.sleep(delay)
    # logger.error is only for if all download attempts fail
    logger.error(
        "Download failed after %d attempts.",
        max_attempts,
    )
    raise RuntimeError(
        f"Download failed after {max_attempts} attempts."
    ) from last_error


def load_economic_data(series_id):
    ### Initial Error  Reliability Checks for FRED API Data Loading
    # If the series_id is not a string or is empty, raise an error
    if not isinstance(series_id, str) or not series_id.strip():
        raise ValueError("A nonempty FRED series ID is required to load economic data.")
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    # Download the CSV data from the FRED API
    csv_text = download_csv(url)
    df = pd.read_csv(StringIO(csv_text))
    # Check that required columns exist (Validating Data in case of change)
    required_columns = ["observation_date", series_id]
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    # Convert the date column after validation
    df["observation_date"] = pd.to_datetime(df["observation_date"])

    # Sort by observation date so last row is the latest observation
    df = df.sort_values(by="observation_date").reset_index(drop=True)
    df = df.dropna(subset=[series_id])
    df = df.reset_index(drop=True)
    return df