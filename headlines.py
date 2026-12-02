
import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
headers = {"User-Agent": "Mozilla/5.0"}

page = requests.get(URL, headers=headers, timeout=10)

if page.status_code == 200:
    soup = BeautifulSoup(page.text, "html.parser")
    items = soup.select('h2[class*="CardHeadlineStyled"]')

    headlines = []

    for item in items:
        headline = item.get_text(strip=True)

        if headline and headline not in headlines:
            headlines.append(headline)

        if len(headlines) == 5:
            break

    for i, headline in enumerate(headlines, 1):
        print(f"{i}. {headline}")

    if len(headlines) < 5:
        print("Fewer than 5 headlines found.")

else:
    print("Failed to fetch the page:", page.status_code)
