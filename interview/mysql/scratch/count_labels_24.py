fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

import re
labels = re.findall(r"-\s+\*\*([^*]+)\*\*:", text)
from collections import Counter
c = Counter(labels)
for k, v in c.items():
    print(f"{k}: {v}")
