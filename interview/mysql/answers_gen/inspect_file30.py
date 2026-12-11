import json

with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

q30 = data["30. MySQL Stored Procedures.md"][:100]
print(f"Total questions: {len(q30)}")
for q in q30:
    print(f"{q['num']:3d} | {q['section']:<30} | {q['title']}")
