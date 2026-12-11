with open(r"d:\Data\Github\course\mysql\tasks.md", "r", encoding="utf-8") as f:
    text = f.read()

print("Tasks.md total length:", len(text))
import re
lines = text.splitlines()
print(f"Total lines: {len(lines)}")
# Search for Suite 2 or 100 questions or answers
for i, line in enumerate(lines):
    if any(k in line.lower() for k in ["suite 2", "questions/2", "100-question", "36 files"]):
        print(f"Line {i}: {line}")
