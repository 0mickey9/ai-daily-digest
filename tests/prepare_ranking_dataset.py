from src.sources.github import fetch_pull_requests
import random
from pathlib import Path
import csv

result = fetch_pull_requests("microsoft/vscode", "2026-12-03", "2026-12-04")
sorted_result = sorted(result, key=lambda k: k.id )
result_sample = random.Random(42).sample(sorted_result, k = 40)
output_path = Path(__file__).with_name("ranking_activities.csv")
columns = ["id", "title", "description", "merged_at", "url"]

with open(output_path, 'w', newline='', encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=columns)
    writer.writeheader()

    for item in result_sample:
        writer.writerow({
            "id": item.id,
            "title": item.title,
            "description": item.description,
            "merged_at": item.merged_at.isoformat(),
            "url": item.url,
        })

with open(output_path, 'r', newline='') as csvfile:
    rows = list(csv.DictReader(csvfile))

for row in rows[5:10]:
    print(row)