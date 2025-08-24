import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    url = "https://www.bbc.com/news"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.find_all("h2")[:10]

    print("📰 Latest Headlines:")
    for i, h in enumerate(headlines, 1):
        print(f"{i}. {h.get_text()}")

if __name__ == "__main__":
    scrape_headlines()
