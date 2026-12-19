
import requests
from bs4 import BeautifulSoup
import json
import time
from collections import Counter

BASE_URL = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "Student Learning Project"
}


def scrape_quotes():

    url = BASE_URL + "/"
    all_quotes = []

    while url:

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            quote_items = soup.select("div.quote")

            for item in quote_items:

                text = item.select_one("span.text")
                author = item.select_one("small.author")

                if text is None or author is None:
                    continue

                tags = [
                    tag.get_text(strip=True)
                    for tag in item.select("a.tag")
                ]

                quote_data = {
                    "quote": text.get_text(strip=True),
                    "author": author.get_text(strip=True),
                    "tags": tags
                }

                all_quotes.append(quote_data)

            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL + next_page["href"]
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as error:
            print("Website connection error:", error)
            break

    return all_quotes


def save_data(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes,
            file,
            indent=4,
            ensure_ascii=False
        )

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for number, item in enumerate(quotes, 1):

            file.write(f"Quote {number}\n")
            file.write(item["quote"] + "\n")
            file.write("Author: " + item["author"] + "\n")
            file.write("Tags: " + ", ".join(item["tags"]) + "\n")
            file.write("-" * 50 + "\n")


def show_summary(quotes):

    print("\n----- SCRAPING SUMMARY -----")

    print("Total quotes collected:", len(quotes))

    if not quotes:
        print("No quotes were collected.")
        return

    authors = Counter(
        item["author"] for item in quotes
    )

    tags = Counter(
        tag
        for item in quotes
        for tag in item["tags"]
    )

    print("Most quoted author:", authors.most_common(1)[0][0])

    if tags:
        print("Most common tag:", tags.most_common(1)[0][0])

    print("----------------------------")


def main():

    print("WEB SCRAPER FOR QUOTES")
    print("Collecting quotes...")

    quotes = scrape_quotes()

    save_data(quotes)

    show_summary(quotes)

    print("\nFiles saved successfully!")
    print("Check quotes.json and quotes.txt")


if __name__ == "__main__":
    main()
    