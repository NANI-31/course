import sys
import json

file_num = sys.argv[1]
start = int(sys.argv[2])
end = int(sys.argv[3])

with open(r'd:\Data\Github\course\mysql\answers_gen\p5_questions_dump.json', 'r', encoding='utf-8') as f:
    dump = json.load(f)

for fname in dump:
    if f"{file_num}." in fname:
        qs = dump[fname]
        for q in qs:
            if start <= q['num'] <= end:
                print(f"{q['num']}: {q['title']}")
