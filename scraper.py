import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

all_data = []

for page in range(1, 6):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.select(".product_pod")

        for book in books:
            title = book.h3.a["title"]

            price = book.select_one(".price_color").text.strip()

            availability = book.select_one(".instock.availability").text.strip()

            rating = book.p["class"][1]

            all_data.append({
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
                "page": page
            })

        print(f"Page {page} scraped")
        time.sleep(1)

    except Exception as e:
        print("Failed page", page, e)

df = pd.DataFrame(all_data)
df.to_csv("raw.csv", index=False)

print("Raw data saved")