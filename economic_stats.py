# For economic statistics calculations, we will create a separate module called economic_stats.py. This module will contain functions to calculate average unemployment and monthly changes in unemployment rates.

def calculate_average_unemployment(df):
    return df["UNRATE"].mean()

def calculate_monthly_change(df):
    latest = df["UNRATE"].iloc[-1]
    previous = df["UNRATE"].iloc[-2]
    return latest - previous