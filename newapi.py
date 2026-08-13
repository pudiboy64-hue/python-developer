import requests
import json
query=input("what type of news are you insterested are you: ")
url=f"https://newsapi.org/v2/everything?q={query}&from=2026-07-10&sortBy=publishedAt&apiKey="
r=requests.get(url)
news = json.loads(r.text)
for article in news["articles"]:
    print(article["title"])
    print(article["author"])
    print(article["description"])
    print("-----------------------crypto")
