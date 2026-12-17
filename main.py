
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from scraper.fetcher import PageFetcher
from scraper.parser import parse_books
from scraper.transformer import transform_books
from scraper.exporter import DataExporter
from scraper.report import generate_report


BASE_URL = "https://books.toscrape.com/"


def run_pipeline():
    print("======================================")
    print(" AUTOMATED WEB SCRAPING ETL PIPELINE")
    print("======================================")

    fetcher = PageFetcher(delay=1, max_retries=3)

    all_books = []
    current_url = BASE_URL
    page_number = 1

    while current_url:
        print(f"\nFetching page {page_number}...")

        try:
            html = fetcher.fetch(current_url)

            books = parse_books(html, current_url)

            if not books:
                print("No books found on this page.")
                break

            all_books.extend(books)

            soup = BeautifulSoup(html, "html.parser")
            next_button = soup.select_one("li.next a")

            if next_button:
                current_url = urljoin(
                    current_url,
                    next_button.get("href")
                )
                page_number += 1
            else:
                current_url = None

        except Exception as error:
            print(f"Error processing page: {error}")
            break

    if not all_books:
        print("\nNo data collected. Pipeline stopped.")
        return

    print(f"\nTotal books extracted: {len(all_books)}")

    transformed_books = transform_books(all_books)

    DataExporter.save_csv(transformed_books)
    DataExporter.save_json(transformed_books)

    generate_report(transformed_books)

    print("\n======================================")
    print(" PIPELINE EXECUTION COMPLETED")
    print("======================================")


if __name__ == "__main__":
    run_pipeline()
