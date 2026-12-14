from src.data import *
from src.digest import *
from random import *
from datetime import date
from src.models import Activity, UserProfile
from src.legacy_ranking import get_top_activities_for_all_employees, github_activities


reference_date = date(2026, 12, 3)
top_of = get_top_activities_for_all_employees(semantic_weight = 1,reference_date = reference_date, test_activities= github_activities)
for emp, his_top in top_of.items():
    generate_digest(emp, his_top, reference_date)
    print(emp, [i['activity_id'] for i in his_top])


from src.llm import generate_llm_summary
from src.database import names_to_role

employee = {
    'name': 'Bob',
    "role" : names_to_role["Bob"]
}

activities = [
    activity["description"] for activity in top_of["Bob"]
]

summary = generate_llm_summary(employee, activities)

print(summary)