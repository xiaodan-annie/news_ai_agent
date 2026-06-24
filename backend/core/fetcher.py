import feedparser
from concurrent.futures import ThreadPoolExecutor
"""
RSS_FEEDS = [
    "https://news.google.com/rss/search?q=stock+market",
    "https://finance.yahoo.com/rss/topstories",
    "https://www.cnbc.com/id/100003114/device/rss/rss.html"
]
"""
RSS_FEEDS = [
    "https://news.google.com/rss/search?q=stock+market",
    "https://finance.yahoo.com/rss/topstories",
    "https://www.cnbc.com/id/100003114/device/rss/rss.html",
    "https://news.google.com/rss/search?q=stock+market",
    "https://feeds.reuters.com/reuters/businessNews",
    "https://feeds.reuters.com/reuters/marketsNews",
    "https://www.bloomberg.com/feed/podcast/etf-report.xml",
    "https://www.bloomberg.com/feeds/podcasts.xml",
    "https://www.marketwatch.com/rss/topstories",
    "https://www.marketwatch.com/rss/marketpulse",
    "https://feeds.a.dj.com/rss/RSSMarketsMain.xml",
    "https://www.investing.com/rss/news_25.rss",
    "https://www.investing.com/rss/news_301.rss",
    "https://finance.yahoo.com/rss/mostviewed",
    "https://finance.yahoo.com/rss/earnings",
    "https://finance.yahoo.com/rss/earnings"
]



def fetch_feed(url):

    feed = feedparser.parse(url)

    articles = []

    for entry in feed.entries[:15]:

        articles.append({
            "title": entry.title,
            "summary": entry.get("summary", ""),
            "link": entry.link
        })

    return articles


def fetch_news():

    all_articles = []

    with ThreadPoolExecutor(max_workers=3) as ex:

        results = ex.map(fetch_feed, RSS_FEEDS)

        for articles in results:
            all_articles.extend(articles)

    #return all_articles[:10]
    return all_articles[:30]
