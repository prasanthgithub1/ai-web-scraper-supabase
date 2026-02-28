from scraper import scrape_articles
from summarizer import generate_summary
from database import insert_article

def main():
    articles = scrape_articles()

    for article in articles:
        summary = generate_summary(article["content"])
        article["summary"] = summary

        insert_article(article)
        print("Inserted:", article["title"])

if __name__ == "__main__":
    main()