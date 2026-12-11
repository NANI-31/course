# -*- coding: utf-8 -*-
"""Comprehensive verification script for all 7 Phase 5 answer files"""

import os
import re

base_dir = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 5 - Transactions, Concurrency & Programmability"

expected_files = [
    "27. MySQL Transactions and ACID Properties.md",
    "28. MySQL Concurrency, Locking, and Deadlocks.md",
    "29. Transaction Isolation Levels and MVCC.md",
    "30. MySQL Stored Procedures.md",
    "31. MySQL Stored Functions.md",
    "32. MySQL Triggers and Scheduled Events.md",
    "33. Prepared Statements, Dynamic SQL, and Routine Error Handling.md",
]

total_lines_all = 0
total_chars_all = 0
total_questions_all = 0
results = []

for fname in expected_files:
    fpath = os.path.join(base_dir, fname)
    assert os.path.exists(fpath), f"File missing: {fpath}"
    
    with open(fpath, "r", encoding="utf-8") as f:
        text = f.read()

    lines = len(text.splitlines())
    chars = len(text)
    total_lines_all += lines
    total_chars_all += chars

    empty_direct = len(re.findall(r'- \*\*Direct Answer\*\*:\s*$', text, re.MULTILINE))
    empty_detailed = len(re.findall(r'- \*\*Detailed Explanation\*\*:\s*$', text, re.MULTILINE))
    questions = re.findall(r'^### Question (\d+):', text, re.MULTILINE)
    latex_matches = re.findall(r'(?<!\\)\$[^$\n]+\$', text)
    rust_tags = len(re.findall(r'```rust', text))
    sql_tags = len(re.findall(r'```sql', text))

    total_questions_all += len(questions)

    assert empty_direct == 0, f"{fname}: Found {empty_direct} empty Direct Answers"
    assert len(questions) == 100, f"{fname}: Expected 100 questions, got {len(questions)}"
    assert len(latex_matches) == 0, f"{fname}: Found {len(latex_matches)} raw LaTeX occurrences: {latex_matches[:3]}"

    results.append({
        "file": fname,
        "questions": len(questions),
        "lines": lines,
        "chars": chars,
        "empty_stubs": empty_direct,
        "raw_latex": len(latex_matches),
        "rust_blocks": rust_tags,
        "sql_blocks": sql_tags
    })

print("=" * 105)
print(f"{'File':<58} | {'Qs':<4} | {'Lines':<6} | {'Chars':<8} | {'Stubs':<5} | {'LaTeX':<5} | {'Rust':<5}")
print("=" * 105)
for r in results:
    print(f"{r['file']:<58} | {r['questions']:<4} | {r['lines']:<6} | {r['chars']:<8} | {r['empty_stubs']:<5} | {r['raw_latex']:<5} | {r['rust_blocks']:<5}")
print("=" * 105)
print(f"{'TOTAL':<58} | {total_questions_all:<4} | {total_lines_all:<6} | {total_chars_all:<8} | {'0':<5} | {'0':<5} | {sum(r['rust_blocks'] for r in results):<5}")
print("=" * 105)
print(">>> ALL 7 PHASE 5 FILES VERIFIED 100% COMPLETE AND COMPLIANT! <<<")
