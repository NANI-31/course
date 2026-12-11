fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

import re
m = re.search(r"### Question 21:.*", text)
if m:
    print(text[m.start():m.start()+1500])
else:
    m2 = re.search(r"21\..*", text)
    if m2:
        print(text[m2.start():m2.start()+1500])
    else:
        print("Not found")
