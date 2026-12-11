fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

import re
questions = re.split(r"(?=### Question \d+:)", text)
# first piece is header
header = questions[0]
qs = questions[1:]
print(f"Total parsed questions: {len(qs)}")

no_sql_verif = []
has_sql_block_in_detailed = []
no_sql_at_all = []

for i, q in enumerate(qs, start=1):
    has_tier3 = bool(re.search(r"-\s+\*\*SQL (?:/ course_db )?Verification\*\*:", q))
    has_sql_block = "```sql" in q
    if not has_tier3:
        no_sql_verif.append(i)
        if has_sql_block:
            has_sql_block_in_detailed.append(i)
        else:
            no_sql_at_all.append(i)

print(f"Questions without explicit '- **SQL / course_db Verification**:': {len(no_sql_verif)}")
print(f"  Of those, with ```sql in detailed: {len(has_sql_block_in_detailed)}")
print(f"  Of those, with no SQL code block at all: {len(no_sql_at_all)}")
print("Questions with no SQL code block at all:", no_sql_at_all[:20])
