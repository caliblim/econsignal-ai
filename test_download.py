# Error Handling Test for download_csv function

# Imports
from unittest.mock import Mock, patch
from requests.exceptions import ConnectionError
# Import the function to be tested
from data_loader import download_csv

### Successful Download Test
# Simulated response object
fake_response = Mock()
# CSV content returned by fake_response
fake_response.text = "observation_date,UNRATE\n2026-01-01,4.3\n"
# call simulated successful download
fake_response.raise_for_status.return_value = None

### Failed Download followed by successful retry
with patch(
    "data_loader.requests.get",
    side_effect=[
        ConnectionError("Temporary connection failure"),
        fake_response
    ]
) as mock_get:

    with patch("data_loader.time.sleep"):

        result = download_csv(
            "https://example.com/test.csv",
            max_attempts=3
        )

    print(result)
    print(f"Number of attempts: {mock_get.call_count}")

assert mock_get.call_count == 2
assert result == fake_response.text
print("Retry test passed.")


### Failed Download Test (3 Failed attempts)
# Raise runtime error after 3 failed attempts
with patch(
    "data_loader.requests.get",
    side_effect=[
        ConnectionError("Temporary connection failure"),
        ConnectionError("Temporary connection failure"),
        ConnectionError("Temporary connection failure")
    ]
) as mock_get:
    with patch("data_loader.time.sleep"):
        try:
            download_csv(
                "https://example.com/test.csv",
                max_attempts=3
            )
        except RuntimeError as e:
            print(f"Caught expected RuntimeError: {e}")
        else:
            raise AssertionError(
                "Expected RuntimeError, but no exception occurred."
            )
    assert mock_get.call_count == 3
    print("Test passed: All three attempts failed correctly.")