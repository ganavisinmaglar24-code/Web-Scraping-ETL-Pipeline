# Automated Web Scraping & Data Extraction Pipeline

## Project Overview

The Automated Web Scraping & Data Extraction Pipeline is a Python-based project that collects book information from a public website, extracts useful details, cleans and transforms the collected data, and exports it into structured CSV and JSON files.

The project also generates a summary report containing statistical information about the collected books.

## Website Used

Books to Scrape: https://books.toscrape.com/

This website is designed for practicing web scraping.

## Features

- Automated extraction of book information.
- Custom HTTP headers and User-Agent.
- Request rate limiting.
- Retry logic for temporary request failures.
- HTML parsing using BeautifulSoup.
- Data cleaning and transformation.
- Export data into CSV and JSON formats.
- Summary statistics report generation.
- Automated testing using Pytest.

## Technologies Used

- Python 3.14
- Requests
- BeautifulSoup4
- CSV and JSON
- Pytest
- Pytest-Cov

## Project Structure

```text
Web_Scraping_ETL_Pipeline/
│
├── scraper/
│   ├── __init__.py
│   ├── fetcher.py
│   ├── parser.py
│   ├── transformer.py
│   ├── exporter.py
│   └── report.py
│
├── data/
│   ├── books.csv
│   └── books.json
│
├── reports/
│   └── summary_report.txt
│
├── tests/
│   ├── test_scraper.py
│   └── test_fetcher.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Web_Scraping_ETL_Pipeline
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Execute:

```bash
python main.py
```

The pipeline automatically fetches book information and generates CSV, JSON and summary report files.

## Run Tests

Execute:

```bash
python -m pytest -v
```

## Test Coverage

The project currently has:

- 9 passing tests.
- 93% overall code coverage.

Run the coverage report:

```bash
python -m pytest --cov=scraper --cov-report=term-missing
```

## Results

The pipeline successfully collected 1,000 book records from 50 pages.

| Metric | Result |
|---|---:|
| Total Books | 1,000 |
| Average Price | £35.07 |
| Minimum Price | £10.00 |
| Maximum Price | £59.99 |
| In-stock Books | 1,000 |

## Output Files

- `data/books.csv` – Extracted book data in CSV format.
- `data/books.json` – Extracted book data in JSON format.
- `reports/summary_report.txt` – Statistical summary of collected data.

## Conclusion

This project demonstrates a complete web scraping and ETL workflow using Python. It covers data extraction, parsing, transformation, storage, reporting and automated testing.
