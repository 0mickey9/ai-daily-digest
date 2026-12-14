import numpy as np
from sentence_transformers import SentenceTransformer
from src.models import Activity, UserProfile
from src.config import EMBEDDING_MODEL

model = None

def get_model() -> SentenceTransformer:
    global model
    if model is None:
        model = SentenceTransformer(EMBEDDING_MODEL)
    return model

def get_semantic_similarity(a,b):
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    similarity = dot_product / (norm_a * norm_b)

    return similarity

def ranking_activities(
        user : UserProfile,
        activities : list[Activity],
        top_k : int = 5
):
    model = get_model()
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
