import pandas as pd

data = {
    "month": ["January", "February", "March"],
    "unemployment_rate": [4.0, 4.2, 4.1]
}

df = pd.DataFrame(data)

print("EconSignal AI")
print(df)

average = df["unemployment_rate"].mean()
print(f"The average unemployment rate: {average:.2f}%")

max_rate = df["unemployment_rate"].max()
print(f"The maximum unemployment rate: {max_rate:.2f}%")