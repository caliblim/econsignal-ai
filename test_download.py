# Error Handling Test for download_csv function

# Imports
from unittest.mock import Mock, patch
from requests.exceptions import ConnectionError
# Import the function to be tested
from data_loader import download_json


# Fake API parameters (not your real API key)
params = {
    "series_id": "UNRATE",
    "api_key": "fake-test-key",
    "file_type": "json"
}


### Successful Download Test
# Simulated response object
fake_response = Mock()
fake_response.raise_for_status.return_value = None
fake_response.json.return_value = {
    "observations": [
        {"date": "2026-01-01", "value": "4.3"}
    ]
}

# TEST 1: First attempt fails, second succeeds
with patch(
    "data_loader.requests.get",
    side_effect=[
        ConnectionError("Temporary failure"),
        fake_response
    ]
) as mock_get:

    with patch("data_loader.time.sleep") as mock_sleep:
        result = download_json(
            "https://example.com/api",
            params,
            max_attempts=3
        )

    assert mock_get.call_count == 2
    mock_sleep.assert_called_once_with(1)
    assert result == fake_response.json.return_value

print("Test 1 passed: Retry succeeded.")


# TEST 2: All three attempts fail
with patch(
    "data_loader.requests.get",
    side_effect=ConnectionError("Temporary failure")
) as mock_get:

    with patch("data_loader.time.sleep"):
        try:
            download_json(
                "https://example.com/api",
                params,
                max_attempts=3
            )
        except RuntimeError:
            pass
        else:
            raise AssertionError("Expected RuntimeError.")

    assert mock_get.call_count == 3

print("Test 2 passed: Three failed attempts handled.")