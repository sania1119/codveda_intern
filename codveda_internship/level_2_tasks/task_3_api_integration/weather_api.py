"""
Module: weather_api.py
Description: A production-quality, PEP 8 compliant OpenWeatherMap API interface.
Integrates GET requests, JSON parsing, environment configurations, custom timeout
handling, and a resilient retry mechanism with exponential backoff.
Python Version: 3.12+
"""

import os
import sys
import time
from pathlib import Path
import requests
from dotenv import load_dotenv

# Load env variables from .env file
load_dotenv()


class WeatherClient:
    """
    Client for interacting with OpenWeatherMap API.
    Handles network queries, API errors, timeouts, and retries.
    """

    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key: str | None = None, timeout: int = 5, max_retries: int = 3) -> None:
        self.api_key = api_key or os.getenv("OPENWEATHER_API_KEY")
        self.timeout = timeout
        self.max_retries = max_retries

    def get_weather(self, city: str) -> dict[str, any]:
        """
        Retrieves weather details for the specified city.
        Includes a custom exponential backoff retry mechanism.
        """
        if not self.api_key:
            raise ValueError(
                "API Key is missing! Set the OPENWEATHER_API_KEY env variable or configure it in a .env file."
            )

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        delay = 1.0
        last_exception: Exception | None = None

        for attempt in range(1, self.max_retries + 1):
            try:
                print(f"[*] Fetching weather data (Attempt {attempt}/{self.max_retries})...")
                response = requests.get(self.BASE_URL, params=params, timeout=self.timeout)

                # Explicitly raise exception for status codes 4xx or 5xx
                if response.status_code == 401:
                    raise PermissionError("Unauthorized: Invalid OpenWeatherMap API Key.")
                elif response.status_code == 404:
                    raise KeyError(f"City '{city}' not found in OpenWeatherMap directory.")

                response.raise_for_status()

                # Parse JSON
                return response.json()

            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
                last_exception = e
                print(f"[!] Network issue on attempt {attempt}: {e}")
                if attempt < self.max_retries:
                    print(f"[*] Retrying in {delay} seconds...")
                    time.sleep(delay)
                    delay *= 2  # Exponential backoff
            except requests.exceptions.RequestException as e:
                # HTTP errors or other request anomalies
                raise RuntimeError(f"HTTP request failed: {e}") from e

        # If all retries fail
        raise ConnectionError(
            f"Failed to connect after {self.max_retries} attempts. Last error: {last_exception}"
        )


class WeatherCLI:
    """
    CLI boundary class to format weather outputs and prompt inputs.
    """

    def __init__(self) -> None:
        self.client = WeatherClient()

    def display_weather(self, data: dict[str, any]) -> None:
        """Print formatted weather reports to the console."""
        city = data.get("name")
        country = data.get("sys", {}).get("country")
        temp = data.get("main", {}).get("temp")
        feels_like = data.get("main", {}).get("feels_like")
        humidity = data.get("main", {}).get("humidity")
        wind_speed = data.get("wind", {}).get("speed")
        description = data.get("weather", [{}])[0].get("description", "N/A").title()

        print("\n" + "=" * 50)
        print(f"        WEATHER REPORT: {city.upper()}, {country}        ")
        print("=" * 50)
        print(f"Current Condition : {description}")
        print(f"Temperature       : {temp}°C (Feels like {feels_like}°C)")
        print(f"Humidity          : {humidity}%")
        print(f"Wind Speed        : {wind_speed} m/s")
        print("=" * 50)

    def run(self) -> None:
        """Main client menu and input execution loop."""
        print("=" * 50)
        print("            CODVEDA WEATHER APP (API)            ")
        print("=" * 50)

        # Prompt for key if not set in environment
        if not self.client.api_key:
            print("\n[!] OPENWEATHER_API_KEY environment variable not detected.")
            api_key_input = input("Please enter your OpenWeatherMap API Key (or press Enter for Demo Mode): ").strip()
            if api_key_input:
                self.client.api_key = api_key_input
            else:
                print("\n[*] Entering DEMO MODE (loading simulated weather details)...")
                demo_data = {
                    "name": "London",
                    "sys": {"country": "GB"},
                    "main": {"temp": 18.5, "feels_like": 17.9, "humidity": 72},
                    "wind": {"speed": 4.1},
                    "weather": [{"description": "scattered clouds"}]
                }
                self.display_weather(demo_data)
                return

        city = input("\nEnter city name (e.g. London, Mumbai): ").strip()
        if not city:
            print("Error: City name cannot be empty.")
            return

        try:
            weather_data = self.client.get_weather(city)
            self.display_weather(weather_data)
        except PermissionError as e:
            print(f"\nAuthorization Error: {e}")
        except KeyError as e:
            print(f"\nLookup Error: {e}")
        except (ConnectionError, RuntimeError) as e:
            print(f"\nNetwork/API Error: {e}")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")


def main() -> None:
    """Application entry point."""
    try:
        cli = WeatherCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nWeather application closed. Exiting.")
        sys.exit(0)


if __name__ == "__main__":
    main()
