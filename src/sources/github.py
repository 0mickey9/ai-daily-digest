from src.models import Activity
from datetime import datetime
import requests


url = "https://api.github.com/search/issues"

params = {
    "q": "repo:microsoft/vscode is:pr is:merged merged:2026-12-03",
    "per_page": 10
}

response = requests.get(url, params=params, timeout=30)

print(response.status_code)


data = response.json()

print(data.keys())
print(data["total_count"])
print(data["items"][0].keys())