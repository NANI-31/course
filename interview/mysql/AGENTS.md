# MySQL Curriculum Workspace Rules & Content Guidelines

This directory (`d:\Data\Github\course\mysql\`) and all its subdirectories constitute the master comprehensive MySQL 8.4 LTS curriculum repository. All agents, subagents, and tools generating, updating, or reviewing files in this workspace must strictly adhere to the following rules.

---

## 1. Pedagogical Blueprint: 6 Mandatory Content Layers

Every lesson and topic file (`.md`) must be structured with the following 6 sequential sections:

1. **Mental Model & Architectural Diagram**:
   - Begin with an intuitive real-world analogy.
   - Include a clear ASCII architecture or relational diagram visualizing data flow, B-Tree indexes, or set operations.
   - **Diagrams must be enclosed strictly in a code block tagged `rust` (` ```rust ... ``` `)**.
2. **Core Syntax Blueprint & Parameter Anatomy**:
   - Provide formal SQL grammar and syntax blueprints.
   - Detail parameter definitions, execution order, and clause mechanics.
3. **Relational Implementation with `course_db`**:
   - Use the active learning database `course_db` (`localhost:3306`).
   - Query against realistic tables: `departments`, `employees`, `projects`, `employee_projects`, and `orders`.
   - Exercise deliberate edge cases: NULL foreign keys, empty departments, salary ties, unstaffed projects, and JSON anomalies.
4. **Verified Live Terminal Output**:
   - Show exact, realistic console output as produced by MySQL 8.4 CLI.
   - **Terminal outputs must be tagged strictly as `rust` (` ```rust ... ``` `)**.
5. **Common Pitfalls, Engine Quirks & Anti-Patterns**:
   - Highlight optimizer pitfalls (Full Table Scans, filesort, temporary tables, index invalidation).
   - Clarify edge cases like NULL propagation in three-valued logic, collation mismatches, and implicit type conversion traps.
6. **Hands-On Practice Exercises with Solutions**:
   - Provide at least 2 real-world exercises per topic.
   - Solutions must be hidden inside collapsible HTML tags: `<details><summary>View Solution</summary> ... </details>`.

---

## 2. Strict Formatting & Style Rules

### Rule 1: Zero Raw LaTeX (Unicode Math Only)
- Never use raw LaTeX markup (`$...$`, `$$...$$`, `\sum`, `\hat`, `\sigma`, `\frac`, `\log`).
- Always format mathematical formulas, complexities, and numerical bounds using clean Unicode characters:
  - Big-O: `O(1)`, `O(log N)`, `O(N)`, `O(N · log N)`.
  - Integer limits: `-2³¹ to 2³¹ - 1`, `0 to 2⁶⁴ - 1`.
  - Formulas: `σ(z) = 1 / (1 + e⁻ᶻ)`, `∑ (xᵢ - x̄)²`, `√x`.

### Rule 2: Code Block Tagging Standards
- Tag all plain text, terminal outputs, directory trees, and ASCII diagrams as `rust` (` ```rust ... ``` `).
- Tag SQL scripts as `sql` (` ```sql ... ``` `).
- Tag Python scripts as `python` (` ```python ... ``` `).
- **Prohibited**: Never use generic `text`, `ascii`, or untagged code blocks.

### Rule 3: Native Markdown Tables (No ASCII Box Tables)
- All structured data, comparisons, options, and parameter breakdowns must strictly be native GitHub Markdown tables (`| Col 1 | Col 2 |`).
- Never convert tables into ASCII box drawings (`┌─┐`, `===`) to wrap them inside `rust`.

### Rule 4: Clickable File Links
- Always format file paths as clickable markdown links with `file:///` and forward slashes:
  `[init_learning_db.sql](file:///d:/Data/Github/course/mysql/init_learning_db.sql)`.

### Rule 5: Concept-to-Code Parity (Zero Asymmetry Rule)
- Whenever an overview table, hierarchy diagram, or bulleted taxonomy lists multiple scopes, variants, modes, or data types (e.g., Global, Database, Table, and Column scopes in privileges; or various numeric types; or different join types), **every single variant listed must have an accompanying, executable SQL code block and verified terminal output**.
- Never introduce a concept or scope in a reference table and omit its practical code demonstration ("Theory-Without-Code" defect).

### Rule 6: Syllabus Topic Completeness (Zero-Omission Rule)
- Every generated file corresponds directly to a numbered subsection in `mysql_roadmap2.md`.
- You may reorder the subtopics for optimal pedagogical flow and clarity, but **NEVER OMIT ANY SUBTOPIC** listed in `mysql_roadmap2.md` for that section.
- Every listed subtopic must be explicitly covered with dedicated headings/subsections, theoretical explanation, and runnable SQL examples.
- All files are verified automatically by `validate_course_content.py` cross-referencing `mysql_roadmap2.md`.

---

## 3. Database Environment Details

- **DBMS**: MySQL Server 8.4.0 LTS
- **Host**: `localhost:3306`
- **Installation Path**: `D:\Data\Chowd\mysql`
- **Active Database**: `course_db` (initialized via `init_learning_db.sql`)
- **Tables**:
  - `departments` (7 rows, budget, location, active status)
  - `employees` (25 rows, full_name generated virtual, skills SET, salary, commission_pct, dept_id, manager_id)
  - `projects` (8 rows, budget, status ENUM, fulltext description)
  - `employee_projects` (25 junction rows, composite PK, role, hours, rating)
  - `orders` (25 rows, date, amount, order_details JSON)

---

## 4. Verification Protocol

When creating or modifying content files:
1. Validate queries against MySQL 8.4 syntax.
2. Confirm all tables and columns exist in `course_db`.
3. Verify that code blocks, math symbols, and tables strictly follow Rules 1, 2, and 3.
4. Conclude conversational responses with a `### What Next` section featuring 3–4 concrete, actionable next steps.

---

## 5. Model Quota Safety Protocol

To prevent generation interruptions when running intensive batches:
- Check live model quota using `python d:\Data\Github\course\mysql\scripts\check_model_quota.py`.
- If remaining quota for **Gemini 3.8 Flash (High)** falls below **3%**, execute with `--wait-if-low` to automatically sleep until the exact `resetTime` and resume generation seamlessly without manual intervention.
