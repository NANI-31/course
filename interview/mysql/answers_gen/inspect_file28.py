import json

with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

q28 = data["28. MySQL Concurrency, Locking, and Deadlocks.md"][:100]
print(f"Total questions: {len(q28)}")
for q in q28:
    print(f"{q['num']:3d} | {q['section']:<30} | {q['title']}")
