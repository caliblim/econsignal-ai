# Logging for error handling and debugging
import logging

# Real Fred Data, cleaned and prepared
from data_loader import load_economic_data
# Average Unemployment Rate
from economic_stats import calculate_average_unemployment, calculate_monthly_change
# Class for Economic Series Data
from economic_series import EconomicSeries

def main():
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s"
    )

    # Load economic data
    unemployment_df = load_economic_data("UNRATE")
    cpi_df = load_economic_data("CPIAUCSL")

    # Create EconomicSeries objects
    unemployment = EconomicSeries("UNRATE", unemployment_df)
    cpi = EconomicSeries("CPIAUCSL", cpi_df)

    # Calculate unemployment statistics
    average = unemployment.average()
    maximum = unemployment_df["UNRATE"].max()
    minimum = unemployment_df["UNRATE"].min()
    change = calculate_monthly_change(unemployment_df)

    # Retrieve latest observations
    latest_unemployment = unemployment.latest()
    latest_unemployment_date = unemployment_df["observation_date"].iloc[-1]

    latest_cpi = cpi.latest()
    latest_cpi_date = cpi_df["observation_date"].iloc[-1]

    # Display results
    print("EconSignal AI")
    
    print("\n--- Unemployment Statistics ---")
    print(f"Average Unemployment: {average:.2f}%")
    print(f"Maximum Unemployment: {maximum:.2f}%")
    print(f"Minimum Unemployment: {minimum:.2f}%")
    print(f"Monthly Change: {change:+.2f} percentage points")
    print(f"Latest Unemployment: {latest_unemployment:.2f}%")
    print(f"Latest Observation Date: {latest_unemployment_date.strftime('%B %Y')}")

    print("\n--- Consumer Price Index ---")
    print(f"Latest CPI Value: {latest_cpi:.2f}")
    print(f"Latest CPI Date: {latest_cpi_date.strftime('%B %Y')}")

# So that main() is only executed when this script is run directly, not when imported as a module
if __name__ == "__main__":
    main()