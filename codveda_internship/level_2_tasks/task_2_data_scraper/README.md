# Task 2: Data Scraper

This project is part of the Codveda Technology Python Development Internship portfolio.

## 1. Project Overview
The **Data Scraper** is a command-line web crawling utility that fetches target websites, parses the response HTML to retrieve all link titles and anchor URLs, and saves the formatted records to a local CSV spreadsheet file.

## 2. Problem Statement
Many simple web scraping scripts crash when encountering missing connections, timeouts, HTTP errors (e.g. 404 or 500), or malformed HTML templates. This project resolves these issues by implementing a structured scraper utilizing BeautifulSoup and requests with detailed try-except blocks for connection issues and invalid URLs.

## 3. Objectives
- Establish standard HTTP query connections.
- Clean and parse HTML bodies using BeautifulSoup's tree operations.
- Extract relative links and resolve them into absolute paths using URL resolution.
- Export records to structured CSV formats with safe file system writes.

## 4. Features
- **Absolute URL Resolution**: Merges relative href directories with the base host URL automatically.
- **Header Masking**: Includes browser User-Agent mock headers to avoid automated access blocks.
- **Interactive Prompts**: Allows users to specify target URLs and output CSV filenames.
- **Robust Verification**: Filters out script, email, anchor-link, and empty-text elements.

## 5. Technologies Used
- **Language**: Python 3.12+
- **Libraries**: `requests`, `beautifulsoup4`, `lxml`
- **Standard Library Modules**: `csv`, `urllib.parse`, `sys`, `unittest`, `tempfile`

## 6. Folder Structure
```text
task_2_data_scraper/
├── scraper.py             # Main application file
├── test_scraper.py        # Unit test suite
├── requirements.txt       # Project dependencies list
└── README.md              # Project documentation
```

## 7. Complete Source Code
Can be viewed in [scraper.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_2_tasks/task_2_data_scraper/scraper.py).

## 8. Line-by-line Explanation
- **Lines 13-25 (`WebScraper` initialization)**: Defines `timeout` and `headers` to resemble standard browser agents.
- **Lines 27-32 (`is_valid_url`)**: Validates input syntax by checking scheme and netloc via `urlparse`.
- **Lines 34-45 (`fetch_html`)**: Makes a `requests.get` call. Triggers `.raise_for_status()` to flag HTTP faults.
- **Lines 47-75 (`extract_links`)**: Feeds HTML into `BeautifulSoup` with the `lxml` parser. Loops over all `<a>` tags and cleans titles/URLs, converting relative paths using `urljoin`.
- **Lines 77-94 (`save_to_csv`)**: Writes a list of dictionaries to a CSV file using `csv.DictWriter`.

## 9. Error Handling
- **requests.exceptions.Timeout**: Handled when connection limits are exceeded.
- **requests.exceptions.ConnectionError**: Handled when DNS resolution or network connectivity fails.
- **requests.exceptions.HTTPError**: Catches server side responses (such as 403 Forbidden or 404 Not Found).
- **ValueError**: Raised if HTML content is blank or URL format is incorrect.

## 10. Testing Guide
To run unit tests (uses `unittest.mock` to mock web requests):
```bash
python -m unittest test_scraper.py
```

## 11. Sample Output
```text
==================================================
             CODVEDA WEB DATA SCRAPER            
==================================================
Enter target website URL to scrape (e.g. https://www.python.org): https://www.python.org
Enter destination CSV file name (e.g. python_links.csv): python.csv

[1/4] Connecting to target URL: https://www.python.org ...
[2/4] Successfully fetched page source content.
[3/4] Parsing HTML content and extracting links...
[*] Found and processed 154 valid links.
[4/4] Saving results to output CSV file: python.csv ...
[✓] Data export completed. Saved to 'python.csv'.
```

## 12. Requirements.txt
Included in [requirements.txt](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_2_tasks/task_2_data_scraper/requirements.txt).

## 13. GitHub Repository Structure
```text
codveda_internship/
├── level_2_tasks/
│   └── task_2_data_scraper/
│       ├── scraper.py
│       ├── test_scraper.py
│       ├── requirements.txt
│       └── README.md
```

## 14. Resume Project Description
**Modular Web Data Scraper (Codveda Internship)**: Developed a resilient web crawler in Python. Integrated `BeautifulSoup` and `requests` to fetch and extract hyperlink metadata from structured DOM hierarchies. Built mock request assertions to guarantee robust parsing behavior across complex web structures.

## 15. LinkedIn Project Description
🌐 Project 5 complete! Created a Python Web Scraper designed to extract page links and titles to CSV. Leveraged BeautifulSoup and mock test validations to ensure robust handling of HTTP failures. #WebScraping #BeautifulSoup #Requests #SoftwareInternship

## 16. Viva Interview Questions with Answers
- **Q**: What is the purpose of `.raise_for_status()` in the requests library?
  - **A**: It automatically throws a `HTTPError` exception if the server returns an unsuccessful HTTP status code (4xx or 5xx), simplifying response verification.
- **Q**: Why should we parse relative links using `urljoin`?
  - **A**: Websites often list local paths (e.g. `/about`). `urljoin` reconstructs these relative links into absolute URLs by combining them with the source site domain.

## 17. Common Mistakes
- Scraping without a custom User-Agent, which can result in requests being blocked by target servers.
- Not closing file handles properly or ignoring Unicode decoding differences during file writes.

## 18. Possible Enhancements
- Scrape elements inside specific HTML/CSS containers (like articles, navs, footers) to target content.
- Support multi-threaded scraper tasks to scan multiple pages concurrently.
