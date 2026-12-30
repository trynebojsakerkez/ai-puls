import feedparser
import json

feeds = [
    "https://artificialintelligence-news.com/feed/",
    "https://www.technologyreview.com/feed/artificial-intelligence/"
]

all_news = []
for url in feeds:
    feed = feedparser.parse(url)
    for entry in feed.entries[:6]:
        all_news.append({
            "title": entry.title,
            "link": entry.link,
            "summary": entry.summary[:150] + "...",
            "published": entry.published
        })

with open('news.json', 'w', encoding='utf-8') as f:
    json.dump(all_news, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    update_news()
