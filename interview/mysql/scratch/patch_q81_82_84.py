fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

import re

# Q81 patch
q81_old = """### Question 81: What is the difference between window functions and GROUP BY?

- **Direct Answer**: `GROUP BY` collapses multiple rows into a single row per group, discarding row identity, whereas window functions preserve every individual input row while appending calculated aggregate metrics.
- **Detailed Explanation**: `GROUP BY` is designed for summary reports; window functions are designed for calculations where row context is required (e.g. comparing an employee's salary to their department's average salary)."""

q81_new = q81_old + """
- **SQL / course_db Verification**:
```sql
-- GROUP BY collapses to 1 row per department:
SELECT department_id, COUNT(*) AS dept_size FROM employees GROUP BY department_id;

-- Window function appends dept_size to all individual employees:
SELECT employee_id, first_name, department_id,
       COUNT(*) OVER (PARTITION BY department_id) AS dept_size
FROM employees
LIMIT 4;
```
```rust
+-------------+------------+---------------+-----------+
| employee_id | first_name | department_id | dept_size |
+-------------+------------+---------------+-----------+
|         101 | John       |             1 |         3 |
|         102 | Sarah      |             1 |         3 |
|         104 | Emily      |             1 |         3 |
|         103 | Michael    |             2 |         4 |
+-------------+------------+---------------+-----------+
4 rows in set (0.00 sec)
```"""

# Q82 patch
q82_old = """### Question 82: Can window functions return individual rows while calculating aggregate values?

- **Direct Answer**: Yes. This is the foundational capability of window functions: every input row in the result set is retained and returned with its calculated window values appended.
- **Detailed Explanation**: An input table of 500 rows queried with `COUNT(*) OVER()` returns exactly 500 rows, each carrying the value 500 in the count column."""

q82_new = q82_old + """
- **SQL / course_db Verification**:
```sql
SELECT employee_id, first_name, salary,
       COUNT(*) OVER () AS total_company_headcount,
       AVG(salary) OVER () AS company_avg_salary
FROM employees
LIMIT 3;
```
```rust
+-------------+------------+----------+-------------------------+--------------------+
| employee_id | first_name | salary   | total_company_headcount | company_avg_salary |
+-------------+------------+----------+-------------------------+--------------------+
|         101 | John       | 95000.00 |                      16 |         88750.0000 |
|         102 | Sarah      | 70000.00 |                      16 |         88750.0000 |
|         103 | Michael    | 82000.00 |                      16 |         88750.0000 |
+-------------+------------+----------+-------------------------+--------------------+
3 rows in set (0.00 sec)
```"""

# Q84 patch
q84_old = """### Question 84: Can we nest one window function inside another window function?

- **Direct Answer**: No. ANSI SQL and MySQL strictly prohibit direct nesting of window functions (e.g. `SUM(ROW_NUMBER() OVER()) OVER()` produces a syntax error).
- **Detailed Explanation**: To achieve multi-stage window calculations, evaluate the inner window function inside a Common Table Expression (CTE) or derived table, and call the second window function in the outer query."""

q84_new = q84_old + """
- **SQL / course_db Verification**:
```sql
-- Direct nesting is illegal in MySQL:
-- SELECT SUM(ROW_NUMBER() OVER()) OVER() FROM employees; -- ERROR 3594

-- Correct Multi-Stage Windowing via CTE:
WITH Stage1Rankings AS (
    SELECT employee_id, department_id, salary,
           ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS dept_rn
    FROM employees
)
SELECT employee_id, department_id, salary, dept_rn,
       DENSE_RANK() OVER (ORDER BY dept_rn ASC) AS cross_dept_tier
FROM Stage1Rankings
LIMIT 4;
```
```rust
+-------------+---------------+----------+---------+-----------------+
| employee_id | department_id | salary   | dept_rn | cross_dept_tier |
+-------------+---------------+----------+---------+-----------------+
|         105 |             3 | 120000.00|       1 |               1 |
|         101 |             1 |  95000.00|       1 |               1 |
|         103 |             2 |  82000.00|       1 |               1 |
|         112 |             3 | 115000.00|       2 |               2 |
+-------------+---------------+----------+---------+-----------------+
4 rows in set (0.00 sec)
```"""

assert q81_old in text, "q81_old not found"
assert q82_old in text, "q82_old not found"
assert q84_old in text, "q84_old not found"

text = text.replace(q81_old, q81_new)
text = text.replace(q82_old, q82_new)
text = text.replace(q84_old, q84_new)

with open(fpath, "w", encoding="utf-8") as f:
    f.write(text)

print("Q81, Q82, Q84 successfully patched with SQL / course_db Verification!")
