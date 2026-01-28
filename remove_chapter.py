
import csv
import re

# Input and output file names
input_file = "2024_sermon_references_chapter_only.csv"  # Replace with your actual file name
output_file = "2024_sermon_references_book_only.csv"

# Regex to remove chapter numbers (e.g., John 3 -> John)
pattern = re.compile(r"\s\d+(-\d+)?")

all_rows = []

# Read the input CSV and process rows
with open(input_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        date = row["Date"]
        reference = row["Reference"]
        # Remove chapter numbers
        cleaned_ref = pattern.sub("", reference).strip()
        all_rows.append([date, cleaned_ref])

# Write the output CSV
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Date", "Book"])
    writer.writerows(all_rows)

print(f"✅ Finished cleaning references (book only). Total rows: {len(all_rows)}")
print(f"Saved to: {output_file}")
