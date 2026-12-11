import json

with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

for q in data["27. MySQL Transactions and ACID Properties.md"]:
    print(f"{q['num']:3d} | {q['section']:<35} | {q['title']}")
