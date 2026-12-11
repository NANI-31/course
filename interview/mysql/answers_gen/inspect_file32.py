import json

with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

q32 = data["32. MySQL Triggers and Scheduled Events.md"][:100]
print(f"Total questions: {len(q32)}")
for q in q32:
    print(f"{q['num']:3d} | {q['section']:<30} | {q['title']}")
