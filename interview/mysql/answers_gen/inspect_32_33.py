import json

with open(r'd:\Data\Github\course\mysql\answers_gen\p5_questions_dump.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for fname in ['32. MySQL Triggers and Scheduled Events.md', '33. Prepared Statements, Dynamic SQL, and Routine Error Handling.md']:
    qs = [q for q in data[fname] if q['section'] != 'Recommended Interview Preparation Order'][:100]
    print(f"=== {fname} ({len(qs)}) ===")
    for q in qs:
        print(f"{q['num']:3d} | {q['section']:<35} | {q['title']}")
