"""
CodeAlpha Project: Web Scraping and Dataset Collection
Scrapes the public practice website https://books.toscrape.com/
Designed for learning. Uses respectful request delays and extracts public catalogue data.
"""
import csv
import json
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
OUTPUT_DIR = Path("data")
CSV_PATH = OUTPUT_DIR / "books_dataset.csv"
JSON_PATH = OUTPUT_DIR / "books_dataset.json"

HEADERS = {
    "User-Agent": "CodeAlpha-WebScraping-Learning-Project/1.0 (educational use)"
}
RATING_MAP = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
}


def get_soup(url, session):
    """Download one page and parse its HTML."""
    response = session.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def scrape_book_page(book_url, session):
    """Extract details from one book's product page."""
    soup = get_soup(book_url, session)
    title_tag = soup.select_one("div.product_main h1")
    price_tag = soup.select_one("div.product_main p.price_color")
    availability_tag = soup.select_one("div.product_main p.instock")
    rating_tag = soup.select_one("div.product_main p.star-rating")
    description_tag = soup.select_one("#product_description + p")
    category_tag = soup.select("ul.breadcrumb li a")

    rating_word = ""
    if rating_tag:
        classes = rating_tag.get("class", [])
        rating_word = next((c for c in classes if c in RATING_MAP), "")

    category = category_tag[-1].get_text(strip=True) if category_tag else "Unknown"

    return {
        "title": title_tag.get_text(strip=True) if title_tag else "",
        "price": price_tag.get_text(strip=True) if price_tag else "",
        "availability": availability_tag.get_text(" ", strip=True) if availability_tag else "",
        "rating": RATING_MAP.get(rating_word, 0),
        "category": category,
        "description": description_tag.get_text(" ", strip=True) if description_tag else "",
        "product_url": book_url,
    }


def scrape_catalogue(session, max_pages=None):
    """Walk through catalogue pagination and collect each book."""
    current_url = BASE_URL
    books = []
    page_number = 0

    while current_url:
        page_number += 1
        if max_pages is not None and page_number > max_pages:
            break

        print(f"[INFO] Scraping catalogue page {page_number}: {current_url}")
        soup = get_soup(current_url, session)

        product_links = soup.select("article.product_pod h3 a")
        for link in product_links:
            book_url = urljoin(current_url, link.get("href", ""))
            try:
                book = scrape_book_page(book_url, session)
                books.append(book)
                print(f"  [OK] {book['title']}")
                time.sleep(0.25)  # polite delay between product requests
            except requests.RequestException as exc:
                print(f"  [WARNING] Could not scrape {book_url}: {exc}")

        next_link = soup.select_one("li.next a")
        current_url = urljoin(current_url, next_link["href"]) if next_link else None
        time.sleep(0.5)  # polite delay between catalogue pages

    return books


def save_dataset(books):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if not books:
        print("[WARNING] No records collected. No output files were created.")
        return

    fieldnames = list(books[0].keys())
    with CSV_PATH.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    with JSON_PATH.open("w", encoding="utf-8") as file:
        json.dump(books, file, indent=4, ensure_ascii=False)

    print(f"\n[SUCCESS] Saved {len(books)} records.")
    print(f"CSV:  {CSV_PATH}")
    print(f"JSON: {JSON_PATH}")


def main():
    print("=" * 60)
    print("CODEALPHA - WEB SCRAPING PROJECT")
    print("Source: Books to Scrape (practice website)")
    print("=" * 60)

    with requests.Session() as session:
        try:
            books = scrape_catalogue(session)
            save_dataset(books)
        except requests.RequestException as exc:
            print(f"[ERROR] Website request failed: {exc}")
            print("Check your internet connection and try again.")


if __name__ == "__main__":
    main()
