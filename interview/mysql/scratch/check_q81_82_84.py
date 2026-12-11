fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

import re
parts = re.split(r"(?=### Question \d+:)", text)[1:]

for q_num in [81, 82, 84]:
    print(f"--- Q{q_num} ---")
    print(parts[q_num-1][:600])
