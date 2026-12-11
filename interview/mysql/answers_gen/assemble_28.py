# -*- coding: utf-8 -*-
"""Assembles complete 100 answers for File 28"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from gen_28_part1 import P1_ANSWERS
from gen_28_part2 import P2_ANSWERS
from gen_28_part3 import P3_ANSWERS

all_answers = {}
all_answers.update(P1_ANSWERS)
all_answers.update(P2_ANSWERS)
all_answers.update(P3_ANSWERS)

print(f"Total answers collected for File 28: {len(all_answers)}")
assert len(all_answers) == 100, f"Expected 100 answers, got {len(all_answers)}"

import json
with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    dump = json.load(f)

q_list = dump["28. MySQL Concurrency, Locking, and Deadlocks.md"][:100]

output_lines = [
    "# 100 SQL Interview Answers & Explanations – MySQL Concurrency, Locking, and Deadlocks",
    "",
    "> **Category**: 28. MySQL Concurrency, Locking, and Deadlocks  ",
    "> **Questions Companion**: [28. MySQL Concurrency, Locking, and Deadlocks.md](file:///d:/Data/Github/course/mysql/questions/2/questions/Phase%205%20-%20Transactions,%20Concurrency%20&%20Programmability/28.%20MySQL%20Concurrency,%20Locking,%20and%20Deadlocks.md)  ",
    "> **Database Environment**: MySQL 8.4 LTS (`course_db`)  ",
    "> **Target Level**: Junior (L3) to Senior (L5) Database Engineers & Backend Developers  ",
    "",
    "---",
    "",
]

for q in q_list:
    num = q["num"]
    title = q["title"]

    if num == 1:
        output_lines.extend(["## 28.1 Concurrency Basics (Questions 1–25)", ""])
    elif num == 26:
        output_lines.extend(["## 28.2 Locking Mechanisms (Questions 26–60)", "", "### Shared Locks and Exclusive Locks", ""])
    elif num == 36:
        output_lines.extend(["### Record Locks, Gap Locks, and Next-Key Locks", ""])
    elif num == 46:
        output_lines.extend(["### Table Locks and Metadata Locks", ""])
    elif num == 56:
        output_lines.extend(["### Intention Locks and Other Locking Mechanisms", ""])
    elif num == 61:
        output_lines.extend(["## 28.3 Deadlocks and Lock Handling (Questions 61–100)", "", "### Deadlock Fundamentals", ""])
    elif num == 71:
        output_lines.extend(["### Deadlock Detection and Recovery", ""])
    elif num == 81:
        output_lines.extend(["### Lock Wait Timeout and Troubleshooting", ""])
    elif num == 91:
        output_lines.extend(["### Deadlock Prevention and Real-World Scenarios", ""])

    ans = all_answers[num]
    output_lines.append(f"### Question {num}: {title}")
    output_lines.append("")
    output_lines.append(f"- **Direct Answer**: {ans['direct']}")
    output_lines.append(f"- **Detailed Explanation**: {ans['detailed']}")
    output_lines.append("- **SQL / course_db Verification**:")
    output_lines.append("```sql")
    output_lines.append(ans["sql"].strip())
    output_lines.append("```")
    if ans.get("output"):
        output_lines.append("```rust")
        output_lines.append(ans["output"].strip())
        output_lines.append("```")
    output_lines.append("")
    output_lines.append("---")
    output_lines.append("")

output_lines.extend([
    "## Topic-wise Distribution",
    "",
    "| Section | Topic | Questions |",
    "| :--- | :--- | :--- |",
    "| 28.1 | Concurrency Basics | 25 |",
    "| 28.2 | Locking Mechanisms | 35 |",
    "| 28.3 | Deadlocks and Lock Handling | 40 |",
    "| **Total** | **All Sections** | **100** |",
    "",
    "## Recommended Interview Preparation Order",
    "",
    "1. **Questions 1–25**: Concurrency fundamentals, concurrent transactions, and MVCC vs locking.",
    "2. **Questions 26–35**: Shared (`S`) and Exclusive (`X`) locks, `SELECT ... FOR UPDATE`, and `SELECT ... FOR SHARE`.",
    "3. **Questions 36–45**: Record locks, gap locks, and next-key locks in InnoDB under `REPEATABLE READ`.",
    "4. **Questions 46–60**: Table locks, Metadata Locks (MDL), intention locks (`IS`/`IX`), and lock escalation.",
    "5. **Questions 61–80**: Deadlock fundamentals, cycle detection, wait-for graphs, and `SHOW ENGINE INNODB STATUS` autopsy.",
    "6. **Questions 81–90**: Lock wait timeouts (`innodb_lock_wait_timeout`) and `performance_schema.data_lock_waits` diagnostics.",
    "7. **Questions 91–100**: Deadlock prevention, deterministic lock ordering, exponential backoff retries, and high-concurrency production design.",
    ""
])

target_path = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 5 - Transactions, Concurrency & Programmability\28. MySQL Concurrency, Locking, and Deadlocks.md"
with open(target_path, "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))

print(f"File 28 written successfully to: {target_path}")
print(f"Total lines: {len(output_lines)}")
