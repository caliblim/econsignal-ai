# Real Fred Data, cleaned and prepared
from data_loader import load_economic_data
# Average Unemployment Rate
from economic_stats import calculate_average_unemployment, calculate_monthly_change
# Logging for error handling and debugging
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s"
)

def main():
    # Load Economic Data
    unemployment_df = load_economic_data("UNRATE")
    cpi_df = load_economic_data("CPIAUCSL")

    # Calculate Unemployment Statistics
    average_unemployment = calculate_average_unemployment(unemployment_df)
    monthly_change = calculate_monthly_change(unemployment_df)

    # Get Latest Observations
    latest_unemployment_date = unemployment_df["observation_date"].iloc[-1]
    latest_cpi_date = cpi_df["observation_date"].iloc[-1]
    latest_cpi_value = cpi_df["CPIAUCSL"].iloc[-1]

    # Display Results
    print("EconSignal AI")
    print("\n--- Unemployment Statistics ---")
    print(f"Average Unemployment Rate: {average_unemployment:.2f}%")
    print(f"Monthly Change in Unemployment Rate: {monthly_change:.2f} percentage points")
    print(f"Latest Unemployment Observation Date: {latest_unemployment_date.strftime('%B %Y')}")
    print(f"Latest CPI Value: {latest_cpi_value:.2f}")
    print(f"Latest CPI Observation Date: {latest_cpi_date.strftime('%B %Y')}")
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

# So that main() is only executed when this script is run directly, not when imported as a module
if __name__ == "__main__":
    main()