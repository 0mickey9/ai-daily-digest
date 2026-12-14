from src.models import UserProfile
from src.ranking import ranking_activities
from src.sources.github import fetch_pull_requests
from src.llm import generate_activity_summary

def generate_user_digest(
        user : UserProfile,
        start_date : str,
        end_date : str,
        top_k : int = 5
):
    activities = []
    for repository in user.repositories:
        pr = fetch_pull_requests(repository, start_date=start_date, end_date=end_date)
        activities.extend(pr)
    result = ranking_activities(user, activities, top_k=top_k)

    digest = []
    for activity, score in result:
        summary = {
            "activity_id": activity.id,
            "title": activity.title,
            "summary": generate_activity_summary(user,activity),
            "url": activity.url,
            "relevance_score": float(score),
        }
        digest.append(summary)
    return digest
bob = UserProfile(
    username="Bob",
    role="Frontend Developer",
    responsibilities="User interfaces, navigation, browser experience",
    repositories=["microsoft/vscode"]
)

if __name__ == "__main__":
    digest = generate_user_digest(
        bob,
        "2026-12-03",
        "2026-12-03",
        top_k=2
    )

    for item in digest:
        print(item)