
import csv
import re

# Input and output file names
input_file = "2024_sermon_references_split.csv"  # Replace with your actual file name
output_file = "2024_sermon_references_chapter_only.csv"

# Regex to remove verse numbers (e.g., John 3:16 -> John 3)
pattern = re.compile(r"(:\d+(-\d+)?)")

all_rows = []

# Read the input CSV and process rows
with open(input_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        date = row["Date"]
        reference = row["Reference"]
        # Remove verse numbers
        cleaned_ref = pattern.sub("", reference).strip()
        all_rows.append([date, cleaned_ref])

# Write the output CSV
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Date", "Reference"])
    writer.writerows(all_rows)

print(f"✅ Finished cleaning references (book + chapter only). Total rows: {len(all_rows)}")
print(f"Saved to: {output_file}")
