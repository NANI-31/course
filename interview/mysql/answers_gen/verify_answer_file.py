# -*- coding: utf-8 -*-
"""Verification script for completed answers files"""

import sys
import re

def verify_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    print(f"=== Verifying {filepath} ===")
    lines = text.splitlines()
    print(f"Total lines: {len(lines)}")
    print(f"Total characters: {len(text)}")

    # Check empty stubs
    empty_direct = len(re.findall(r'- \*\*Direct Answer\*\*:\s*$', text, re.MULTILINE))
    empty_detailed = len(re.findall(r'- \*\*Detailed Explanation\*\*:\s*$', text, re.MULTILINE))
    empty_sql = len(re.findall(r'- \*\*SQL / course_db Verification\*\*:\s*$', text, re.MULTILINE))

    print(f"Empty Direct Answers: {empty_direct}")
    print(f"Empty Detailed Explanations: {empty_detailed}")
    print(f"Empty SQL Verifications: {empty_sql}")

    # Check questions count
    questions = re.findall(r'^### Question (\d+):', text, re.MULTILINE)
    print(f"Total questions found: {len(questions)}")
    if questions:
        nums = [int(q) for q in questions]
        print(f"Min Q: {min(nums)}, Max Q: {max(nums)}")

    # Check LaTeX ($...$)
    latex_matches = re.findall(r'(?<!\\)\$[^$\n]+\$', text)
    print(f"Raw LaTeX instances found: {len(latex_matches)}")
    if latex_matches:
        print("Sample LaTeX:", latex_matches[:5])

    # Check rust code tags
    rust_tags = len(re.findall(r'```rust', text))
    sql_tags = len(re.findall(r'```sql', text))
    print(f"Code blocks: ```sql: {sql_tags}, ```rust: {rust_tags}")

    assert empty_direct == 0, f"Found {empty_direct} empty Direct Answers!"
    assert len(questions) == 100, f"Expected exactly 100 questions, got {len(questions)}"
    assert len(latex_matches) == 0, f"Found {len(latex_matches)} raw LaTeX occurrences!"
    print(">>> VERIFICATION PASSED 100%! <<<\n")

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else r"d:\Data\Github\course\mysql\questions\2\answers\Phase 5 - Transactions, Concurrency & Programmability\27. MySQL Transactions and ACID Properties.md"
    verify_file(path)
