import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone

# Target site
URL = "https://www.dailyuw.com/"

def fetch_articles():
    r = requests.get(URL, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    items = []
    for article in soup.select("article h3 a")[:10]:  # grab the latest 10
        title = article.get_text(strip=True)
        link = article["href"]
        if link.startswith("/"):
            link = f"https://www.dailyuw.com{link}"

        items.append((title, link))
    return items

def make_rss(items):
    now = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S %Z")
    rss_items = ""
    for title, link in items:
        rss_items += f"""
        <item>
            <title>{title}</title>
            <link>{link}</link>
            <guid>{link}</guid>
            <pubDate>{now}</pubDate>
        </item>
        """

    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
    <rss version="2.0">
      <channel>
        <title>The Daily UW (auto feed)</title>
        <link>{URL}</link>
        <description>Latest headlines scraped automatically from dailyuw.com</description>
        <lastBuildDate>{now}</lastBuildDate>
        {rss_items}
      </channel>
    </rss>"""
    return rss

def main():
    items = fetch_articles()
    rss = make_rss(items)
    with open("index.xml", "w", encoding="utf-8") as f:
        f.write(rss)

if __name__ == "__main__":
    main()
