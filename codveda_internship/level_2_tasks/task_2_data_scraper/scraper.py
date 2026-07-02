"""
Module: scraper.py
Description: A production-quality, PEP 8 compliant Web Scraper.
Connects to websites, parses link anchors (titles/URLs) using BeautifulSoup, and exports results to CSV.
Python Version: 3.12+
"""

import csv
import sys
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup


class WebScraper:
    """
    Manages HTTP connections, HTML parsing, content extraction, and CSV storage.
    """

    def __init__(self, timeout: int = 10) -> None:
        self.timeout = timeout
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/120.0.0.0 Safari/537.36"
        }

    def is_valid_url(self, url: str) -> bool:
        """Verify URL string has scheme and netloc."""
        try:
            parsed = urlparse(url)
            return bool(parsed.scheme and parsed.netloc)
        except Exception:
            return False

    def fetch_html(self, url: str) -> str:
        """
        Fetches the HTML source of a URL.
        Raises:
            requests.RequestException: On connection failures or bad response codes.
        """
        print(f"[1/4] Connecting to target URL: {url} ...")
        response = requests.get(url, headers=self.headers, timeout=self.timeout)

        # Raise HTTPError if status code is 4xx or 5xx
        response.raise_for_status()

        print("[2/4] Successfully fetched page source content.")
        return response.text

    def extract_links(self, html_content: str, base_url: str) -> list[dict[str, str]]:
        """
        Parses HTML content and extracts titles/URLs from anchor tags.
        """
        print("[3/4] Parsing HTML content and extracting links...")
        if not html_content.strip():
            raise ValueError("HTML content is empty or invalid.")

        soup = BeautifulSoup(html_content, "lxml")
        results = []

        # Look for anchor elements with text titles
        anchors = soup.find_all("a", href=True)

        for anchor in anchors:
            title = anchor.get_text().strip()
            href = anchor["href"].strip()

            # Clean and resolve relative URLs to absolute links
            absolute_url = urljoin(base_url, href)

            # Skip empty labels, anchors, or javascript links
            if not title or href.startswith(("#", "javascript:", "mailto:")):
                continue

            results.append({
                "Title": title,
                "URL": absolute_url
            })

        print(f"[*] Found and processed {len(results)} valid links.")
        return results

    def save_to_csv(self, data: list[dict[str, str]], filename: str) -> None:
        """Writes extracted results dictionary list to CSV."""
        print(f"[4/4] Saving results to output CSV file: {filename} ...")
        if not data:
            print("[!] No data extracted. CSV output will not be created.")
            return

        try:
            with open(filename, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=["Title", "URL"])
                writer.writeheader()
                writer.writerows(data)
            print(f"[SUCCESS] Data export completed. Saved to '{filename}'.")
        except PermissionError as e:
            raise PermissionError(f"Permission denied: Unable to write to '{filename}'.") from e
        except Exception as e:
            raise IOError(f"Failed to write CSV file: {e}") from e

    def scrape(self, url: str, output_csv: str) -> None:
        """Orchestrates the full fetching, parsing, and exporting process."""
        if not self.is_valid_url(url):
            raise ValueError(f"Invalid URL formatting: '{url}'. Verify protocol prefix (e.g. http://).")

        html_text = self.fetch_html(url)
        extracted = self.extract_links(html_text, url)
        self.save_to_csv(extracted, output_csv)


def main() -> None:
    """CLI runner logic."""
    print("=" * 50)
    print("             CODVEDA WEB DATA SCRAPER            ")
    print("=" * 50)

    url_to_scrape = input("Enter target website URL to scrape (e.g. https://www.python.org): ").strip()
    csv_name = input("Enter destination CSV file name (e.g. python_links.csv): ").strip()

    if not url_to_scrape or not csv_name:
        print("Error: Target URL and destination CSV name cannot be empty.")
        sys.exit(1)

    scraper = WebScraper()
    try:
        scraper.scrape(url_to_scrape, csv_name)
    except requests.exceptions.Timeout:
        print("\nScraping Failed: Connection timeout. The website took too long to respond.")
    except requests.exceptions.ConnectionError:
        print("\nScraping Failed: Network connection failed. Verify URL or internet status.")
    except requests.exceptions.HTTPError as e:
        print(f"\nScraping Failed: HTTP error response received: {e}")
    except (ValueError, PermissionError, IOError) as e:
        print(f"\nScraping Failed: {e}")
    except KeyboardInterrupt:
        print("\nProcess interrupted by user. Exiting.")
    except Exception as e:
        print(f"\nAn unexpected runtime error occurred: {e}")


if __name__ == "__main__":
    main()
