"""
Unit tests for the WebScraper class.
Python Version: 3.12+
"""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch
import requests
from scraper import WebScraper


class TestWebScraper(unittest.TestCase):
    """
    Test suite for web scraping operations and error handling.
    """

    def setUp(self) -> None:
        self.scraper = WebScraper()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_dir_path = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_is_valid_url(self) -> None:
        self.assertTrue(self.scraper.is_valid_url("https://www.google.com"))
        self.assertTrue(self.scraper.is_valid_url("http://python.org"))
        self.assertFalse(self.scraper.is_valid_url("google.com"))
        self.assertFalse(self.scraper.is_valid_url("ftp:///something"))

    @patch("requests.get")
    def test_fetch_html_success(self, mock_get) -> None:
        mock_response = MagicMock()
        mock_response.text = "<html><body>Some content</body></html>"
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        content = self.scraper.fetch_html("https://example.com")
        self.assertEqual(content, "<html><body>Some content</body></html>")
        mock_get.assert_called_once_with(
            "https://example.com", headers=self.scraper.headers, timeout=self.scraper.timeout
        )

    @patch("requests.get")
    def test_fetch_html_http_error(self, mock_get) -> None:
        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("404 Client Error")
        mock_get.return_value = mock_response

        with self.assertRaises(requests.exceptions.HTTPError):
            self.scraper.fetch_html("https://example.com/notfound")

    def test_extract_links(self) -> None:
        html = """
        <html>
            <body>
                <a href="/about">About Us</a>
                <a href="https://other.com/contact">Contact Page</a>
                <a href="#anchor">Hash link</a>
                <a href="javascript:void(0)">JS link</a>
            </body>
        </html>
        """
        results = self.scraper.extract_links(html, "https://example.com")
        # Should filter out hash and javascript links. Base URL should resolve relative paths.
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["Title"], "About Us")
        self.assertEqual(results[0]["URL"], "https://example.com/about")
        self.assertEqual(results[1]["Title"], "Contact Page")
        self.assertEqual(results[1]["URL"], "https://other.com/contact")

    def test_extract_links_empty_html_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.scraper.extract_links("", "https://example.com")

    def test_save_to_csv(self) -> None:
        data = [
            {"Title": "Home", "URL": "https://example.com/"},
            {"Title": "Docs", "URL": "https://example.com/docs"}
        ]
        csv_file = self.temp_dir_path / "output.csv"
        self.scraper.save_to_csv(data, str(csv_file))

        self.assertTrue(csv_file.exists())
        content = csv_file.read_text(encoding="utf-8")
        self.assertIn("Title,URL", content)
        self.assertIn("Home,https://example.com/", content)
        self.assertIn("Docs,https://example.com/docs", content)


if __name__ == "__main__":
    unittest.main()
