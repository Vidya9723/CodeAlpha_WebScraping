import requests
from bs4 import BeautifulSoup
import pandas as pd

data = []

# Scrape first 5 pages
for page in range(1, 6):

    url = f"https://quotes.toscrape.com/page/{page}/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    for q, a in zip(quotes, authors):

        data.append({
            "Quote": q.text,
            "Author": a.text
        })

# Convert to DataFrame
df = pd.DataFrame(data)

# Save CSV
df.to_csv("../data/quotes.csv", index=False)

print("Multiple pages scraped successfully!")