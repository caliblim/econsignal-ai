# This .py file is responsible for loading economic data from the FRED API and returning it as a pandas DataFrame.

import pandas as pd
import requests # Data, API, and Web Requests
import time # Time library for handling delays and retries
import logging # Logging library for error handling and debugging
# For API Key access
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

# Set up logging
logger = logging.getLogger(__name__) # __name__

def download_json(url, params, max_attempts=3):
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1.")
    for attempt in range(1, max_attempts + 1):

        try:
            response = requests.get(
                url,
                params=params,
                timeout=15
            )
            response.raise_for_status()
            data = response.json()
            logger.info("Successfully downloaded FRED series: %s", params["series_id"])
            return data

        except requests.exceptions.HTTPError as error:

            status = error.response.status_code

            if status not in [500, 502, 503, 504]:
                logger.error("Non-retryable HTTP error: %d", status)

                raise RuntimeError(
                    f"FRED returned HTTP error {status}"
                ) from None

        except (
            requests.exceptions.ConnectionError,
            requests.exceptions.Timeout
        ):
            pass

        except requests.exceptions.JSONDecodeError:
            raise ValueError("FRED returned invalid JSON.") from None

        if attempt < max_attempts:

            delay = 2 ** (attempt - 1)

            logger.warning(
                "Download attempt %d/%d failed. Retrying in %d seconds.",
                attempt,
                max_attempts,
                delay
            )

            time.sleep(delay)

    logger.error(
        "FRED download failed after %d attempts.",
        max_attempts
    )

    raise RuntimeError(
        f"FRED download failed after {max_attempts} attempts."
    )


def load_economic_data(series_id, observation_start=None):
    ### Initial Error  Reliability Checks for FRED API Data Loading
    # Get API Key from Environment Variable
    api_key = os.getenv("FRED_API_KEY")
    # If the series_id is not a string or is empty, raise an error
    if not isinstance(series_id, str) or not series_id.strip():
        raise ValueError("A nonempty FRED series ID is required to load economic data.")
    series_id = series_id.strip()
    if not api_key:
        raise RuntimeError("FRED API key is missing. Please set the FRED_API_KEY environment variable.")
    
    # API endpoint
    url = "https://api.stlouisfed.org/fred/series/observations"
   
    # API parameters
    params = {
        "series_id": series_id,
        "api_key": api_key,
        "file_type": "json"
    }

    if observation_start is not None:
        params["observation_start"] = observation_start

    # Download data from other function download_json
    data = download_json(url, params)

    # Extract observations
    observations = data.get("observations")
    if not isinstance(observations, list) or not observations:
        raise ValueError("FRED returned no observations.")

    # Convert into DataFrame
    df = pd.DataFrame(observations)

    if not {"date", "value"}.issubset(df.columns):
        raise ValueError("FRED returned unexpected columns.")

    # Rename columns
    df = df.rename(columns={
        "date": "observation_date",
        "value": series_id
    })

    # Convert the date column after validation
    df["observation_date"] = pd.to_datetime(df["observation_date"], errors="coerce")
    # Convert economic string observations to numeric values
    df[series_id] = pd.to_numeric(
        df[series_id],
        errors="coerce"
    )
    # Clean Data
    df = df.dropna(subset=["observation_date", series_id])
    df = df.sort_values(by="observation_date").reset_index(drop=True)
    if df.empty:
        raise ValueError("No valid observations remain.")
    
    return df