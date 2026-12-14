from pathlib import Path

import requests
from bs4 import BeautifulSoup

URL = "https://www.thehindu.com/"
OUTPUT = Path(__file__).with_name("headlines.txt")


def extract_headlines(html):
    soup = BeautifulSoup(html, "html.parser")
    headlines = []
    for link in soup.select("h2.title a[href], h3.title a[href]"):
        title = " ".join(link.get_text(" ", strip=True).split())
        if title and title not in headlines:
            headlines.append(title)
        if len(headlines) == 10:
            break
    return headlines


def main():
    print("Fetching headlines from The Hindu...")
    try:
        response = requests.get(URL, timeout=20, headers={
            "User-Agent": "StudentHeadlineReader/1.0"
        })
        response.raise_for_status()
        headlines = extract_headlines(response.content)
        if not headlines:
            raise ValueError("No headlines found. Check the homepage layout or access.")
        lines = [f"{i}. {title}" for i, title in enumerate(headlines, 1)]
        temp = OUTPUT.with_suffix(".tmp")
        temp.write_text(URL + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
        temp.replace(OUTPUT)
        print(f"Saved {len(lines)} headlines to {OUTPUT}")
    except (requests.RequestException, OSError, ValueError) as error:
        raise SystemExit(f"Scrape failed: {error}")


if __name__ == "__main__":
    main()
