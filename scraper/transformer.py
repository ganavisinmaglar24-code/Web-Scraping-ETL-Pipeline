
def transform_books(books):
    cleaned_books = []

    for book in books:
        cleaned_book = {
            "title": book["title"].strip(),
            "price": round(float(book["price"]), 2),
            "rating": book["rating"].strip().title(),
            "availability": book["availability"].strip(),
            "product_url": book["product_url"].strip()
        }

        cleaned_books.append(cleaned_book)

    return cleaned_books
