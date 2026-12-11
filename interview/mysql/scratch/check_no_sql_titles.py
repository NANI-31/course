fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

import re
questions = re.split(r"(?=### Question \d+:)", text)
qs = questions[1:]

no_sql_indices = [2, 16, 19, 20, 22, 25, 27, 28, 43, 52, 53, 60, 61, 62, 63, 65, 66, 67, 68, 69]
for idx in no_sql_indices:
    q_text = qs[idx-1]
    title = q_text.splitlines()[0]
    print(f"Q{idx}: {title}")
