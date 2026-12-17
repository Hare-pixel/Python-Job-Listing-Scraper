import csv
import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"

resp = requests.get(URL, timeout=15)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

with open("job.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["title", "company", "location", "url"])

    for card in soup.select("div.card"):
        writer.writerow([
            card.select_one("h2.title").get_text(strip=True),
            card.select_one("h3.company").get_text(strip=True),
            card.select_one("p.location").get_text(strip=True),
            card.select("footer a")[-1]["href"],
        ])

print("Saved to job.csv")