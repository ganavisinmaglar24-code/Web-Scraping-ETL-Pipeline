
from collections import Counter
from statistics import mean


def generate_report(books, filename="reports/summary_report.txt"):

    if not books:
        print("No data available to generate report.")
        return

    prices = [book["price"] for book in books]

    ratings = Counter(
        book["rating"] for book in books
    )

    availability = Counter(
        book["availability"] for book in books
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write("========== BOOK SCRAPING SUMMARY REPORT ==========\n\n")

        file.write(f"Total books collected: {len(books)}\n")
        file.write(f"Average book price: £{mean(prices):.2f}\n")
        file.write(f"Minimum book price: £{min(prices):.2f}\n")
        file.write(f"Maximum book price: £{max(prices):.2f}\n")

        file.write("\nRating Distribution:\n")
        for rating, count in ratings.items():
            file.write(f"{rating}: {count} books\n")

        file.write("\nAvailability Distribution:\n")
        for status, count in availability.items():
            file.write(f"{status}: {count} books\n")

    print(f"Summary report generated: {filename}")
