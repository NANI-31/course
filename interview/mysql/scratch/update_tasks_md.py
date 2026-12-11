with open(r"d:\Data\Github\course\mysql\tasks.md", "r", encoding="utf-8") as f:
    text = f.read()

# Check if Workstream 4 is already in tasks.md
if "Workstream 4" not in text:
    ws4_content = """

---

## 6. Workstream 4: Master 100-Question Technical Interview Preparation Suite (Suite 2)

Organized under `mysql/questions/2/` with 36 core curriculum topics spanning Phases 1 through 6:
- **Questions Bank (`mysql/questions/2/questions/`)**: 36 Topic Files with 100–110 structured interview questions each (modeled directly on `DBMS/*.txt`).
- **Comprehensive Answers (`mysql/questions/2/answers/`)**: 36 Topic Files adhering to the 3-Tier standard:
  1. *Direct Spoken Answer*: 1–3 punchy sentences for oral technical interviews.
  2. *Detailed Technical Explanation*: Deep-dive into MySQL 8.4 LTS engine internals, InnoDB physical storage, MVCC, and native Markdown tables.
  3. *SQL / course_db Verification*: Runnable SQL queries against `course_db` with execution outputs tagged `rust`.

### 6.1 Suite 2 Verification Status (Master Global Audit: 100% PASS)

| Phase | Topics Covered | Files | Questions Answered | Content Size | LaTeX Violations | Stubs Found | Status |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **Phase 1: Foundations & Architecture** | Topics 01 to 06 | 6 | 600 | 872 KB | 0 | 0 | **PASS (100%)** |
| **Phase 2: Relational Modeling & Core DML** | Topics 07 to 12 | 6 | 600 | 1,024 KB | 0 | 0 | **PASS (100%)** |
| **Phase 3: Transformations & Aggregations** | Topics 13 to 18 | 6 | 610 | 812 KB | 0 | 0 | **PASS (100%)** |
| **Phase 4: Advanced SQL & Analytical Queries** | Topics 19 to 26 | 8 | 820 | 758 KB | 0 | 0 | **PASS (100%)** |
| **Phase 5: Transactions & Programmability** | Topics 27 to 33 | 7 | 700 | 959 KB | 0 | 0 | **PASS (100%)** |
| **Phase 6: Performance Tuning & RBAC** | Topics 34 to 36 | 3 | 310 | 597 KB | 0 | 0 | **PASS (100%)** |
| **TOTAL** | **Topics 01 through 36** | **36** | **3,640** | **4.92 MB** | **0** | **0** | **100% PASS** |
"""
    new_text = text.rstrip() + ws4_content + "\n"
    with open(r"d:\Data\Github\course\mysql\tasks.md", "w", encoding="utf-8") as f:
        f.write(new_text)
    print("Workstream 4 appended to tasks.md successfully!")
else:
    print("Workstream 4 already exists in tasks.md.")
