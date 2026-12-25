from collections import Counter


docs_list = [
    {"ID": "DOC-1", "type": "report", "tags": ["rep", "official"]},
    {"ID": "DOC-2", "type": "error", "tags": ["err", "critical"]},
    {"ID": "DOC-3", "type": "report", "tags": ["rep", "official"]},
    {"ID": "DOC-4", "type": "report", "tags": ["rep", "official"]},
]

by_type = [doc["ID"] for doc in docs_list if doc["type"] == "report"]
id_type = {data["ID"]: data["type"] for data in docs_list}
tags_counted = Counter(tag for doc in docs_list for tag in doc["tags"])

print(by_type)
print(id_type)
print(tags_counted)