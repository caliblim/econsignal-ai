# This .py file is responsible for loading economic data from the FRED API and returning it as a pandas DataFrame.

import pandas as pd

def load_economic_data(series_id):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    df = pd.read_csv(url, parse_dates=["observation_date"])
    # Sort by observation date so last row is the latest observation
    df = df.sort_values(by="observation_date").reset_index(drop=True)
    df = df.dropna(subset=[series_id])
    df = df.reset_index(drop=True)
    return df