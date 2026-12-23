
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

# Website URL
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url, timeout=15)

if response.status_code == 200:
    print("Website connected successfully!")

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract book titles and prices
    books = soup.find_all("article", class_="product_pod")

    book_data = []

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        book_data.append({
            "Title": title,
            "Price": price
        })

    # Create DataFrame
    df = pd.DataFrame(book_data)

    print("\nExtracted Book Data:")
    print(df)

    # Clean price values and convert to numbers
    df["Price"] = (
        df["Price"]
        .str.replace("Â", "", regex=False)
        .str.replace("£", "", regex=False)
        .str.strip()
        .astype(float)
    )

    # Save extracted data
    df.to_csv("books_data.csv", index=False)
    print("\nData saved successfully!")

    # Price analysis
    print("\nAverage Book Price:")
    print(df["Price"].mean())

    print("\nHighest Book Price:")
    print(df["Price"].max())

    print("\nLowest Book Price:")
    print(df["Price"].min())

    # Create price chart
    plt.figure(figsize=(10, 5))
    plt.bar(range(len(df)), df["Price"])
    plt.title("Book Prices")
    plt.xlabel("Book Number")
    plt.ylabel("Price (£)")
    plt.tight_layout()

    # Save chart
    plt.savefig("book_prices.png")
    print("\nChart saved successfully!")

    plt.show()

else:
    print("Unable to connect to website.")
    print("Status code:", response.status_code)