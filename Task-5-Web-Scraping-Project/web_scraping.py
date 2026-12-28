import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin
import time

# Website URL
url = "https://books.toscrape.com/catalogue/page-1.html"

# Store product information
products = []

print("Starting Web Scraping...\n")

while url:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        name = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        rating_element = book.find("p", class_="star-rating")
        rating = rating_element["class"][1]

        products.append({
            "Product Name": name,
            "Price": price,
            "Rating": rating
        })

    print("Scraped", len(products), "products")

    # Find next page
    next_page = soup.find("li", class_="next")

    if next_page:
        next_url = next_page.a["href"]
        url = urljoin(url, next_url)
        time.sleep(1)
    else:
        url = None

# Save data in CSV file
with open("products.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Product Name", "Price", "Rating"]
    )

    writer.writeheader()
    writer.writerows(products)

print("\nWeb Scraping Completed Successfully!")
print("Total Products:", len(products))
print("Data saved in products.csv")