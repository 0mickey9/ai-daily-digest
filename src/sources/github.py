from src.models import Activity
from datetime import datetime
import requests
import os
from dotenv import load_dotenv




url = "https://api.github.com/search/issues"

params = {
    "q": "repo:microsoft/vscode is:pr is:merged merged:2026-12-03",
    "per_page": 10
}

response = requests.get(url, params=params, timeout=30)

data = response.json()

pr = data["items"][0]

print(pr["title"])
print(pr["user"]["login"])
print(pr["pull_request"])
print(pr["body"])

def fetch_pull_requests(    repository : str,
                            start_date : str,
                            end_date : str,
                        ) -> list[Activity]:


    load_dotenv()
    token = os.getenv('GITHUB_TOKEN')
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    page = 1
    activities = []
    while True:

        parameters = {
            "q": f"repo:{repository} is:pr is:merged merged:{start_date}..{end_date}",
            "per_page": 20,
            "page": page,
        }
        url = "https://api.github.com/search/issues"
        try:
            response = requests.get(url,headers=headers, params = parameters, timeout=30)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.Timeout :
            print("Timeout error")
        except requests.exceptions.ConnectionError :
            print("Connection error")
        except requests.exceptions.HTTPError :
            print("HTTP error")
        except requests.exceptions.JSONDecodeError:
            print("JSON decode error")

        for pr in data["items"]:
            activity = Activity(
                id=f'{repository}#{pr["number"]}',
                source="github",
                repository=repository,
                title=pr["title"],
                description=pr['body'] or '',
                author=pr['user']['login'],
                merged_at=datetime.fromisoformat(pr['pull_request']['merged_at'].replace('Z', '+00:00')),
                url=pr['html_url'],
            )
            activities.append(activity)
        if 'next' not in response.links:
            break
        page += 1
        print("Authenticated:", bool(token))
        print("Rate limit:", response.headers.get("X-RateLimit-Limit"))
        print("Remaining:", response.headers.get("X-RateLimit-Remaining"))
    return activities
activities = fetch_pull_requests(
    "microsoft/vscode",
    "2026-12-03",
    "2026-12-03"
)

