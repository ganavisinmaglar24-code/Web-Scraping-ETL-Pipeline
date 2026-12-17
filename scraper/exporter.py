
import csv
import json
import os


class DataExporter:

    @staticmethod
    def save_csv(books, filename="data/books.csv"):
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        if not books:
            print("No book data available to export.")
            return

        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=books[0].keys()
            )

            writer.writeheader()
            writer.writerows(books)

        print(f"CSV file saved: {filename}")

    @staticmethod
    def save_json(books, filename="data/books.json"):
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(books, file, indent=4, ensure_ascii=False)

        print(f"JSON file saved: {filename}")
