import os, re, json

base_dir = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 5 - Transactions, Concurrency & Programmability"
fpath = os.path.join(base_dir, "27. MySQL Transactions and ACID Properties.md")

with open(fpath, "r", encoding="utf-8") as f:
    content = f.read()

# Split into header and questions
parts = re.split(r"(### Question \d+:.*?\n)", content)
print("Header part length:", len(parts[0]))
print("Number of parts:", len(parts))
print("Sample header:")
print(parts[0][:400])

for i in range(1, min(10, len(parts)), 2):
    q_title = parts[i].strip()
    q_body = parts[i+1].strip()
    print(f"\n{q_title}")
    print(f"Body preview: {repr(q_body[:100])}")
