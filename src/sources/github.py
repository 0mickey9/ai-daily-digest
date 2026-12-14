from src.models import Activity
from datetime import datetime
import requests
import os
from dotenv import load_dotenv
from src.config import (GITHUB_API_URL, GITHUB_TIMEOUT, GITHUB_PER_PAGE, GITHUB_SEARCH_LIMIT)

def convert_github_prs(github_prs : list[dict]) -> list[Activity]:
    activities = []
    for pr in github_prs:
        parts = pr["url"].split("/")
        repository = '/'.join(parts[3:5])
        id = '/'.join(parts[3:5]) + '#' + str(parts[6])
        activity = Activity(
            id = id,
            source = "github",
            repository = repository,
            title=pr["title"],
            description = pr['description'],
            author = pr['author'],
            merged_at = datetime.fromisoformat(pr['merged_at']),
            url = pr['url'],
        )
        activities.append(activity)
    return activities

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
            "per_page": GITHUB_PER_PAGE,
            "page": page,
        }
        url = GITHUB_API_URL
        response = requests.get(
            url,
            headers=headers,
            params=parameters,
            timeout=GITHUB_TIMEOUT
        )
        response.raise_for_status()
        data = response.json()
        if data["incomplete_results"]:
            raise RuntimeError("GitHub search returned incomplete results")
        if data["total_count"] > GITHUB_SEARCH_LIMIT:
            raise RuntimeError(
                "The selected date range is too large. "
                "Please reduce the date range and try again.")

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
    return activities

if __name__ == "__main__":
    activities = fetch_pull_requests(
        "microsoft/vscode",
        "2026-12-03",
        "2026-12-03"
    )

    print(len(activities))