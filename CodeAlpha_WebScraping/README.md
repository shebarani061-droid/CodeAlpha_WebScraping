# CodeAlpha_WebScraping

## Project Title
Web Scraping and Dataset Collection Using Python

## Objective
To collect publicly available book catalogue information from the practice website Books to Scrape, parse HTML using BeautifulSoup, and create structured CSV and JSON datasets for analysis.

## Tools and Technologies
- Python 3
- Visual Studio Code
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- CSV and JSON

## Data Source
https://books.toscrape.com/

This is a practice website created for learning web scraping. The project collects book title, price, availability, rating, category, description, and product page URL.

## Project Structure
```text
CodeAlpha_WebScraping/
│
├── scraper.py
├── analyze.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── (scraped CSV and JSON files are created here)
└── output/
    ├── (analysis-ready CSV is created here)
    ├── category_counts.png
    └── rating_distribution.png
```

## Setup in VS Code

1. Install Python 3 and Visual Studio Code.
2. Download or clone this repository.
3. Open the `CodeAlpha_WebScraping` folder in VS Code.
4. Open Terminal → New Terminal.
5. Create a virtual environment:

   Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

6. Install packages:
   ```bash
   pip install -r requirements.txt
   ```

## Run the Project

First, scrape the website:
```bash
python scraper.py
```

Then analyze the collected dataset:
```bash
python analyze.py
```

The scraper visits catalogue pages, follows pagination, opens each book page, extracts details, and saves:
- `data/books_dataset.csv`
- `data/books_dataset.json`

The analysis script creates:
- `output/books_analysis_ready.csv`
- `output/category_counts.png`
- `output/rating_distribution.png`

## Expected Dataset Columns
| Column | Description |
|---|---|
| title | Book title |
| price | Listed price |
| availability | Availability text |
| rating | Rating converted to a number from 1 to 5 |
| category | Book category |
| description | Product description, when available |
| product_url | Product page address |

## Concepts Demonstrated
- HTTP requests
- HTML parsing
- CSS selectors
- Extracting text and attributes
- URL navigation and pagination
- Error handling
- Respectful request delays
- Dataset creation
- Basic data cleaning and exploratory data analysis
- Data visualization

## Notes
- Run the scraper while connected to the internet.
- The website may change its HTML structure; selectors may then need updating.
- This project is for educational practice. Check a website's terms and scraping rules before collecting data from other websites. Do not bypass logins, CAPTCHAs, access controls, or rate limits.
- Generated CSV, JSON, and chart files appear only after running the scripts.

## Author
CodeAlpha Web Scraping Project
