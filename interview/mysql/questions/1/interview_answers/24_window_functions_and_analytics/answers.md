# **Topic 24: MySQL Window Functions and Analytics — Interview Answers & Explanations**

---

### **Q1: What is a Window Function in MySQL 8.4, and how does it fundamentally differ from standard `GROUP BY` aggregation?**
**Direct Answer:**  
A Window Function performs an aggregation, ranking, or analytical calculation across a set of related rows (a "window") **without collapsing rows into a single summary record**. In standard `GROUP BY`, input rows are collapsed and individual row identities are lost. With a window function, **each row retains its original identity, columns, and cardinality** while displaying the calculated aggregate alongside individual row data.

**Detailed Technical Explanation:**  
In `GROUP BY department_id`, a table with 100 rows across 5 departments produces exactly 5 output rows. In `SUM(salary) OVER (PARTITION BY department_id)`, the output still produces all 100 original rows, with each row displaying its own `employee_id`, `name`, `salary`, and the calculated departmental total.

---

### **Q2: What is the execution order of Window Functions within the logical SQL query processing pipeline (relative to `WHERE`, `GROUP BY`, `HAVING`, and `ORDER BY`)?**
**Direct Answer:**  
Window functions execute **late in the query processing pipeline**:
`FROM -> JOIN -> WHERE -> GROUP BY -> HAVING -> [WINDOW FUNCTIONS] -> SELECT DISTINCT -> ORDER BY -> LIMIT`
Window functions are evaluated **after** `WHERE`, `GROUP BY`, and `HAVING` filters have already been applied to the dataset, but **before** final query-level `ORDER BY` and `LIMIT`.

**Detailed Technical Explanation:**  
Because window functions execute after `WHERE`, they can access aggregated grouped values, but cannot be filtered directly within `WHERE` or `HAVING` clauses of the same query block.

---

### **Q3: Can a window function appear inside a `WHERE` clause or `HAVING` clause? Explain the language restriction and the standard workaround.**
**Direct Answer:**  
**No.** Attempting to place a window function inside a `WHERE` or `HAVING` clause triggers **`ERROR 3593 (HY000): You cannot use the window function in this context`**. This restriction exists because `WHERE` filters rows *before* window partitions are constructed. The standard architectural workaround is to **wrap the window query in a Common Table Expression (CTE) or Derived Table (Subquery)** and filter the computed window column in the outer query's `WHERE` clause.

**Detailed Technical Explanation:**  
```sql
-- Workaround using CTE:
WITH RankedStaff AS (
    SELECT employee_id, first_name, salary,
           DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
    FROM course_db.employees
)
SELECT * FROM RankedStaff WHERE rnk <= 2;
```

---

### **Q4: What is the fundamental syntax anatomy of the `OVER()` clause?**
**Direct Answer:**  
The `OVER()` clause defines the window partition, sorting sequence, and frame boundary:
```sql
function_name([arguments]) OVER (
    [window_name]
    [PARTITION BY partition_col1, ...]
    [ORDER BY sort_col1 [ASC|DESC], ...]
    [ROWS|RANGE frame_start AND frame_end]
)
```

**Detailed Technical Explanation:**  
- **`PARTITION BY`**: Divides rows into independent subset groups.
- **`ORDER BY`**: Dictates the sorting of rows within each partition.
- **Frame Clause (`ROWS`/`RANGE`)**: Defines the sliding slice of rows relative to the current row evaluated by the function.

---

### **Q5: What does an empty `OVER()` clause evaluate across a result set?**
**Direct Answer:**  
An empty `OVER()` clause (`COUNT(*) OVER()`) treats the **entire result set as a single, global partition** with an unbounded window frame. Every row in the output receives the exact same aggregate value calculated across the entire query result set.

**Detailed Technical Explanation:**  
```sql
SELECT employee_id, salary, 
       ROUND(salary / SUM(salary) OVER() * 100, 2) AS pct_of_company_payroll
FROM course_db.employees;
```
Here, `SUM(salary) OVER()` evaluates the total company-wide payroll across all rows and displays it on every individual employee row without requiring a separate subquery.

---

### **Q6: What is the role of `PARTITION BY` inside the `OVER()` clause, and how does it differ from a `GROUP BY` clause?**
**Direct Answer:**  
`PARTITION BY` logically segregates rows into independent calculation boundaries. The window function resets its calculation (such as counters, ranks, and running sums) at the start of each new partition. It differs from `GROUP BY` because `PARTITION BY` does not collapse records; multiple rows belonging to the same partition continue to be emitted individually.

**Detailed Technical Explanation:**  
If a query partitions by `department_id`, the rank or running total begins at row 1 for department 1, advances through department 1 rows, and resets back to 1 when the first row of department 2 is reached.

---

### **Q7: How does `ORDER BY` inside an `OVER()` clause change the default evaluation behavior of aggregate functions like `SUM()` and `AVG()`?**
**Direct Answer:**  
- **Without `ORDER BY`**: The default window frame is `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`. The aggregate evaluates across the **entire partition**, outputting the partition total on every row.
- **With `ORDER BY`**: The default window frame automatically changes to **`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`**. The aggregate evaluates as a **cumulative running total (running sum)** from the start of the partition up to the current row.

**Detailed Technical Explanation:**  
```sql
-- Partition Total on every row:
SUM(salary) OVER (PARTITION BY department_id)

-- Cumulative Running Total:
SUM(salary) OVER (PARTITION BY department_id ORDER BY hire_date ASC)
```

---

### **Q8: What is a Named Window (`WINDOW w AS (...)`), and how does it improve query readability and maintainability?**
**Direct Answer:**  
A Named Window allows defining an explicit window specification once in a query using the `WINDOW` clause (placed between `HAVING` and `ORDER BY`), and referencing it by name across multiple window functions in the `SELECT` list. It eliminates repetitive SQL code, improves query clarity, and guarantees that multiple functions share the exact same partition and sort definition.

**Detailed Technical Explanation:**  
```sql
SELECT 
    employee_id,
    first_name,
    salary,
    RANK() OVER w AS sal_rank,
    DENSE_RANK() OVER w AS sal_dense_rank,
    SUM(salary) OVER w AS running_payroll
FROM course_db.employees
WINDOW w AS (PARTITION BY department_id ORDER BY salary DESC);
```

---

### **Q9: Can multiple distinct window definitions (`OVER w1`, `OVER w2`) with different partition and sort criteria coexist within the same `SELECT` query?**
**Direct Answer:**  
**Yes.** A single `SELECT` query can evaluate multiple window functions defined across completely different partitions and sorting criteria (e.g. ranking employees by salary within department while simultaneously ranking employees by hire date company-wide).

**Detailed Technical Explanation:**  
However, when multiple window functions specify conflicting `PARTITION BY` or `ORDER BY` sequences, MySQL cannot share sorted iterators. The engine is forced to perform multiple intermediate sort operations (filesorts) or buffer rows in temporary tables, increasing query CPU and memory overhead.

---

### **Q10: Can an index be used to optimize window function partitioning and sorting?**
**Direct Answer:**  
**Yes.** If an index matches the `PARTITION BY` columns followed by the `ORDER BY` columns in the exact declared sequence (e.g. `INDEX (department_id, salary DESC)` for `OVER (PARTITION BY department_id ORDER BY salary DESC)`), InnoDB streams pre-sorted rows directly to the window function iterator without requiring an internal temporary table or `filesort`.

**Detailed Technical Explanation:**  
In `EXPLAIN`, an unindexed window function displays `Extra: Using filesort`. With a matching composite index, `Using filesort` is eliminated, allowing sub-millisecond execution over massive datasets.

---

### **Q11: Compare and contrast `ROW_NUMBER()`, `RANK()`, and `DENSE_RANK()`. How do they handle tie values in sorting?**
**Direct Answer:**  
- **`ROW_NUMBER()`**: Assigns a strictly unique, sequential integer (1, 2, 3, 4, ...) to every row regardless of ties. Ties receive arbitrary distinct numbers.
- **`RANK()`**: Assigns identical rank values to tied rows, but **leaves gaps** in subsequent rank numbers (e.g. 1, 2, 2, 4).
- **`DENSE_RANK()`**: Assigns identical rank values to tied rows, but **leaves NO gaps** in subsequent rank numbers (e.g. 1, 2, 2, 3).

**Detailed Technical Explanation:**  
| Row Salary | ROW_NUMBER() | RANK() | DENSE_RANK() |
| :--- | :--- | :--- | :--- |
| **95,000.00** | 1 | 1 | 1 |
| **90,000.00** | 2 | 2 | 2 |
| **90,000.00** | 3 | 2 | 2 |
| **85,000.00** | 4 | 4 (Gap: 3 skipped) | 3 (No gaps!) |

---

### **Q12: If three rows share the same sort value at rank 2, what will be the next assigned rank under `RANK()` versus `DENSE_RANK()`?**
**Direct Answer:**  
- Under **`RANK()`**: The next assigned rank will be **5** (ranks 1, 2, 2, 2, 5). The ranks 3 and 4 are skipped to account for the three tied positions.
- Under **`DENSE_RANK()`**: The next assigned rank will be **3** (ranks 1, 2, 2, 2, 3). The sequence advances to the next contiguous integer without skipping.

**Detailed Technical Explanation:**  
`RANK()` answers "How many rows had a strictly higher score + 1?". `DENSE_RANK()` answers "Which distinct tier does this score belong to?".

---

### **Q13: How does `NTILE(N)` divide a result set into discrete buckets, and how are remainder rows distributed across buckets?**
**Direct Answer:**  
`NTILE(N)` divides rows in a partition as evenly as possible into `N` numbered buckets (from 1 to `N`). If the total row count is not evenly divisible by `N`, the remainder rows are distributed **one by one to the lowest-numbered buckets first**.

**Detailed Technical Explanation:**  
If a partition has 10 rows and is divided into `NTILE(4)`:
- 10 / 4 = 2 rows per bucket with remainder 2.
- Bucket 1 receives: 2 + 1 = 3 rows.
- Bucket 2 receives: 2 + 1 = 3 rows.
- Bucket 3 receives: 2 rows.
- Bucket 4 receives: 2 rows.
Bucket distribution: `[1, 1, 1, 2, 2, 2, 3, 3, 4, 4]`.

---

### **Q14: What are `PERCENT_RANK()` and `CUME_DIST()`, and what mathematical formulas govern their evaluation?**
**Direct Answer:**  
- **`PERCENT_RANK()`**: Evaluates the relative rank of a row within a partition on a scale from 0.0 to 1.0:
  `PERCENT_RANK = (Rank - 1) / (Total_Rows - 1)`
  (The first row is always 0.0).
- **`CUME_DIST()` (Cumulative Distribution)**: Evaluates the proportion of rows with values less than or equal to the current row's value:
  `CUME_DIST = Count_of_Rows_LEQ_Current / Total_Rows`
  (The highest row is always 1.0).

**Detailed Technical Explanation:**  
`CUME_DIST()` is widely used for percentile metrics (e.g. identifying candidates who scored in the 90th percentile).

---

### **Q15: How do you solve the "Top-N per Category" problem (e.g. finding the top 2 highest-paid employees in each department) using window ranking functions?**
**Direct Answer:**  
Compute a ranking function (`DENSE_RANK()` or `ROW_NUMBER()`) partitioned by the category (`department_id`) and ordered by the metric descending (`salary DESC`) inside a CTE, and filter `WHERE rnk <= N` in the outer query:

**Detailed Technical Explanation:**  
```sql
WITH RankedEmployees AS (
    SELECT 
        employee_id, 
        first_name, 
        department_id, 
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS sal_rank
    FROM course_db.employees
)
SELECT employee_id, first_name, department_id, salary, sal_rank
FROM RankedEmployees
WHERE sal_rank <= 2
ORDER BY department_id, sal_rank;
```

---

### **Q16: What are `LAG()` and `LEAD()`, and how do their offset and default value parameters function?**
**Direct Answer:**  
- **`LAG(col, offset, default)`**: Accesses a column value from a row that is `offset` positions **prior** to the current row in the sorted partition.
- **`LEAD(col, offset, default)`**: Accesses a column value from a row that is `offset` positions **after** the current row.
`offset` defaults to 1. `default` defaults to `NULL` (returned if the offset points beyond partition boundaries).

**Detailed Technical Explanation:**  
```sql
SELECT employee_id, salary,
       LAG(salary, 1, 0.00) OVER (ORDER BY hire_date) AS prev_salary,
       salary - LAG(salary, 1, salary) OVER (ORDER BY hire_date) AS diff_from_prev
FROM course_db.employees;
```

---

### **Q17: How do you calculate Year-over-Year (YoY) revenue growth or MoM metrics using `LAG()`?**
**Direct Answer:**  
Order monthly revenue by date, retrieve the previous period's revenue using `LAG(revenue, 1)` (or `LAG(revenue, 12)` for annual comparisons), and compute percentage growth:
`YoY Growth = ((Current_Revenue - Prev_Revenue) / Prev_Revenue) * 100`

**Detailed Technical Explanation:**  
```sql
WITH MonthlyRevenue AS (
    SELECT DATE_FORMAT(sale_date, '%Y-%m-01') AS month_start, SUM(amount) AS revenue
    FROM course_db.sales GROUP BY month_start
)
SELECT 
    month_start,
    revenue,
    LAG(revenue, 1) OVER (ORDER BY month_start) AS prev_month_rev,
    ROUND(((revenue - LAG(revenue, 1) OVER (ORDER BY month_start)) / 
           NULLIF(LAG(revenue, 1) OVER (ORDER BY month_start), 0)) * 100, 2) AS mom_growth_pct
FROM MonthlyRevenue;
```

---

### **Q18: Explain the difference between `FIRST_VALUE()`, `LAST_VALUE()`, and `NTH_VALUE()`.**
**Direct Answer:**  
- **`FIRST_VALUE(col)`**: Returns the value of `col` from the first row of the window frame.
- **`LAST_VALUE(col)`**: Returns the value of `col` from the last row of the window frame.
- **`NTH_VALUE(col, N)`**: Returns the value of `col` from the N-th row of the window frame (1-based index).

**Detailed Technical Explanation:**  
All three functions evaluate relative to the **sliding window frame**. If the frame is not defined as `BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`, `LAST_VALUE()` evaluates against `CURRENT ROW` by default, often surprising developers.

---

### **Q19: Why does `LAST_VALUE(col) OVER (ORDER BY col)` often return the current row's value rather than the last value of the entire partition?**
**Direct Answer:**  
Because when `ORDER BY` is present inside `OVER()` without an explicit frame clause, MySQL applies the default frame: **`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`**. The window frame's boundary ends at `CURRENT ROW`. Therefore, the "last value" in the current sliding frame is simply the current row itself!

**Detailed Technical Explanation:**  
To return the true final value of the entire partition, developers must override the frame explicitly:
```sql
LAST_VALUE(col) OVER (
    PARTITION BY dept_id 
    ORDER BY salary ASC
    ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
)
```

---

### **Q20: How do you find the salary difference between each employee and the highest-paid employee in their department using window functions?**
**Direct Answer:**  
Use `MAX(salary) OVER (PARTITION BY department_id)` or `FIRST_VALUE(salary) OVER (PARTITION BY department_id ORDER BY salary DESC)` to retrieve the top departmental salary and subtract the current employee's salary:

**Detailed Technical Explanation:**  
```sql
SELECT 
    employee_id, 
    first_name, 
    department_id, 
    salary,
    MAX(salary) OVER (PARTITION BY department_id) AS max_dept_salary,
    MAX(salary) OVER (PARTITION BY department_id) - salary AS gap_from_top
FROM course_db.employees;
```

---

### **Q21: What is a Window Frame, and what is the default window frame when `ORDER BY` is present inside `OVER()` without an explicit frame clause?**
**Direct Answer:**  
A Window Frame is a sliding subset of rows within a partition that determines which rows are included in the function evaluation for the current row. When `ORDER BY` is specified, the default frame is:
**`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`**
(Includes all rows from the start of the partition up to rows that share the same sort value as the current row).

**Detailed Technical Explanation:**  
Without `ORDER BY`, the default frame is `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` (the entire partition).

---

### **Q22: What is the precise operational difference between `ROWS` and `RANGE` frame specifications?**
**Direct Answer:**  
- **`ROWS`**: Operates on **physical row counts** regardless of row values. `ROWS 1 PRECEDING` includes exactly 1 physical row before the current row.
- **`RANGE`**: Operates on **logical value ranges** based on the `ORDER BY` column values. If multiple rows share identical sort values (ties), `RANGE CURRENT ROW` includes **all tied rows**, not just the single current physical row.

**Detailed Technical Explanation:**  
`ROWS` is generally faster to evaluate because the engine simply counts physical rows in memory rather than comparing data values across tuples to find peer ties.

---

### **Q23: Explain the meaning of `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.**
**Direct Answer:**  
This frame specification includes all rows starting from the **very first row of the partition (`UNBOUNDED PRECEDING`) up to and including the current physical row (`CURRENT ROW`)**. It is the standard definition used for calculating cumulative running totals.

**Detailed Technical Explanation:**  
```sql
SUM(amount) OVER (
    PARTITION BY account_id 
    ORDER BY transaction_date ASC
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
)
```
Row 1 sums Row 1. Row 2 sums Rows 1 and 2. Row 3 sums Rows 1, 2, and 3.

---

### **Q24: How do you construct a 3-month Moving Average using `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`?**
**Direct Answer:**  
Specify a physical sliding window containing the current month and the two preceding months:
```sql
SELECT 
    month_date, 
    monthly_sales,
    ROUND(AVG(monthly_sales) OVER (
        ORDER BY month_date ASC 
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_3mo
FROM course_db.monthly_metrics;
```

**Detailed Technical Explanation:**  
For the first month, the average is calculated over 1 row. For the second month, over 2 rows. For all subsequent months, over exactly 3 contiguous rows.

---

### **Q25: Explain the significance of `ROWS BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING` in reverse running calculations.**
**Direct Answer:**  
This frame calculates from the **current row down to the very last row of the partition**. It is used to compute remaining balances, countdowns, or reverse cumulative totals (e.g. calculating remaining inventory or outstanding debt amortization).

**Detailed Technical Explanation:**  
```sql
-- Reverse running total of remaining project hours:
SUM(hours) OVER (
    PARTITION BY project_id 
    ORDER BY task_seq ASC 
    ROWS BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING
) AS remaining_hours
```

---

### **Q26: How does the MySQL 8.4 engine physically execute window functions using the Volcano iterator model?**
**Direct Answer:**  
MySQL 8.4 implements window functions as specialized execution tree iterators (`WindowIterator`). If rows are not already sorted by partition and order keys, an intermediate `SortIterator` (filesort) sorts input rows. The `WindowIterator` buffers rows into a memory window frame buffer, evaluates window function values, appends the computed columns to each row tuple, and streams rows up to the parent query iterator.

**Detailed Technical Explanation:**  
The window iterator processes rows in a streaming fashion whenever possible. For bounded frames like `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`, it only maintains a tiny 3-row circular memory buffer, keeping memory usage constant `O(1)`.

---

### **Q27: When does window function execution require internal temporary tables and `filesort` operations?**
**Direct Answer:**  
When the incoming rows from preceding `JOIN` or `WHERE` operations are not already physically sorted in the order required by the window's `PARTITION BY` and `ORDER BY` clauses. MySQL must invoke `filesort` to order tuples. If multiple window functions require conflicting sort orders, MySQL materializes intermediate steps into internal `TempTable` temporary tables.

**Detailed Technical Explanation:**  
Check `EXPLAIN FORMAT=TREE`. If you observe `-> Window: ... -> Sort: ...`, MySQL is executing a filesort to prepare rows for the window function.

---

### **Q28: How does `windowing_use_high_mem` control window function memory allocation and spilling to disk?**
**Direct Answer:**  
The system variable **`windowing_use_high_mem`** (default `ON`) controls whether the windowing engine allocates memory buffers aggressively in RAM to process complex window frames. If set to `ON`, MySQL uses memory up to `temptable_max_ram`. If set to `OFF`, or if the dataset exceeds available memory, MySQL streams rows through on-disk temporary files, conserving RAM at the cost of disk I/O.

**Detailed Technical Explanation:**  
In high-concurrency reporting instances, setting `windowing_use_high_mem = ON` with large `temptable_max_ram` ensures complex analytical queries execute purely in RAM.

---

### **Q29: Can window functions be combined with Common Table Expressions (CTEs) to perform multi-stage analytical queries?**
**Direct Answer:**  
**Yes.** Combining window functions with CTEs is the gold-standard architecture for complex analytical SQL. Stage 1 computes partition ranks and running totals inside a CTE; Stage 2 applies filtering (`WHERE rnk <= 3`); and Stage 3 computes subsequent window aggregates (e.g. running totals of the top performers).

**Detailed Technical Explanation:**  
```sql
WITH RankedSales AS (
    SELECT rep_id, region, sales,
           RANK() OVER (PARTITION BY region ORDER BY sales DESC) AS regional_rank
    FROM sales
),
TopPerformers AS (
    SELECT * FROM RankedSales WHERE regional_rank <= 5
)
SELECT rep_id, region, sales,
       SUM(sales) OVER (PARTITION BY region) AS top_5_region_total
FROM TopPerformers;
```

---

### **Q30: What are the performance hazards of defining multiple window functions with conflicting `PARTITION BY` and `ORDER BY` clauses within a single query?**
**Direct Answer:**  
Each distinct combination of `PARTITION BY` and `ORDER BY` requires a **separate sorting pass (filesort)**. If a query defines 4 window functions with 4 different sort sequences, MySQL must sort the entire dataset 4 separate times and materialize 3 intermediate temporary tables, multiplying CPU utilization and query latency by 400% to 1000%.

**Detailed Technical Explanation:**  
Whenever possible, align window definitions to share the same partition and sort order keys using Named Windows (`WINDOW w AS (...)`), allowing the engine to evaluate all functions in a single scan over a single sorted stream.
