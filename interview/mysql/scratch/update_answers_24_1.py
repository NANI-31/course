import os

file_path = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Locate boundary of Section 24.1
start_marker = "## 24.1 Window Function Basics (Questions 1–20)"
end_marker = "## 24.2 Ranking Functions (Questions 21–40)"

part1 = content[:content.find(start_marker)]
part3 = content[content.find(end_marker):]

section_24_1_answers = """## 24.1 Window Function Basics (Questions 1–20)

### Conceptual and fundamental questions

### Question 1: What are window functions in MySQL?

- **Direct Answer**: A window function performs a calculation across a set of table rows (known as a "window" or partition) that are related to the current row, returning a calculated value for every individual row without collapsing the result set into a single summary row.
- **Detailed Explanation**: Introduced in MySQL 8.0 and optimized in MySQL 8.4 LTS, window functions bridge the gap between scalar row operations and aggregate summaries. In standard aggregations (`GROUP BY`), multiple input rows are collapsed into a single output row per group. Window functions, governed by an `OVER()` clause, compute aggregates, rankings, or relative offsets while preserving each row's unique identity, attributes, and total query cardinality. Under the hood, MySQL's Volcano iterator model processes partitioned rowsets and slides or expands a logical window frame across partition buffers.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id, 
    first_name, 
    salary, 
    department_id,
    AVG(salary) OVER (PARTITION BY department_id) AS dept_avg_salary
FROM employees;
```

---

### Question 2: How are window functions different from aggregate functions?

- **Direct Answer**: Standard aggregate functions collapse multiple rows into a single aggregated row per group (reducing query cardinality), whereas window functions compute aggregate or analytical metrics across related rows while preserving every individual input row.
- **Detailed Explanation**:
  - **Cardinality**: A table with 100 rows queried with `GROUP BY department_id` returns N rows (where N is the number of distinct departments). The same query using `AVG(salary) OVER (PARTITION BY department_id)` returns exactly 100 rows.
  - **Column Visibility**: With `GROUP BY`, non-aggregated columns cannot be selected unless included in the `GROUP BY` clause (or functionally dependent under `ONLY_FULL_GROUP_BY`). With window functions, all individual row details (e.g., `employee_id`, `hire_date`, `first_name`) remain directly accessible alongside the aggregated metrics.
  - **Pipeline Placement**: `GROUP BY` collapses rows early in the logical query lifecycle (Step 3), whereas window functions execute late in the pipeline (Step 6, inside the `SELECT` phase), after `WHERE`, `GROUP BY`, and `HAVING` have evaluated.
- **Comparison Matrix**:
  | Dimension | Aggregate Function (`GROUP BY`) | Window Function (`OVER()`) |
  | :--- | :--- | :--- |
  | **Output Cardinality** | Collapses multiple rows into 1 row per group | Preserves 100% of input rows (1 row in = 1 row out) |
  | **Non-aggregated columns** | Forbidden unless in `GROUP BY` clause | Allowed and completely visible |
  | **Execution Timing** | Before `HAVING` clause | After `HAVING` clause, within `SELECT` list |
  | **Use Case** | Group summaries, totals, reporting tables | Running totals, rankings, moving averages, row-level deltas |

---

### Question 3: What is the purpose of the `OVER()` clause in window functions?

- **Direct Answer**: The `OVER()` clause defines the "window" or set of rows that the window function operates on, specifying how rows are partitioned, ordered, and framed relative to the current row.
- **Detailed Explanation**: The presence of the `OVER()` clause transforms an otherwise standard aggregate function (such as `SUM()`, `AVG()`, or `COUNT()`) or dedicated analytical function (such as `ROW_NUMBER()`, `RANK()`, or `LAG()`) into a window function. The `OVER()` clause accepts three optional sub-clauses:
  1. `PARTITION BY <expression>`: Segments rows into independent processing groups.
  2. `ORDER BY <expression>`: Orders rows within each partition to establish evaluation sequences.
  3. `[ROWS | RANGE] <frame_specification>`: Specifies the sliding window frame of rows evaluated relative to the current row.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    salary,
    -- Empty OVER(): window spans entire table
    SUM(salary) OVER () AS total_company_payroll,
    -- OVER with partition: window spans department
    SUM(salary) OVER (PARTITION BY department_id) AS dept_payroll
FROM employees;
```

---

### Question 4: What is the difference between `OVER()` and `OVER(PARTITION BY column_name)`?

- **Direct Answer**: `OVER()` treats the entire query result set as one single global partition, whereas `OVER(PARTITION BY column_name)` breaks the result set into distinct, isolated groups where the function resets its calculations for each partition.
- **Detailed Explanation**:
  - `COUNT(*) OVER()`: Calculates the total count across all rows in the entire table/result set and displays that identical grand total on every single row.
  - `COUNT(*) OVER (PARTITION BY department_id)`: Evaluates the row count independently for each department. When the engine transitions from `department_id = 1` to `department_id = 2`, the accumulator resets to 0.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    department_id,
    salary,
    COUNT(*) OVER () AS total_company_headcount,
    COUNT(*) OVER (PARTITION BY department_id) AS dept_headcount
FROM employees;
```

---

### Question 5: What is the purpose of the `PARTITION BY` clause?

- **Direct Answer**: `PARTITION BY` divides the input rowset into logical subsets (partitions) over which the window function is independently calculated; calculations reset at each partition boundary.
- **Detailed Explanation**: Similar to how `GROUP BY` categorizes data, `PARTITION BY` tells the window engine to treat each unique partition key as an isolated universe. Any rankings (`ROW_NUMBER()`, `RANK()`), cumulative sums, or offset lookups (`LAG()`) start anew at row 1 of each partition. `PARTITION BY` supports single columns, multiple columns (`PARTITION BY region, department_id`), expressions (`PARTITION BY YEAR(hire_date)`), or subqueries. If `NULL` exists in the partition column, all `NULL` values are grouped together into a single valid partition.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    first_name,
    department_id,
    salary,
    RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS dept_salary_rank
FROM employees;
```

---

### Question 6: What is the difference between `PARTITION BY` and `GROUP BY`?

- **Direct Answer**: `GROUP BY` collapses input rows into a single summary row per group and filters out individual row identifiers, whereas `PARTITION BY` divides rows for window calculation while preserving every individual row's unique identity.
- **Detailed Explanation**:
  - **Physical Transformation**: `GROUP BY` constructs a hash table or temporary table that hashes group keys, discarding the underlying row stream once the aggregate accumulators update. `PARTITION BY` sorts or partitions the row stream in memory, processes each row, appends the windowed calculation to that row, and emits the original row untouched.
  - **Coexistence**: Both clauses can coexist in the same query. When combined, `GROUP BY` executes first, collapsing raw records into aggregated rows, and then `PARTITION BY` partitions the aggregated result set (e.g., `SUM(COUNT(*)) OVER (PARTITION BY region)`).
- **SQL / course_db Verification**:
```sql
-- Combining GROUP BY and Window Function PARTITION BY
SELECT 
    department_id,
    COUNT(*) AS employees_in_dept,
    SUM(COUNT(*)) OVER () AS total_employees_all_depts,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS dept_percentage_of_total
FROM employees
GROUP BY department_id;
```

---

### Question 7: What is the purpose of the `ORDER BY` clause inside a window function?

- **Direct Answer**: `ORDER BY` inside `OVER()` establishes the logical sorting sequence of rows within each partition, which is required for ranking functions and determines the evaluation direction for running totals and value lookups.
- **Detailed Explanation**: When `ORDER BY` is added inside an `OVER()` clause, it dictates the order in which rows are processed by ranking functions (`ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`) and value offset functions (`LAG()`, `LEAD()`). Crucially, for aggregate functions like `SUM()` or `AVG()`, adding `ORDER BY` implicitly changes the default window frame from `RANGE BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` to `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, transforming a static group total into a cumulative running total.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    hire_date,
    salary,
    -- Static department total (No ORDER BY)
    SUM(salary) OVER (PARTITION BY department_id) AS static_dept_total,
    -- Cumulative running total (With ORDER BY)
    SUM(salary) OVER (PARTITION BY department_id ORDER BY hire_date) AS running_dept_total
FROM employees;
```

---

### Question 8: What is the difference between the main query's `ORDER BY` and the window function's `ORDER BY`?

- **Direct Answer**: The window function's `ORDER BY` strictly controls the row evaluation order inside the window partition for calculation purposes, whereas the main query's `ORDER BY` controls the final presentation sorting of the result set returned to the client.
- **Detailed Explanation**:
  - **Window `ORDER BY`**: Evaluated during the `SELECT` phase when the window buffer is sorted. It has zero guarantee over how the final output rows are ordered unless the main query specifies an explicit `ORDER BY`.
  - **Main Query `ORDER BY`**: Evaluated as the final operational step of the query lifecycle (Step 8), sorting the complete result set after all window functions, aliases, and `DISTINCT` operations have been resolved.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id, 
    hire_date, 
    salary,
    ROW_NUMBER() OVER (ORDER BY salary DESC) AS salary_rank
FROM employees
ORDER BY hire_date ASC; -- Output presented chronologically, but salary_rank reflects salary magnitude
```

---

### Question 9: Can we use multiple window functions in a single SELECT statement?

- **Direct Answer**: Yes. A single `SELECT` statement can define multiple window functions, and each window function can have completely different `PARTITION BY`, `ORDER BY`, or framing specifications.
- **Detailed Explanation**: MySQL 8.4 allows queries to invoke arbitrary numbers of window functions concurrently. For example, a single query can compute `ROW_NUMBER()`, `RANK()`, a running sum, and a department average simultaneously.
  - **Performance Optimization**: When multiple window functions share the exact same window specification (same partition and sort keys), MySQL's optimizer groups them into a single window evaluation step, avoiding redundant memory sorting or multiple temporary tables.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    department_id,
    salary,
    ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS dept_salary_rank,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS global_salary_rank,
    AVG(salary)  OVER (PARTITION BY department_id) AS dept_avg_salary,
    SUM(salary)  OVER (ORDER BY employee_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_payroll
FROM employees;
```

---

### Question 10: Can we use window functions without specifying `PARTITION BY`?

- **Direct Answer**: Yes. If `PARTITION BY` is omitted, the entire result set is treated as one single partition, and the window function operates globally across all returned rows.
- **Detailed Explanation**: Omitting `PARTITION BY` is very common when calculating global metrics across an entire company or dataset, such as:
  - `ROW_NUMBER() OVER (ORDER BY salary DESC)`: Global salary rank across the entire organization.
  - `SUM(salary) OVER ()`: Grand total company payroll appended to every employee record.
  - `AVG(salary) OVER ()`: Company-wide average salary for calculating deviations.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    first_name,
    salary,
    salary - AVG(salary) OVER () AS diff_from_company_avg
FROM employees;
```

---

### Question 11: What happens when we use `OVER()` without `PARTITION BY` or `ORDER BY`?

- **Direct Answer**: An empty `OVER()` clause creates a single global partition spanning the entire result set with no ordering, causing aggregate functions to evaluate across all rows and return the exact same grand total on every row.
- **Detailed Explanation**:
  - **Default Frame**: When both `PARTITION BY` and `ORDER BY` are omitted, the default frame is `RANGE BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`.
  - **Aggregates**: `SUM(salary) OVER()` evaluates the total sum of all rows in the dataset and outputs that identical scalar sum on every row.
  - **Ranking Functions**: Calling `ROW_NUMBER() OVER()` or `RANK() OVER()` without `ORDER BY` is invalid in MySQL because ranking requires an explicit ordering sequence to be mathematically meaningful.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    salary,
    SUM(salary) OVER () AS company_total_payroll,
    COUNT(*)    OVER () AS total_rows_in_dataset
FROM employees;
```

---

### Question 12: What are named windows in MySQL?

- **Direct Answer**: A named window is a reusable window specification defined using the `WINDOW` clause at the end of a `SELECT` statement, allowing multiple window functions to reference it by name rather than duplicating `OVER (...)` syntax.
- **Detailed Explanation**: Introduced in MySQL 8.0, named windows improve query readability, maintainability, and DRY (Don't Repeat Yourself) compliance. When a query requires multiple calculations over the same partition and order criteria (such as ranking, running totals, and moving averages on the same window), defining a named window prevents code duplication and helps the optimizer recognize shared execution pipelines.
- **Syntax Anatomy**:
```sql
SELECT ...
FROM ...
WINDOW <window_name> AS (<window_specification>);
```

---

### Question 13: How do you define and reuse a named window using the `WINDOW` clause?

- **Direct Answer**: Define the window after the `HAVING` clause using `WINDOW <window_name> AS (<window_spec>)`, and reference it in the `SELECT` list using `OVER <window_name>`.
- **Detailed Explanation**: The `WINDOW` clause is placed between `HAVING` and `ORDER BY`. Multiple named windows can be defined by separating them with commas: `WINDOW w1 AS (...), w2 AS (...)`.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    department_id,
    salary,
    ROW_NUMBER() OVER w_dept AS sal_rank,
    DENSE_RANK() OVER w_dept AS sal_dense_rank,
    FIRST_VALUE(salary) OVER w_dept AS highest_salary_in_dept
FROM employees
WINDOW w_dept AS (PARTITION BY department_id ORDER BY salary DESC);
```

---

### Question 14: Can multiple window functions share the same named window?

- **Direct Answer**: Yes. Any number of window functions in the `SELECT` list can reference the same named window identifier, ensuring synchronized partitioning and sorting.
- **Detailed Explanation**: Furthermore, MySQL supports **window extension/inheritance**, where an existing named window can be extended with additional specifications:
```sql
SELECT 
    employee_id,
    department_id,
    salary,
    COUNT(*)    OVER w_base AS dept_count,
    ROW_NUMBER() OVER (w_base ORDER BY salary DESC) AS dept_rank
FROM employees
WINDOW w_base AS (PARTITION BY department_id);
```
  In this example, `(w_base ORDER BY salary DESC)` inherits `PARTITION BY department_id` from `w_base` and appends an ordering specification.

---

### Question 15: Can we use window functions directly inside the WHERE clause?

- **Direct Answer**: No, window functions cannot be used directly inside a `WHERE` clause. Attempting to do so causes MySQL error `ERROR 3593 (HY000): You cannot use the window function in this context`.
- **Detailed Explanation**: This restriction exists because of SQL's logical execution lifecycle. The `WHERE` clause filters rows *before* any grouping or window calculation occurs. When MySQL processes `WHERE`, the window partitions and frames do not yet exist.
- **Incorrect vs. Correct**:
```sql
-- INCORRECT (Fails with ERROR 3593)
SELECT employee_id, salary
FROM employees
WHERE ROW_NUMBER() OVER (ORDER BY salary DESC) <= 5;

-- CORRECT (Using CTE)
WITH RankedEmployees AS (
    SELECT employee_id, salary, ROW_NUMBER() OVER (ORDER BY salary DESC) AS rn
    FROM employees
)
SELECT employee_id, salary
FROM RankedEmployees
WHERE rn <= 5;
```

---

### Question 16: Why can't we directly use window functions in the WHERE clause?

- **Direct Answer**: Because the `WHERE` clause is evaluated at Step 2 of query processing to determine which rows qualify for processing, while window functions are evaluated at Step 6 within the `SELECT` phase after all rows have already been filtered, grouped, and aggregated.
- **Detailed Explanation**: If window functions were allowed in `WHERE`, a logical paradox would occur: filtering rows based on a window function (e.g. `WHERE ROW_NUMBER() <= 5`) would change the partition composition, which in turn would recalculate the window function, altering the rows that qualify. To prevent recursive dependency cycles, ANSI SQL strictly isolates window calculation to the projection (`SELECT`) and presentation (`ORDER BY`) stages.

---

### Question 17: How can we filter records based on the result of a window function?

- **Direct Answer**: Wrap the query containing the window function inside a Common Table Expression (CTE) or a derived table (subquery), and filter the calculated window column in the outer query's `WHERE` clause.
- **Detailed Explanation**: Because MySQL 8.4 does not support the ANSI `QUALIFY` clause (available in Snowflake or BigQuery), CTEs are the idiomatic, performant pattern. The CTE executes the window calculation and assigns it an alias, which the outer query's `WHERE` clause can then filter like a standard table column.
- **SQL / course_db Verification**:
```sql
WITH RankedSalaries AS (
    SELECT 
        employee_id, 
        first_name, 
        department_id, 
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rank_in_dept
    FROM employees
)
SELECT * 
FROM RankedSalaries
WHERE rank_in_dept <= 2;
```

---

### Question 18: Can window functions be used with aggregate functions such as SUM(), AVG(), MIN(), and MAX()?

- **Direct Answer**: Yes. When standard aggregate functions like `SUM()`, `AVG()`, `MIN()`, and `MAX()` are followed by an `OVER()` clause, they operate as window aggregate functions, computing cumulative or partition-wide values across rows without collapsing rows.
- **Detailed Explanation**:
  - Without `OVER()`: `SUM(salary)` requires a `GROUP BY` (or evaluates the whole table to 1 row).
  - With `OVER()`: `SUM(salary) OVER (PARTITION BY department_id)` calculates the department total and appends that sum to each employee row.
  - Windowing Over Aggregated Data: You can evaluate window functions over `GROUP BY` aggregates, such as computing running totals of monthly sums: `SUM(SUM(amount)) OVER (ORDER BY order_month)`.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    department_id,
    salary,
    MIN(salary) OVER (PARTITION BY department_id) AS dept_min_salary,
    MAX(salary) OVER (PARTITION BY department_id) AS dept_max_salary,
    AVG(salary) OVER (PARTITION BY department_id) AS dept_avg_salary,
    SUM(salary) OVER (PARTITION BY department_id) AS dept_total_payroll
FROM employees;
```

---

### Question 19: Which MySQL version introduced window functions?

- **Direct Answer**: Window functions were officially introduced in **MySQL 8.0** (specifically GA release 8.0.2 in April 2018), and are fully supported and optimized in MySQL 8.4 LTS.
- **Detailed Explanation**: Prior to MySQL 8.0, developers had to rely on complex, inefficient workarounds to achieve analytical calculations:
  - User-defined session variables (`@row_num := @row_num + 1`) to simulate `ROW_NUMBER()`.
  - Correlated subqueries and self-joins with `COUNT(*)` to simulate `RANK()`.
  - Temporary tables and stored procedures to calculate running totals.
  MySQL 8.0 implemented native C++ window iterators adhering to the ANSI SQL:2003 / SQL:2011 standards, dramatically increasing query performance and execution plan efficiency.

---

### Question 20: What is the logical execution order of SQL queries involving window functions?

- **Direct Answer**: 
  1. `FROM` & `JOIN` -> 2. `WHERE` -> 3. `GROUP BY` -> 4. `HAVING` -> 5. `WINDOW` definitions -> 6. `SELECT` (Window functions evaluated) -> 7. `DISTINCT` -> 8. `ORDER BY` -> 9. `LIMIT` / `OFFSET`.
- **Detailed Explanation**:
  Understanding this lifecycle explains why window functions cannot appear in `WHERE` or `HAVING`, and why window outputs can be sorted by the query's outer `ORDER BY`:
```rust
Step 1: FROM / JOIN      --> Generate Cartesian product and apply ON conditions
Step 2: WHERE            --> Filter raw rowsets (window functions NOT available)
Step 3: GROUP BY         --> Collapse rows into grouped buckets
Step 4: HAVING           --> Filter collapsed grouped buckets
Step 5: WINDOW           --> Define named window specifications
Step 6: SELECT           --> Evaluate projection expressions AND Window Functions
Step 7: DISTINCT         --> Eliminate duplicate tuples across output rows
Step 8: ORDER BY         --> Sort final output rows
Step 9: LIMIT / OFFSET   --> Slice row range for client pagination
```
- **Key Architectural Consequence**: Window functions evaluate *after* `HAVING` (Step 4), which means they can operate on aggregated group rows, but evaluate *before* `ORDER BY` (Step 8), allowing outer queries to re-sort the calculated window rows.

---

"""

new_content = part1 + section_24_1_answers + part3

with open(file_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"Updated {file_path} successfully. Total characters: {len(new_content)}")
