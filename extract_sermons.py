
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time
import csv
from datetime import date, timedelta

# Configure headless Chrome
options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)

# Base URL without duration filter
base_url = "https://www.sermonaudio.com/sermons/date/{year}/{month}/{day}?sort=downloads&languageCode=eng&eventType=Sunday+Service"

# Duration ranges in seconds
duration_ranges = [
    (0, 600),
    (601, 1200),
    (1201, 1800),
    (1801, 2400),
    (2401, 3000),
    (3001, 3600),
    (3601, 9999)
]

# Generate all Sundays in 2024
start_date = date(2024, 1, 1)
end_date = date(2024, 12, 31)
sundays = []
while start_date <= end_date:
    if start_date.weekday() == 6:  # Sunday
        sundays.append(start_date)
    start_date += timedelta(days=1)

all_data = []

for s_idx, sunday in enumerate(sundays, start=1):
    print(f"\n=== [{s_idx}/{len(sundays)}] Scraping Sunday: {sunday} ===")
    for r_idx, (min_dur, max_dur) in enumerate(duration_ranges, start=1):
        url = base_url.format(year=sunday.year, month=sunday.month, day=sunday.day)
        url += f"&duration={min_dur}-{max_dur}"
        print(f"  [{r_idx}/{len(duration_ranges)}] Range: {min_dur}-{max_dur} seconds")
        driver.get(url)

        # Scroll until all sermons load or max scroll limit reached
        scroll_count = 0
        last_height = driver.execute_script("return document.body.scrollHeight")
        while scroll_count < 11:  # Max scroll limit
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            scroll_count += 1
            print(f"    Scrolling... attempt {scroll_count}")
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                print("    No more content to load.")
                break
            last_height = new_height
        else:
            print("    Max scroll limit reached.")

        # Parse HTML
        soup = BeautifulSoup(driver.page_source, "html.parser")
        references = [span.get_text(strip=True) for span in soup.select('span[title="Bible Text"] span')]
        print(f"    Found {len(references)} references.")
        for ref in references:
            all_data.append([sunday.isoformat(), ref])

driver.quit()

# Add timestamp to filename
timestamp = time.strftime("%Y%m%d_%H%M%S")
output_file = f"sermon_references_all_sundays_{timestamp}.csv"

# Save all references to CSV
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Date", "Reference"])
    writer.writerows(all_data)

print(f"\n✅ Finished scraping all Sundays in 2024.")
print(f"Total references collected: {len(all_data)}")
print(f"Saved to: {output_file}")
