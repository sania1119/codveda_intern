# Task 3: API Integration

This project is part of the Codveda Technology Python Development Internship portfolio.

## 1. Project Overview
The **API Integration Weather Client** is a CLI utility that fetches real-time weather summaries from the OpenWeatherMap API. It implements environment-based configurations, response validation, connection timeout safety, and a resilient exponential backoff retry loop for network robustness.

## 2. Problem Statement
Production integrations are vulnerable to intermittent network drops, API changes, or quota lockouts. Standard scripts fail to handle timeouts or lack retry attempts, resulting in poor user experience. This project resolves these issues by creating a client that checks environment keys, retries queries using exponential wait adjustments, and parses JSON structures safely.

## 3. Objectives
- Establish standard GET calls to RESTful Web APIs.
- Configure variable parameters (city details, metric formats).
- Build a resilient custom retry backoff handler.
- Verify JSON responses and translate key value structures into user-friendly summaries.

## 4. Features
- **Resilient Retry Loop**: Tries connection up to 3 times, doubling the sleep interval on successive timeouts.
- **Environment Management**: Integrates `.env` load files via `python-dotenv`.
- **Demo Mode**: Allows exploring the application without registering an API key by feeding static mock weather details.
- **Detail Validation**: Identifies 401 Unauthorized API keys and 404 Missing City parameters directly.

## 5. Technologies Used
- **Language**: Python 3.12+
- **Libraries**: `requests`, `python-dotenv`
- **Standard Library Modules**: `os`, `sys`, `time`, `pathlib`, `unittest`, `unittest.mock`

## 6. Folder Structure
```text
task_3_api_integration/
├── weather_api.py         # Main application file
├── test_weather_api.py    # Unit test suite
├── requirements.txt       # Project dependencies list
└── README.md              # Project documentation
```

## 7. Complete Source Code
Can be viewed in [weather_api.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_2_tasks/task_3_api_integration/weather_api.py).

## 8. Line-by-line Explanation
- **Lines 17-21 (`load_dotenv`)**: Reads key-value configurations from the workspace directory.
- **Lines 24-87 (`WeatherClient` class)**:
  - **`get_weather` (Lines 37-87)**: Formulates API parameters. Loops up to `max_retries` with exponential backoff (`delay *= 2`) to handle connection failures. Raises `PermissionError` on unauthorized HTTP 401 status or `KeyError` on city lookup HTTP 404 status.
- **Lines 90-146 (`WeatherCLI` interface handler)**: Handles input checks and prints details. Includes a fallback static data display for Demo Mode if no API key is specified.

## 9. Error Handling
- **Missing API Key**: Raises a warning if `OPENWEATHER_API_KEY` is not configured in `.env` or input.
- **Invalid API Key**: Detects HTTP 401 and raises a clean warning.
- **City Not Found**: Handles HTTP 404 and displays a city lookup failure message.
- **Network Failures / Timeouts**: Implements the retry backoff and handles connection drops gracefully.

## 10. Testing Guide
To run unit tests (mocks API calls to simulate timeouts, invalid keys, and successful responses):
```bash
python -m unittest test_weather_api.py
```

## 11. Sample Output
```text
==================================================
            CODVEDA WEATHER APP (API)            
==================================================

Enter city name (e.g. London, Mumbai): Mumbai
[*] Fetching weather data (Attempt 1/3)...

==================================================
        WEATHER REPORT: MUMBAI, IN        
==================================================
Current Condition : Haze
Temperature       : 31.05°C (Feels like 38.05°C)
Humidity          : 74%
Wind Speed        : 3.6 m/s
==================================================
```

## 12. Requirements.txt
Included in [requirements.txt](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_2_tasks/task_3_api_integration/requirements.txt).

## 13. GitHub Repository Structure
```text
codveda_internship/
├── level_2_tasks/
│   └── task_3_api_integration/
│       ├── weather_api.py
│       ├── test_weather_api.py
│       ├── requirements.txt
│       └── README.md
```

## 14. Resume Project Description
**Resilient API Integration Weather Client (Codveda Internship)**: Built a modular Python weather client integrating the OpenWeatherMap REST API. Implemented a resilient connection retry system with exponential backoff, secured calls against timeouts, and handled JSON parsing and authentication exceptions.

## 15. LinkedIn Project Description
🌤️ Project 6 completed! Built a Python Weather Client that integrates with the OpenWeatherMap API. Implemented exponential backoff retries and timeout protection to handle network instability. #API #REST #PythonDev #SoftwareEngineering #CleanCode

## 16. Viva Interview Questions with Answers
- **Q**: What is exponential backoff?
  - **A**: It is an algorithm that increases the waiting time between consecutive retry attempts (e.g., 1s, 2s, 4s) to allow a failing service or network to recover without overloading it.
- **Q**: Why do we load API credentials using environment files (`.env`)?
  - **A**: Hardcoding secrets is a security risk. Storing credentials in `.env` and ignoring them in source control (`.gitignore`) keeps sensitive keys secure.

## 17. Common Mistakes
- Hardcoding API keys directly in code, exposing them to GitHub.
- Failing to set a connection timeout, which can cause the application to hang indefinitely.

## 18. Possible Enhancements
- Support multi-day weather forecasts.
- Cache weather responses locally to reduce API queries.
