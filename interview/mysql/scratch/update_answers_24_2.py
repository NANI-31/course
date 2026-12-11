import os

file_path = r"d:\Data\Github\course\mysql\questions\2\answers\Phase 4 - Advanced SQL & Analytical Queries\24. MySQL Window Functions and Analytics.md"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Locate boundary of Section 24.2
start_marker = "## 24.2 Ranking Functions (Questions 21–40)"
end_marker = "## 24.3 Analytical Value Functions (Questions 41–60)"

part1 = content[:content.find(start_marker)]
part3 = content[content.find(end_marker):]

section_24_2_answers = """## 24.2 Ranking Functions (Questions 21–40)

### ROW_NUMBER(), RANK(), DENSE_RANK(), NTILE()

### Question 21: What is the purpose of the `ROW_NUMBER()` function?

- **Direct Answer**: `ROW_NUMBER()` assigns a unique, sequential integer starting from 1 to each row within an ordered partition, without gaps or duplicate values, even when rows have identical sorting values.
- **Detailed Explanation**: `ROW_NUMBER()` is non-deterministic when tie values exist in the `ORDER BY` clause unless secondary unique tie-breaker columns (such as primary keys) are appended. It is the industry-standard window function for pagination (`LIMIT` / `OFFSET` replacement), deduplication of staging records, and identifying the single top or bottom record per group.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id, 
    first_name, 
    department_id, 
    salary,
    ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC, employee_id ASC) AS seq_num
FROM employees;
```

---

### Question 22: What is the difference between `ROW_NUMBER()`, `RANK()`, and `DENSE_RANK()`?

- **Direct Answer**: `ROW_NUMBER()` assigns strictly unique sequential integers ignoring ties (1, 2, 3, 4); `RANK()` assigns identical ranks to ties and skips subsequent numbers creating gaps (1, 2, 2, 4); `DENSE_RANK()` assigns identical ranks to ties without skipping numbers (1, 2, 2, 3).
- **Detailed Explanation**:
  - **ROW_NUMBER()**: Always increments by 1 for every consecutive row (`1, 2, 3, 4, 5`). Order between tied values is arbitrary unless a secondary unique sort key is provided.
  - **RANK()**: Computes the rank as 1 plus the count of preceding rows that strictly precede the current row's peer group. When ties occur, a numerical gap equals `(count of ties - 1)`.
  - **DENSE_RANK()**: Computes the rank as 1 plus the count of distinct peer groups preceding the current row, ensuring consecutive rank integers with zero gaps.
- **Comparison Matrix**:
  | Sort Value (Salary) | `ROW_NUMBER()` | `RANK()` (Competition) | `DENSE_RANK()` (Dense) |
  | :--- | :--- | :--- | :--- |
  | 95000 | 1 | 1 | 1 |
  | 80000 (Tie A) | 2 | 2 | 2 |
  | 80000 (Tie B) | 3 | 2 | 2 |
  | 75000 | 4 | 4 (Gap: skipped 3) | 3 (No gap) |
  | 60000 | 5 | 5 | 4 |

---

### Question 23: How does `RANK()` handle duplicate values?

- **Direct Answer**: `RANK()` assigns the exact same integer rank to all rows sharing identical sort values within a partition, and then skips the subsequent rank values by the number of tied rows.
- **Detailed Explanation**: If two rows tie for rank 1, both receive rank 1, and the next row receives rank 3 (rank 2 is omitted). If three rows tie for rank 4, all three receive rank 4, and the next row receives rank 7. This matches Olympic competition ranking rules (e.g. two silver medalists result in no bronze medal awarded).
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id, 
    salary,
    RANK() OVER (ORDER BY salary DESC) AS sal_rank
FROM employees;
```

---

### Question 24: How does `DENSE_RANK()` handle duplicate values?

- **Direct Answer**: `DENSE_RANK()` assigns the exact same rank to all tied duplicate values, but does not skip any subsequent ranks, continuing with the immediate next sequential integer.
- **Detailed Explanation**: If two rows tie for rank 1, both receive rank 1, and the next distinct value receives rank 2. Because no numbers are skipped, `DENSE_RANK()` is the preferred analytical function for answering business questions such as "Find the Nth highest salary" or "Top N distinct salary tiers".
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id, 
    salary,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_sal_rank
FROM employees;
```

---

### Question 25: What happens when two or more records have the same ORDER BY value in ROW_NUMBER()?

- **Direct Answer**: MySQL non-deterministically assigns arbitrary unique row numbers (e.g., one row gets 2 and the other gets 3) based on the physical retrieval order from the storage engine or buffer pool.
- **Detailed Explanation**: Because `ROW_NUMBER()` is contractually required to produce distinct integers, it must break ties. If the query does not specify a deterministic secondary sort column, different query executions, server restarts, or index scans may assign different row numbers to the tied rows. To guarantee determinism across repeated executions, always append the primary key as a final tie-breaker: `ORDER BY salary DESC, employee_id ASC`.

---

### Question 26: What is the purpose of the `NTILE()` function?

- **Direct Answer**: `NTILE(n)` distributes the rows of an ordered partition into `n` approximately equal-sized numbered buckets or quantiles (from 1 to `n`).
- **Detailed Explanation**: `NTILE()` is used for statistical segmentation, such as dividing customers into quartiles (`NTILE(4)`), deciles (`NTILE(10)`), or percentiles (`NTILE(100)`). Each row is tagged with its bucket number (`1` through `n`), enabling queries to filter top 25% spenders (`WHERE quartile = 1`) or bottom 10% performers.
- **SQL / course_db Verification**:
```sql
SELECT 
    employee_id,
    salary,
    NTILE(4) OVER (ORDER BY salary DESC) AS salary_quartile
FROM employees;
```

---

### Question 27: How does `NTILE(4)` divide records into groups?

- **Direct Answer**: `NTILE(4)` sorts the partition rows and divides the total row count by 4, assigning bucket number 1 to the top 25%, bucket 2 to the next 25%, bucket 3 to the third 25%, and bucket 4 to the final 25%.
- **Detailed Explanation**: For a table with 20 rows, `NTILE(4)` places exactly 5 rows in bucket 1, 5 rows in bucket 2, 5 rows in bucket 3, and 5 rows in bucket 4.

---

### Question 28: What happens if the total number of records cannot be divided equally using NTILE()?

- **Direct Answer**: MySQL places the remainder rows into the lowest-numbered buckets first; each of the initial buckets receives one extra row until all remainder rows are allocated.
- **Detailed Explanation**: For example, if there are 10 rows and `NTILE(4)` is called:
  - Total rows = 10, buckets = 4 -> Base size = 10 / 4 = 2, Remainder = 10 % 4 = 2.
  - Bucket 1 gets: 2 + 1 = 3 rows.
  - Bucket 2 gets: 2 + 1 = 3 rows.
  - Bucket 3 gets: 2 rows.
  - Bucket 4 gets: 2 rows.
  The extra rows are always front-loaded into buckets starting from 1 upward.

---

### Question 29: How do you find the highest-paid employee in each department using ROW_NUMBER()?

- **Direct Answer**: Partition by `department_id`, order by `salary DESC`, assign `ROW_NUMBER()`, and filter where `rn = 1` inside an outer query or CTE.
- **Detailed Explanation**:
```sql
WITH RankedDeptEmployees AS (
    SELECT 
        employee_id,
        first_name,
        department_id,
        salary,
        ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC, employee_id ASC) AS rn
    FROM employees
)
SELECT employee_id, first_name, department_id, salary
FROM RankedDeptEmployees
WHERE rn = 1;
```

---

### Question 30: How do you find the second-highest salary in each department using DENSE_RANK()?

- **Direct Answer**: Partition by `department_id`, order by `salary DESC`, compute `DENSE_RANK()`, and filter where the dense rank equals 2 inside an outer CTE.
- **Detailed Explanation**: Using `DENSE_RANK()` is superior to `ROW_NUMBER()` because if two employees tie for the highest salary, `ROW_NUMBER()` would falsely label the second tied employee as rank 2, whereas `DENSE_RANK()` gives both rank 1 and correctly identifies the true second-highest distinct salary tier as rank 2.
- **SQL / course_db Verification**:
```sql
WITH DeptSalaries AS (
    SELECT 
        employee_id,
        first_name,
        department_id,
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
    FROM employees
)
SELECT department_id, employee_id, first_name, salary
FROM DeptSalaries
WHERE rnk = 2;
```

---

### Question 31: How do you find the top 3 highest-paid employees in each department?

- **Direct Answer**: Partition by `department_id`, order by `salary DESC`, assign `DENSE_RANK()` (or `ROW_NUMBER()`), and filter in the outer query with `WHERE rnk <= 3`.
- **Detailed Explanation**:
```sql
WITH Top3Salaries AS (
    SELECT 
        employee_id,
        first_name,
        department_id,
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS salary_rank
    FROM employees
)
SELECT department_id, salary_rank, employee_id, first_name, salary
FROM Top3Salaries
WHERE salary_rank <= 3
ORDER BY department_id, salary_rank;
```

---

### Question 32: How do you find the top 5 products based on sales within each category?

- **Direct Answer**: Join the products and sales tables, aggregate total sales by product and category, apply `DENSE_RANK() OVER (PARTITION BY category_id ORDER BY total_sales DESC)`, and filter `WHERE sales_rank <= 5`.
- **Detailed Explanation**:
```sql
WITH ProductSalesSummary AS (
    SELECT 
        p.category_id,
        p.product_id,
        p.product_name,
        SUM(oi.quantity * oi.unit_price) AS total_revenue,
        DENSE_RANK() OVER (PARTITION BY p.category_id ORDER BY SUM(oi.quantity * oi.unit_price) DESC) AS rank_in_category
    FROM products p
    JOIN order_items oi ON p.product_id = oi.product_id
    GROUP BY p.category_id, p.product_id, p.product_name
)
SELECT * 
FROM ProductSalesSummary
WHERE rank_in_category <= 5;
```

---

### Question 33: How do you find the bottom 3 employees based on salary within each department?

- **Direct Answer**: Use `DENSE_RANK()` with `ORDER BY salary ASC` partitioned by `department_id`, and filter where the rank is `<= 3`.
- **Detailed Explanation**:
```sql
WITH LowestPaidEmployees AS (
    SELECT 
        employee_id,
        first_name,
        department_id,
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary ASC) AS bottom_rank
    FROM employees
)
SELECT department_id, bottom_rank, employee_id, first_name, salary
FROM LowestPaidEmployees
WHERE bottom_rank <= 3
ORDER BY department_id, bottom_rank;
```

---

### Question 34: How do you identify duplicate records using ROW_NUMBER()?

- **Direct Answer**: Partition by the set of natural business key columns that define a duplicate, order by a timestamp or primary key, and select rows where `ROW_NUMBER() > 1`.
- **Detailed Explanation**:
```sql
WITH DuplicateDetector AS (
    SELECT 
        id,
        email,
        created_at,
        ROW_NUMBER() OVER (PARTITION BY email ORDER BY created_at ASC, id ASC) AS occurrence_count
    FROM user_accounts
)
SELECT id, email, created_at, occurrence_count
FROM DuplicateDetector
WHERE occurrence_count > 1;
```

---

### Question 35: How do you delete duplicate records while retaining one record using ROW_NUMBER()?

- **Direct Answer**: Join the target table against a subquery or derived table that calculates `ROW_NUMBER()` over the duplicate key columns, and execute a multi-table `DELETE` for rows where `rn > 1`.
- **Detailed Explanation**: In MySQL, you cannot directly mutate a CTE that uses window functions in a single statement. Instead, use a multi-table DELETE joining on the primary key:
```sql
DELETE t1
FROM user_accounts t1
JOIN (
    SELECT 
        id,
        ROW_NUMBER() OVER (PARTITION BY email ORDER BY created_at ASC, id ASC) AS rn
    FROM user_accounts
) t2 ON t1.id = t2.id
WHERE t2.rn > 1;
```

---

### Question 36: How do you find employees who share the same salary rank?

- **Direct Answer**: Compute `RANK() OVER (PARTITION BY department_id ORDER BY salary DESC)`, wrap it in a CTE, and perform a `COUNT(*) OVER (PARTITION BY department_id, sal_rank)` filtering where the count is greater than 1.
- **Detailed Explanation**:
```sql
WITH RankedEmployees AS (
    SELECT 
        employee_id,
        first_name,
        department_id,
        salary,
        RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS sal_rank
    FROM employees
),
TiedGroups AS (
    SELECT 
        *,
        COUNT(*) OVER (PARTITION BY department_id, sal_rank) AS tie_count
    FROM RankedEmployees
)
SELECT department_id, sal_rank, employee_id, first_name, salary, tie_count
FROM TiedGroups
WHERE tie_count > 1
ORDER BY department_id, sal_rank;
```

---

### Question 37: How do you assign sequential numbers to customers based on their registration date?

- **Direct Answer**: Apply `ROW_NUMBER() OVER (ORDER BY registration_date ASC, customer_id ASC)` without a `PARTITION BY` clause.
- **Detailed Explanation**:
```sql
SELECT 
    customer_id,
    customer_name,
    registration_date,
    ROW_NUMBER() OVER (ORDER BY registration_date ASC, customer_id ASC) AS global_member_sequence
FROM customers;
```

---

### Question 38: How do you divide employees into four salary-based groups using NTILE(4)?

- **Direct Answer**: Execute `NTILE(4) OVER (ORDER BY salary DESC)` to generate quartile assignments from 1 (highest 25% earners) to 4 (lowest 25% earners).
- **Detailed Explanation**:
```sql
SELECT 
    employee_id,
    first_name,
    salary,
    NTILE(4) OVER (ORDER BY salary DESC) AS salary_quartile,
    CASE NTILE(4) OVER (ORDER BY salary DESC)
        WHEN 1 THEN 'Tier 1 - Executive / Top 25%'
        WHEN 2 THEN 'Tier 2 - Upper Mid'
        WHEN 3 THEN 'Tier 3 - Lower Mid'
        WHEN 4 THEN 'Tier 4 - Entry / Bottom 25%'
    END AS tier_label
FROM employees;
```

---

### Question 39: How do you find the highest-selling product in each region?

- **Direct Answer**: Aggregate sales by region and product, assign `ROW_NUMBER() OVER (PARTITION BY region_id ORDER BY total_sales DESC)`, and filter where row number equals 1.
- **Detailed Explanation**:
```sql
WITH RegionalProductSales AS (
    SELECT 
        r.region_name,
        p.product_id,
        p.product_name,
        SUM(s.sale_amount) AS total_revenue,
        ROW_NUMBER() OVER (PARTITION BY r.region_id ORDER BY SUM(s.sale_amount) DESC) AS rn
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    JOIN regions r ON s.region_id = r.region_id
    GROUP BY r.region_id, r.region_name, p.product_id, p.product_name
)
SELECT region_name, product_id, product_name, total_revenue
FROM RegionalProductSales
WHERE rn = 1;
```

---

### Question 40: How would you retrieve the top N records per group dynamically using window functions?

- **Direct Answer**: Encapsulate the window calculation (`DENSE_RANK()` or `ROW_NUMBER()`) in a prepared statement or parameterized view/stored procedure that accepts a dynamic `@N` parameter and filters `WHERE rnk <= @N`.
- **Detailed Explanation**:
```sql
-- Stored Procedure accepting dynamic N
DELIMITER //
CREATE PROCEDURE GetTopNEmployeesPerDept(IN top_n INT)
BEGIN
    WITH RankedEmployees AS (
        SELECT 
            employee_id,
            first_name,
            department_id,
            salary,
            DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
        FROM employees
    )
    SELECT department_id, rnk, employee_id, first_name, salary
    FROM RankedEmployees
    WHERE rnk <= top_n
    ORDER BY department_id, rnk;
END //
DELIMITER ;

CALL GetTopNEmployeesPerDept(3);
```

---

"""

new_content = part1 + section_24_2_answers + part3

with open(file_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"Updated Section 24.2 in {file_path} successfully. Total characters: {len(new_content)}")
