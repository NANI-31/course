import os
import glob
import re
import json

base_dir = r"d:\Data\Github\course\mysql\questions\2\answers"

phase_folders = [
    "Phase 1 - Foundations & Architecture",
    "Phase 2 - Relational Modeling & Core DML",
    "Phase 3 - Transformations & Aggregations",
    "Phase 4 - Advanced SQL & Analytical Queries",
    "Phase 5 - Transactions, Concurrency & Programmability",
    "Phase 6 - Performance Tuning, Indexing & Administration"
]

results = []
total_files = 0
total_questions = 0
total_direct_answers = 0
total_detailed_explanations = 0
total_sql_verifications = 0
total_stubs = 0
total_latex_violations = 0
total_bytes = 0
total_lines = 0

# Check each phase
for phase in phase_folders:
    # case-insensitive search for phase folder
    phase_path = None
    for item in os.listdir(base_dir):
        if item.lower() == phase.lower() and os.path.isdir(os.path.join(base_dir, item)):
            phase_path = os.path.join(base_dir, item)
            actual_phase_name = item
            break
            
    if not phase_path:
        print(f"ERROR: Phase directory not found: {phase}")
        continue
        
    md_files = sorted([f for f in os.listdir(phase_path) if f.endswith(".md") and f.lower() != "readme.md"])
    for md_file in md_files:
        full_path = os.path.join(phase_path, md_file)
        size_bytes = os.path.getsize(full_path)
        total_bytes += size_bytes
        total_files += 1
        
        with open(full_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        lines = len(content.splitlines())
        total_lines += lines
        
        # Check questions
        direct_answers = len(re.findall(r"-\s+\*\*Direct Answer\*\*:", content))
        # Stubs are empty direct answers
        stubs = len(re.findall(r"-\s+\*\*Direct Answer\*\*:\s*(\r?\n\s*-\s+\*\*Detailed Explanation\*\*:)", content))
        # Also check for empty direct answer line
        stubs_loose = len(re.findall(r"-\s+\*\*Direct Answer\*\*:\s*(\r?\n|\Z)", content)) - direct_answers
        
        detailed_exps = len(re.findall(r"-\s+\*\*Detailed (?:Technical )?Explanation\*\*:", content))
        sql_verifs = len(re.findall(r"-\s+\*\*SQL (?:/ course_db )?Verification\*\*:", content))
        
        # Check for raw LaTeX: $...$ not inside code blocks or spans
        # Remove code blocks ```...``` and inline code `...`
        cleaned = re.sub(r"```[\s\S]*?```", "", content)
        cleaned = re.sub(r"`[^`\n]*`", "", cleaned)
        # Check for unescaped $ signs
        latex_matches = re.findall(r"(?<!\\)\$[^$\n]+\$", cleaned)
        latex_violations = len(latex_matches)
        
        total_questions += direct_answers
        total_direct_answers += direct_answers
        total_detailed_explanations += detailed_exps
        total_sql_verifications += sql_verifs
        total_stubs += stubs
        total_latex_violations += latex_violations
        
        status = "PASS" if (stubs == 0 and direct_answers >= 20 and latex_violations == 0) else "FAIL"
        
        results.append({
            "phase": actual_phase_name,
            "file": md_file,
            "questions": direct_answers,
            "detailed": detailed_exps,
            "sql": sql_verifs,
            "stubs": stubs,
            "latex": latex_violations,
            "size_kb": round(size_bytes / 1024, 1),
            "lines": lines,
            "status": status,
            "path": full_path
        })

print("\n" + "=" * 115)
print(f"{'FILE NAME':<50} | {'Qs':<4} | {'Exps':<4} | {'SQL':<4} | {'Stubs':<5} | {'LaTeX':<5} | {'KB':<6} | {'Status'}")
print("=" * 115)

for r in results:
    print(f"{r['file'][:50]:<50} | {r['questions']:<4} | {r['detailed']:<4} | {r['sql']:<4} | {r['stubs']:<5} | {r['latex']:<5} | {r['size_kb']:<6} | {r['status']}")

print("=" * 115)
print(f"TOTAL FILES:               {total_files} / 36")
print(f"TOTAL QUESTIONS ANSWERED:  {total_questions}")
print(f"TOTAL DIRECT ANSWERS:      {total_direct_answers}")
print(f"TOTAL DETAILED EXPLANATIONS: {total_detailed_explanations}")
print(f"TOTAL SQL VERIFICATIONS:   {total_sql_verifications}")
print(f"TOTAL EMPTY STUBS:         {total_stubs}")
print(f"TOTAL RAW LATEX:           {total_latex_violations}")
print(f"TOTAL CONTENT SIZE:        {round(total_bytes / 1024 / 1024, 2)} MB ({total_bytes:,} bytes)")
print(f"TOTAL LINES:               {total_lines:,}")
print("=" * 115)

# Save JSON report
with open(r"d:\Data\Github\course\mysql\scratch\master_audit_report.json", "w", encoding="utf-8") as f:
    json.dump({
        "total_files": total_files,
        "total_questions": total_questions,
        "total_stubs": total_stubs,
        "total_latex_violations": total_latex_violations,
        "total_bytes": total_bytes,
        "total_lines": total_lines,
        "results": results
    }, f, indent=2)
print("Master audit report saved to scratch/master_audit_report.json")
