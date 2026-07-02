"""
Unit tests for the WeatherClient class.
Python Version: 3.12+
"""

import unittest
from unittest.mock import MagicMock, patch
import requests
from weather_api import WeatherClient


class TestWeatherClient(unittest.TestCase):
    """
    Test suite for weathering API request mechanics.
    """

    def setUp(self) -> None:
        # Initialize client with dummy credentials to bypass key check
        self.client = WeatherClient(api_key="dummy_key", timeout=1, max_retries=2)

    def test_missing_api_key_raises_value_error(self) -> None:
        no_key_client = WeatherClient(api_key=None)
        # Ensure it checks env as well (temporarily clear it if present)
        with patch.dict("os.environ", {}, clear=True):
            no_key_client.api_key = None
            with self.assertRaises(ValueError):
                no_key_client.get_weather("London")

    @patch("requests.get")
    def test_get_weather_success(self, mock_get) -> None:
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "name": "London",
            "sys": {"country": "GB"},
            "main": {"temp": 15.0, "feels_like": 14.0, "humidity": 80},
            "wind": {"speed": 5.0},
            "weather": [{"description": "clear sky"}]
        }
        mock_get.return_value = mock_response

        data = self.client.get_weather("London")
        self.assertEqual(data["name"], "London")
        self.assertEqual(data["main"]["temp"], 15.0)
        mock_get.assert_called_once()

    @patch("requests.get")
    def test_get_weather_unauthorized(self, mock_get) -> None:
        mock_response = MagicMock()
        mock_response.status_code = 401
        mock_get.return_value = mock_response

        with self.assertRaises(PermissionError):
            self.client.get_weather("London")

    @patch("requests.get")
    def test_get_weather_not_found(self, mock_get) -> None:
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        with self.assertRaises(KeyError):
            self.client.get_weather("Atlantis")

    @patch("time.sleep")  # Patch sleep to make tests run instantly
    @patch("requests.get")
    def test_get_weather_timeout_retry(self, mock_get, mock_sleep) -> None:
        # Mock requests.get to raise a Timeout twice
        mock_get.side_effect = [
            requests.exceptions.Timeout("Timeout occurred"),
            requests.exceptions.Timeout("Timeout occurred")
        ]

        with self.assertRaises(ConnectionError):
            self.client.get_weather("London")

        # Verify requests.get was called max_retries times (2)
        self.assertEqual(mock_get.call_count, 2)
        # Verify sleep was called once (between attempt 1 and 2)
        mock_sleep.assert_called_once_with(1.0)


if __name__ == "__main__":
    unittest.main()
