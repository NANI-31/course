# -*- coding: utf-8 -*-
"""Assembles complete 100 answers for File 30"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from gen_30_part1 import P1_ANSWERS
from gen_30_part2 import P2_ANSWERS
from gen_30_part3 import P3_ANSWERS

all_answers = {}
all_answers.update(P1_ANSWERS)
all_answers.update(P2_ANSWERS)
all_answers.update(P3_ANSWERS)

print(f"Total answers collected for File 30: {len(all_answers)}")
assert len(all_answers) == 100, f"Expected 100 answers, got {len(all_answers)}"

import json
with open("p5_questions_dump.json", "r", encoding="utf-8") as f:
    dump = json.load(f)

q_list = dump["30. MySQL Stored Procedures.md"][:100]

output_lines = [
    "# 100 SQL Interview Answers & Explanations – MySQL Stored Procedures",
    "",
    "> **Category**: 30. MySQL Stored Procedures  ",
    "> **Questions Companion**: [30. MySQL Stored Procedures.md](file:///d:/Data/Github/course/mysql/questions/2/questions/Phase%205%20-%20Transactions,%20Concurrency%20&%20Programmability/30.%20MySQL%20Stored%20Procedures.md)  ",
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
        output_lines.extend(["## 30.1 Stored Procedure Basics (Questions 1–20)", ""])
    elif num == 21:
        output_lines.extend(["## 30.2 Procedure Parameters (Questions 21–40)", "", "### IN, OUT, and INOUT Parameters", ""])
    elif num == 41:
        output_lines.extend(["## 30.3 Procedure Control Flow (Questions 41–70)", "", "### IF, ELSEIF, ELSE, and CASE", ""])
    elif num == 56:
        output_lines.extend(["### WHILE, REPEAT, and LOOP", ""])
    elif num == 71:
        output_lines.extend(["## 30.4 Advanced Stored Procedures and Cursors (Questions 71–100)", "", "### Variables and DECLARE", ""])
    elif num == 80:
        output_lines.extend(["### Cursors and Cursor Handlers", ""])
    elif num == 91:
        output_lines.extend(["### Transactions, Dynamic SQL, and Best Practices", ""])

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
    "| 30.1 | Stored Procedure Basics | 20 |",
    "| 30.2 | Procedure Parameters | 20 |",
    "| 30.3 | Procedure Control Flow | 30 |",
    "| 30.4 | Advanced Stored Procedures and Cursors | 30 |",
    "| **Total** | **All Sections** | **100** |",
    "",
    "## Recommended Interview Preparation Order",
    "",
    "1. **Questions 1–20**: Stored procedure fundamentals, delimiters, routine lifecycle (`CREATE`/`CALL`/`DROP`), and catalog views.",
    "2. **Questions 21–40**: Parameter modes (`IN`, `OUT`, `INOUT`), variable binding, argument count rules, and default value workarounds.",
    "3. **Questions 41–55**: Conditional control flow: `IF`, `ELSEIF`, `ELSE`, Simple `CASE`, and Searched `CASE`.",
    "4. **Questions 56–70**: Iterative constructs: `WHILE`, `REPEAT`, `LOOP`, loop labels, `LEAVE`, and `ITERATE`.",
    "5. **Questions 71–79**: Local variables, `DECLARE` statement rules, variable scoping, and `SELECT ... INTO`.",
    "6. **Questions 80–90**: Cursor mechanics: `DECLARE`, `OPEN`, `FETCH`, `CLOSE`, and `NOT FOUND` handler termination.",
    "7. **Questions 91–100**: Transaction control inside routines, `SQLEXCEPTION` handlers with `ROLLBACK`, Dynamic SQL (`PREPARE`/`EXECUTE`), and production procedure architecture.",
    ""
])

target_path = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 5 - Transactions, Concurrency & Programmability\30. MySQL Stored Procedures.md"
with open(target_path, "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))

print(f"File 30 written successfully to: {target_path}")
print(f"Total lines: {len(output_lines)}")
