from src.database import employees, activities, projects, relevance_reasons,employee_descriptions
from datetime import datetime
import json
from sentence_transformers import SentenceTransformer

from src.models import Activity

model = SentenceTransformer('all-MiniLM-L6-v2')

with open(r'C:\Users\Admin\OneDrive\Desktop\пр пр шкибиди доп\програмування\my ml github projects\ai-daily-digest\data\github_prs.json', 'r', encoding ='utf-8') as f:
    github_prs = json.load(f)

print(github_prs)

github_activities = [
    {
        "id": int(pr["url"].split("/")[-1]),
        "description": pr["title"] + ". " + pr["description"],
        "created_at": datetime.fromisoformat(pr["merged_at"]),
        "creator_id": None,
        "project_id": 2,
        "author": pr["author"],
        "url": pr["url"]
    }
    for pr in github_prs
]

project_roles = {
    "web-service": [
        "backend-developer",
        "frontend-developer",
        "qa-tester"
    ],
    "data-processing": [
        "data-scientist",
        "product-manager"
    ]
}

import numpy as np

def find_dict_by_id(dict,id):
    for dicts in dict:
        if dicts['id'] == id:
            return dicts
    raise ValueError(f'ID {id} not found')

def create_embeddings(employees_text, activities_text):


    role_names = list(employees_text.keys())
    role_texts = list(employees_text.values())
    role_embeddings_array = model.encode(role_texts)

    local_activities_embeddings = model.encode(activities_text)

    employees_embeddings = dict(zip(role_names, role_embeddings_array))
    return employees_embeddings, local_activities_embeddings

def prepare_activities(test_activities=None):
    current_activities = activities if test_activities is None else test_activities

    employee_embeddings, activity_embeddings = create_embeddings(
        employee_descriptions,
        [activity['description'] for activity in current_activities]
    )

    return current_activities, employee_embeddings, activity_embeddings

def get_semantic_similarity(a,b):
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    similarity = dot_product / (norm_a * norm_b)

    return similarity


def get_top_activities_for_all_employees(semantic_weight = 0 , reference_date = None,test_activities=None):
    current_activities, employee_embeddings, activity_embeddings = prepare_activities(test_activities)
    today = datetime.today().date() if reference_date is None else reference_date
    top3_dic = {}
    for em in range(len(employees)):
        top3 = []
        for ac in range(len(current_activities)):
            relevance = 0
            if employees[em]['id'] == current_activities[ac]['creator_id']:
                continue

            created_at = current_activities[ac]['created_at'].date()
            if created_at > today:
                continue

            reasons = []

            employee_id = employees[em]['id']
            cosine = get_semantic_similarity(activity_embeddings[ac] , employee_embeddings[employee_id])
            semantic_score = max(cosine, 0)


            if created_at == today:
                relevance += 2
                reasons.append(relevance_reasons[0])

            if current_activities[ac]['creator_id'] is not None:
                if employees[em]['team'] == find_dict_by_id(
                        employees, current_activities[ac]['creator_id']
                )['team']:
                    relevance += 3
                    reasons.append(relevance_reasons[1])

            project = find_dict_by_id(projects,current_activities[ac]['project_id'])

            if employees[em]['role'] in project_roles[project['name']]:
                relevance += 2
                reasons.append(relevance_reasons[2])

            if relevance == 0 or (len(reasons) == 1 and reasons[0] == relevance_reasons[0]):
                continue

            relevance += semantic_score * semantic_weight

            if len(top3) < 3:
                top3.append(
                    {
                        'activity_id' : current_activities[ac]['id'],
                        'description' : current_activities[ac]['description'],
                        'score'       : relevance,
                        'reasons'     : reasons,
                        'created_at'  : current_activities[ac]['created_at'].date()
                    }
                )
            else:
                mn = min(top3, key=lambda x: x['score'])
                if relevance > mn['score']:
                    top3[top3.index(mn)] = {
                        'activity_id': current_activities[ac]['id'],
                        'description': current_activities[ac]['description'],
                        'score'      : relevance,
                        'reasons'    : reasons,
                        'created_at' : current_activities[ac]['created_at'].date()
                    }

        top3.sort(key=lambda x: x['score'], reverse=True)

        # print(employees[em]['name'], ':')
        # for i in range(len(top3)):
        #     print(top3[i]['description'], '| score :', top3[i]['score'])
        # print()

        top3_dic[employees[em]['name']] = top3

    return top3_dic

from models import *
def ranking_activities(
        user : UserProfile,
        activities : list[Activity],
        top_k : int = 5
):
    user_text = user.get_text()
    user_text_embeddings = model.encode(user_text)
    activities_text = []

    for activity in activities:
        activity_get_text = activity.get_text()
        activities_text.append(activity_get_text)
    activities_embeddings = model.encode(activities_text)


    ranked_activities = []
    for activity, embedding in zip(activities, activities_embeddings):
        similarity = get_semantic_similarity(user_text_embeddings, embedding)
        ranked_activities.append((activity, similarity))
    ranked_activities.sort(key=lambda x: x[1], reverse=True)
    return ranked_activities[:top_k]


bob = UserProfile(
    username="Bob",
    role="Frontend Developer",
    responsibilities="User interfaces, navigation, browser experience",
    repositories=["microsoft/vscode"]
)

denny = UserProfile(
    username="Denny",
    role="QA Engineer",
    responsibilities="Integration testing, bug detection, network isolation",
    repositories=["microsoft/vscode"]
)


# for user in [bob, denny]:
#     print(f"\nRanking for {user.username}:")
#
#     ranked = ranking_activities(user, github_activities)
#
#     for activity, score in ranked:
#         print(activity.id, round(float(score), 4))