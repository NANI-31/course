import os
import re
import json

base_dir = r"d:\Data\Github\course\mysql\questions\2\questions\Phase 5 - Transactions, Concurrency & Programmability"

def parse_questions_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    current_section = "General"
    questions = []

    for line in lines:
        if line.startswith('## '):
            current_section = line[3:].strip()
            continue
        m = re.match(r'^(?:###\s+)?(\d+)\.\s+(.*)', line)
        if m:
            num = int(m.group(1))
            title = m.group(2).strip()
            if num <= 100:
                questions.append({
                    "num": num,
                    "section": current_section,
                    "title": title
                })
    return questions

dump = {}
for fname in os.listdir(base_dir):
    if fname.endswith('.md'):
        dump[fname] = parse_questions_file(os.path.join(base_dir, fname))

out_path = r"d:\Data\Github\course\mysql\answers_gen\p5_questions_dump.json"
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(dump, f, indent=2)

print("Dumped questions to:", out_path)
for k, v in dump.items():
    print(f"{k}: {len(v)} questions")
