import requests
from bs4 import BeautifulSoup

def scrape_articles():
    url = "https://techcrunch.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []

    for item in soup.select("a.post-block__title__link")[:5]:
        article_url = item["href"]
        title = item.get_text(strip=True)

        article_response = requests.get(article_url)
        article_soup = BeautifulSoup(article_response.text, "html.parser")

        paragraphs = article_soup.select("div.article-content p")
        content = " ".join([p.get_text() for p in paragraphs])

        articles.append({
            "title": title,
            "url": article_url,
            "content": content,
            "published_date": "N/A"
        })

    return articles