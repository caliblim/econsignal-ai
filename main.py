import pandas as pd

# Real Fred Data
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE"

df = pd.read_csv(url)
# Examining DataFrame
print(df.head())
print(df.tail())
print(df.columns)
print(df.dtypes)

# Average Unemployment Rate
average = df["UNRATE"].mean()
print(f"Average Unemployment: {average:.2f}%")

# Maximum and Minimum Unemployment Rate
maximum = df["UNRATE"].max()
print(f"Maximum Unemployment: {maximum:.2f}%")
minimum = df["UNRATE"].min()
print(f"Minimum Unemployment: {minimum:.2f}%")

# Change in Unemployment Rate
latest = df["UNRATE"].iloc[-1]
previous = df["UNRATE"].iloc[-2]
change = latest - previous
print(f"Monthly Change: {change:.2f} percentage points")

df["observation_date"] = pd.to_datetime(df["observation_date"])
latest_date = df["observation_date"].iloc[-1]
# Used strftime to format the date in a more readable way
print(f"Latest Observation Date: {latest_date.strftime('%B %Y')}")