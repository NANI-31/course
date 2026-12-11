import json

with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

q29 = data["29. Transaction Isolation Levels and MVCC.md"][:100]
print(f"Total questions: {len(q29)}")
for q in q29:
    print(f"{q['num']:3d} | {q['section']:<30} | {q['title']}")
