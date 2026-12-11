import json

with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

q31 = data["31. MySQL Stored Functions.md"][:100]
print(f"Total questions: {len(q31)}")
for q in q31:
    print(f"{q['num']:3d} | {q['section']:<30} | {q['title']}")
