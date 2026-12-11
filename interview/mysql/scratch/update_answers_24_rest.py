import os

file_path = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Locate boundary of Section 24.3
start_marker = "## 24.3 Analytical Value Functions (Questions 41–60)"
recs_marker = "## Recommended interview preparation order"

part1 = content[:content.find(start_marker)]
recs_part = content[content.find(recs_marker):] if recs_marker in content else ""

sections_24_3_to_5 = """## 24.3 Analytical Value Functions (Questions 41–60)

### LAG(), LEAD(), FIRST_VALUE(), LAST_VALUE(), NTH_VALUE()

### Question 41: What is the purpose of the `LAG()` function?

- **Direct Answer**: `LAG()` accesses column data from a previous row at a specified physical offset within the same partition without requiring a self-join.
- **Detailed Explanation**: `LAG(expr [, offset [, default]])` evaluates `expr` against the row that precedes the current row by `offset` positions (defaulting to 1). If the offset points to a position outside the partition boundaries (such as for the very first row), it returns `default` (or `NULL` if omitted). It is primarily used for period-over-period trend analysis and sequential delta calculations.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    first_name,
    hire_date,
    salary,
    LAG(salary, 1, 0) OVER (ORDER BY hire_date ASC) AS prev_hired_employee_salary
FROM employees;
```

---

### Question 42: What is the purpose of the `LEAD()` function?

- **Direct Answer**: `LEAD()` accesses column data from a subsequent (forward-looking) row at a specified physical offset within the same partition without requiring a self-join.
- **Detailed Explanation**: `LEAD(expr [, offset [, default]])` operates symmetrically to `LAG()`, evaluating the row that follows the current row by `offset` positions. It is invaluable for event duration tracking (calculating time elapsed until the next event) and lead-time analysis.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    hire_date,
    salary,
    LEAD(hire_date, 1) OVER (ORDER BY hire_date ASC) AS next_hired_date
FROM employees;
```

---

### Question 43: What is the difference between LAG() and LEAD()?

- **Direct Answer**: `LAG()` looks backward to evaluate rows preceding the current row, whereas `LEAD()` looks forward to evaluate rows following the current row.
- **Detailed Explanation**:
  - `LAG(val, 1)` retrieves the previous row's value; for row index 1, it returns `NULL` or the default fallback.
  - `LEAD(val, 1)` retrieves the next row's value; for the final row of a partition, it returns `NULL` or the default fallback.
- **Comparison Matrix**:
  | Function | Look Direction | First Row Output | Final Row Output | Primary Use Case |
  | :--- | :--- | :--- | :--- | :--- |
  | **`LAG()`** | Preceding (Backward) | `NULL` / Default | Value of N-1 | Prior period, MoM delta |
  | **`LEAD()`** | Following (Forward) | Value of Row 2 | `NULL` / Default | Next event, duration to next |

---

### Question 44: How do you retrieve the previous month's sales using LAG()?

- **Direct Answer**: Group sales by month, order by the chronological month column, and apply `LAG(total_sales, 1) OVER (ORDER BY sales_month)`.
- **Detailed Explanation**:
```sql
WITH MonthlySales AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
        SUM(total_amount) AS current_month_sales
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
)
SELECT 
    sales_month,
    current_month_sales,
    LAG(current_month_sales, 1) OVER (ORDER BY sales_month ASC) AS previous_month_sales
FROM MonthlySales;
```

---

### Question 45: How do you retrieve the next month's sales using LEAD()?

- **Direct Answer**: Group sales by month, order by month ascending, and evaluate `LEAD(total_sales, 1) OVER (ORDER BY sales_month)`.
- **Detailed Explanation**:
```sql
WITH MonthlySales AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
        SUM(total_amount) AS current_month_sales
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
)
SELECT 
    sales_month,
    current_month_sales,
    LEAD(current_month_sales, 1) OVER (ORDER BY sales_month ASC) AS upcoming_month_sales
FROM MonthlySales;
```

---

### Question 46: How do you calculate the month-over-month sales difference using LAG()?

- **Direct Answer**: Subtract the previous month's sales retrieved via `LAG()` from the current month's sales.
- **Detailed Explanation**:
```sql
WITH MonthlySales AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
        SUM(total_amount) AS revenue
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
)
SELECT 
    sales_month,
    revenue,
    LAG(revenue, 1) OVER (ORDER BY sales_month) AS prev_revenue,
    revenue - LAG(revenue, 1, revenue) OVER (ORDER BY sales_month) AS mom_dollar_delta
FROM MonthlySales;
```

---

### Question 47: How do you calculate month-over-month percentage growth using LAG()?

- **Direct Answer**: Compute `ROUND(((revenue - prev_revenue) / prev_revenue) * 100.0, 2)` using `LAG()` to fetch `prev_revenue`.
- **Detailed Explanation**:
```sql
WITH MonthlySales AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
        SUM(total_amount) AS revenue
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
),
SalesWithLag AS (
    SELECT 
        sales_month,
        revenue,
        LAG(revenue, 1) OVER (ORDER BY sales_month) AS prev_revenue
    FROM MonthlySales
)
SELECT 
    sales_month,
    revenue,
    prev_revenue,
    ROUND((revenue - prev_revenue) * 100.0 / NULLIF(prev_revenue, 0), 2) AS mom_growth_pct
FROM SalesWithLag;
```

---

### Question 48: How do you identify employees whose salaries are higher than their previous employee's salary?

- **Direct Answer**: Use `LAG(salary) OVER (PARTITION BY dept_id ORDER BY hire_date)` in a CTE, and filter where `salary > prev_salary`.
- **Detailed Explanation**:
```sql
WITH SalaryTimeline AS (
    SELECT 
        employee_id,
        first_name,
        department_id,
        hire_date,
        salary,
        LAG(salary, 1) OVER (PARTITION BY department_id ORDER BY hire_date ASC) AS prev_salary
    FROM employees
)
SELECT employee_id, first_name, department_id, salary, prev_salary
FROM SalaryTimeline
WHERE prev_salary IS NOT NULL AND salary > prev_salary;
```

---

### Question 49: How do you find customers who made purchases on consecutive days using LAG()?

- **Direct Answer**: Calculate the day difference between the current order date and the previous order date using `DATEDIFF(order_date, LAG(order_date) OVER (...)) = 1`.
- **Detailed Explanation**:
```sql
WITH CustomerOrders AS (
    SELECT DISTINCT 
        customer_id, 
        DATE(order_date) AS order_day,
        LAG(DATE(order_date), 1) OVER (PARTITION BY customer_id ORDER BY DATE(order_date) ASC) AS prev_order_day
    FROM orders
)
SELECT customer_id, prev_order_day, order_day
FROM CustomerOrders
WHERE DATEDIFF(order_day, prev_order_day) = 1;
```

---

### Question 50: What is the purpose of the `FIRST_VALUE()` function?

- **Direct Answer**: `FIRST_VALUE(expr)` returns the value of `expr` evaluated against the very first row in the window frame.
- **Detailed Explanation**: When combined with `ORDER BY`, `FIRST_VALUE()` retrieves the extreme value (maximum if `DESC`, minimum if `ASC`) within the window frame. Unlike `MAX()` or `MIN()`, `FIRST_VALUE()` can return non-aggregated attribute values associated with that extreme row (e.g., retrieving the employee name who earns the top salary).
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    first_name,
    department_id,
    salary,
    FIRST_VALUE(first_name) OVER (PARTITION BY department_id ORDER BY salary DESC) AS highest_earner_name,
    FIRST_VALUE(salary)     OVER (PARTITION BY department_id ORDER BY salary DESC) AS highest_earner_salary
FROM employees;
```

---

### Question 51: What is the purpose of the `LAST_VALUE()` function?

- **Direct Answer**: `LAST_VALUE(expr)` returns the value of `expr` evaluated against the final row of the current window frame.
- **Detailed Explanation**: `LAST_VALUE()` must be used with explicit window framing. Because the default window frame for queries with `ORDER BY` is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, calling `LAST_VALUE()` without overriding the frame returns the current row's value rather than the true partition end.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    salary,
    LAST_VALUE(salary) OVER (
        PARTITION BY department_id 
        ORDER BY salary ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS highest_salary_in_dept
FROM employees;
```

---

### Question 52: What is the difference between FIRST_VALUE() and LAST_VALUE()?

- **Direct Answer**: `FIRST_VALUE()` evaluates the top boundary of the frame, which remains stable across rows under default framing, whereas `LAST_VALUE()` evaluates the bottom boundary of the frame, which moves with each row unless `UNBOUNDED FOLLOWING` is explicitly declared.
- **Detailed Explanation**:
  - `FIRST_VALUE(salary) OVER (ORDER BY salary)` inspects row 1 of the frame (`UNBOUNDED PRECEDING`), correctly returning the lowest salary for all rows.
  - `LAST_VALUE(salary) OVER (ORDER BY salary)` inspects the end of the frame (`CURRENT ROW`), returning the current row's salary instead of the partition maximum unless framed with `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`.

---

### Question 53: Why does LAST_VALUE() sometimes return the current row's value instead of the last value in the partition?

- **Direct Answer**: Because the default frame specification when `ORDER BY` is present is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, which terminates the evaluation frame at the current row.
- **Detailed Explanation**: Under default framing, the window expands as the iterator scans down the partition:
  - Row 1 frame: [Row 1 to Row 1] -> Last value is Row 1.
  - Row 2 frame: [Row 1 to Row 2] -> Last value is Row 2.
  - Row N frame: [Row 1 to Row N] -> Last value is Row N.
  To instruct MySQL to evaluate the entire partition, you must override the frame:
  `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`.

---

### Question 54: How do you retrieve the highest salary in each department using FIRST_VALUE()?

- **Direct Answer**: Partition by `department_id`, order by `salary DESC`, and call `FIRST_VALUE(salary)`.
- **Detailed Explanation**:
```sql
SELECT 
    employee_id,
    first_name,
    department_id,
    salary,
    FIRST_VALUE(salary) OVER (
        PARTITION BY department_id 
        ORDER BY salary DESC
    ) AS max_dept_salary
FROM employees;
```

---

### Question 55: How do you retrieve the latest transaction amount for each customer using LAST_VALUE()?

- **Direct Answer**: Partition by `customer_id`, order by `transaction_date ASC`, define the frame as `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`, and call `LAST_VALUE(amount)`.
- **Detailed Explanation**:
```sql
SELECT 
    customer_id,
    transaction_id,
    transaction_date,
    amount,
    LAST_VALUE(amount) OVER (
        PARTITION BY customer_id 
        ORDER BY transaction_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS latest_transaction_amount
FROM transactions;
```

---

### Question 56: What is the purpose of the `NTH_VALUE()` function?

- **Direct Answer**: `NTH_VALUE(expr, N)` returns the value of `expr` evaluated from the Nth row of the window frame.
- **Detailed Explanation**: `NTH_VALUE()` accepts an expression and an integer `N` (1-indexed). If the current window frame contains fewer than `N` rows, it returns `NULL`. Like `LAST_VALUE()`, it requires `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` when seeking rows beyond the current row index.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    department_id,
    salary,
    NTH_VALUE(salary, 2) OVER (
        PARTITION BY department_id 
        ORDER BY salary DESC
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS second_highest_dept_salary
FROM employees;
```

---

### Question 57: How do you retrieve the second-highest salary in each department using NTH_VALUE()?

- **Direct Answer**: Partition by `department_id`, sort by `salary DESC`, specify the full partition frame, and pass `N = 2` to `NTH_VALUE(salary, 2)`.
- **Detailed Explanation**:
```sql
SELECT DISTINCT
    department_id,
    NTH_VALUE(salary, 2) OVER (
        PARTITION BY department_id 
        ORDER BY salary DESC
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS second_highest_salary
FROM employees;
```

---

### Question 58: What is the purpose of the `PERCENT_RANK()` function?

- **Direct Answer**: `PERCENT_RANK()` calculates the relative percentile rank of a row within an ordered partition as a fraction between 0.0 and 1.0.
- **Detailed Explanation**: The mathematical formula implemented by MySQL is:
  `PERCENT_RANK() = (rank - 1) / (total_rows - 1)`
  where `rank` is the value produced by `RANK()`, and `total_rows` is the partition row count. Row 1 always receives `0.0`. If a partition has only 1 row, `PERCENT_RANK()` returns `0.0`.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    salary,
    RANK() OVER (ORDER BY salary ASC) AS rnk,
    ROUND(PERCENT_RANK() OVER (ORDER BY salary ASC), 4) AS pct_rank
FROM employees;
```

---

### Question 59: What is the purpose of the `CUME_DIST()` function?

- **Direct Answer**: `CUME_DIST()` calculates the cumulative distribution of a value within an ordered partition, representing the proportion of rows with values less than or equal to the current row's value.
- **Detailed Explanation**: The mathematical formula is:
  `CUME_DIST() = (number of preceding or peer rows) / total_rows`
  The result strictly ranges from greater than 0.0 up to 1.0. Tied rows always receive the identical cumulative distribution reflecting the highest position in their tie group.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    salary,
    ROUND(CUME_DIST() OVER (ORDER BY salary ASC), 4) AS cume_dist_val
FROM employees;
```

---

### Question 60: What is the difference between PERCENT_RANK() and CUME_DIST()?

- **Direct Answer**: `PERCENT_RANK()` measures relative position `(rank - 1)/(N - 1)` and always starts at 0.0, whereas `CUME_DIST()` measures cumulative density `count(values <= current)/N` and always starts at a value greater than 0.0.
- **Detailed Explanation**:
- **Comparison Matrix**:
  | Dimension | `PERCENT_RANK()` | `CUME_DIST()` |
  | :--- | :--- | :--- |
  | **Mathematical Formula** | `(rank - 1) / (total_rows - 1)` | `rows_with_value_le_current / total_rows` |
  | **Minimum Value** | Exactly `0.0` (Row 1) | `1.0 / total_rows` (Always > 0) |
  | **Maximum Value** | `1.0` (Final Row) | `1.0` (Final Row) |
  | **Single Row Partition** | Returns `0.0` | Returns `1.0` |

---

## 24.4 Window Frames and Running Aggregations (Questions 61–80)

### ROWS, RANGE, running totals, and moving averages

### Question 61: What is a window frame in MySQL?

- **Direct Answer**: A window frame is a dynamic subset of rows within a partition that defines the exact range of rows evaluated by an aggregate or value window function for the current row.
- **Detailed Explanation**: While `PARTITION BY` defines the broad boundary of data, the window frame slides or expands row-by-row inside that partition. Window frames are defined using either `ROWS` (physical counts) or `RANGE` (logical value offsets), bounded by starting and ending specifications (`BETWEEN <start> AND <end>`).

---

### Question 62: What is the purpose of the `ROWS` keyword in a window frame?

- **Direct Answer**: `ROWS` defines the window frame using physical row counts relative to the position of the current row, treating each row as a distinct entity regardless of value ties.
- **Detailed Explanation**: `ROWS 2 PRECEDING` means exactly 2 physical rows above the current row. Even if rows share identical values in the sort column, `ROWS` increments one row at a time. It is deterministic, predictable, and the required choice for calculating rolling moving averages.

---

### Question 63: What is the purpose of the `RANGE` keyword in a window frame?

- **Direct Answer**: `RANGE` defines the window frame using logical value offsets relative to the sort column value of the current row, grouping all tied peer rows together.
- **Detailed Explanation**: Under `RANGE`, if three rows have the identical sort value (e.g. `salary = 50000`), the frame encompasses all three peer rows simultaneously. This causes running totals under `RANGE` to jump by the combined sum of all duplicate peers rather than incrementing smoothly row-by-row.

---

### Question 64: What is the difference between ROWS and RANGE?

- **Direct Answer**: `ROWS` specifies physical row offsets ignoring ties, while `RANGE` specifies logical value boundaries that group duplicate peer values together.
- **Detailed Explanation**:
  - `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`: Produces a smooth running total incrementing exactly one row at a time.
  - `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`: At any row with tied duplicate sort values, the running total evaluates through the end of the entire tie group, displaying the identical multi-row jumped total on all tied rows.
- **SQL Verification**:
```sql
SELECT 
    employee_id, salary,
    SUM(salary) OVER (ORDER BY salary ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS rows_running_total,
    SUM(salary) OVER (ORDER BY salary RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS range_running_total
FROM employees;
```

---

### Question 65: What does `UNBOUNDED PRECEDING` mean?

- **Direct Answer**: `UNBOUNDED PRECEDING` specifies that the window frame starts at the very first row of the partition.
- **Detailed Explanation**: It instructs the engine to accumulate all rows from row index 1 up to the designated end boundary. It is the universal starting boundary for cumulative running totals.

---

### Question 66: What does `UNBOUNDED FOLLOWING` mean?

- **Direct Answer**: `UNBOUNDED FOLLOWING` specifies that the window frame extends to the very last row of the partition.
- **Detailed Explanation**: It instructs the engine to look all the way to the end of the partition. It is required when calling `LAST_VALUE()` or when calculating reverse running totals and forward-looking balances.

---

### Question 67: What does `CURRENT ROW` mean in a window frame?

- **Direct Answer**: Under `ROWS`, `CURRENT ROW` represents the single physical row currently being evaluated; under `RANGE`, it represents all rows that share the same sort value as the current row (the peer group).
- **Detailed Explanation**: As the query iterator moves from top to bottom, `CURRENT ROW` shifts dynamically, allowing frames like `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` to slide down the table.

---

### Question 68: What is the difference between `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` and `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW`?

- **Direct Answer**: `UNBOUNDED PRECEDING` accumulates all rows from the start of the partition (cumulative running total), whereas `1 PRECEDING` evaluates only the immediate prior row plus the current row (a 2-row rolling window).
- **Detailed Explanation**:
  - `UNBOUNDED PRECEDING AND CURRENT ROW`: Expanding window. Row 1 has 1 row; Row 10 has 10 rows.
  - `1 PRECEDING AND CURRENT ROW`: Fixed-width sliding window. Always contains at most 2 rows (Row 1 has 1 row; Row 2..N have 2 rows).

---

### Question 69: What is the default window frame when ORDER BY is specified?

- **Direct Answer**: `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.
- **Detailed Explanation**: This ANSI standard default explains why adding an `ORDER BY` to an aggregate function automatically turns it into a running total. It also explains why `LAST_VALUE()` fails unexpectedly unless the default frame is overridden.

---

### Question 70: How do you calculate a running total of employee salaries?

- **Direct Answer**: Use `SUM(salary) OVER (ORDER BY employee_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
- **Detailed Explanation**:
```sql
SELECT 
    employee_id,
    first_name,
    salary,
    SUM(salary) OVER (
        ORDER BY employee_id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_salary_expense
FROM employees;
```

---

### Question 71: How do you calculate cumulative sales for each customer?

- **Direct Answer**: Partition by `customer_id`, order by `order_date`, and compute `SUM(amount) OVER (...)` with an expanding `ROWS` frame.
- **Detailed Explanation**:
```sql
SELECT 
    customer_id,
    order_id,
    order_date,
    total_amount,
    SUM(total_amount) OVER (
        PARTITION BY customer_id 
        ORDER BY order_date ASC, order_id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS customer_cumulative_spend
FROM orders;
```

---

### Question 72: How do you calculate a running balance for a bank account?

- **Direct Answer**: Compute `SUM(credit - debit) OVER (PARTITION BY account_id ORDER BY transaction_date, transaction_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
- **Detailed Explanation**:
```sql
SELECT 
    account_id,
    transaction_id,
    transaction_date,
    amount,
    transaction_type,
    SUM(CASE WHEN transaction_type = 'CREDIT' THEN amount ELSE -amount END) OVER (
        PARTITION BY account_id 
        ORDER BY transaction_date ASC, transaction_id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_account_balance
FROM bank_transactions;
```

---

### Question 73: How do you calculate a 3-day moving average of sales?

- **Direct Answer**: Group daily sales by date, order chronologically, and apply `AVG(daily_sales) OVER (ORDER BY sale_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`.
- **Detailed Explanation**:
```sql
WITH DailySales AS (
    SELECT DATE(order_date) AS sale_date, SUM(total_amount) AS daily_revenue
    FROM orders
    GROUP BY DATE(order_date)
)
SELECT 
    sale_date,
    daily_revenue,
    ROUND(AVG(daily_revenue) OVER (
        ORDER BY sale_date ASC 
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_3day
FROM DailySales;
```

---

### Question 74: How do you calculate a 7-day moving average of website traffic?

- **Direct Answer**: Apply `AVG(visits) OVER (ORDER BY visit_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)` on daily aggregated records.
- **Detailed Explanation**:
```sql
SELECT 
    visit_date,
    page_views,
    ROUND(AVG(page_views) OVER (
        ORDER BY visit_date ASC 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_7day
FROM daily_website_stats;
```

---

### Question 75: How do you calculate a 3-month moving average of revenue?

- **Direct Answer**: Aggregate revenue by calendar month and execute `AVG(revenue) OVER (ORDER BY revenue_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`.
- **Detailed Explanation**:
```sql
WITH MonthlyRev AS (
    SELECT DATE_FORMAT(order_date, '%Y-%m') AS rev_month, SUM(total_amount) AS rev
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
)
SELECT 
    rev_month,
    rev,
    ROUND(AVG(rev) OVER (
        ORDER BY rev_month ASC 
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_3month
FROM MonthlyRev;
```

---

### Question 76: How do you calculate a cumulative average salary within each department?

- **Direct Answer**: Compute `AVG(salary) OVER (PARTITION BY department_id ORDER BY hire_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
- **Detailed Explanation**:
```sql
SELECT 
    employee_id,
    first_name,
    department_id,
    hire_date,
    salary,
    ROUND(AVG(salary) OVER (
        PARTITION BY department_id 
        ORDER BY hire_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ), 2) AS dept_cumulative_avg_salary
FROM employees;
```

---

### Question 77: How do you calculate the highest salary recorded so far within each department?

- **Direct Answer**: Execute `MAX(salary) OVER (PARTITION BY department_id ORDER BY hire_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
- **Detailed Explanation**:
```sql
SELECT 
    employee_id,
    first_name,
    department_id,
    hire_date,
    salary,
    MAX(salary) OVER (
        PARTITION BY department_id 
        ORDER BY hire_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS highest_salary_seen_so_far
FROM employees;
```

---

### Question 78: How do you calculate the lowest sales value recorded so far for each product?

- **Direct Answer**: Execute `MIN(sale_amount) OVER (PARTITION BY product_id ORDER BY sale_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
- **Detailed Explanation**:
```sql
SELECT 
    product_id,
    sale_date,
    sale_amount,
    MIN(sale_amount) OVER (
        PARTITION BY product_id 
        ORDER BY sale_date ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS lowest_sale_so_far
FROM product_sales;
```

---

### Question 79: How do you calculate a running total separately for each customer using PARTITION BY?

- **Direct Answer**: Combine `PARTITION BY customer_id` with `ORDER BY order_date` and `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.
- **Detailed Explanation**:
```sql
SELECT 
    customer_id,
    order_id,
    order_date,
    total_amount,
    SUM(total_amount) OVER (
        PARTITION BY customer_id 
        ORDER BY order_date ASC 
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS customer_running_spend
FROM orders;
```

---

### Question 80: How do you calculate the difference between the current row's value and the average of the previous three rows?

- **Direct Answer**: Subtract `AVG(val) OVER (ORDER BY date ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING)` from the current row's value.
- **Detailed Explanation**:
```sql
SELECT 
    sale_date,
    amount,
    ROUND(AVG(amount) OVER (
        ORDER BY sale_date ASC 
        ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING
    ), 2) AS prev_3_avg,
    ROUND(amount - AVG(amount) OVER (
        ORDER BY sale_date ASC 
        ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING
    ), 2) AS diff_from_prior_3_avg
FROM daily_sales;
```

---

## 24.5 Advanced Window Analytics and Real-World Scenarios (Questions 81–100)

### Interview-level SQL problem-solving

### Question 81: What is the difference between window functions and GROUP BY?

- **Direct Answer**: `GROUP BY` collapses multiple rows into a single row per group, discarding row identity, whereas window functions preserve every individual input row while appending calculated aggregate metrics.
- **Detailed Explanation**: `GROUP BY` is designed for summary reports; window functions are designed for calculations where row context is required (e.g. comparing an employee's salary to their department's average salary).

---

### Question 82: Can window functions return individual rows while calculating aggregate values?

- **Direct Answer**: Yes. This is the foundational capability of window functions: every input row in the result set is retained and returned with its calculated window values appended.
- **Detailed Explanation**: An input table of 500 rows queried with `COUNT(*) OVER()` returns exactly 500 rows, each carrying the value 500 in the count column.

---

### Question 83: Can we use GROUP BY and window functions together in the same query?

- **Direct Answer**: Yes. When combined, `GROUP BY` executes first to aggregate the underlying table rows, and window functions execute second over the aggregated group tuples.
- **Detailed Explanation**:
```sql
SELECT 
    department_id,
    SUM(salary) AS dept_total_payroll,
    SUM(SUM(salary)) OVER () AS company_total_payroll,
    ROUND(SUM(salary) * 100.0 / SUM(SUM(salary)) OVER (), 2) AS dept_pct_of_company
FROM employees
GROUP BY department_id;
```

---

### Question 84: Can we nest one window function inside another window function?

- **Direct Answer**: No. ANSI SQL and MySQL strictly prohibit direct nesting of window functions (e.g. `SUM(ROW_NUMBER() OVER()) OVER()` produces a syntax error).
- **Detailed Explanation**: To achieve multi-stage window calculations, evaluate the inner window function inside a Common Table Expression (CTE) or derived table, and call the second window function in the outer query.

---

### Question 85: Can we use a window function result inside another window function?

- **Direct Answer**: Yes, by computing the first window function inside a CTE or derived table and applying the second window function to that column in an outer query.
- **Detailed Explanation**:
```sql
WITH FirstPass AS (
    SELECT 
        customer_id,
        order_date,
        SUM(total_amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_spend
    FROM orders
)
SELECT 
    customer_id,
    order_date,
    running_spend,
    LAG(running_spend, 1) OVER (PARTITION BY customer_id ORDER BY order_date) AS prev_running_spend
FROM FirstPass;
```

---

### Question 86: How do you find the highest, second-highest, and third-highest salaries in every department in a single query?

- **Direct Answer**: Compute `DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC)`, filter for ranks 1, 2, and 3, and pivot using conditional aggregation.
- **Detailed Explanation**:
```sql
WITH RankedSalaries AS (
    SELECT 
        department_id,
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
    FROM employees
)
SELECT 
    department_id,
    MAX(CASE WHEN rnk = 1 THEN salary END) AS highest_salary,
    MAX(CASE WHEN rnk = 2 THEN salary END) AS second_highest_salary,
    MAX(CASE WHEN rnk = 3 THEN salary END) AS third_highest_salary
FROM RankedSalaries
WHERE rnk <= 3
GROUP BY department_id;
```

---

### Question 87: How do you find employees whose salaries are greater than their department's average salary?

- **Direct Answer**: Calculate `AVG(salary) OVER (PARTITION BY department_id)` in a CTE and filter `WHERE salary > dept_avg_salary` in the outer query.
- **Detailed Explanation**:
```sql
WITH DeptAvgCTE AS (
    SELECT 
        employee_id,
        first_name,
        department_id,
        salary,
        AVG(salary) OVER (PARTITION BY department_id) AS dept_avg
    FROM employees
)
SELECT employee_id, first_name, department_id, salary, ROUND(dept_avg, 2) AS dept_avg_salary
FROM DeptAvgCTE
WHERE salary > dept_avg;
```

---

### Question 88: How do you find departments where the salary difference between the highest-paid and lowest-paid employees is greater than 50,000?

- **Direct Answer**: Compute `MAX(salary) OVER (PARTITION BY dept_id) - MIN(salary) OVER (PARTITION BY dept_id)` and filter where the difference exceeds 50,000.
- **Detailed Explanation**:
```sql
WITH DeptSalarySpread AS (
    SELECT DISTINCT
        department_id,
        MAX(salary) OVER (PARTITION BY department_id) - 
        MIN(salary) OVER (PARTITION BY department_id) AS salary_spread
    FROM employees
)
SELECT department_id, salary_spread
FROM DeptSalarySpread
WHERE salary_spread > 50000;
```

---

### Question 89: How do you identify customers whose current purchase amount is greater than their previous purchase amount?

- **Direct Answer**: Use `LAG(amount) OVER (PARTITION BY customer_id ORDER BY order_date)` in a CTE and filter `WHERE current_amount > prev_amount`.
- **Detailed Explanation**:
```sql
WITH CustomerPurchaseHistory AS (
    SELECT 
        order_id,
        customer_id,
        order_date,
        total_amount,
        LAG(total_amount) OVER (PARTITION BY customer_id ORDER BY order_date ASC) AS prev_order_amount
    FROM orders
)
SELECT order_id, customer_id, order_date, total_amount, prev_order_amount
FROM CustomerPurchaseHistory
WHERE prev_order_amount IS NOT NULL AND total_amount > prev_order_amount;
```

---

### Question 90: How do you identify products whose sales have continuously increased for three consecutive months?

- **Direct Answer**: Use `LAG(sales, 1)` and `LAG(sales, 2)` over consecutive months and filter where `month_sales > prev_month` AND `prev_month > prev_prev_month`.
- **Detailed Explanation**:
```sql
WITH MonthlyProductSales AS (
    SELECT 
        product_id,
        DATE_FORMAT(order_date, '%Y-%m') AS sale_month,
        SUM(total_amount) AS revenue
    FROM order_items
    GROUP BY product_id, DATE_FORMAT(order_date, '%Y-%m')
),
SalesWithLags AS (
    SELECT 
        product_id,
        sale_month,
        revenue,
        LAG(revenue, 1) OVER (PARTITION BY product_id ORDER BY sale_month) AS rev_m1,
        LAG(revenue, 2) OVER (PARTITION BY product_id ORDER BY sale_month) AS rev_m2
    FROM MonthlyProductSales
)
SELECT product_id, sale_month, revenue, rev_m1, rev_m2
FROM SalesWithLags
WHERE rev_m2 IS NOT NULL 
  AND revenue > rev_m1 
  AND rev_m1 > rev_m2;
```

---

### Question 91: How do you find the first and last transaction for every customer?

- **Direct Answer**: Apply `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY transaction_date ASC)` for first and `DESC` for last, filtering where either equals 1.
- **Detailed Explanation**:
```sql
WITH NumberedTxns AS (
    SELECT 
        customer_id,
        transaction_id,
        transaction_date,
        amount,
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY transaction_date ASC, transaction_id ASC) AS first_rn,
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY transaction_date DESC, transaction_id DESC) AS last_rn
    FROM transactions
)
SELECT 
    customer_id,
    MAX(CASE WHEN first_rn = 1 THEN transaction_date END) AS first_transaction_date,
    MAX(CASE WHEN first_rn = 1 THEN amount END)           AS first_transaction_amount,
    MAX(CASE WHEN last_rn = 1 THEN transaction_date END)  AS last_transaction_date,
    MAX(CASE WHEN last_rn = 1 THEN amount END)            AS last_transaction_amount
FROM NumberedTxns
WHERE first_rn = 1 OR last_rn = 1
GROUP BY customer_id;
```

---

### Question 92: How do you calculate the percentage contribution of each product to total category sales?

- **Direct Answer**: Divide the product's sales by `SUM(product_sales) OVER (PARTITION BY category_id)` and multiply by 100.
- **Detailed Explanation**:
```sql
WITH ProductTotals AS (
    SELECT 
        category_id,
        product_id,
        SUM(sale_amount) AS product_sales
    FROM sales
    GROUP BY category_id, product_id
)
SELECT 
    category_id,
    product_id,
    product_sales,
    SUM(product_sales) OVER (PARTITION BY category_id) AS total_category_sales,
    ROUND(product_sales * 100.0 / SUM(product_sales) OVER (PARTITION BY category_id), 2) AS category_contribution_pct
FROM ProductTotals;
```

---

### Question 93: How do you calculate each employee's percentage contribution to their department's total salary?

- **Direct Answer**: Divide the employee's salary by `SUM(salary) OVER (PARTITION BY department_id)` and multiply by 100.
- **Detailed Explanation**:
```sql
SELECT 
    employee_id,
    first_name,
    department_id,
    salary,
    SUM(salary) OVER (PARTITION BY department_id) AS dept_payroll,
    ROUND(salary * 100.0 / SUM(salary) OVER (PARTITION BY department_id), 2) AS salary_percentage
FROM employees;
```

---

### Question 94: How do you identify gaps in sequential order IDs using window functions?

- **Direct Answer**: Apply `LEAD(order_id) OVER (ORDER BY order_id)`, and filter where `next_id - current_id > 1`.
- **Detailed Explanation**:
```sql
WITH OrderSequence AS (
    SELECT 
        order_id,
        LEAD(order_id) OVER (ORDER BY order_id ASC) AS next_order_id
    FROM orders
)
SELECT 
    order_id AS gap_start,
    next_order_id AS gap_end,
    (next_order_id - order_id - 1) AS missing_ids_count
FROM OrderSequence
WHERE next_order_id - order_id > 1;
```

---

### Question 95: How do you identify consecutive login days for each user?

- **Direct Answer**: Use the "Islands and Gaps" technique: subtract `ROW_NUMBER()` days from `login_date` to form an invariant group date identifier.
- **Detailed Explanation**:
```sql
WITH DistinctLogins AS (
    SELECT DISTINCT user_id, DATE(login_time) AS login_date
    FROM user_logins
),
GroupedLogins AS (
    SELECT 
        user_id,
        login_date,
        DATE_SUB(login_date, INTERVAL ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date ASC) DAY) AS streak_group
    FROM DistinctLogins
)
SELECT 
    user_id,
    MIN(login_date) AS streak_start,
    MAX(login_date) AS streak_end,
    COUNT(*) AS consecutive_days
FROM GroupedLogins
GROUP BY user_id, streak_group
HAVING COUNT(*) >= 2
ORDER BY user_id, streak_start;
```

---

### Question 96: How do you find the longest consecutive purchasing streak for each customer?

- **Direct Answer**: Group consecutive purchase days using `date - ROW_NUMBER()` day offsets, count streak days per group, and select `MAX(streak)` per customer.
- **Detailed Explanation**:
```sql
WITH UniquePurchaseDays AS (
    SELECT DISTINCT customer_id, DATE(order_date) AS purchase_date
    FROM orders
),
StreakGroups AS (
    SELECT 
        customer_id,
        purchase_date,
        DATE_SUB(purchase_date, INTERVAL ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY purchase_date) DAY) AS grp
    FROM UniquePurchaseDays
),
StreakCounts AS (
    SELECT 
        customer_id,
        grp,
        COUNT(*) AS streak_length
    FROM StreakGroups
    GROUP BY customer_id, grp
)
SELECT 
    customer_id,
    MAX(streak_length) AS longest_streak_days
FROM StreakCounts
GROUP BY customer_id;
```

---

### Question 97: How do you calculate year-over-year revenue growth using window functions?

- **Direct Answer**: Aggregate revenue by year, apply `LAG(revenue, 1) OVER (ORDER BY sales_year)`, and calculate the percentage growth.
- **Detailed Explanation**:
```sql
WITH AnnualRevenue AS (
    SELECT 
        YEAR(order_date) AS sales_year,
        SUM(total_amount) AS total_revenue
    FROM orders
    GROUP BY YEAR(order_date)
)
SELECT 
    sales_year,
    total_revenue,
    LAG(total_revenue) OVER (ORDER BY sales_year ASC) AS prior_year_revenue,
    ROUND((total_revenue - LAG(total_revenue) OVER (ORDER BY sales_year ASC)) * 100.0 / 
          NULLIF(LAG(total_revenue) OVER (ORDER BY sales_year ASC), 0), 2) AS yoy_growth_pct
FROM AnnualRevenue;
```

---

### Question 98: How do you find the median salary in each department using MySQL window functions?

- **Direct Answer**: Assign `ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary)` and compare with `COUNT(*) OVER (PARTITION BY department_id)`, filtering for middle row indices.
- **Detailed Explanation**:
```sql
WITH RankedSalaries AS (
    SELECT 
        department_id,
        salary,
        ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary ASC) AS row_num,
        COUNT(*)     OVER (PARTITION BY department_id) AS total_rows
    FROM employees
)
SELECT 
    department_id,
    ROUND(AVG(salary), 2) AS median_salary
FROM RankedSalaries
WHERE row_num IN (FLOOR((total_rows + 1) / 2.0), CEIL((total_rows + 1) / 2.0))
GROUP BY department_id;
```

---

### Question 99: How do you compare each product's sales with the average sales of its category?

- **Direct Answer**: Compute `AVG(sales) OVER (PARTITION BY category_id)` and calculate the delta `product_sales - category_avg`.
- **Detailed Explanation**:
```sql
WITH ProductSales AS (
    SELECT 
        p.category_id,
        p.product_id,
        p.product_name,
        SUM(oi.quantity * oi.unit_price) AS sales_revenue
    FROM products p
    JOIN order_items oi ON p.product_id = oi.product_id
    GROUP BY p.category_id, p.product_id, p.product_name
)
SELECT 
    category_id,
    product_id,
    product_name,
    sales_revenue,
    ROUND(AVG(sales_revenue) OVER (PARTITION BY category_id), 2) AS category_avg_sales,
    ROUND(sales_revenue - AVG(sales_revenue) OVER (PARTITION BY category_id), 2) AS delta_from_category_avg
FROM ProductSales;
```

---

### Question 100: Given an employee sales table, how would you rank employees by monthly sales, calculate running totals, find previous-month sales, and identify the top 3 employees in each department?

- **Direct Answer**: Construct a multi-window analytical query utilizing `DENSE_RANK()`, `SUM() OVER (...)`, and `LAG() OVER (...)` within a structured CTE.
- **Detailed Explanation**:
```sql
WITH MonthlyEmployeeSales AS (
    SELECT 
        e.department_id,
        e.employee_id,
        e.first_name,
        DATE_FORMAT(s.sale_date, '%Y-%m') AS sale_month,
        SUM(s.sale_amount) AS monthly_sales
    FROM employees e
    JOIN sales s ON e.employee_id = s.employee_id
    GROUP BY e.department_id, e.employee_id, e.first_name, DATE_FORMAT(s.sale_date, '%Y-%m')
),
AnalyticalMetrics AS (
    SELECT 
        department_id,
        employee_id,
        first_name,
        sale_month,
        monthly_sales,
        -- 1. Rank within department for the month
        DENSE_RANK() OVER (
            PARTITION BY department_id, sale_month 
            ORDER BY monthly_sales DESC
        ) AS dept_month_rank,
        -- 2. Cumulative running total for employee year-to-date
        SUM(monthly_sales) OVER (
            PARTITION BY employee_id, LEFT(sale_month, 4) 
            ORDER BY sale_month ASC
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS ytd_running_sales,
        -- 3. Previous month sales
        LAG(monthly_sales) OVER (
            PARTITION BY employee_id 
            ORDER BY sale_month ASC
        ) AS prev_month_sales
    FROM MonthlyEmployeeSales
)
SELECT 
    department_id,
    sale_month,
    dept_month_rank,
    employee_id,
    first_name,
    monthly_sales,
    prev_month_sales,
    monthly_sales - COALESCE(prev_month_sales, 0) AS mom_dollar_change,
    ytd_running_sales
FROM AnalyticalMetrics
WHERE dept_month_rank <= 3
ORDER BY department_id, sale_month, dept_month_rank;
```

---

"""

new_content = part1 + sections_24_3_to_5 + "\n" + recs_part

with open(file_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"Updated Topic 24 file completely. Total size: {len(new_content)} characters.")
