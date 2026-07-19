import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/catalogue/category/books/fiction_10/"
HEADERS = {"User-Agent": "Mozilla/5.0"}

# Rating words to numbers
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

all_books = []
page = 1

while True:
    url = f"{BASE_URL}page-{page}.html" if page > 1 else f"{BASE_URL}index.html"
    response = requests.get(url, headers=HEADERS)
    response.encoding = "utf-8"  # fix garbled currency symbols

    if response.status_code != 200:
        print(f"Stopped at page {page} (status {response.status_code})")
        break

    soup = BeautifulSoup(response.text, "lxml")
    books = soup.find_all("article", class_="product_pod")

    if not books:
        break

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.strip()
        rating_word = book.p["class"][1]
        availability = book.find("p", class_="instock availability").text.strip()

        all_books.append({
            "title": title,
            "price": price,
            "rating": RATING_MAP.get(rating_word, None),
            "availability": availability
        })

    print(f"Scraped page {page} — {len(books)} books")
    page += 1
    time.sleep(1)  # be polite to the server

# Convert to DataFrame
df = pd.DataFrame(all_books)

# Clean price column: strip out any non-numeric characters (handles encoding issues safely)
df["price"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)

# Clean availability column (optional: keep only "In stock" or "Out of stock")
df["availability"] = df["availability"].str.strip()

# Save to CSV
df.to_csv("scraped_books.csv", index=False)

print(f"\nDone! Scraped {len(df)} books total.")
print(df.head())