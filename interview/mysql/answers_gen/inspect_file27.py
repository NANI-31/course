import json

with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

q27 = data["27. MySQL Transactions and ACID Properties.md"][:100]
for q in q27:
    print(f"{q['num']}: {q['title']}")
