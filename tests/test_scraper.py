
from scraper.parser import parse_books
from scraper.transformer import transform_books
import csv
import json

from scraper.exporter import DataExporter
from scraper.report import generate_report


def test_parse_books():
    html = """
    <html>
        <body>
            <article class="product_pod">
                <p class="star-rating Three"></p>
                <h3>
                    <a href="catalogue/test-book_1/index.html"
                       title="Test Book">Test Book</a>
                </h3>
                <div class="product_price">
                    <p class="price_color">£25.99</p>
                    <p class="availability">
                        In stock
                    </p>
                </div>
            </article>
        </body>
    </html>
    """

    books = parse_books(
        html,
        "https://books.toscrape.com/"
    )

    assert len(books) == 1
    assert books[0]["title"] == "Test Book"
    assert books[0]["price"] == 25.99
    assert books[0]["rating"] == "Three"


def test_transform_books():
    books = [{
        "title": " Test Book ",
        "price": 25.999,
        "rating": "three",
        "availability": " In stock ",
        "product_url": "https://example.com/book"
    }]

    result = transform_books(books)

    assert result[0]["title"] == "Test Book"
    assert result[0]["price"] == 26.0
    assert result[0]["rating"] == "Three"
    assert result[0]["availability"] == "In stock"


def test_parse_empty_page():
    books = parse_books(
        "<html><body></body></html>",
        "https://books.toscrape.com/"
    )

    assert books == []
    
def test_save_csv(tmp_path):
    books = [{
        "title": "Test Book",
        "price": 25.99,
        "rating": "Three",
        "availability": "In stock",
        "product_url": "https://example.com/book"
    }]

    file_path = tmp_path / "books.csv"

    DataExporter.save_csv(books, str(file_path))

    with open(file_path, encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["title"] == "Test Book"


def test_save_json(tmp_path):
    books = [{
        "title": "Test Book",
        "price": 25.99,
        "rating": "Three",
        "availability": "In stock",
        "product_url": "https://example.com/book"
    }]

    file_path = tmp_path / "books.json"

    DataExporter.save_json(books, str(file_path))

    with open(file_path, encoding="utf-8") as file:
        data = json.load(file)

    assert data[0]["title"] == "Test Book"


def test_generate_report(tmp_path):
    books = [
        {"title": "Book A", "price": 20.0, "rating": "Three",
         "availability": "In stock", "product_url": "url1"},
        {"title": "Book B", "price": 40.0, "rating": "Five",
         "availability": "In stock", "product_url": "url2"}
    ]

    file_path = tmp_path / "report.txt"

    generate_report(books, str(file_path))

    report = file_path.read_text(encoding="utf-8")

    assert "Total books collected: 2" in report
    assert "Average book price: £30.00" in report
    assert "Minimum book price: £20.00" in report
    assert "Maximum book price: £40.00" in report

