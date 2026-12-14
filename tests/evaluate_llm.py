from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

from sentence_transformers import CrossEncoder

nli_model = CrossEncoder(
    "cross-encoder/nli-deberta-v3-small",
    device="cpu"
)
#test data for check_format function


summary_1 = "- Activity A\n- Activity B\n- Activity C"
summary_2 = "- Activity A\n- Activity B"
summary_3 = "- Activity A\n- Activity B\n- Activity C\n- Activity D"
summary_4 = "- Activity A\n- Activity A\n- Activity A"

activities = [
    "Found a bug in the registration API.",
    "Updated the navigation menu.",
    "Fixed mobile layout issues."
]

good_summary = """
- Identified a bug in the registration API.
- Updated the website navigation menu.
- Resolved mobile layout problems.
"""

bad_summary = """
- Identified a bug in the registration API.
- Updated the website navigation menu.
- Found an issue in the registration API.
"""

hallucinated_summary = """
- Fixed a bug in the registration API.
- Updated the navigation menu.
- Fixed mobile layout issues.
"""

duplicate_summary = """
- Found a bug in the registration API.
- Found a bug in the registration API.
- Found a bug in the registration API.
"""

extra_summary = """
- Found a bug in the registration API.
- Updated the navigation menu.
- Fixed mobile layout issues.
- Released a new payment system.
"""

def check_format(summary, activities):
    summary = summary.splitlines()
    bullet_points = 0
    for line in summary:
        if line.strip().startswith("- "):
            bullet_points += 1
    return bullet_points == len(activities)


def check_completeness(summary, activities):
    summary = summary.splitlines()
    summary_activities = []
    for line in summary:
        line = line.strip().replace("  ", " ")
        if line.startswith("- "):
            summary_activities.append(line.removeprefix("- "))
    return summary_activities


def create_embeddings(summaries,activities):
    summaries_embeddings = model.encode(summaries)
    activities_embeddings = model.encode(activities)
    return (summaries_embeddings, activities_embeddings)


from src.ranking import get_semantic_similarity

def create_similarity_matrix(summary_embeddings, activities_embeddings):
    matrix = []

    for activity in activities_embeddings:
        row = []

        for summary in summary_embeddings:
            similarity = get_semantic_similarity(activity, summary)
            row.append(similarity)

        matrix.append(row)

    return matrix



# summary_embeddings, activities_embeddings = create_embeddings(
#     check_completeness(summary_1, activities), activities
# )
# matrix = create_similarity_matrix(summary_embeddings, activities_embeddings)
# for row in matrix:
#     print(row)

def calculate_completeness_score(matrix, threshold=0.7):
    covered_count = 0
    for row in matrix:
        max_similarity = max(row)
        if max_similarity >= threshold:
            covered_count += 1
    return covered_count / len(matrix)


def evaluate_completeness(summary, activities, threshold = 0.7):
    summary_activities = check_completeness(summary, activities)
    summary_embeddings, activities_embeddings = create_embeddings(
        summary_activities, activities
    )
    embedding_matrix = create_similarity_matrix(summary_embeddings, activities_embeddings)
    result = calculate_completeness_score(embedding_matrix, threshold)
    print('Format Compliance :' + str(check_format(summary, activities)))
    print('Completeness	     :' + str(result))

def get_nli_label(premise, hypothesis):
    labels = [
        "Contradiction",
        "Entailment",
        "Neutral"
    ]
    scores = nli_model.predict([premise, hypothesis])
    return labels[scores.argmax()]

print(get_nli_label(
    "Fixed two issues.",
    "Alice fixed two issues."
))

def create_nli_similarity_matrix(summary_activities, activities):
    matrix = []
    for activity in activities:
        row = []
        for summary in summary_activities:
            row.append(get_nli_label(activity, summary))

        matrix.append(row)
    return matrix

def calculate_faithfulness_score(matrix):
    score = 0
    for col in range(len(matrix[0])):
        for row in range(len(matrix)):
            if matrix[row][col] == 'Entailment':
                score += 1
                break
    return score / len(matrix[0])
matrix = [
    ["Entailment", "Neutral", "Neutral", "Neutral"],
    ["Entailment", "Entailment", "Neutral", "Neutral"],
    ["Neutral", "Neutral", "Contradiction", "Entailment"]
]

print(calculate_faithfulness_score(matrix))


def evaluate_summary(summary, activities, threshold=0.7):

    format_compliance = check_format(summary, activities)
    completeness = calculate_completeness_score(format_compliance, threshold)
    completeness = completeness / len(activities)

