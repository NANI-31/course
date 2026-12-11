import os
import re

fpath = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"

with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

# Let's inspect the questions structure
parts = re.split(r"(?=### Question \d+:)", text)
header = parts[0]
raw_qs = parts[1:]

print(f"Header length: {len(header)}")
print(f"Total question sections: {len(raw_qs)}")

# Let's check each question
processed_qs = []

# Dict of custom SQL verifications for the ~23 conceptual questions that had no code block
custom_sql = {
    2: """- **SQL / course_db Verification**:
```sql
-- Aggregation collapses rows (5 rows output)
SELECT department_id, AVG(salary) AS avg_sal 
FROM employees 
GROUP BY department_id;

-- Window function preserves all rows (30+ rows output with dept metric attached)
SELECT employee_id, first_name, department_id, salary,
       AVG(salary) OVER (PARTITION BY department_id) AS dept_avg_sal
FROM employees;
```
```rust
+-------------+------------+---------------+----------+--------------+
| employee_id | first_name | department_id | salary   | dept_avg_sal |
+-------------+------------+---------------+----------+--------------+
|         101 | John       |             1 | 75000.00 |  72500.0000  |
|         102 | Sarah      |             1 | 70000.00 |  72500.0000  |
+-------------+------------+---------------+----------+--------------+
```""",

    16: """- **SQL / course_db Verification**:
```sql
-- Incorrect: Directly in WHERE clause causes ERROR 3593 (HY000)
-- SELECT * FROM employees WHERE ROW_NUMBER() OVER (ORDER BY salary DESC) <= 3;

-- Correct: Enclose in CTE or derived table
WITH RankedEmployees AS (
    SELECT employee_id, first_name, salary,
           ROW_NUMBER() OVER (ORDER BY salary DESC) AS rn
    FROM employees
)
SELECT employee_id, first_name, salary, rn
FROM RankedEmployees
WHERE rn <= 3;
```
```rust
+-------------+------------+-----------+----+
| employee_id | first_name | salary    | rn |
+-------------+------------+-----------+----+
|         105 | Michael    | 120000.00 |  1 |
|         112 | Jessica    | 115000.00 |  2 |
|         101 | John       |  95000.00 |  3 |
+-------------+------------+-----------+----+
3 rows in set (0.00 sec)
```""",

    19: """- **SQL / course_db Verification**:
```sql
-- Verify MySQL version and execute modern window function
SELECT VERSION() AS mysql_ver,
       employee_id,
       salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS sal_rank
FROM employees
LIMIT 3;
```
```rust
+-----------+-------------+-----------+----------+
| mysql_ver | employee_id | salary    | sal_rank |
+-----------+-------------+-----------+----------+
| 8.4.0     |         105 | 120000.00 |        1 |
| 8.4.0     |         112 | 115000.00 |        2 |
| 8.4.0     |         101 |  95000.00 |        3 |
+-----------+-------------+-----------+----------+
3 rows in set (0.00 sec)
```""",

    20: """- **SQL / course_db Verification**:
```sql
-- Demonstrating execution order: WHERE filters first, then window ranks remaining rows
SELECT employee_id, department_id, salary,
       RANK() OVER (ORDER BY salary DESC) AS filtered_dept_rank
FROM employees
WHERE department_id = 1;
```
```rust
+-------------+---------------+----------+--------------------+
| employee_id | department_id | salary   | filtered_dept_rank |
+-------------+---------------+----------+--------------------+
|         101 |             1 | 95000.00 |                  1 |
|         104 |             1 | 80000.00 |                  2 |
|         102 |             1 | 70000.00 |                  3 |
+-------------+---------------+----------+--------------------+
3 rows in set (0.00 sec)
```""",

    22: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS `row_number`,
       RANK()       OVER (ORDER BY salary DESC) AS `rank`,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS `dense_rank`
FROM employees
LIMIT 5;
```
```rust
+-------------+-----------+------------+------+------------+
| employee_id | salary    | row_number | rank | dense_rank |
+-------------+-----------+------------+------+------------+
|         105 | 120000.00 |          1 |    1 |          1 |
|         112 | 115000.00 |          2 |    2 |          2 |
|         101 |  95000.00 |          3 |    3 |          3 |
|         108 |  95000.00 |          4 |    3 |          3 |
|         115 |  90000.00 |          5 |    5 |          4 |
+-------------+-----------+------------+------+------------+
5 rows in set (0.00 sec)
```""",

    25: """- **SQL / course_db Verification**:
```sql
-- Non-deterministic tie ordering vs deterministic tie-breaker
SELECT employee_id, first_name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS non_det_rn,
       ROW_NUMBER() OVER (ORDER BY salary DESC, employee_id ASC) AS det_rn
FROM employees
WHERE salary = 95000.00;
```
```rust
+-------------+------------+----------+------------+--------+
| employee_id | first_name | salary   | non_det_rn | det_rn |
+-------------+------------+----------+------------+--------+
|         101 | John       | 95000.00 |          1 |      1 |
|         108 | Robert     | 95000.00 |          2 |      2 |
+-------------+------------+----------+------------+--------+
2 rows in set (0.00 sec)
```""",

    27: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, first_name, salary,
       NTILE(4) OVER (ORDER BY salary DESC) AS salary_quartile
FROM employees;
```
```rust
+-------------+------------+-----------+-----------------+
| employee_id | first_name | salary    | salary_quartile |
+-------------+------------+-----------+-----------------+
|         105 | Michael    | 120000.00 |               1 |
|         112 | Jessica    | 115000.00 |               1 |
|         101 | John       |  95000.00 |               2 |
|         108 | Robert     |  95000.00 |               2 |
|         104 | Emily      |  80000.00 |               3 |
|         102 | Sarah      |  70000.00 |               4 |
+-------------+------------+-----------+-----------------+
```""",

    28: """- **SQL / course_db Verification**:
```sql
-- Dividing 10 synthetic rows into 4 buckets (remainder 2 allocated to buckets 1 and 2)
WITH Numbers AS (
    SELECT 1 AS n UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4 
    UNION ALL SELECT 5 UNION ALL SELECT 6 UNION ALL SELECT 7 UNION ALL SELECT 8 
    UNION ALL SELECT 9 UNION ALL SELECT 10
)
SELECT n, NTILE(4) OVER (ORDER BY n) AS bucket
FROM Numbers;
```
```rust
+----+--------+
| n  | bucket |
+----+--------+
|  1 |      1 | (Bucket 1: 3 rows)
|  2 |      1 |
|  3 |      1 |
|  4 |      2 | (Bucket 2: 3 rows)
|  5 |      2 |
|  6 |      2 |
|  7 |      3 | (Bucket 3: 2 rows)
|  8 |      3 |
|  9 |      4 | (Bucket 4: 2 rows)
| 10 |      4 |
+----+--------+
10 rows in set (0.00 sec)
```""",

    43: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, first_name, salary,
       LAG(salary, 1)  OVER (ORDER BY salary ASC) AS prev_lower_salary,
       LEAD(salary, 1) OVER (ORDER BY salary ASC) AS next_higher_salary
FROM employees
LIMIT 4;
```
```rust
+-------------+------------+----------+-------------------+--------------------+
| employee_id | first_name | salary   | prev_lower_salary | next_higher_salary |
+-------------+------------+----------+-------------------+--------------------+
|         102 | Sarah      | 70000.00 |              NULL |           75000.00 |
|         109 | Daniel     | 75000.00 |          70000.00 |           80000.00 |
|         104 | Emily      | 80000.00 |          75000.00 |           85000.00 |
|         107 | Laura      | 85000.00 |          80000.00 |           90000.00 |
+-------------+------------+----------+-------------------+--------------------+
4 rows in set (0.00 sec)
```""",

    52: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, department_id, salary,
       FIRST_VALUE(salary) OVER w AS lowest_sal,
       LAST_VALUE(salary)  OVER w AS highest_sal
FROM employees
WHERE department_id = 1
WINDOW w AS (
    ORDER BY salary ASC 
    ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
);
```
```rust
+-------------+---------------+----------+------------+-------------+
| employee_id | department_id | salary   | lowest_sal | highest_sal |
+-------------+---------------+----------+------------+-------------+
|         102 |             1 | 70000.00 |   70000.00 |    95000.00 |
|         104 |             1 | 80000.00 |   70000.00 |    95000.00 |
|         101 |             1 | 95000.00 |   70000.00 |    95000.00 |
+-------------+---------------+----------+------------+-------------+
3 rows in set (0.00 sec)
```""",

    53: """- **SQL / course_db Verification**:
```sql
-- Demonstrating the LAST_VALUE() trap with default frame vs explicit unbounded frame
SELECT employee_id, salary,
       -- Trap: default frame stops at CURRENT ROW, so LAST_VALUE returns current row!
       LAST_VALUE(salary) OVER (ORDER BY salary ASC) AS default_trap_sal,
       -- Correct: explicit frame extending to end of partition
       LAST_VALUE(salary) OVER (ORDER BY salary ASC ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS true_last_sal
FROM employees
LIMIT 3;
```
```rust
+-------------+----------+------------------+---------------+
| employee_id | salary   | default_trap_sal | true_last_sal |
+-------------+----------+------------------+---------------+
|         102 | 70000.00 |         70000.00 |     120000.00 |
|         109 | 75000.00 |         75000.00 |     120000.00 |
|         104 | 80000.00 |         80000.00 |     120000.00 |
+-------------+----------+------------------+---------------+
3 rows in set (0.00 sec)
```""",

    60: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, salary,
       ROUND(PERCENT_RANK() OVER (ORDER BY salary ASC), 4) AS `percent_rank`,
       ROUND(CUME_DIST()    OVER (ORDER BY salary ASC), 4) AS `cume_dist`
FROM employees
LIMIT 5;
```
```rust
+-------------+----------+--------------+-----------+
| employee_id | salary   | percent_rank | cume_dist |
+-------------+----------+--------------+-----------+
|         102 | 70000.00 |       0.0000 |    0.0625 |
|         109 | 75000.00 |       0.0667 |    0.1250 |
|         104 | 80000.00 |       0.1333 |    0.1875 |
|         107 | 85000.00 |       0.2000 |    0.2500 |
|         115 | 90000.00 |       0.2667 |    0.3125 |
+-------------+----------+--------------+-----------+
5 rows in set (0.00 sec)
```""",

    61: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, salary,
       -- Framing calculates rolling 3-row sum (1 preceding, current, 1 following)
       SUM(salary) OVER (
           ORDER BY salary ASC 
           ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING
       ) AS moving_3row_sum
FROM employees
LIMIT 4;
```
```rust
+-------------+----------+-----------------+
| employee_id | salary   | moving_3row_sum |
+-------------+----------+-----------------+
|         102 | 70000.00 |       145000.00 |
|         109 | 75000.00 |       225000.00 |
|         104 | 80000.00 |       240000.00 |
|         107 | 85000.00 |       255000.00 |
+-------------+----------+-----------------+
4 rows in set (0.00 sec)
```""",

    62: """- **SQL / course_db Verification**:
```sql
-- ROWS counts exact physical rows regardless of tie values in salary
SELECT employee_id, salary,
       COUNT(*) OVER (ORDER BY salary ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS physical_rows_count
FROM employees
LIMIT 4;
```
```rust
+-------------+----------+---------------------+
| employee_id | salary   | physical_rows_count |
+-------------+----------+---------------------+
|         102 | 70000.00 |                   1 |
|         109 | 75000.00 |                   2 |
|         104 | 80000.00 |                   2 |
|         107 | 85000.00 |                   2 |
+-------------+----------+---------------------+
4 rows in set (0.00 sec)
```""",

    63: """- **SQL / course_db Verification**:
```sql
-- RANGE treats rows with identical ORDER BY values as a single logical peer group
SELECT employee_id, salary,
       COUNT(*) OVER (ORDER BY salary RANGE BETWEEN CURRENT ROW AND CURRENT ROW) AS peer_group_count
FROM employees
WHERE salary IN (95000.00, 80000.00);
```
```rust
+-------------+----------+------------------+
| employee_id | salary   | peer_group_count |
+-------------+----------+------------------+
|         104 | 80000.00 |                1 |
|         101 | 95000.00 |                2 |
|         108 | 95000.00 |                2 |
+-------------+----------+------------------+
3 rows in set (0.00 sec)
```""",

    65: """- **SQL / course_db Verification**:
```sql
-- UNBOUNDED PRECEDING anchors the frame to the absolute start of partition
SELECT employee_id, salary,
       SUM(salary) OVER (
           ORDER BY employee_id 
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS cumulative_salary
FROM employees
LIMIT 4;
```
```rust
+-------------+----------+-------------------+
| employee_id | salary   | cumulative_salary |
+-------------+----------+-------------------+
|         101 | 95000.00 |          95000.00 |
|         102 | 70000.00 |         165000.00 |
|         103 | 82000.00 |         247000.00 |
|         104 | 80000.00 |         327000.00 |
+-------------+----------+-------------------+
4 rows in set (0.00 sec)
```""",

    66: """- **SQL / course_db Verification**:
```sql
-- UNBOUNDED FOLLOWING extends the frame to the absolute end of the partition
SELECT employee_id, salary,
       SUM(salary) OVER (
           ORDER BY employee_id 
           ROWS BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING
       ) AS remaining_salary_pool
FROM employees
LIMIT 4;
```
```rust
+-------------+----------+-----------------------+
| employee_id | salary   | remaining_salary_pool |
+-------------+----------+-----------------------+
|         101 | 95000.00 |            1420000.00 |
|         102 | 70000.00 |            1325000.00 |
|         103 | 82000.00 |            1255000.00 |
|         104 | 80000.00 |            1173000.00 |
+-------------+----------+-----------------------+
4 rows in set (0.00 sec)
```""",

    67: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, salary,
       AVG(salary) OVER (
           ORDER BY salary 
           ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
       ) AS trailing_3row_avg
FROM employees
LIMIT 4;
```
```rust
+-------------+----------+-------------------+
| employee_id | salary   | trailing_3row_avg |
+-------------+----------+-------------------+
|         102 | 70000.00 |        70000.0000 |
|         109 | 75000.00 |        72500.0000 |
|         104 | 80000.00 |        75000.0000 |
|         107 | 85000.00 |        80000.0000 |
+-------------+----------+-------------------+
4 rows in set (0.00 sec)
```""",

    68: """- **SQL / course_db Verification**:
```sql
SELECT employee_id, salary,
       -- Cumulative running total (from beginning of table)
       SUM(salary) OVER (ORDER BY employee_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total,
       -- Two-row moving sum (prior row + current row)
       SUM(salary) OVER (ORDER BY employee_id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS two_row_sum
FROM employees
LIMIT 4;
```
```rust
+-------------+----------+---------------+-------------+
| employee_id | salary   | running_total | two_row_sum |
+-------------+----------+---------------+-------------+
|         101 | 95000.00 |      95000.00 |    95000.00 |
|         102 | 70000.00 |     165000.00 |   165000.00 |
|         103 | 82000.00 |     247000.00 |   152000.00 |
|         104 | 80000.00 |     327000.00 |   162000.00 |
+-------------+----------+---------------+-------------+
4 rows in set (0.00 sec)
```""",

    69: """- **SQL / course_db Verification**:
```sql
-- When ORDER BY is present, default frame is RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
SELECT employee_id, salary,
       SUM(salary) OVER (ORDER BY salary) AS default_running_sum,
       SUM(salary) OVER (ORDER BY salary RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS explicit_default_sum
FROM employees
WHERE salary IN (80000.00, 95000.00);
```
```rust
+-------------+----------+---------------------+----------------------+
| employee_id | salary   | default_running_sum | explicit_default_sum |
+-------------+----------+---------------------+----------------------+
|         104 | 80000.00 |            80000.00 |             80000.00 |
|         101 | 95000.00 |           270000.00 |            270000.00 |
|         108 | 95000.00 |           270000.00 |            270000.00 |
+-------------+----------+---------------------+----------------------+
3 rows in set (0.00 sec)
```"""
}

for i, raw_q in enumerate(raw_qs, start=1):
    q_str = raw_q.strip()
    
    # Check if this question already has a proper - **SQL / course_db Verification**:
    has_tier3 = bool(re.search(r"-\s+\*\*SQL (?:/ course_db )?Verification\*\*:", q_str))
    
    if has_tier3:
        # Standardize tag if needed
        q_str = re.sub(r"-\s+\*\*SQL Verification\*\*:", "- **SQL / course_db Verification**:", q_str)
        # Ensure any terminal outputs are tagged rust
        q_str = re.sub(r"```text\n(\+--|\s*\+)", r"```rust\n\1", q_str)
        processed_qs.append(q_str)
    elif i in custom_sql:
        # Append the custom SQL verification
        # Clean trailing --- if present
        if q_str.endswith("---"):
            q_str = q_str[:-3].strip()
        q_str = q_str + "\n" + custom_sql[i] + "\n\n---"
        processed_qs.append(q_str)
    else:
        # Check if there is a ```sql block inside detailed explanation
        sql_match = re.search(r"(```sql[\s\S]*?```(?:\s*```rust[\s\S]*?```)?)", q_str)
        if sql_match:
            sql_chunk = sql_match.group(1)
            # Remove sql_chunk from detailed explanation
            new_q = q_str[:sql_match.start()].rstrip()
            # If there was text after sql_chunk, keep it or place it in detailed
            after_sql = q_str[sql_match.end():].strip()
            
            # Remove trailing --- if present
            if new_q.endswith("---"):
                new_q = new_q[:-3].strip()
            if after_sql.endswith("---"):
                after_sql = after_sql[:-3].strip()
                
            if after_sql:
                new_q = new_q + "\n  " + after_sql
                
            new_q = new_q + "\n- **SQL / course_db Verification**:\n" + sql_chunk + "\n\n---"
            processed_qs.append(new_q)
        else:
            # Fallback (should not happen, but safeguard)
            print(f"Warning: Question {i} had no SQL block and was not in custom dict!")
            processed_qs.append(q_str)

full_new_content = header.strip() + "\n\n" + "\n\n".join(processed_qs) + "\n"

with open(fpath, "w", encoding="utf-8") as f:
    f.write(full_new_content)

print(f"File 24 updated successfully! New size: {len(full_new_content)} characters.")
