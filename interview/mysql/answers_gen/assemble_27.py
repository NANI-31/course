# -*- coding: utf-8 -*-
"""Assembles complete 100 answers for File 27"""

import os
import sys

# Ensure local dir is on sys.path
sys.path.insert(0, os.path.dirname(__file__))

from gen_27_part1 import P1_ANSWERS
from gen_27_part2 import P2_ANSWERS
from gen_27_part3 import P3_ANSWERS

all_answers = {}
all_answers.update(P1_ANSWERS)
all_answers.update(P2_ANSWERS)
all_answers.update(P3_ANSWERS)

print(f"Total answers collected: {len(all_answers)}")
assert len(all_answers) == 100, f"Expected 100 answers, got {len(all_answers)}"

# Load question titles from dump
import json
with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    dump = json.load(f)

q_list = dump["27. MySQL Transactions and ACID Properties.md"][:100]

output_lines = [
    "# 100 SQL Interview Answers & Explanations – MySQL Transactions and ACID Properties",
    "",
    "> **Category**: 27. MySQL Transactions and ACID Properties  ",
    "> **Questions Companion**: [27. MySQL Transactions and ACID Properties.md](file:///d:/Data/Github/course/mysql/questions/2/questions/Phase%205%20-%20Transactions,%20Concurrency%20&%20Programmability/27.%20MySQL%20Transactions%20and%20ACID%20Properties.md)  ",
    "> **Database Environment**: MySQL 8.4 LTS (`course_db`)  ",
    "> **Target Level**: Junior (L3) to Senior (L5) Database Engineers & Backend Developers  ",
    "",
    "---",
    "",
]

# Section tracking
for q in q_list:
    num = q["num"]
    title = q["title"]
    
    # Add section headers at appropriate boundaries
    if num == 1:
        output_lines.extend(["## 27.1 Transaction Basics (1–35)", "", "### Beginner Level", ""])
    elif num == 16:
        output_lines.extend(["### Intermediate Level", ""])
    elif num == 31:
        output_lines.extend(["### Advanced Level", ""])
    elif num == 36:
        output_lines.extend(["## 27.2 ACID Properties (36–65)", "", "### Beginner Level", ""])
    elif num == 46:
        output_lines.extend(["### Intermediate Level", ""])
    elif num == 61:
        output_lines.extend(["### Advanced Level", ""])
    elif num == 66:
        output_lines.extend(["## 27.3 Transaction Use Cases (66–100)", "", "### Beginner Level", ""])
    elif num == 76:
        output_lines.extend(["### Intermediate Level", ""])
    elif num == 86:
        output_lines.extend(["### Advanced Level", ""])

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

# Append clean distribution and study guide
output_lines.extend([
    "## Topic-wise Distribution",
    "",
    "| Section | Topic | Questions |",
    "| :--- | :--- | :--- |",
    "| 27.1 | Transaction Basics | 35 |",
    "| 27.2 | ACID Properties | 30 |",
    "| 27.3 | Transaction Use Cases | 35 |",
    "| **Total** | **All Sections** | **100** |",
    "",
    "## Recommended Interview Preparation Order",
    "",
    "1. **Questions 1–15**: Understand transaction fundamentals, autocommit mechanics, and basic SQL transaction control (`START TRANSACTION`, `COMMIT`, `ROLLBACK`).",
    "2. **Questions 16–35**: Master savepoints, implicit commits caused by DDL, transaction boundary design, and transaction monitoring in Performance Schema.",
    "3. **Questions 36–50**: Study ACID internal mechanics, Write-Ahead Logging (WAL), redo logs, undo logs, and InnoDB architecture.",
    "4. **Questions 51–65**: Master isolation levels (`READ COMMITTED`, `REPEATABLE READ`, `SERIALIZABLE`), MVCC ReadViews, and crash recovery using the doublewrite buffer.",
    "5. **Questions 66–85**: Practice real-world transactional workflows (banking, inventory reservations, order processing, and chunked batch operations).",
    "6. **Questions 86–100**: Prepare for senior concurrency topics (deadlock detection, lock wait timeouts, `SELECT ... FOR UPDATE`, and production troubleshooting).",
    ""
])

target_path = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 5 - Transactions, Concurrency & Programmability\27. MySQL Transactions and ACID Properties.md"
with open(target_path, "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))

print(f"File 27 written successfully to: {target_path}")
print(f"Total lines: {len(output_lines)}")
