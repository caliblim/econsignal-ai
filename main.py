import pandas as pd

# Real Fred Data, cleaned and prepared
def load_economic_data(series_id):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    df = pd.read_csv(url, parse_dates=["observation_date"])
    # Sort by observation date so last row is the latest observation
    df = df.sort_values(by="observation_date").reset_index(drop=True)
    df = df.dropna(subset=[series_id])
    df = df.reset_index(drop=True)
    return df

# Average Unemployment Rate
def calculate_average_unemployment(df):
    return df["UNRATE"].mean()

def calculate_monthly_change(df):
    latest = df["UNRATE"].iloc[-1]
    previous = df["UNRATE"].iloc[-2]
    return latest - previous



# Statistical Calculations
### Economic Indicators
unemployment_df = load_economic_data("UNRATE")
cpi_df = load_economic_data("CPIAUCSL")
### Unemployment Statistics 
average = calculate_average_unemployment(unemployment_df)
maximum = unemployment_df["UNRATE"].max()
minimum = unemployment_df["UNRATE"].min()
change = calculate_monthly_change(unemployment_df)
latest_date = unemployment_df["observation_date"].iloc[-1]
### CPI latest observation
latest_cpi = cpi_df["CPIAUCSL"].iloc[-1]
latest_cpi_date = cpi_df["observation_date"].iloc[-1]

# Display Unemployment Results
print("EconSignal AI")

print("\n--- Unemployment Statistics ---")
print(f"Average Unemployment: {average:.2f}%")
print(f"Maximum Unemployment: {maximum:.2f}%")
print(f"Minimum Unemployment: {minimum:.2f}%")
print(f"Monthly Change: {change:.2f} percentage points")
print(f"Latest Observation Date: {latest_date.strftime('%B %Y')}")


print(f"Latest CPI Value: {latest_cpi:.2f}")
print(f"Latest CPI Date: {latest_cpi_date.strftime('%B %Y')}")
