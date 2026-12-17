
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def parse_books(html, base_url):
    soup = BeautifulSoup(html, "html.parser")

    books = []

    book_cards = soup.select("article.product_pod")

    for card in book_cards:
        title_tag = card.select_one("h3 a")
        price_tag = card.select_one(".price_color")
        availability_tag = card.select_one(".availability")
        rating_tag = card.select_one("p.star-rating")

        if not all([title_tag, price_tag, availability_tag, rating_tag]):
            continue

        title = title_tag.get("title", "").strip()

        price_text = price_tag.get_text(strip=True)
        price = float(
            price_text.replace("£", "").replace("Â", "")
        )

        rating = rating_tag.get("class", [])
        rating = next(
            (word for word in rating if word in
             ["One", "Two", "Three", "Four", "Five"]),
            "Unknown"
        )

        availability = availability_tag.get_text(
            " ", strip=True
        )

        product_url = urljoin(
            base_url,
            title_tag.get("href", "")
        )

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
            "product_url": product_url
        })

    return books
