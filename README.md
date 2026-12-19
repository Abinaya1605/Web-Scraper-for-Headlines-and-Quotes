Web Scraper for Headlines & Quotes

Project Description

This project is a Python-based Web Scraper that collects quotes, authors, and tags from a practice website using Requests and BeautifulSoup. The extracted information is saved in JSON and TXT files.

Features

- Fetches data from a public website.
- Extracts quotes and author names.
- Collects tags related to each quote.
- Scrapes multiple pages automatically.
- Handles HTTP request errors.
- Saves collected data in JSON format.
- Saves readable results in a TXT file.
- Displays a summary of collected quotes.
- Identifies the most quoted author and common tag.

Technologies Used

- Python
- Requests
- BeautifulSoup
- JSON

Website Used

https://quotes.toscrape.com

This website is designed for practising web scraping and is used as the project's data source.

Project Files

- "scraper.py" – Main Python scraping program.
- "quotes.json" – Extracted data in JSON format.
- "quotes.txt" – Extracted data in readable text format.

How to Run

1. Install the required libraries:
   pip install requests beautifulsoup4
2. Run the Python program:
   python scraper.py
3. The program collects quotes and saves the results in JSON and TXT files.

Responsible Scraping

- Uses a public practice website.
- Includes a request timeout.
- Adds a one-second delay between page requests.
- Does not collect personal information.
- Uses the website only for educational purposes.

Expected Outcome

To gain practical knowledge of web scraping, HTTP requests, HTML parsing, data extraction, and file handling using Python.
