# CodeAlpha Data Analytics Internship — Task 1: Web Scraping

## Objective
Extract book data (title, price, rating, and availability) from an online bookstore using Python web scraping techniques.

## Tools Used
- Python
- `requests` — to fetch web pages
- `BeautifulSoup` (bs4) — to parse HTML and extract data
- `pandas` — to structure and clean data, export to CSV

## Source
[Books to Scrape](https://books.toscrape.com/) — Fiction category (a website built specifically for scraping practice)

## Approach
1. Sent HTTP requests to each paginated category page.
2. Parsed the HTML using BeautifulSoup to locate book listings.
3. Extracted title, price, star rating, and stock availability for each book.
4. Handled pagination automatically until no further pages were found.
5. Cleaned the data:
   - Converted price strings (e.g., "£50.10") into numeric float values.
   - Mapped star rating words ("Three") into numeric values (3).
6. Exported the final cleaned dataset to `scraped_books.csv`.

## Output
- **File:** `scraped_books.csv`
- **Rows:** 65 books
- **Columns:** `title`, `price`, `rating`, `availability`

## How to Run
```bash
pip install requests beautifulsoup4 pandas lxml
python scraper.py
```

## Author
Danish Khan — CodeAlpha Data Analytics Intern