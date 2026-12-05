from dataclasses import dataclass
from datetime import datetime

@dataclass
class Activity:
    id : str
    source : str
    repository : str
    title : str
    description : str
    author : str
    merged_at : datetime
    url : str

    def get_text(self):
        return f'{self.title} {self.description}'

@dataclass
class UserProfile:
    username : str
    role : str
    responsibilities : str
    repositories : list[str]

    def get_text(self):
        return f'{self.role} {self.responsibilities}'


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

from json import loads

with open(r"C:\Users\Admin\OneDrive\Desktop\пр пр шкибиди доп\програмування\my ml github projects\ai-daily-digest\data\github_prs.json") as f:
    github_prs = loads(f.read())
github_activities = convert_github_prs(github_prs)

print(github_activities[0].title)
print(github_activities[0].get_text())
print(type(github_activities[0]))
print(github_activities[0])