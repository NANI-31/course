#!/usr/bin/env python3
"""
MySQL Course Content Validator & Audit CLI
Audits markdown curriculum files against pedagogical architecture, formatting rules,
and cross-references mysql_roadmap2.md to ensure Zero Omission of syllabus subtopics.
"""

import sys
import re
import argparse
from pathlib import Path

# Regular expressions for rule checking
REGEX_LATEX = re.compile(r'(?<!\\)\$[^$\n]+\$|\\[a-zA-Z]+\{[^}]*\}')
REGEX_UNSTYLED_CODEBLOCK = re.compile(r'```(?:text|ascii)?\s*\n')
REGEX_ASCII_BOX_TABLE = re.compile(r'```(?:rust|text)?\s*\n\s*[┌\+]-+[┬\+]-+[┐\+]')
REGEX_DETAILS_SOLUTION = re.compile(r'<details>\s*<summary>.*?Solution.*?</summary>', re.IGNORECASE)

# Keywords to detect the 6 pedagogical layers
LAYER_KEYWORDS = {
    "Layer 1: Mental Model & Architecture": [
        re.compile(r'##\s*.*?mental model', re.IGNORECASE),
        re.compile(r'##\s*.*?architecture', re.IGNORECASE),
        re.compile(r'##\s*.*?set theory', re.IGNORECASE),
        re.compile(r'##\s*.*?visual', re.IGNORECASE)
    ],
    "Layer 2: Core Syntax & Anatomy": [
        re.compile(r'##\s*.*?syntax', re.IGNORECASE),
        re.compile(r'##\s*.*?anatomy', re.IGNORECASE),
        re.compile(r'##\s*.*?parameters?', re.IGNORECASE),
        re.compile(r'##\s*.*?blueprint', re.IGNORECASE)
    ],
    "Layer 3: Relational Implementation (course_db)": [
        re.compile(r'##\s*.*?(?:implementation|query|practical|examples?|course_db|relational)', re.IGNORECASE),
        re.compile(r'course_db', re.IGNORECASE),
        re.compile(r'FROM\s+(?:employees|departments|projects|employee_projects|orders)', re.IGNORECASE)
    ],
    "Layer 4: Verified Terminal Output": [
        re.compile(r'(?:output|terminal|result|verified)', re.IGNORECASE),
        re.compile(r'```rust\s*\n.*?(?:\+-{3,}|[a-zA-Z_]+\s+[a-zA-Z_]+|\d+\s+rows?)', re.IGNORECASE | re.DOTALL)
    ],
    "Layer 5: Common Pitfalls & Anti-Patterns": [
        re.compile(r'##\s*.*?(?:pitfall|anti-pattern|mistake|quirk|trap)', re.IGNORECASE)
    ],
    "Layer 6: Practice Exercises with Solutions": [
        re.compile(r'##\s*.*?(?:exercise|practice|challenge)', re.IGNORECASE)
    ]
}

def find_roadmap_file(start_path: Path) -> Path:
    """Traverse up to locate mysql_roadmap2.md."""
    current = start_path.resolve()
    for parent in [current] + list(current.parents):
        candidate = parent / "mysql_roadmap2.md"
        if candidate.exists():
            return candidate
        candidate2 = parent / "mysql" / "mysql_roadmap2.md"
        if candidate2.exists():
            return candidate2
    return None

def get_roadmap_subtopics(file_name: str, roadmap_path: Path):
    """Extract numbered subtopics for the section from mysql_roadmap2.md."""
    if not roadmap_path or not roadmap_path.exists():
        return []
    
    # Extract section number prefix (e.g., '24.1', '5.1', '36.2')
    m = re.match(r'^(\d+\.\d+)', file_name)
    if not m:
        return []
    sec_prefix = m.group(1)
    
    roadmap_text = roadmap_path.read_text(encoding="utf-8", errors="replace")
    # Search for section header e.g. ## **24.1 Window Function Basics**
    pattern = rf'##\s*\*\*{re.escape(sec_prefix)}\b[^\n]*\*\*(.*?)(?=\n##|\n#\s|\Z)'
    match = re.search(pattern, roadmap_text, re.DOTALL)
    if not match:
        return []
    
    section_body = match.group(1)
    # Extract numbered list items: '1. What are window functions?'
    items = re.findall(r'^\s*\d+\.\s+(.+?)\s*$', section_body, re.MULTILINE)
    return items

def check_subtopic_in_content(subtopic: str, content: str) -> bool:
    """Check if the essence of a subtopic appears in the content."""
    # Clean subtopic string: strip ?, (), commas, periods, dashes, code marks
    cleaned = re.sub(r'[\(\)\?`,:;\.\-\/]', ' ', subtopic).strip()
    words = [w for w in cleaned.split() if len(w) > 2 and w.lower() not in ["what", "are", "and", "the", "for", "with"]]
    if not words:
        words = cleaned.split()
    
    # Check if all significant words appear in content (handle words vs symbols)
    for w in words:
        if re.match(r'^\w+$', w):
            if not re.search(rf'\b{re.escape(w)}\b', content, re.IGNORECASE):
                return False
        else:
            if re.escape(w) not in content and not re.search(re.escape(w), content):
                return False
    return True

def audit_file(file_path: Path):
    if not file_path.exists():
        return {"error": f"File not found: {file_path}"}
    
    content = file_path.read_text(encoding="utf-8", errors="replace")
    lines = content.splitlines()
    
    violations = []
    warnings = []
    score = 100
    
    # 1. LaTeX Check
    latex_matches = []
    for idx, line in enumerate(lines, 1):
        if not line.strip().startswith("```"):
            m = REGEX_LATEX.findall(line)
            if m:
                latex_matches.append((idx, m))
    if latex_matches:
        score -= 20
        for line_no, m in latex_matches[:5]:
            violations.append(f"Line {line_no}: Raw LaTeX detected {m}. Must use clean Unicode symbols.")

    # 2. Code Block Tagging Check
    codeblock_matches = []
    in_codeblock = False
    for idx, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            if not in_codeblock:
                in_codeblock = True
                current_lang = line.strip()[3:].strip()
                if not current_lang:
                    codeblock_matches.append((idx, "Untagged code block. Use 'rust', 'sql', etc."))
                elif current_lang in ["text", "ascii"]:
                    codeblock_matches.append((idx, f"Generic '{current_lang}' code block used. Plain text/terminal output must be tagged 'rust'."))
            else:
                in_codeblock = False
    if codeblock_matches:
        score -= 15
        for line_no, msg in codeblock_matches[:5]:
            violations.append(f"Line {line_no}: {msg}")

    # 3. 6-Layer Presence Check
    layers_status = {}
    for layer_name, patterns in LAYER_KEYWORDS.items():
        found = any(p.search(content) for p in patterns)
        layers_status[layer_name] = found
        if not found:
            warnings.append(f"Missing or weak {layer_name}")
            score -= 5

    # 4. Roadmap Subtopic Zero-Omission Check
    roadmap_path = find_roadmap_file(file_path)
    subtopics = get_roadmap_subtopics(file_path.name, roadmap_path)
    subtopic_results = {}
    if subtopics:
        for st in subtopics:
            covered = check_subtopic_in_content(st, content)
            subtopic_results[st] = covered
            if not covered:
                warnings.append(f"Roadmap Subtopic Missing: '{st}' from mysql_roadmap2.md was not found in content!")
                score -= 5

    # 5. Check for collapsible solutions if exercises exist
    if layers_status.get("Layer 6: Practice Exercises with Solutions"):
        if not REGEX_DETAILS_SOLUTION.search(content):
            warnings.append("Practice exercises found, but missing <details><summary>View Solution</summary> collapsible blocks.")
            score -= 5

    # 6. Practice Exercises Count Check (Minimum 2)
    exercise_matches = re.findall(r'###\s*.*?(?:exercise|challenge)', content, re.IGNORECASE)
    if layers_status.get("Layer 6: Practice Exercises with Solutions") and len(exercise_matches) < 2:
        warnings.append(f"Only {len(exercise_matches)} practice exercise(s) found. Minimum 2 required (1 Core + 1 Edge Case).")
        score -= 5

    # 7. SQL Code Block Density Check (Minimum 2)
    sql_blocks = re.findall(r'```sql\s*\n(.*?)\n```', content, re.DOTALL)
    if len(sql_blocks) < 2:
        warnings.append(f"Only {len(sql_blocks)} SQL code block(s) found. Every topic must provide concrete, runnable code examples.")
        score -= 10

    # 8. Database Alignment Check
    db_tables = ["employees", "departments", "projects", "employee_projects", "orders"]
    has_db_ref = any(tbl in content for tbl in db_tables) or "course_db" in content
    if not has_db_ref:
        warnings.append("No reference to 'course_db' tables (departments, employees, projects, orders). Ensure queries relate to course database.")
        score -= 10

    # Ensure score bounds
    score = max(0, min(100, score))
    status = "PASS" if score >= 85 else ("WARN" if score >= 70 else "FAIL")

    return {
        "file": str(file_path),
        "status": status,
        "score": score,
        "layers": layers_status,
        "subtopics": subtopic_results,
        "violations": violations,
        "warnings": warnings
    }

def print_audit_report(result: dict):
    if "error" in result:
        print(f"ERROR: {result['error']}")
        return

    print("=" * 70)
    print(f"AUDIT REPORT: {Path(result['file']).name}")
    print(f"Path:   {result['file']}")
    print(f"Status: {result['status']} (Score: {result['score']}/100)")
    print("=" * 70)
    
    print("\n--- 6-Layer Architecture Status ---")
    for layer, present in result["layers"].items():
        mark = "✓" if present else "✗"
        print(f"  [{mark}] {layer}")

    if result.get("subtopics"):
        print("\n--- Roadmap Subtopics (Zero-Omission Check) ---")
        for st, present in result["subtopics"].items():
            mark = "✓" if present else "✗"
            print(f"  [{mark}] {st}")
        
    if result["violations"]:
        print("\n--- Critical Rule Violations ---")
        for v in result["violations"]:
            print(f"  [!] {v}")
            
    if result["warnings"]:
        print("\n--- Deficiencies / Warnings ---")
        for w in result["warnings"]:
            print(f"  [*] {w}")
            
    print("\n" + "=" * 70 + "\n")

def main():
    parser = argparse.ArgumentParser(description="Audit MySQL course markdown files for rule compliance.")
    parser.add_argument("target", help="Path to markdown file or directory to audit")
    args = parser.parse_args()
    
    target_path = Path(args.target)
    if target_path.is_file():
        result = audit_file(target_path)
        print_audit_report(result)
        sys.exit(0 if result["status"] in ["PASS", "WARN"] else 1)
    elif target_path.is_dir():
        md_files = list(target_path.rglob("*.md"))
        print(f"Auditing {len(md_files)} markdown files in {target_path}...\n")
        total_score = 0
        passed = 0
        for f in md_files:
            if f.name.lower().startswith("readme") or "roadmap" in f.name.lower() or f.name.lower().startswith("agent"):
                continue
            res = audit_file(f)
            total_score += res["score"]
            if res["status"] in ["PASS", "WARN"]:
                passed += 1
            print(f"[{res['status']:4s}] ({res['score']:3d}/100) {f.relative_to(target_path)}")
        print(f"\nAudit complete: {passed} files compliant.")
    else:
        print(f"Invalid path: {args.target}")
        sys.exit(1)

if __name__ == "__main__":
    main()
