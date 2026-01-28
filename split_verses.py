
import csv

# Input and output file names
input_file = "sermon_references_all_sundays_20251126_133228.csv"  # Replace with your actual file name
output_file = "sermon_references_split.csv"

# Function to split references by semicolon
def split_references(ref):
    return [r.strip() for r in ref.split(';') if r.strip()]

all_rows = []

# Read the input CSV and process rows
with open(input_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        date = row["Date"]
        reference = row["Reference"]
        split_refs = split_references(reference)
        for ref in split_refs:
            all_rows.append([date, ref])

# Write the output CSV
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Date", "Reference"])
    writer.writerows(all_rows)

print(f"✅ Finished splitting references. Total rows: {len(all_rows)}")
print(f"Saved to: {output_file}")
