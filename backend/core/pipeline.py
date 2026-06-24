from datetime import datetime
import json
import os

from core.fetcher import fetch_news
from core.cache import get, set_cache, make_key
from core.analyzer import analyze_article
from core.ranker import score_article


def save(data):

    os.makedirs("data", exist_ok=True)

    with open("data/news.json", "w") as f:
        json.dump(data, f, indent=2)


def run_pipeline():
    print("🚀 Pipeline started")
    print("STEP 1 - Fetching RSS")

    articles = fetch_news()

    articles.sort(
        key=lambda a: score_article(
            a["title"],
            a["summary"]
        ),
        reverse=True
    )

    articles = articles[:25]

    print(f"Fetched {len(articles)} articles")

    processed = []

    #for article in articles:
    for i, article in enumerate(articles):

        print(f"Processing {i+1}/{len(articles)}")

        key = make_key(article["title"])

        cached = get(key)

        if cached:
            analysis = cached
        else:
            analysis = analyze_article(
                article["title"],
                article["summary"]
            )

            set_cache(key, analysis)

        processed.append({
            "title": article["title"],
            "summary": analysis["summary"],
            "category": analysis["category"],
            "impact": analysis["impact"],
            "score": score_article(
                    article["title"],
                    article["summary"]
            ),
            "link": article["link"]
        })

    save({
        "timestamp": str(datetime.now()),
        "articles": processed
    })

    print("Pipeline finished")