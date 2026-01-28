
import requests
from bs4 import BeautifulSoup
import csv

# URL of the page
url = "https://www.biblegateway.com/learn/bible-verses/most-read-bible-verses-2024/"

# Fetch the page
response = requests.get(url)
response.raise_for_status()  # Ensure the request was successful

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Extract verses from <ol> inside the specific div
verses = [a.get_text(strip=True) for a in soup.select("div.tdb-block-inner.td-fix-index ol li a")]

# Print first 10 verses to confirm
print("First 10 verses scraped:")
for v in verses[:10]:
    print(v)

# Save all verses to CSV
output_file = "top_100_verses.csv"
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Rank", "Verse"])
    for i, verse in enumerate(verses, start=1):
        writer.writerow([i, verse])

print(f"\n✅ Scraped {len(verses)} verses.")
print(f"Saved to: {output_file}")
