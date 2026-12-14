import csv

bob_dict = {}
qa_dict = {}
with open("ranking_labels.csv", 'r', newline='') as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        if row["profile"] == 'bob' :
            bob_dict[row["pr_id"]] = int(row["relevance"])
        else :
            qa_dict[row["pr_id"]] = int(row["relevance"])

with open("ranking_activities.csv", 'r', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in range(len(bob_dict)):
        if bob_dict["pr_id"] ==
