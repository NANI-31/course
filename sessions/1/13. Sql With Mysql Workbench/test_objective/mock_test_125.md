# Topic 8 — SQL with MySQL Workbench: Comprehensive Mock Test (125 Questions)

### 1. Question

In the standard analytical workflow presented in the course materials, how do SQL and Python complement each other?

- [ ] **A.** Python is used to store relational tables on disk, whereas SQL is used solely to train machine learning models on CSV files.
- [ ] **B.** SQL is used to fetch and filter the required data from relational databases first, while Python and Pandas are used afterward to perform deeper EDA and modeling.
- [ ] **C.** SQL replaces Python completely once a company migrates from CSV files to a relational database server.
- [ ] **D.** Python must always download the entire database into Excel before SQL can filter any records.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Databases store relational tables (not Python), and SQL is a query language for retrieving and summarizing data rather than training machine learning models.
- **Option B (Correct):** As introduced in `Pre-Notes.md`, SQL is the language used to fetch the right data from databases in the first place, whereas Python (with Pandas and visualization libraries) is used afterward for Exploratory Data Analysis and Machine Learning.
- **Option C (Incorrect):** Analysts and data scientists use both together: SQL for database extraction/aggregation and Python for downstream analysis and modeling.
- **Option D (Incorrect):** The core advantage of SQL is avoiding downloading complete databases into local tools like Excel; SQL filters and summarizes directly at the database level.

</details>

---

### 2. Question

```sql
SELECT column_name
FROM table_name
WHERE condition
GROUP BY column_name
HAVING condition
ORDER BY column_name
LIMIT number;
```

Which statement accurately describes the clause writing order in a standard SQL query?

- [ ] **A.** `HAVING` must be written immediately before `GROUP BY` so that groups are filtered prior to aggregation.
- [ ] **B.** `WHERE` is written after `GROUP BY` whenever an aggregate function such as `SUM()` appears in `SELECT`.
- [ ] **C.** Not every query uses all clauses, but the relative writing order of the clauses never changes.
- [ ] **D.** `ORDER BY` may be placed either before `FROM` or after `LIMIT` depending on whether sorting is ascending or descending.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `HAVING` always follows `GROUP BY` in SQL syntax, because it filters aggregated groups.
- **Option B (Incorrect):** `WHERE` always precedes `GROUP BY`; individual rows are filtered before grouping occurs.
- **Option C (Correct):** As emphasized in `Pre-Notes.md`, optional clauses can be omitted, but any clauses included must strictly follow the fixed sequence `SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT`.
- **Option D (Incorrect):** `ORDER BY` always comes after `HAVING` (or `WHERE`/`FROM` if grouping is absent) and immediately before `LIMIT`.

</details>

---

### 3. Question

Which of the following statements about SQL query writing order versus database execution are true? (Select every correct statement.)

- [ ] **A.** Every `SELECT` query begins with the `SELECT` keyword to specify which columns or expressions you want to display.
- [ ] **B.** The database engine strictly executes every clause from top to bottom in the exact order it is written, starting with `SELECT` and ending with `WHERE`.
- [ ] **C.** The `WHERE` clause evaluates rows before grouping and discards rows that do not satisfy its condition.
- [ ] **D.** A `FROM` clause specifies the source table from which SQL retrieves data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** In SQL writing order, `SELECT` comes first because you first specify what information you want to see.
- **Option B (Incorrect):** `Pre-Notes.md` explicitly warns that although you write starting with `SELECT`, the database internally processes clauses in a different logical execution order (for example, resolving `FROM` and `WHERE` before projecting `SELECT`).
- **Option C (Correct):** `WHERE` is a row-level filter applied prior to grouping; failing rows are discarded before subsequent stages.
- **Option D (Correct):** `FROM` identifies the table (or joined tables) containing the records to query.

</details>

---

### 4. Question

Why do real-world company databases split information across separate tables like `customers`, `orders`, and `products` instead of storing everything in one giant table?

- [ ] **A.** Because SQL's `SELECT` clause cannot display more than five columns from a single table.
- [ ] **B.** Because databases are normalized so different entities are stored separately, reducing redundancy and keeping each entity cleanly organized.
- [ ] **C.** Because `WHERE` clauses only work on tables that have fewer than three columns.
- [ ] **D.** Because MySQL Workbench refuses to open tables that contain text and numeric columns together.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SELECT` can retrieve many columns from a single table; column count is not the reason tables are separated.
- **Option B (Correct):** Databases are normalized, storing distinct entities (customers, orders, products, payments) in separate tables linked via primary and foreign keys, which are combined with `JOIN` when needed.
- **Option C (Incorrect):** `WHERE` works on tables of any column count.
- **Option D (Incorrect):** Relational tables routinely combine text, numeric, and date columns.

</details>

---

### 5. Question

In relational table design for joins, what role do Primary Keys and Foreign Keys play?

- [ ] **A.** They act as common join keys representing the same logical entity across tables so rows match accurately.
- [ ] **B.** They automatically sort every query result in descending order without requiring `ORDER BY`.
- [ ] **C.** They convert every `INNER JOIN` into a `LEFT JOIN` whenever `NULL` values appear in another column.
- [ ] **D.** They restrict `SELECT *` from displaying numeric columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Join conditions should match columns representing the same entity—specifically Primary Keys (such as `customer_id` in `customers`) and Foreign Keys (such as `customer_id` in `orders`).
- **Option B (Incorrect):** Keys enforce uniqueness/relationships, not query output sorting; `ORDER BY` controls output order.
- **Option C (Incorrect):** Join semantics are determined strictly by the join keyword (`INNER`, `LEFT`, `RIGHT`), not by key constraints.
- **Option D (Incorrect):** `SELECT *` always displays all columns regardless of key constraints.

</details>

---

### 6. Question

Which statements accurately compare `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, and `FULL OUTER JOIN`? (Select every correct statement.)

- [ ] **A.** `INNER JOIN` returns only rows that have matching join-key values in both tables.
- [ ] **B.** `LEFT JOIN` returns every row from the left table and fills right-table columns with `NULL` when no match exists.
- [ ] **C.** `RIGHT JOIN` keeps every row from the right table and fills left-table columns with `NULL` when no match exists.
- [ ] **D.** MySQL directly supports the `FULL OUTER JOIN` keyword out of the box just like `INNER JOIN`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `INNER JOIN` keeps only matched pairs from both tables; unmatched rows from either side are excluded.
- **Option B (Correct):** `LEFT JOIN` preserves all rows of the left table and pads unmatched right-side columns with `NULL`.
- **Option C (Correct):** `RIGHT JOIN` is the mirror image of `LEFT JOIN`, preserving all rows of the right table.
- **Option D (Incorrect):** As noted in `Pre-Notes.md`, MySQL does **not** support `FULL OUTER JOIN` directly; it must be simulated using `LEFT JOIN` combined with `UNION` and `RIGHT JOIN`.

</details>

---

### 7. Question

Why do most SQL analysts prefer rewriting a `RIGHT JOIN` as a `LEFT JOIN` in day-to-day queries?

- [ ] **A.** Because `RIGHT JOIN` is prohibited inside queries that also contain a `WHERE` clause.
- [ ] **B.** Because `RIGHT JOIN` cannot return `NULL` values for unmatched rows.
- [ ] **C.** Because swapping the table order and using `LEFT JOIN` produces the identical result while keeping the primary "keep everything from" table first for readability.
- [ ] **D.** Because `RIGHT JOIN` automatically deduplicates rows whereas `LEFT JOIN` preserves duplicates.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `RIGHT JOIN` works normally with `WHERE` clauses.
- **Option B (Incorrect):** `RIGHT JOIN` produces `NULL`s on the left-table side whenever a right-table row has no match.
- **Option C (Correct):** As explained in `Notes.md`, `A RIGHT JOIN B` and `B LEFT JOIN A` are interchangeable; analysts habitually put the primary table first and use `LEFT JOIN` for clearer left-to-right reading.
- **Option D (Incorrect):** Neither `LEFT JOIN` nor `RIGHT JOIN` deduplicates rows; matching multiplicity behaves symmetrically.

</details>

---

### 8. Question

```sql
SELECT c.customer_id, c.name
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

What is the specific analytical purpose of this query pattern?

- [ ] **A.** To find all orders that belong to multiple customers simultaneously.
- [ ] **B.** To identify customers who have never placed any orders (the left-join anti-pattern).
- [ ] **C.** To remove customers whose names are stored as `NULL` in the `customers` table.
- [ ] **D.** To calculate the total revenue of customers whose orders were cancelled.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Each order in `orders` references a single `customer_id`, and the query filters for missing orders (`IS NULL`).
- **Option B (Correct):** Starting from `customers` with `LEFT JOIN orders` keeps every customer; customers with zero matching orders receive `NULL` in `o.order_id`, which `WHERE o.order_id IS NULL` isolates.
- **Option C (Incorrect):** The `IS NULL` check is on `o.order_id`, not `c.name`, and `SELECT` never deletes rows from a table.
- **Option D (Incorrect):** Cancelled orders still have non-null `order_id` values and would be excluded by `WHERE o.order_id IS NULL`.

</details>

---

### 9. Question

Why would substituting `INNER JOIN` in place of `LEFT JOIN` break a query designed to find "customers with no orders"?

- [ ] **A.** `INNER JOIN` converts `NULL` values in `order_id` to `0`, making `IS NULL` evaluate to false.
- [ ] **B.** `INNER JOIN` drops customers with no matching order immediately, so no unmatched customer rows remain for `WHERE o.order_id IS NULL` to find.
- [ ] **C.** `INNER JOIN` does not allow a `WHERE` clause in the same query.
- [ ] **D.** `INNER JOIN` returns all rows from `orders` even when `customer_id` is missing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `INNER JOIN` does not convert `NULL` to `0`; it simply never emits unmatched rows.
- **Option B (Correct):** As warned in `Notes.md`, an `INNER JOIN` excludes unmatched customers before `WHERE` can inspect them, resulting in zero rows when filtering for `o.order_id IS NULL`.
- **Option C (Incorrect):** `INNER JOIN` routinely pairs with `WHERE` clauses.
- **Option D (Incorrect):** `INNER JOIN` drops unmatched rows from both sides.

</details>

---

### 10. Question

Which statements accurately distinguish `WHERE` from `HAVING`? (Select every correct statement.)

- [ ] **A.** `WHERE` filters individual rows before `GROUP BY` creates groups.
- [ ] **B.** `HAVING` filters grouped results after aggregation has been computed.
- [ ] **C.** Using `WHERE SUM(Amount) > 1000` is invalid because aggregate totals do not exist at the row-filtering stage.
- [ ] **D.** `HAVING` can never be used in a query that also includes a `WHERE` clause.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `WHERE` acts as a row-level filter before grouping.
- **Option B (Correct):** `HAVING` acts as a group-level filter after `GROUP BY` and aggregate functions run.
- **Option C (Correct):** `Pre-Notes.md` specifically highlights `WHERE SUM(Amount) > 1000` as a classic error; it must be written as `HAVING SUM(Amount) > 1000`.
- **Option D (Incorrect):** `WHERE` and `HAVING` are frequently combined in the same query—`WHERE` filters input rows first, then `GROUP BY` aggregates, and then `HAVING` filters the resulting groups.

</details>

---

### 11. Question

When changing from `SELECT Customer, Amount FROM Orders` to `SELECT Customer, SUM(Amount) FROM Orders GROUP BY Customer`, how does the grain (level of analysis) of the output change?

- [ ] **A.** The output switches from one row per individual order to one summary row per unique customer.
- [ ] **B.** The output doubles the number of rows so both individual orders and group totals appear together.
- [ ] **C.** Only the customer with the single highest order is returned.
- [ ] **D.** `GROUP BY` leaves every individual row intact and appends a running sum column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `GROUP BY` collapses rows sharing the same grouping value into one summary row per group, changing the analysis level from rows to groups.
- **Option B (Incorrect):** `GROUP BY` reduces (collapses) row count to the number of distinct groups; it does not double rows.
- **Option C (Incorrect):** All customer groups appear unless filtered by `HAVING` or `LIMIT`.
- **Option D (Incorrect):** Preserving individual rows while adding a calculated column describes Window Functions (`OVER`), not `GROUP BY`.

</details>

---

### 12. Question

In an analytical query summarizing orders by customer tier, what is the difference between `COUNT(c.customer_id)` and `COUNT(DISTINCT c.customer_id)`?

- [ ] **A.** `COUNT(c.customer_id)` counts only unique customers, whereas `COUNT(DISTINCT c.customer_id)` counts every order row.
- [ ] **B.** `COUNT(c.customer_id)` counts every matched order row where `customer_id` is non-null (counting repeat customers multiple times), whereas `COUNT(DISTINCT c.customer_id)` counts each unique customer once per group.
- [ ] **C.** Both always return the exact same integer whenever an `INNER JOIN` is used.
- [ ] **D.** `COUNT(DISTINCT c.customer_id)` ignores `GROUP BY` and always returns the grand total across the whole table.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the two expressions.
- **Option B (Correct):** As demonstrated in `Notes.md` and `sql.ipynb` Cells 21–22, joining `orders` to `customers` creates one row per order, so a customer with multiple orders is counted multiple times unless `DISTINCT` is used.
- **Option C (Incorrect):** They differ whenever any customer has placed more than one order in the group (e.g., Gold tier in `sql.ipynb`: 5 vs 2).
- **Option D (Incorrect):** `COUNT(DISTINCT ...)` respects `GROUP BY` and computes unique customers within each group.

</details>

---

### 13. Question

Which statements about `COUNT(*)` versus `COUNT(column_name)` and `NULL` handling are correct? (Select every correct statement.)

- [ ] **A.** `COUNT(*)` counts all rows in a table or group, including rows where some columns contain `NULL`.
- [ ] **B.** `WHERE Document IS NULL` is the proper SQL syntax to find rows with missing values in `Document`.
- [ ] **C.** `WHERE Document = NULL` reliably matches rows whose `Document` column is `NULL`.
- [ ] **D.** `COUNT(DISTINCT Customer_ID)` counts unique non-null customer identifiers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `COUNT(*)` counts rows regardless of `NULL` values inside individual columns.
- **Option B (Correct):** SQL requires `IS NULL` (or `IS NOT NULL`) to test for missing values.
- **Option C (Incorrect):** Comparing with `= NULL` evaluates to `UNKNOWN` (not true) in SQL three-valued logic and returns no rows.
- **Option D (Correct):** `COUNT(DISTINCT col)` counts unique non-null values in `col`.

</details>

---

### 14. Question

What is a SQL Subquery, and in which clauses can subqueries commonly appear according to the course notes? (Select every correct statement.)

- [ ] **A.** A subquery is a complete SQL query nested inside another SQL query whose result is consumed by the outer query.
- [ ] **B.** A subquery can appear inside a `WHERE` clause to supply a threshold or list of matching IDs.
- [ ] **C.** A subquery can appear inside a `FROM` clause to act as a temporary derived table.
- [ ] **D.** A subquery can appear inside a `SELECT` clause to compute an additional scalar column per row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `Pre-Notes.md` defines a subquery as a complete query inside another query where the inner result feeds the outer query.
- **Option B (Correct):** Example: `WHERE Salary > (SELECT AVG(Salary) FROM Employees)` or `WHERE customer_id IN (SELECT ...)`.
- **Option C (Correct):** Example: `FROM (SELECT Customer, SUM(Amount) AS Total_Sales FROM Orders GROUP BY Customer) AS Sales_Table`.
- **Option D (Correct):** Example: `SELECT Customer, Amount, (SELECT AVG(Amount) FROM Orders) AS Average_Order FROM Orders`.

</details>

---

### 15. Question

How does a Window Function using `OVER (PARTITION BY ...)` differ fundamentally from `GROUP BY`?

- [ ] **A.** `PARTITION BY` collapses multiple rows into one summary row per group, while `GROUP BY` keeps every individual row.
- [ ] **B.** `PARTITION BY` performs calculations across related rows while preserving every original row in the output, whereas `GROUP BY` collapses rows into one row per group.
- [ ] **C.** Window functions cannot use aggregate names like `SUM()` or `AVG()`.
- [ ] **D.** Window functions can only be written inside a `WHERE` clause.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the behavior of `GROUP BY` and `PARTITION BY`.
- **Option B (Correct):** As illustrated by the bank statement analogy in `Pre-Notes.md` and `video_summary.md`, `PARTITION BY` creates logical windows without collapsing rows, attaching the window calculation to each original row.
- **Option C (Incorrect):** Aggregate functions like `SUM()`, `AVG()`, and `COUNT()` are routinely used as window functions with `OVER (...)`.
- **Option D (Incorrect):** Window functions are placed in the `SELECT` list (or `ORDER BY`), never directly in `WHERE`.

</details>

---

### 16. Question

Consider four rows with scores `[100, 90, 90, 80]` sorted in descending order. Which ranking outputs correspond to `ROW_NUMBER()`, `RANK()`, and `DENSE_RANK()` respectively?

- [ ] **A.** `ROW_NUMBER`: `1, 2, 3, 4`; `RANK`: `1, 2, 2, 4`; `DENSE_RANK`: `1, 2, 2, 3`
- [ ] **B.** `ROW_NUMBER`: `1, 2, 2, 3`; `RANK`: `1, 2, 3, 4`; `DENSE_RANK`: `1, 2, 2, 4`
- [ ] **C.** `ROW_NUMBER`: `1, 2, 3, 4`; `RANK`: `1, 2, 2, 3`; `DENSE_RANK`: `1, 2, 2, 4`
- [ ] **D.** `ROW_NUMBER`: `1, 2, 2, 4`; `RANK`: `1, 2, 2, 3`; `DENSE_RANK`: `1, 2, 3, 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ROW_NUMBER()` always assigns unique sequential integers (`1, 2, 3, 4`); `RANK()` assigns ties the same rank and skips the next rank (`1, 2, 2, 4`); `DENSE_RANK()` assigns ties the same rank without skipping (`1, 2, 2, 3`).
- **Option B (Incorrect):** Mixes up all three definitions.
- **Option C (Incorrect):** Swaps `RANK()` and `DENSE_RANK()`.
- **Option D (Incorrect):** Assigns tie-aware ranking to `ROW_NUMBER()`, which never produces ties.

</details>

---

### 17. Question

What is a Common Table Expression (CTE), and when is it recommended over a deeply nested subquery?

- [ ] **A.** A CTE is a permanently saved table stored on disk in MySQL Workbench that persists across sessions.
- [ ] **B.** A CTE (`WITH name AS (...)`) is a temporary named result set existing only during query execution, recommended for multi-step logic, readability, and reusing intermediate results.
- [ ] **C.** A CTE replaces `SELECT` completely so queries can run without a `SELECT` or `FROM` clause.
- [ ] **D.** A CTE can only be used in SQLite and fails in MySQL 8+.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A CTE is temporary and exists only for the duration of the single SQL statement.
- **Option B (Correct):** `Pre-Notes.md` defines a CTE as a temporary named result set defined with `WITH ... AS (...)` that breaks complex queries into readable, maintainable logical steps.
- **Option C (Incorrect):** A CTE still contains a `SELECT` query inside `WITH` and is followed by an outer `SELECT` statement.
- **Option D (Incorrect):** CTEs are standard SQL supported in MySQL 8+, PostgreSQL, and SQLite.

</details>

---

### 18. Question

Which statements accurately compare SQLite and MySQL as described in the course materials? (Select every correct statement.)

- [ ] **A.** SQLite is an embedded, lightweight database commonly integrated directly with Python for learning and prototyping.
- [ ] **B.** MySQL runs as a database server used in production and enterprise environments, accessed via tools like MySQL Workbench.
- [ ] **C.** Core SQL concepts such as `SELECT`, `FROM`, `JOIN`, `WHERE`, and `GROUP BY` work almost identically across SQLite and MySQL.
- [ ] **D.** SQLite queries require completely different keywords from MySQL, so `SELECT` and `GROUP BY` do not exist in SQLite.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sql.ipynb` uses `sqlite3` in-memory inside Python (`sqlite3.connect(':memory:')`), matching `Pre-Notes.md`'s description of SQLite as an embedded, lightweight Python-integrated database.
- **Option B (Correct):** MySQL is a client-server database used in production, paired with MySQL Workbench as the graphical client.
- **Option C (Correct):** Both dialects share nearly identical core SQL syntax, with only minor dialect differences.
- **Option D (Incorrect):** `sql.ipynb` executes standard `SELECT`, `INNER JOIN`, `LEFT JOIN`, `WHERE`, `GROUP BY`, and window functions in SQLite.

</details>

---

### 19. Question

In MySQL Workbench, which keyboard shortcut pairs are matched correctly with their actions? (Select every correct statement.)

- [ ] **A.** `Ctrl + Enter` executes the current query under the cursor.
- [ ] **B.** `Ctrl + Shift + Enter` executes the complete SQL script.
- [ ] **C.** `Ctrl + /` comments or uncomments a line.
- [ ] **D.** `Ctrl + Alt + Delete` formats the SQL script using the Workbench Formatter.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Listed in `Pre-Notes.md` under Common Shortcuts (`Ctrl + Enter` → Execute current query).
- **Option B (Correct):** Listed in `Pre-Notes.md` (`Ctrl + Shift + Enter` → Execute complete script).
- **Option C (Correct):** Listed in `Pre-Notes.md` (`Ctrl + /` → Comment line).
- **Option D (Incorrect):** `Ctrl + Alt + Delete` is an OS system interrupt, not a MySQL Workbench SQL formatting shortcut.

</details>

---

### 20. Question

What does the `BETWEEN '2024-01-01' AND '2024-03-31'` predicate do in a `WHERE Order_Date BETWEEN ...` clause?

- [ ] **A.** It excludes both `'2024-01-01'` and `'2024-03-31'` because `BETWEEN` is strictly exclusive.
- [ ] **B.** It checks whether `Order_Date` falls within the specified date range, inclusively covering `'2024-01-01'` through `'2024-03-31'`.
- [ ] **C.** It automatically groups all orders in that quarter into a single summary row.
- [ ] **D.** It deletes all orders outside the first quarter of 2024.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** SQL `BETWEEN` is inclusive of both boundary endpoints (`>= '2024-01-01' AND <= '2024-03-31'`).
- **Option B (Correct):** Pattern 2 in `Pre-Notes.md` uses `BETWEEN '2024-01-01' AND '2024-03-31'` to filter orders placed in Q1 2024.
- **Option C (Incorrect):** `BETWEEN` is a filtering predicate, not a grouping operator.
- **Option D (Incorrect):** A `SELECT ... WHERE` query reads and filters output without modifying stored table data.

</details>

---

### 21. Question

When building a "Top N Records" analytical query (such as the top 5 products by revenue), which combination of SQL features is standard?

- [ ] **A.** `GROUP BY`, `SUM()`, `ORDER BY ... DESC`, and `LIMIT 5`
- [ ] **B.** `WHERE`, `COUNT(*)`, `ORDER BY ... ASC`, and `IS NULL`
- [ ] **C.** `RIGHT JOIN`, `HAVING`, and `BETWEEN` without `GROUP BY`
- [ ] **D.** `SELECT *`, `DISTINCT`, and `LIMIT 5` without `ORDER BY`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pattern 1 in `Pre-Notes.md` combines `GROUP BY Product_Name`, `SUM(Sales) AS Revenue`, `ORDER BY Revenue DESC`, and `LIMIT 5`.
- **Option B (Incorrect):** Ascending sort (`ASC`) returns the lowest values rather than the top records, and `IS NULL` is for missing values.
- **Option C (Incorrect):** `HAVING` requires grouping, and `RIGHT JOIN` / `BETWEEN` do not rank top records.
- **Option D (Incorrect):** Without `ORDER BY` and aggregation, `LIMIT 5` simply returns 5 arbitrary rows.

</details>

---

### 22. Question

Which statements correctly describe SQL `AS` aliases for columns and tables? (Select every correct statement.)

- [ ] **A.** Column aliases (`SUM(o.amount) AS total_revenue`) rename output columns for clarity.
- [ ] **B.** Table aliases (`FROM orders o INNER JOIN customers c ...`) keep multi-table queries concise and readable.
- [ ] **C.** Table aliases permanently rename the underlying tables inside the database schema.
- [ ] **D.** Consistent casing (e.g., uppercase SQL keywords) is a readability convention rather than a strict syntax requirement across standard SQL keywords.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `AS` assigns readable names to computed columns or existing columns in the result set.
- **Option B (Correct):** Short aliases like `o`, `c`, `p` simplify column qualification (`o.customer_id = c.customer_id`) in multi-table joins.
- **Option C (Incorrect):** Aliases apply only within the scope of that single query.
- **Option D (Correct):** As noted in `Notes.md`, SQL keyword casing is a convention (not a strict syntax rule), though staying consistent within a query is good practice.

</details>

---

### 23. Question

Suppose a `LEFT JOIN` output displays many `NULL` values in the right table's columns. Before assuming your query is buggy, which valid reasons could explain those `NULL`s? (Select every correct statement.)

- [ ] **A.** Those left-table entities genuinely have no corresponding records in the right table (e.g., customers who never placed an order).
- [ ] **B.** The right table actually stores `NULL` values inside its columns for matched rows.
- [ ] **C.** `LEFT JOIN` always converts every `INNER JOIN` column into `NULL` whenever `ORDER BY` is omitted.
- [ ] **D.** A `LEFT JOIN` intentionally preserves unmatched left rows by padding missing right-table fields with `NULL`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Genuine absence of matching records (Spot the Error #4 in `Pre-Notes.md`) is the most common reason for `NULL`s in a `LEFT JOIN`.
- **Option B (Correct):** Even when a join key matches, if the right table itself has `NULL` in a non-key attribute, those `NULL`s appear in the output.
- **Option C (Incorrect):** `ORDER BY` has no effect on whether join columns become `NULL`.
- **Option D (Correct):** Padding missing right-table columns with `NULL` is the defining mechanism of `LEFT JOIN`.

</details>

---

### 24. Question

According to the "Thinking Like an Analyst" workflow, what should you do *before* typing SQL keywords for a business request?

- [ ] **A.** Immediately write `SELECT *` and join every table in the database.
- [ ] **B.** Clarify the business question and determine which tables are needed, whether row/group filtering, joins, aggregation, ranking, or subqueries/CTEs are required.
- [ ] **C.** Memorize the exact byte size of every column in MySQL Workbench.
- [ ] **D.** Export all tables to CSV and compute sums manually in Python before writing `FROM`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Writing blind `SELECT *` joins across all tables causes unnecessary complexity and errors.
- **Option B (Correct):** `Pre-Notes.md` emphasizes "business thinking before SQL syntax": identify the required tables, filtering, joins, grouping, aggregation, and ranking first.
- **Option C (Incorrect):** Column byte sizes are irrelevant to formulating analytical query logic.
- **Option D (Incorrect):** The goal of SQL is to query directly inside the database without manual CSV exports first.

</details>

---

### 25. Question

A business question asks: "Find the top 5 cities by revenue during the last quarter, considering only completed orders." Given tables `Customers`, `Orders`, and `Payments`, in what exact clause sequence should the SQL query be structured?

- [ ] **A.** `SELECT` → `FROM` → `JOIN` → `WHERE` → `GROUP BY` → `ORDER BY` → `LIMIT`
- [ ] **B.** `FROM` → `WHERE` → `SELECT` → `GROUP BY` → `LIMIT` → `ORDER BY`
- [ ] **C.** `SELECT` → `FROM` → `HAVING` → `JOIN` → `WHERE` → `LIMIT`
- [ ] **D.** `SELECT` → `GROUP BY` → `FROM` → `JOIN` → `WHERE` → `ORDER BY`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Planning Ahead Exercise #5 in `Pre-Notes.md` follows the exact SQL clause writing order: `SELECT` city & `SUM(revenue)`, `FROM` `Orders`, `JOIN` `Customers` (and `Payments` if needed), `WHERE` completed status & last-quarter date filter, `GROUP BY` city, `ORDER BY` revenue `DESC`, `LIMIT 5`.
- **Option B (Incorrect):** Uses logical execution order (`FROM` first) and places `LIMIT` before `ORDER BY`, which is invalid SQL syntax.
- **Option C (Incorrect):** Places `HAVING` before `JOIN` and `WHERE`, violating SQL syntax order.
- **Option D (Incorrect):** Places `GROUP BY` before `FROM`, which is syntactically invalid.

</details>

### 26. Question

In the `Pre-Notes.md` MySQL Workbench workflow diagram, what happens immediately after you write and execute a SQL query?

- [ ] **A.** You delete the database schema and re-import CSV files.
- [ ] **B.** You review the results, modify the query if needed, and save the SQL script.
- [ ] **C.** MySQL Workbench automatically converts the script into a Jupyter Notebook.
- [ ] **D.** The database server shuts down until the next query is typed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Querying does not delete schemas or require re-importing CSVs.
- **Option B (Correct):** The Typical Workflow in `Pre-Notes.md` flows: Open MySQL Workbench → Connect to Database → Write SQL Query → Execute Query → Review Results → Modify Query if Needed → Save Script.
- **Option C (Incorrect):** MySQL Workbench saves `.sql` scripts, not `.ipynb` notebooks.
- **Option D (Incorrect):** The MySQL server remains running across queries during your connection session.

</details>

---

### 27. Question

Which statements describe valid use cases for placing a subquery inside the `FROM` clause? (Select every correct statement.)

- [ ] **A.** Treating an aggregated intermediate result (such as total sales per customer) as a temporary derived table for an outer query.
- [ ] **B.** Computing per-customer totals first and then sorting or ranking those aggregated results in an outer query.
- [ ] **C.** Replacing the need to give the query any `SELECT` keyword at all.
- [ ] **D.** Allowing an outer query to filter or order by a computed alias defined inside the inner `SELECT`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `Pre-Notes.md` shows `FROM (SELECT Customer, SUM(Amount) AS Total_Sales FROM Orders GROUP BY Customer) AS Sales_Table`, where the grouped result behaves like a table.
- **Option B (Correct):** `sql.ipynb` Cell 31 wraps `GROUP BY c.city, c.name` inside a `FROM (...) ranked` subquery and sorts the outer result by `city, city_total DESC`.
- **Option C (Incorrect):** Both the inner subquery and the outer query require `SELECT`.
- **Option D (Correct):** Aliases like `city_total` created inside the `FROM` subquery can be selected, filtered, or sorted directly in the outer query.

</details>

---

### 28. Question

```sql
SELECT
    Customer,
    Amount,
    (SELECT AVG(Amount) FROM Orders) AS Average_Order
FROM Orders;
```

What does the subquery inside the `SELECT` clause accomplish here?

- [ ] **A.** It collapses all rows in `Orders` into a single average row.
- [ ] **B.** It displays every individual order row alongside a column showing the overall average order amount across all orders.
- [ ] **C.** It filters out orders whose `Amount` is below the average.
- [ ] **D.** It throws an error because subqueries are forbidden inside `SELECT`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because there is no `GROUP BY` on the outer query, every row in `Orders` is preserved.
- **Option B (Correct):** As shown in `Pre-Notes.md` ("Subquery inside SELECT"), a scalar subquery in `SELECT` computes one summary value and attaches it as an extra column on every output row.
- **Option C (Incorrect):** Filtering requires a `WHERE` clause; there is no `WHERE` here.
- **Option D (Incorrect):** Scalar subqueries returning a single value are completely valid inside `SELECT`.

</details>

---

### 29. Question

When choosing between a Subquery and a Common Table Expression (CTE), which recommendations match the course guidelines? (Select every correct statement.)

- [ ] **A.** Use a subquery for a simple, single comparison such as `WHERE Salary > (SELECT AVG(Salary) FROM Employees)`.
- [ ] **B.** Use a CTE when a query involves multiple logical steps that benefit from clear, top-to-bottom readability.
- [ ] **C.** Use a CTE when the same intermediate calculation needs to be referenced multiple times or shared across a team.
- [ ] **D.** Always avoid CTEs in production because they execute slower and make debugging impossible.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Pre-Notes.md` recommends subqueries for simple calculations and single comparisons.
- **Option B (Correct):** CTEs divide multi-step logic into named, readable blocks.
- **Option C (Correct):** CTEs allow reusing an intermediate named result set and simplify maintenance when multiple developers work on a script.
- **Option D (Incorrect):** CTEs are specifically praised in `Pre-Notes.md` for improving debugging and maintainability.

</details>

---

### 30. Question

What happens when you write `SUM(amount) OVER ()` with empty parentheses inside `OVER`?

- [ ] **A.** SQL raises a syntax error because `PARTITION BY` is mandatory inside `OVER()`.
- [ ] **B.** The window spans the entire filtered result set as one single window, returning the grand total on every row without collapsing rows.
- [ ] **C.** It behaves identically to `GROUP BY amount` and collapses rows by distinct amounts.
- [ ] **D.** It returns `NULL` for every row except the last row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both `PARTITION BY` and `ORDER BY` inside `OVER()` are optional.
- **Option B (Correct):** As demonstrated in `sql.ipynb` Cell 35 (`SUM(amount) OVER () AS grand_total`), an empty `OVER()` treats all rows in the query result as a single window and displays the grand total (`167600.0`) on every row.
- **Option C (Incorrect):** Window functions never collapse rows.
- **Option D (Incorrect):** Every row receives the full window sum.

</details>

---

### 31. Question

In a window function `SUM(Amount) OVER (PARTITION BY Customer ORDER BY Order_Date)`, how does adding `ORDER BY Order_Date` change the calculation compared to `SUM(Amount) OVER (PARTITION BY Customer)`?

- [ ] **A.** With `ORDER BY Order_Date`, it computes a cumulative running total per customer ordered chronologically, whereas without `ORDER BY`, it returns each customer's overall total on every row of that customer.
- [ ] **B.** Adding `ORDER BY Order_Date` forces `GROUP BY` to collapse all rows for each customer into one row.
- [ ] **C.** Without `ORDER BY Order_Date`, `SUM()` returns the count of rows instead of the sum of `Amount`.
- [ ] **D.** Both queries always produce identical numbers on every row even when a customer has multiple orders on different dates.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `Pre-Notes.md`, `SUM(Amount) OVER (PARTITION BY Customer ORDER BY Order_Date)` produces a running total (`500 → 1200 → 1500` for Aman), whereas `SUM(amount) OVER (PARTITION BY customer_id)` in `sql.ipynb` Cell 35 (without `ORDER BY`) produces the customer's full partition total (`77800.0` on all three rows of `C1`).
- **Option B (Incorrect):** Neither form collapses rows.
- **Option C (Incorrect):** `SUM()` always sums values; only `COUNT()` counts rows.
- **Option D (Incorrect):** For a customer with multiple orders on distinct dates, the running total changes row by row whereas the un-ordered partition total stays constant across that customer's rows.

</details>

---

### 32. Question

Which of the following are valid real-world business applications of Window Functions highlighted in the course? (Select every correct statement.)

- [ ] **A.** Computing running sales totals and monthly revenue tracking while keeping individual transactions visible.
- [ ] **B.** Creating employee salary rankings and leaderboards with `RANK()` or `DENSE_RANK()`.
- [ ] **C.** Calculating moving averages with `AVG() OVER (...)` for trend analysis.
- [ ] **D.** Permanently dropping unused columns from a MySQL database table.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Running sales totals and monthly revenue tracking are core applications listed in `Pre-Notes.md`.
- **Option B (Correct):** Employee rankings and leaderboards use `RANK()`, `DENSE_RANK()`, and `ROW_NUMBER()`.
- **Option C (Correct):** Moving averages using `AVG() OVER()` support trend analysis in BI dashboards.
- **Option D (Incorrect):** Dropping columns is a DDL (`ALTER TABLE`) operation, unrelated to window functions.

</details>

---

### 33. Question

Look at this analytical question: "Which products have never been sold?" Assuming tables `products(product_id, product_name)` and `orders(order_id, product_id)`, which SQL pattern answers this accurately?

- [ ] **A.** `FROM products p INNER JOIN orders o ON p.product_id = o.product_id WHERE o.order_id IS NULL`
- [ ] **B.** `FROM products p LEFT JOIN orders o ON p.product_id = o.product_id WHERE o.order_id IS NULL`
- [ ] **C.** `FROM orders o LEFT JOIN products p ON o.product_id = p.product_id WHERE p.product_id IS NOT NULL`
- [ ] **D.** `FROM products p RIGHT JOIN orders o ON p.product_id = o.product_id WHERE o.order_id IS NULL`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `INNER JOIN` drops unsold products before `WHERE` runs, so `o.order_id IS NULL` will match nothing.
- **Option B (Correct):** `products LEFT JOIN orders` preserves every product; any product with zero orders has `NULL` for `o.order_id`, which `WHERE o.order_id IS NULL` isolates.
- **Option C (Incorrect):** Starting from `orders` only inspects products that *were* ordered, missing unsold products entirely.
- **Option D (Incorrect):** `products RIGHT JOIN orders` keeps all `orders`, not all `products`, so `o.order_id` is never `NULL` for valid orders.

</details>

---

### 34. Question

Why does `Pre-Notes.md` note that joining unrelated columns (for instance, matching `Orders.Amount` to `Customers.Customer_ID`) produces invalid results even if both columns happen to be integers?

- [ ] **A.** SQL refuses to compare two numeric columns from different tables under any circumstance.
- [ ] **B.** A `JOIN` should match columns that represent the same logical entity (Primary Key to Foreign Key); matching coincidental numeric values pairs unrelated records.
- [ ] **C.** `ON` clauses only accept text columns and fail on integer columns.
- [ ] **D.** Joining non-key integer columns automatically triggers a `FULL OUTER JOIN`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** SQL syntactically permits comparing compatible data types in `ON`, even if logically nonsensical.
- **Option B (Correct):** `Pre-Notes.md` states under Important Rule: a `JOIN` must match columns representing the same entity (Primary Keys and Foreign Keys), otherwise unrelated records get falsely paired.
- **Option C (Incorrect):** `ON` works on integers, strings, and other comparable types.
- **Option D (Incorrect):** Join type is determined by the join keyword (`INNER`, `LEFT`, `RIGHT`), not column semantics.

</details>

---

### 35. Question

Which statements accurately summarize the "SQL Analyst Cheat Sheet" mapping between business needs and SQL features? (Select every correct statement.)

- [ ] **A.** Use `WHERE` to filter individual rows before grouping, and `HAVING` to filter aggregated groups.
- [ ] **B.** Use `JOIN` to combine related tables and `GROUP BY` to form summary buckets.
- [ ] **C.** Use `SUM()`, `AVG()`, and `COUNT()` for aggregate calculations, and Window Functions for running calculations without row collapse.
- [ ] **D.** Use `LIMIT` to define the primary key of a table.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Matches the cheat sheet in `Pre-Notes.md`: `WHERE` = filter rows, `HAVING` = filter groups.
- **Option B (Correct):** `JOIN` = combine tables, `GROUP BY` = create groups.
- **Option C (Correct):** Aggregates summarize groups; Window Functions perform running/partitioned calculations while retaining all rows.
- **Option D (Incorrect):** `LIMIT` restricts the number of returned output rows; it does not define keys.

</details>

---

### 36. Question

In the `Notes.md` and `video_summary.md` schema (`orders`, `customers`, `products`), why does the "All completed orders with customer name and product name" query use two `INNER JOIN`s instead of `LEFT JOIN`s?

- [ ] **A.** Because SQLite does not support chaining two `LEFT JOIN`s in one query.
- [ ] **B.** Because every valid completed order should have a valid matching customer and product, and `INNER JOIN` returns only matched rows across all three tables.
- [ ] **C.** Because `LEFT JOIN` cannot filter on `o.status = 'completed'`.
- [ ] **D.** Because `INNER JOIN` automatically aggregates `amount` by `product_name`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Multiple `LEFT JOIN`s can be chained in both SQLite and MySQL.
- **Option B (Correct):** `Notes.md` explains that `INNER JOIN` is the right choice for "match everything" questions where every completed order should reference a valid customer and product (whereas `LEFT JOIN` would retain orphaned orders with `NULL`s).
- **Option C (Incorrect):** `WHERE o.status = 'completed'` works with both `INNER JOIN` and `LEFT JOIN`.
- **Option D (Incorrect):** `INNER JOIN` combines columns row-by-row; it performs no aggregation.

</details>

---

### 37. Question

```sql
SELECT o.order_id, c.name AS customer_name, p.product_name
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'completed';
```

Suppose order `O9` exists in `orders` with `status = 'completed'` and `customer_id = 'C99'`, where `'C99'` does NOT exist in `customers`. What happens to `O9` in the query above?

- [ ] **A.** `O9` appears in the output with `customer_name` set to `NULL`.
- [ ] **B.** `O9` is silently dropped from the output because `INNER JOIN customers` finds no match for `'C99'`.
- [ ] **C.** SQL automatically inserts a new `'C99'` row into `customers`.
- [ ] **D.** The entire query fails with a runtime syntax error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Keeping an unmatched left-side row with `NULL` occurs with `LEFT JOIN`, not `INNER JOIN`.
- **Option B (Correct):** `Notes.md` explicitly warns: "if a customer or product were missing, an inner join would silently drop that order. A left join would keep it and show `NULL` instead."
- **Option C (Incorrect):** `SELECT` queries never insert rows into tables.
- **Option D (Incorrect):** Unmatched join keys in `INNER JOIN` simply exclude those rows; no error is raised.

</details>

---

### 38. Question

Your manager asks: "Show total revenue, average order value, and unique customer count per tier, considering only completed orders." Which SQL features are essential to prevent overcounting customers and including cancelled orders? (Select every correct statement.)

- [ ] **A.** `WHERE o.status = 'completed'` to exclude cancelled orders before grouping.
- [ ] **B.** `GROUP BY c.tier` to produce one summary row per customer tier.
- [ ] **C.** `COUNT(DISTINCT c.customer_id)` so repeat buyers are counted once per tier rather than once per order.
- [ ] **D.** `HAVING o.status = 'completed'` without including `o.status` in `GROUP BY` or an aggregate.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `WHERE o.status = 'completed'` removes cancelled orders at the row level before aggregation.
- **Option B (Correct):** Grouping by `c.tier` aggregates revenue and counts per tier (`Gold`, `Silver`, `Bronze`).
- **Option C (Correct):** `COUNT(DISTINCT c.customer_id)` ensures customers with multiple orders (like `C1` and `C3` in Gold) are counted once each instead of 5 times.
- **Option D (Incorrect):** Filtering an ungrouped row-level attribute like `o.status` belongs in `WHERE`, not `HAVING`.

</details>

---

### 39. Question

In `video_summary.md`, why does the lecture recommend using `WHERE column IN (SELECT ...)` only selectively and preferring `JOIN`s when combining multi-table data?

- [ ] **A.** `WHERE column IN (SELECT ...)` is generally slower than `JOIN`s and only lets you filter on a key without pulling columns from the inner table into `SELECT`.
- [ ] **B.** `IN (SELECT ...)` can only return numeric values and crashes on text IDs like `'C1'`.
- [ ] **C.** `JOIN`s can only join two tables, whereas `IN` joins ten tables.
- [ ] **D.** `IN (SELECT ...)` automatically deletes duplicate rows from the outer table.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `video_summary.md` explicitly states under Important Notes: "Can use `WHERE column IN (SELECT ...)` as an alternative to joins, though joins are generally faster." Additionally, a `WHERE IN` subquery cannot expose columns from the inner table in the outer `SELECT`.
- **Option B (Incorrect):** `sql.ipynb` Cell 28 successfully runs `WHERE customer_id IN (SELECT customer_id FROM customers WHERE tier='Gold')` with text IDs `'C1'`, `'C3'`.
- **Option C (Incorrect):** Multi-table `JOIN`s can chain many tables together.
- **Option D (Incorrect):** `SELECT ... WHERE IN` never modifies stored table rows.

</details>

---

### 40. Question

In `video_summary.md`, which Query Execution Best Practices are explicitly recommended? (Select every correct statement.)

- [ ] **A.** Specify short table aliases (e.g., `FROM orders o`) to keep queries readable.
- [ ] **B.** Use `WHERE` clauses to filter rows before grouping for better performance.
- [ ] **C.** Verify primary/foreign keys match correctly before joining tables.
- [ ] **D.** Test queries with `LIMIT` or smaller datasets first to verify logic.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Listed in `video_summary.md` best practices (`FROM orders O`).
- **Option B (Correct):** Filtering with `WHERE` prior to `GROUP BY` reduces the rows that need to be grouped and aggregated.
- **Option C (Correct):** Verifying join keys prevents mismatched joins or accidental row multiplication.
- **Option D (Correct):** Testing with `LIMIT` or small datasets verifies query logic before running expensive scans.

</details>

---

### 41. Question

A colleague writes two queries to find customers who placed NO completed orders. Query 1 puts `o.status = 'completed'` inside `ON`, while Query 2 puts `o.status = 'completed'` inside `WHERE`:

```sql
-- Query 1
SELECT c.customer_id
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id AND o.status = 'completed'
WHERE o.order_id IS NULL;

-- Query 2
SELECT c.customer_id
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.status = 'completed' AND o.order_id IS NULL;
```

If customer `C2` has one `completed` order and one `cancelled` order, and customer `C5` has ONLY a `cancelled` order (zero completed orders), what does Query 2 return for `C5`?

- [ ] **A.** Query 2 returns `C5`, matching Query 1.
- [ ] **B.** Query 2 returns zero rows (dropping `C5`) because filtering `o.status = 'completed'` in `WHERE` eliminates the `NULL`-padded unmatched rows and turns the join behavior into an inner-like filter on `o.status`.
- [ ] **C.** Query 2 returns both `C2` and `C5`.
- [ ] **D.** Query 2 raises a syntax error because `AND` cannot combine `=` and `IS NULL`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Query 1 preserves `C5` (whose `cancelled` order fails the `ON` condition, producing a `NULL`-padded row where `o.order_id IS NULL` is true), whereas Query 2 rejects `C5`.
- **Option B (Correct):** In Query 2, `C5` matches the cancelled order so `o.status = 'cancelled'` (fails `o.status = 'completed'`) and `o.order_id` is non-null (fails `IS NULL`). Even for a customer with zero orders at all, `o.status` would be `NULL`, failing `o.status = 'completed'`. Thus Query 2 always returns 0 rows!
- **Option C (Incorrect):** Neither `C2` nor `C5` satisfies both `o.status = 'completed'` and `o.order_id IS NULL` simultaneously.
- **Option D (Incorrect):** Combining conditions with `AND` in `WHERE` is syntactically valid.

</details>

---

### 42. Question

Suppose you want to display every order along with the percentage of that customer's total spend that the order represents (`amount / customer_total * 100`). Why is a Window Function (`SUM(amount) OVER (PARTITION BY customer_id)`) ideal here instead of `GROUP BY customer_id`?

- [ ] **A.** Because `GROUP BY` cannot compute `SUM(amount)`.
- [ ] **B.** Because `GROUP BY` collapses individual orders into one row per customer, hiding each order's `amount`, whereas `SUM(amount) OVER (PARTITION BY customer_id)` keeps every order row alongside the customer's total.
- [ ] **C.** Because `GROUP BY` does not allow arithmetic division (`/`) in `SELECT`.
- [ ] **D.** Because Window Functions automatically exclude cancelled orders without needing `WHERE`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `GROUP BY` computes `SUM(amount)` routinely.
- **Option B (Correct):** Calculating an order's share of customer spend requires both the individual row's `amount` and the customer's partition total on the same row, which Window Functions preserve without collapsing rows.
- **Option C (Incorrect):** Arithmetic in `SELECT` works with `GROUP BY` too (e.g., `SUM(a) / COUNT(*)`), provided columns are grouped or aggregated.
- **Option D (Incorrect):** Window Functions still include all rows passing `WHERE`; filtering cancelled orders still requires `WHERE`.

</details>

---

### 43. Question

An analyst runs the following query in MySQL 8+ and gets an error:

```sql
SELECT order_id, customer_id, amount
FROM orders
WHERE RANK() OVER (ORDER BY amount DESC) <= 3;
```

Why does this query fail, and how should it be fixed?

- [ ] **A.** `RANK()` does not accept `ORDER BY` inside `OVER()`; replace `RANK()` with `GROUP BY`.
- [ ] **B.** Window functions cannot be used directly in `WHERE`; compute `RANK() OVER (...) AS rnk` inside a CTE or subquery first, then filter `WHERE rnk <= 3` in the outer query.
- [ ] **C.** `<= 3` is invalid in SQL; it must be written as `BETWEEN 1 AND 3`.
- [ ] **D.** `ORDER BY amount DESC` must be placed at the very end of the query, not inside `OVER()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Ranking functions like `RANK()` specifically require `ORDER BY` inside `OVER()`.
- **Option B (Correct):** Because `WHERE` executes before window functions are evaluated, placing a window function inside `WHERE` raises an error. Wrapping it in a CTE (`WITH ranked AS (...)`) or `FROM (...)` subquery and filtering in the outer `WHERE` solves it cleanly.
- **Option C (Incorrect):** `<= 3` is completely valid SQL comparison syntax.
- **Option D (Incorrect):** `ORDER BY` inside `OVER()` is required to define the ranking order.

</details>

---

### 44. Question

You need to find the single highest-spending customer in each city. Suppose two customers in Mumbai tie for the exact same highest total spending. Which ranking approach ensures BOTH tied top customers in Mumbai are returned?

- [ ] **A.** Using `ROW_NUMBER() OVER (PARTITION BY city ORDER BY city_total DESC)` and filtering `= 1`.
- [ ] **B.** Using `RANK() OVER (PARTITION BY city ORDER BY city_total DESC)` (or `DENSE_RANK()`) and filtering `= 1`.
- [ ] **C.** Using `LIMIT 1` at the end of the `GROUP BY city, name` query without `PARTITION BY`.
- [ ] **D.** Using `ORDER BY city_total ASC LIMIT 2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ROW_NUMBER()` breaks ties arbitrarily (`1, 2`), so filtering `= 1` would drop one of the tied top customers.
- **Option B (Correct):** Both `RANK()` and `DENSE_RANK()` assign `1` to every tied highest-spending customer within each `city` partition, so filtering `= 1` returns all tied winners.
- **Option C (Incorrect):** `LIMIT 1` returns only 1 row across the entire table (not per city) and drops ties.
- **Option D (Incorrect):** `ASC` sorts lowest spenders first, and `LIMIT 2` does not operate per city.

</details>

---

### 45. Question

Which of the following queries correctly answers: "Find all completed orders whose amount is strictly greater than the average amount of ALL orders (both completed and cancelled)"?

- [ ] **A.**
```sql
SELECT order_id, amount
FROM orders
WHERE status = 'completed'
  AND amount > (SELECT AVG(amount) FROM orders);
```
- [ ] **B.**
```sql
SELECT order_id, amount
FROM orders
WHERE status = 'completed'
  AND amount > (SELECT AVG(amount) FROM orders WHERE status = 'completed');
```
- [ ] **C.**
```sql
SELECT order_id, amount
FROM orders
HAVING status = 'completed' AND amount > AVG(amount);
```
- [ ] **D.**
```sql
SELECT order_id, AVG(amount)
FROM orders
WHERE status = 'completed'
GROUP BY order_id;
```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The outer `WHERE` restricts output rows to `status = 'completed'`, while the inner subquery computes `AVG(amount)` across all rows in `orders` (both completed and cancelled).
- **Option B (Incorrect):** Restricting the inner subquery to `WHERE status = 'completed'` computes the average of completed orders only, rather than all orders.
- **Option C (Incorrect):** Uses `HAVING` without `GROUP BY` and compares an unaggregated row column `amount` against `AVG(amount)`.
- **Option D (Incorrect):** Simply outputs each completed order's own amount as `AVG(amount)` without comparing against the overall average.

</details>

---

### 46. Question

In `Notes.md`, the `customers` table has `(customer_id, name, city, tier)` and `orders` has `(order_id, customer_id, product_id, amount, status, order_date)`. Which scenarios require joining `customers` and `orders`? (Select every correct statement.)

- [ ] **A.** Finding total revenue per customer `tier`.
- [ ] **B.** Listing `order_id` and `amount` for orders with `amount > 10000`.
- [ ] **C.** Finding customers who have placed zero orders.
- [ ] **D.** Identifying the top-spending customer in each `city`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `tier` lives in `customers` while `amount` lives in `orders`, requiring a join.
- **Option B (Incorrect):** Both `order_id` and `amount` reside in `orders`, so no join is needed.
- **Option C (Correct):** Requires `customers LEFT JOIN orders` to detect customers with `o.order_id IS NULL`.
- **Option D (Correct):** `city` and `name` are in `customers` while `amount` is in `orders`, requiring a join.

</details>

---

### 47. Question

Suppose an analyst wants to list every `product_name` and the total completed revenue generated by that product, INCLUDING products that have never been sold (showing `0` or `NULL` revenue). Which query structure achieves this?

- [ ] **A.**
```sql
SELECT p.product_name, SUM(o.amount) AS revenue
FROM products p
INNER JOIN orders o ON p.product_id = o.product_id
WHERE o.status = 'completed'
GROUP BY p.product_name;
```
- [ ] **B.**
```sql
SELECT p.product_name, SUM(o.amount) AS revenue
FROM products p
LEFT JOIN orders o
    ON p.product_id = o.product_id AND o.status = 'completed'
GROUP BY p.product_name;
```
- [ ] **C.**
```sql
SELECT p.product_name, SUM(o.amount) AS revenue
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id
WHERE o.status = 'completed'
GROUP BY p.product_name;
```
- [ ] **D.**
```sql
SELECT p.product_name, SUM(o.amount) AS revenue
FROM orders o
LEFT JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'completed'
GROUP BY p.product_name;
```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `INNER JOIN` drops products with zero matching completed orders.
- **Option B (Correct):** Keeping `products` on the left and placing `o.status = 'completed'` inside the `ON` clause preserves every product (even those with zero completed orders, giving `NULL` for `SUM(o.amount)`).
- **Option C (Incorrect):** Putting `WHERE o.status = 'completed'` in the `WHERE` clause filters out `NULL`-padded rows for unsold products, effectively turning the `LEFT JOIN` into an `INNER JOIN`.
- **Option D (Incorrect):** Starting from `orders` omits products that never appeared in `orders`.

</details>

---

### 48. Question

Which statements about `ORDER BY` behavior in SQL are accurate? (Select every correct statement.)

- [ ] **A.** You can sort by multiple columns, such as `ORDER BY city ASC, city_total DESC`, where ties in `city` are broken by `city_total` descending.
- [ ] **B.** `ORDER BY` defaults to ascending order (`ASC`) if neither `ASC` nor `DESC` is specified.
- [ ] **C.** `ORDER BY` can reference a column alias defined in the `SELECT` clause (for example, `ORDER BY total_revenue DESC`).
- [ ] **D.** `ORDER BY` is mandatory in every `SELECT` query; otherwise SQL raises a syntax error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sql.ipynb` Cell 31 uses `ORDER BY city, city_total DESC`, sorting alphabetically by `city` ascending and breaking ties by `city_total` descending.
- **Option B (Correct):** `ASC` is SQL's default sort direction.
- **Option C (Correct):** Because `ORDER BY` executes after `SELECT` projection in logical execution, column aliases like `total_revenue` or `Revenue` (`Pre-Notes.md` Pattern 1) can be used in `ORDER BY`.
- **Option D (Incorrect):** `ORDER BY` is optional.

</details>

---

### 49. Question

In a MySQL database, an analyst needs a list of ALL customers and ALL orders, including any hypothetical orphaned orders whose `customer_id` is missing from `customers` AND any customers who have never placed an order. Since MySQL does NOT support `FULL OUTER JOIN`, how should they write it?

- [ ] **A.** Use `INNER JOIN` followed by `GROUP BY customer_id`.
- [ ] **B.** Combine a `LEFT JOIN` (from `customers` to `orders`) with a `RIGHT JOIN` (from `customers` to `orders`) using `UNION`.
- [ ] **C.** Use `CROSS JOIN` with `WHERE c.customer_id = o.customer_id`.
- [ ] **D.** Replace `FULL OUTER JOIN` with `PARTITION BY customer_id`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `INNER JOIN` drops both unmatched customers and unmatched orders.
- **Option B (Correct):** `Pre-Notes.md` explicitly states that MySQL simulates `FULL OUTER JOIN` using `LEFT JOIN` + `UNION` + `RIGHT JOIN`.
- **Option C (Incorrect):** `CROSS JOIN` filtered by `c.customer_id = o.customer_id` behaves like an `INNER JOIN`, dropping unmatched rows on both sides.
- **Option D (Incorrect):** `PARTITION BY` is a window clause, not a table join.

</details>

---

### 50. Question

An analyst needs to filter out cities whose total completed revenue is ₹50,000 or less, and also exclude cancelled orders before summing. Which combination of filtering clauses is correct?

- [ ] **A.** `WHERE o.status = 'completed'` and `HAVING SUM(o.amount) > 50000`
- [ ] **B.** `WHERE SUM(o.amount) > 50000` and `HAVING o.status = 'completed'`
- [ ] **C.** `HAVING o.status = 'completed' AND SUM(o.amount) > 50000` (without `WHERE`)
- [ ] **D.** `WHERE o.status = 'completed' AND SUM(o.amount) > 50000` (without `HAVING`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Row-level filtering (`o.status = 'completed'`) belongs in `WHERE` before grouping, and group-level filtering (`SUM(o.amount) > 50000`) belongs in `HAVING` after `GROUP BY c.city`.
- **Option B (Incorrect):** Aggregates (`SUM()`) cannot appear in `WHERE`.
- **Option C (Incorrect):** `o.status` is neither in `GROUP BY` nor aggregated, so filtering it in `HAVING` is invalid in standard SQL / MySQL `ONLY_FULL_GROUP_BY` and misses pre-group filtering.
- **Option D (Incorrect):** `SUM(o.amount)` cannot appear in `WHERE`.

</details>

### 51. Question

In an e-commerce schema with `orders`, `customers`, and `products`, a teammate reports that after joining `orders` to `customers`, the sum of `o.amount` doubled compared to `SELECT SUM(amount) FROM orders`. What is the most plausible data-integrity cause?

- [ ] **A.** `customers` contains duplicate rows for the same `customer_id` (so `customer_id` is not unique), causing each order to match multiple customer rows.
- [ ] **B.** `INNER JOIN` always multiplies every numeric column by 2.
- [ ] **C.** `SUM(o.amount)` automatically adds `unit_price` from `products` even when `products` is not joined.
- [ ] **D.** `customer_id` was aliased as `c` instead of `cust`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted in `Notes.md` and `video_summary.md`, primary keys like `customer_id` in `customers` must be unique to ensure clean one-to-many matching; duplicate join keys in the lookup table duplicate order rows and inflate sums.
- **Option B (Incorrect):** `INNER JOIN` does not alter column values; it only multiplies rows when the join key has duplicates.
- **Option C (Incorrect):** Unreferenced tables have no effect on `SUM(o.amount)`.
- **Option D (Incorrect):** Alias naming has no effect on arithmetic totals.

</details>

---

### 52. Question

Which edge cases can cause `AVG(amount)` to produce misleading business numbers if you do not inspect or filter the data first? (Select every correct statement.)

- [ ] **A.** Including `cancelled` orders alongside `completed` orders when computing average completed order value.
- [ ] **B.** Ignoring `NULL` values in `amount`, because `AVG(amount)` skips `NULL`s in the denominator (`SUM / COUNT(amount)`), whereas `SUM(amount) / COUNT(*)` divides by all rows including `NULL`s.
- [ ] **C.** Joining a table with duplicate key rows before calling `AVG(amount)`.
- [ ] **D.** Using `AS avg_order_value` to rename the output column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cancelled orders (like `O5` for `65000` in `sql.ipynb`) distort revenue metrics unless filtered by `WHERE status = 'completed'`.
- **Option B (Correct):** Standard SQL `AVG(col)` ignores `NULL`s, which differs from treating `NULL` as `0` in `SUM(col) / COUNT(*)`.
- **Option C (Correct):** Duplicate rows from a bad join weight duplicated orders more heavily in the average.
- **Option D (Incorrect):** Column aliasing only renames the header; it never changes calculations.

</details>

---

### 53. Question

In `Pre-Notes.md`, the `Orders` table has `Order_Date` values. Suppose a table stores `Order_Date` as `'2024-01-15 14:30:00'` (DATETIME) instead of `'2024-01-15'` (DATE). What edge case occurs with `WHERE Order_Date BETWEEN '2024-01-01' AND '2024-03-31'`?

- [ ] **A.** Orders placed on `'2024-03-31'` at `'10:00:00'` are excluded because `'2024-03-31'` defaults to midnight `'2024-03-31 00:00:00'`, which is earlier than `'2024-03-31 10:00:00'`.
- [ ] **B.** All orders in January and February are automatically excluded.
- [ ] **C.** SQL converts `DATETIME` columns into `NULL` whenever `BETWEEN` is used.
- [ ] **D.** `BETWEEN` automatically rounds timestamps up to `'2024-04-01'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A classic date-range edge case: `'2024-03-31'` compares as `'2024-03-31 00:00:00'`, so timestamps later on March 31 (`10:00:00`) fail `<= '2024-03-31 00:00:00'`. Using `>= '2024-01-01' AND < '2024-04-01'` avoids this truncation bug.
- **Option B (Incorrect):** January and February timestamps fall strictly inside the range and are included.
- **Option C (Incorrect):** `BETWEEN` never mutates values to `NULL`.
- **Option D (Incorrect):** `BETWEEN` performs exact boundary comparisons without rounding up.

</details>

---

### 54. Question

You want to write a query that returns ONLY cities with at least 2 distinct customers who placed completed orders. Which query structure satisfies this requirement?

- [ ] **A.**
```sql
SELECT c.city, COUNT(DISTINCT c.customer_id) AS unique_customers
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.city
HAVING COUNT(DISTINCT c.customer_id) >= 2;
```
- [ ] **B.**
```sql
SELECT c.city, COUNT(DISTINCT c.customer_id) AS unique_customers
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
  AND COUNT(DISTINCT c.customer_id) >= 2
GROUP BY c.city;
```
- [ ] **C.**
```sql
SELECT c.city, COUNT(c.customer_id) AS unique_customers
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.city
HAVING COUNT(c.customer_id) >= 2;
```
- [ ] **D.**
```sql
SELECT DISTINCT c.city
FROM customers c
WHERE COUNT(*) >= 2;
```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Filters completed orders with `WHERE`, groups by `c.city`, counts unique buyers with `COUNT(DISTINCT c.customer_id)`, and filters aggregated groups with `HAVING COUNT(DISTINCT c.customer_id) >= 2`.
- **Option B (Incorrect):** Places `COUNT(...)` inside `WHERE`, which is illegal in SQL.
- **Option C (Incorrect):** Uses `COUNT(c.customer_id)` without `DISTINCT`, which counts total orders (e.g., 1 customer with 2 orders would falsely pass `>= 2`).
- **Option D (Incorrect):** Uses `COUNT(*)` in `WHERE` without `GROUP BY` and without checking `orders`.

</details>

---

### 55. Question

Which scenarios are valid reasons to choose a `CTE` (`WITH ... AS (...)`) over a single flat `GROUP BY` query? (Select every correct statement.)

- [ ] **A.** You first need to compute each customer's total spend (`GROUP BY customer_id`) and then compute the average of those customer totals in a second step.
- [ ] **B.** You need to compute a window rank (`RANK() OVER (...)`) and then filter `WHERE rnk = 1` in the next step.
- [ ] **C.** You want to compute a simple `SELECT COUNT(*) FROM orders` without any intermediate steps.
- [ ] **D.** You need to reference the same summarized table twice (for example, comparing each customer's total against the maximum customer total).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Two-level aggregation (avg of per-customer sums) cannot be written in a single flat `GROUP BY` without nesting/CTEs.
- **Option B (Correct):** Filtering on a window function result requires computing the window column in a CTE or subquery first.
- **Option C (Incorrect):** A single `SELECT COUNT(*) FROM orders` needs no CTE.
- **Option D (Correct):** Reusing a temporary named result set cleanly in multiple places is a core benefit of CTEs noted in `Pre-Notes.md`.

</details>

---

### 56. Question

In `SELECT`, a student writes:

```sql
SELECT c.tier, o.order_id, SUM(o.amount)
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.tier;
```

Why does strict SQL (such as MySQL with `ONLY_FULL_GROUP_BY` enabled) reject this query?

- [ ] **A.** Because `o.order_id` is neither included in `GROUP BY` nor wrapped in an aggregate function like `COUNT(o.order_id)` or `MAX(o.order_id)`.
- [ ] **B.** Because `c.tier` cannot be both in `SELECT` and in `GROUP BY`.
- [ ] **C.** Because `INNER JOIN` cannot be combined with `GROUP BY`.
- [ ] **D.** Because `SUM(o.amount)` requires a `HAVING` clause whenever `GROUP BY` is present.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When grouping by `c.tier`, multiple `order_id` values map to each tier; selecting ungrouped, non-aggregated `o.order_id` is ambiguous and rejected by standard SQL / MySQL `ONLY_FULL_GROUP_BY`.
- **Option B (Incorrect):** Grouping columns are normally included in `SELECT` to label each group.
- **Option C (Incorrect):** Joins and `GROUP BY` are routinely combined.
- **Option D (Incorrect):** `HAVING` is optional with `GROUP BY`.

</details>

---

### 57. Question

Which statements about running `SELECT` queries with `LIMIT` and `OFFSET` (or `LIMIT offset, count` in MySQL) are true? (Select every correct statement.)

- [ ] **A.** `LIMIT 5` without `ORDER BY` returns an arbitrary 5 rows depending on table storage/scan order, rather than guaranteed top or newest rows.
- [ ] **B.** Pairing `ORDER BY amount DESC LIMIT 3` reliably retrieves the 3 highest-amount rows (though ties at the 3rd position may be arbitrarily cut off).
- [ ] **C.** `LIMIT 3 OFFSET 2` skips the first 2 rows and returns up to the next 3 rows.
- [ ] **D.** `LIMIT` executes *before* `WHERE` filtering, so `WHERE` only inspects the limited rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Without `ORDER BY`, SQL does not guarantee row ordering before `LIMIT`.
- **Option B (Correct):** `ORDER BY ... DESC LIMIT 3` gets the top 3 rows; note that if there is a tie at rank 3, `LIMIT` cuts strictly by row count rather than keeping ties (unlike `RANK() <= 3`).
- **Option C (Correct):** `OFFSET 2` skips 2 rows and `LIMIT 3` takes the subsequent 3 rows.
- **Option D (Incorrect):** `LIMIT` is the final clause applied after `WHERE`, `GROUP BY`, `HAVING`, and `ORDER BY`.

</details>

---

### 58. Question

In `video_summary.md`, the "Top Customer per City" section mentions computing total spending per `(city, name)` using `GROUP BY` and sorting by `total spending DESC`. What happens if an analyst forgets `GROUP BY` and writes:

```sql
SELECT c.city, c.name, SUM(o.amount) AS total_spend
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
ORDER BY total_spend DESC;
```

- [ ] **A.** It collapses the entire joined result into a single row showing the grand total across all cities and an arbitrary customer/city (or raises an aggregation error in MySQL `ONLY_FULL_GROUP_BY`).
- [ ] **B.** It behaves identically to `GROUP BY c.city, c.name`.
- [ ] **C.** It computes a window running total across all rows.
- [ ] **D.** It returns one row per city automatically because `c.city` is listed first in `SELECT`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `SUM(o.amount)` without `GROUP BY` or `OVER()` treats the entire result set as one single aggregate row; in MySQL strict mode (`ONLY_FULL_GROUP_BY`) selecting `c.city, c.name` fails, and in SQLite it collapses to 1 arbitrary row with the grand sum.
- **Option B (Incorrect):** Grouping does not happen implicitly without `GROUP BY`.
- **Option C (Incorrect):** Running totals require `OVER (...)`.
- **Option D (Incorrect):** Column position in `SELECT` never triggers grouping.

</details>

---

### 59. Question

Suppose you want to count how many orders fall into `'High Value'` (`amount >= 20000`) versus `'Standard'` (`amount < 20000`). Which SQL expression inside an aggregate query cleanly creates these two buckets?

- [ ] **A.** `CASE WHEN amount >= 20000 THEN 'High Value' ELSE 'Standard' END`
- [ ] **B.** `WHERE amount >= 20000 AS 'High Value'`
- [ ] **C.** `PARTITION BY amount >= 20000`
- [ ] **D.** `HAVING amount >= 20000 OR 'Standard'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A `CASE WHEN ... THEN ... ELSE ... END` expression maps each order's `amount` to a category label that can be grouped with `GROUP BY` or summed conditionally.
- **Option B (Incorrect):** `WHERE` cannot assign labels with `AS`.
- **Option C (Incorrect):** `PARTITION BY` defines window frames, not bucket labels in `GROUP BY`.
- **Option D (Incorrect):** Invalid `HAVING` syntax.

</details>

---

### 60. Question

When joining `orders` (`o`) to `customers` (`c`) on `o.customer_id = c.customer_id`, what happens if both tables have a column named `customer_id` and you write `SELECT customer_id FROM orders o INNER JOIN customers c ON o.customer_id = c.customer_id`?

- [ ] **A.** SQL raises an "ambiguous column name: `customer_id`" error because `customer_id` exists in both `orders` and `customers`.
- [ ] **B.** SQL automatically concatenates both `customer_id` values with a hyphen.
- [ ] **C.** SQL always drops `orders` and queries only `customers`.
- [ ] **D.** SQL converts `INNER JOIN` to `LEFT JOIN`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both MySQL and SQLite reject unqualified `customer_id` when both joined tables define a column with that exact name; qualifying it as `c.customer_id` or `o.customer_id` resolves the ambiguity.
- **Option B (Incorrect):** SQL never auto-concatenates identically named columns.
- **Option C (Incorrect):** Both tables remain in the join.
- **Option D (Incorrect):** Join type is unaffected.

</details>

---

### 61. Question

An analyst runs `SELECT * FROM orders WHERE status != 'cancelled'`. Suppose a new order `O9` has `status = NULL`. Will `O9` appear in the output?

- [ ] **A.** Yes, because `NULL` is treated as `'completed'`.
- [ ] **B.** No, because comparing `NULL != 'cancelled'` evaluates to `UNKNOWN` (not true), so `WHERE` excludes `O9` unless `OR status IS NULL` is explicitly added.
- [ ] **C.** Yes, because `!=` matches `NULL` values automatically in MySQL and SQLite.
- [ ] **D.** No, because `!=` is invalid syntax in SQLite.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `NULL` represents unknown/missing data, never `'completed'`.
- **Option B (Correct):** In SQL three-valued logic, any comparison (`=`, `!=`, `<>`) against `NULL` yields `UNKNOWN`, which `WHERE` filters out. Testing for `NULL` requires `IS NULL`.
- **Option C (Incorrect):** `!=` never matches `NULL`.
- **Option D (Incorrect):** `!=` (as well as `<>`) is valid in both SQLite and MySQL.

</details>

---

### 62. Question

Which statements correctly describe how `SUM()`, `AVG()`, `MIN()`, `MAX()`, and `COUNT()` behave when a column contains `NULL` values? (Select every correct statement.)

- [ ] **A.** `COUNT(*)` counts every row in the group even if all columns in a row are `NULL`.
- [ ] **B.** `COUNT(amount)` counts only rows where `amount` is NOT `NULL`.
- [ ] **C.** `SUM(amount)` and `AVG(amount)` ignore `NULL` values rather than crashing.
- [ ] **D.** `AVG(amount)` treats `NULL` values as `0` and includes them in the denominator.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `COUNT(*)` counts rows regardless of `NULL` column values.
- **Option B (Correct):** `COUNT(col)` skips `NULL` values in `col`.
- **Option C (Correct):** Aggregate functions (`SUM`, `AVG`, `MIN`, `MAX`) ignore `NULL` entries (returning `NULL` only if all inputs in the group are `NULL`).
- **Option D (Incorrect):** `AVG(amount)` excludes `NULL`s from both numerator and denominator.

</details>

---

### 63. Question

In `Notes.md`, a query joins three tables: `orders o`, `customers c`, and `products p`. Which join keys connect these three tables accurately?

- [ ] **A.** `o.customer_id = c.customer_id` and `o.product_id = p.product_id`
- [ ] **B.** `c.customer_id = p.product_id` and `o.order_id = p.product_id`
- [ ] **C.** `o.amount = p.unit_price` and `c.city = p.category`
- [ ] **D.** `o.order_date = c.tier` and `c.name = p.product_name`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As implemented in `Notes.md` and `sql.ipynb` Cell 8–10, `orders` is the fact/bridge table containing foreign keys `customer_id` (matching `customers.customer_id`) and `product_id` (matching `products.product_id`).
- **Option B (Incorrect):** `customers` and `products` have no direct foreign key to each other, and `order_id` does not match `product_id`.
- **Option C (Incorrect):** `amount` and `unit_price` are measurements, not relational keys.
- **Option D (Incorrect):** `order_date`, `tier`, `name`, and `product_name` are unrelated attributes.

</details>

---

### 64. Question

Why is `DENSE_RANK()` often preferred over `RANK()` in business reporting according to `Pre-Notes.md`?

- [ ] **A.** `DENSE_RANK()` runs without needing an `OVER()` clause.
- [ ] **B.** `DENSE_RANK()` does not skip rank numbers after ties (e.g., `1, 2, 2, 3` instead of `1, 2, 2, 4`), which produces clean contiguous rank tiers for stakeholders.
- [ ] **C.** `DENSE_RANK()` collapses tied rows into one row automatically.
- [ ] **D.** `DENSE_RANK()` assigns unique sequential numbers even when values tie.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Every ranking window function requires `OVER (ORDER BY ...)`.
- **Option B (Correct):** `Pre-Notes.md` states: "`DENSE_RANK()` is similar to `RANK()`. However, rank numbers are **not skipped**... This is often preferred for business reporting."
- **Option C (Incorrect):** Window functions never collapse rows.
- **Option D (Incorrect):** Assigning unique numbers despite ties is `ROW_NUMBER()`, not `DENSE_RANK()`.

</details>

---

### 65. Question

Suppose you want to filter for the top 3 highest-paid distinct salary tiers in a company (meaning if two people tie for #1 and one person is #2, you still include the #3 salary tier). Which window function should you filter `<= 3` on?

- [ ] **A.** `ROW_NUMBER()`
- [ ] **B.** `RANK()`
- [ ] **C.** `DENSE_RANK()`
- [ ] **D.** `COUNT() OVER()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `ROW_NUMBER()` assigns `1, 2, 3` to the top 3 individual rows, cutting off at 3 employees instead of 3 distinct salary tiers.
- **Option B (Incorrect):** With two ties at #1, `RANK()` assigns `1, 1, 3, 4`—skipping rank `2`, so the 3rd distinct salary tier gets rank `4` and would be excluded by `<= 3`!
- **Option C (Correct):** `DENSE_RANK()` assigns `1, 1, 2, 3`, preserving all employees in the top 3 distinct salary levels.
- **Option D (Incorrect):** `COUNT() OVER()` counts rows rather than ranking salary tiers.

</details>

---

### 66. Question

Which of the following statements about `JOIN` order and `SELECT *` in multi-table queries are true? (Select every correct statement.)

- [ ] **A.** `SELECT *` across multiple joined tables returns columns from all joined tables, including duplicate join-key columns (like two `customer_id` columns).
- [ ] **B.** Explicitly selecting qualified columns (e.g., `o.order_id, c.name AS customer_name, p.product_name`) avoids duplicate join keys and produces cleaner output.
- [ ] **C.** Changing `INNER JOIN` to `LEFT JOIN` can alter which rows appear when some keys lack matches, even if the `SELECT` list stays the same.
- [ ] **D.** Using `SELECT *` removes all `NULL` values automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Seen directly in `sql.ipynb` Cell 7 and Cell 8 outputs, where `SELECT *` prints duplicate `customer_id` and `product_id` columns.
- **Option B (Correct):** `sql.ipynb` Cells 9–10 refine `SELECT *` to `o.order_id, c.name AS customer_name, p.product_name`.
- **Option C (Correct):** Join type controls row retention/exclusion for unmatched keys.
- **Option D (Incorrect):** `SELECT *` displays `NULL` values wherever they exist.

</details>

---

### 67. Question

An analyst writes a CTE and tries to query it in a second separate SQL statement after a semicolon:

```sql
WITH GoldCustomers AS (
    SELECT customer_id, name
    FROM customers
    WHERE tier = 'Gold'
)
SELECT * FROM GoldCustomers;

SELECT COUNT(*) FROM GoldCustomers;
```

What happens when the second statement (`SELECT COUNT(*) FROM GoldCustomers;`) executes?

- [ ] **A.** It returns `2`, because CTEs remain stored in the database for the entire Workbench session.
- [ ] **B.** It fails with a "table `GoldCustomers` does not exist" error because a CTE exists only for the single SQL statement in which it is defined.
- [ ] **C.** It automatically re-runs the `WITH` block behind the scenes.
- [ ] **D.** It returns `0` rows without an error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Persistent tables or temporary tables (`CREATE TEMPORARY TABLE`) persist across statements, not CTEs.
- **Option B (Correct):** `Pre-Notes.md` defines a CTE as a temporary named result set that "exists only during the execution of a SQL query" (that single statement ending at the semicolon).
- **Option C (Incorrect):** SQL does not persist or re-run CTE definitions across semicolons.
- **Option D (Incorrect):** Referencing an undefined table name raises an error, not 0 rows.

</details>

---

### 68. Question

In `Pre-Notes.md`, the "Pattern 3 — Counting Records" section contrasts `COUNT(*)` with `COUNT(DISTINCT Customer_ID)`. If the `Orders` table has 1,000 rows placed by 250 unique customers (with no `NULL`s), what do `COUNT(*)` and `COUNT(DISTINCT Customer_ID)` return?

- [ ] **A.** Both return `1,000`.
- [ ] **B.** `COUNT(*)` returns `1,000` (total orders), while `COUNT(DISTINCT Customer_ID)` returns `250` (unique customers).
- [ ] **C.** `COUNT(*)` returns `250`, while `COUNT(DISTINCT Customer_ID)` returns `1,000`.
- [ ] **D.** Both return `250`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `COUNT(DISTINCT Customer_ID)` deduplicates repeated customer IDs.
- **Option B (Correct):** `COUNT(*)` counts all rows (`1,000`), whereas `COUNT(DISTINCT Customer_ID)` counts unique customers (`250`).
- **Option C (Incorrect):** Reverses the two counts.
- **Option D (Incorrect):** `COUNT(*)` never deduplicates rows.

</details>

---

### 69. Question

Which of the following queries correctly answers: "Find all employees earning strictly more than their own department's average salary" (extending the `Pre-Notes.md` subquery concept)? (Select every correct approach.)

- [ ] **A.** Computing department averages in a CTE (`WITH DeptAvg AS (SELECT dept, AVG(salary) AS avg_sal FROM Employees GROUP BY dept)`), joining `Employees` on `dept`, and filtering `WHERE e.salary > d.avg_sal`.
- [ ] **B.** Computing `AVG(salary) OVER (PARTITION BY dept) AS dept_avg` in a CTE or subquery, then filtering `WHERE salary > dept_avg` in the outer query.
- [ ] **C.** Writing `SELECT * FROM Employees WHERE salary > AVG(salary) GROUP BY dept`.
- [ ] **D.** Writing `SELECT * FROM Employees WHERE salary > (SELECT AVG(salary) FROM Employees)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** A CTE grouping by `dept` joined back on `dept` cleanly compares each employee's salary against their own department average.
- **Option B (Correct):** A partitioned window average `AVG(salary) OVER (PARTITION BY dept)` wrapped in a CTE/subquery achieves the exact same comparison without needing a self-join.
- **Option C (Incorrect):** Places `AVG(salary)` in `WHERE`, which is invalid SQL.
- **Option D (Incorrect):** Compares against the *company-wide* average salary (`Pre-Notes.md` basic example), not each employee's *own department* average.

</details>

---

### 70. Question

In MySQL Workbench, you highlight a single query inside a 5-query `.sql` script file and want to execute ONLY that highlighted query rather than the entire script. Which shortcut from `Pre-Notes.md` should you use?

- [ ] **A.** `Ctrl + Enter`
- [ ] **B.** `Ctrl + Shift + Enter`
- [ ] **C.** `Ctrl + /`
- [ ] **D.** `Ctrl + Z`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Ctrl + Enter` executes the current/selected query, whereas `Ctrl + Shift + Enter` executes the complete script.
- **Option B (Incorrect):** `Ctrl + Shift + Enter` runs the entire script.
- **Option C (Incorrect):** `Ctrl + /` toggles line comments.
- **Option D (Incorrect):** `Ctrl + Z` is standard Undo.

</details>

---

### 71. Question

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect(':memory:')
...
def sql(query):
    return pd.read_sql_query(query, conn)
```

In `sql.ipynb` Cell 1, what does the helper function `sql(query)` return when invoked?

- [ ] **A.** A Python `dict` mapping column names to lists.
- [ ] **B.** A `pandas.DataFrame` containing the rows and columns returned by `query` executed against the in-memory SQLite connection `conn`.
- [ ] **C.** A raw string of comma-separated values written to disk.
- [ ] **D.** `None`, because `pd.read_sql_query` modifies `conn` in place without returning a value.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `pd.read_sql_query` returns a Pandas `DataFrame`, not a Python dictionary.
- **Option B (Correct):** `pd.read_sql_query(query, conn)` executes the SQL query on `conn` and returns the result set as a `pandas.DataFrame`.
- **Option C (Incorrect):** Nothing is written to disk; `:memory:` lives in RAM and returns a DataFrame.
- **Option D (Incorrect):** `read_sql_query` is a read helper that returns a DataFrame.

</details>

---

### 72. Question

In `sql.ipynb` Cell 6, the notebook contains:

```sql
SELECT ALL_COLUMNS FROM ORDERS ALIAS o
INNER JOIN customers ALIAS c ON o.customer_id=c.customer_id
INNER JOIN products p ON o.product_id=p.product_id
Where o.status='completed'
```

Why is this cell NOT valid executable SQL (and why has it no execution output in `sql.ipynb`)?

- [ ] **A.** `ALL_COLUMNS` and `ALIAS` are conceptual teaching placeholders rather than valid SQL keywords; valid SQL uses `*` (or explicit columns) and omits `ALIAS` (`FROM orders o` or `FROM orders AS o`).
- [ ] **B.** Because `Where` must be written in all uppercase `WHERE` or SQLite rejects it.
- [ ] **C.** Because `INNER JOIN` cannot join three tables in SQLite.
- [ ] **D.** Because `'completed'` uses single quotes instead of double quotes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cells 6, 12, and 27 in `sql.ipynb` are unexecuted pseudocode/draft syntax cells using `ALL_COLUMNS` and `ALIAS` to illustrate the pattern before writing actual SQL in Cells 7–10 (`SELECT *` / explicit columns and `FROM ORDERS o`).
- **Option B (Incorrect):** SQL keywords are case-insensitive; Cell 9 runs `Where o.status='completed'` without issue.
- **Option C (Incorrect):** Cell 8 successfully runs the three-table `INNER JOIN`.
- **Option D (Incorrect):** Single quotes are the standard SQL string literal delimiter.

</details>

---

### 73. Question

Inspect `sql.ipynb` Cell 10:

```python
print(sql("""SELECT o.order_id,c.name as customer_name,p.product_name FROM ORDERS o
INNER JOIN customers c ON o.customer_id=c.customer_id
INNER JOIN products p ON o.product_id=p.product_id
Where o.status='completed' """))
```

Which statements accurately describe the output DataFrame produced by Cell 10? (Select every correct statement.)

- [ ] **A.** It has exactly 7 rows because order `O5` has `status = 'cancelled'` and is filtered out.
- [ ] **B.** Its three column names are `order_id`, `customer_name`, and `product_name`.
- [ ] **C.** Row with `order_id = 'O7'` shows `customer_name = 'Dave'` and `product_name = 'Notebook Bundle'`.
- [ ] **D.** It contains 8 rows because `INNER JOIN` ignores the `Where` clause.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Out of 8 orders (`O1`–`O8`), `O5` is `'cancelled'`, leaving 7 completed orders (`O1, O2, O3, O4, O6, O7, O8`).
- **Option B (Correct):** `c.name as customer_name` renames `name` to `customer_name`.
- **Option C (Correct):** `O7` belongs to `C4` (`Dave`) and `P3` (`Notebook Bundle`).
- **Option D (Incorrect):** `Where` filters out `O5`, leaving 7 rows, not 8.

</details>

---

### 74. Question

In `sql.ipynb` Cell 15, the following query is executed:

```python
print(sql("""SELECT * FROM customers c
LEFT JOIN orders o ON c.customer_id=o.customer_id
Where o.order_id IS NULL"""))
```

What does Cell 15 actually print when run on the `sql.ipynb` dataset, and why?

- [ ] **A.** It prints an `Empty DataFrame` (0 rows) because every one of the 4 customers (`C1`, `C2`, `C3`, `C4`) has at least one order in `orders`.
- [ ] **B.** It prints 1 row for `C4` (`Dave`) because `C4` only has one order.
- [ ] **C.** It prints 1 row for `C2` (`Bob`) because `O5` was cancelled.
- [ ] **D.** It raises an error because `LEFT JOIN` cannot filter on `o.order_id IS NULL`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 1, `C1` has `O1, O3, O6`, `C2` has `O2, O5`, `C3` has `O4, O8`, and `C4` has `O7`. Since every customer has at least one order, no customer has `o.order_id IS NULL`, producing `Empty DataFrame` in Cell 15.
- **Option B (Incorrect):** `C4` has order `O7`, so `o.order_id` is `'O7'`, not `NULL`.
- **Option C (Incorrect):** `C2` has `O2` and `O5`, both with non-null `order_id`s.
- **Option D (Incorrect):** Filtering `WHERE o.order_id IS NULL` after a `LEFT JOIN` is completely valid SQL.

</details>

---

### 75. Question

Look at `sql.ipynb` Cell 18 vs Cell 19:

```sql
SELECT c.tier, SUM(O.amount) AS total_revenue FROM orders o
INNER JOIN customers c ON o.customer_id=c.customer_id
WHERE o.status='completed'
GROUP BY c.tier
```

Notice that the table alias is declared as lowercase `orders o` while the column is referenced as uppercase `O.amount`. What happens when SQLite executes this in Cell 19?

- [ ] **A.** It fails with `no such column: O.amount` because SQLite aliases are strictly case-sensitive.
- [ ] **B.** It executes successfully and returns `Bronze: 800.0`, `Gold: 154800.0`, and `Silver: 12000.0`, because SQL table aliases in SQLite are case-insensitive.
- [ ] **C.** It returns `NULL` for `total_revenue` because `O` does not match `o`.
- [ ] **D.** It automatically runs `df.groupby().sum()` in Pandas instead of SQLite.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** SQLite identifiers and aliases are case-insensitive by default.
- **Option B (Correct):** Cell 19 prints the DataFrame with `Bronze 800.0`, `Gold 154800.0`, and `Silver 12000.0` without error. (Note: in MySQL on case-sensitive Linux filesystems, matching alias casing `o.amount` consistently is still best practice.)
- **Option C (Incorrect):** `SUM(O.amount)` sums the exact `amount` values cleanly.
- **Option D (Incorrect):** `#df.groupby().sum()` in Cell 18 was only an instructional comment comparing SQL `GROUP BY` to Pandas.

</details>

### 76. Question

Compare `sql.ipynb` Cell 21 and Cell 22:

```sql
-- Cell 21
SELECT c.tier, COUNT((c.customer_id)) AS num_customers
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.tier

-- Cell 22
SELECT c.tier, COUNT(DISTINCT(c.customer_id)) AS num_customers
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.tier
```

What do Cell 21 and Cell 22 print for the `Gold` tier, respectively?

- [ ] **A.** Cell 21 prints `2`, and Cell 22 prints `5`.
- [ ] **B.** Cell 21 prints `5`, and Cell 22 prints `2`.
- [ ] **C.** Both print `2`.
- [ ] **D.** Both print `5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Reverses the outputs of Cell 21 and Cell 22.
- **Option B (Correct):** `Gold` customers (`C1` and `C3`) placed 5 completed orders (`O1, O3, O4, O6, O8`). Without `DISTINCT`, Cell 21 counts all 5 joined rows (`5`); with `DISTINCT`, Cell 22 counts unique customers (`2`).
- **Option C (Incorrect):** Cell 21 lacks `DISTINCT`, so it counts every order row.
- **Option D (Incorrect):** Cell 22 uses `DISTINCT`, so `C1` and `C3` are each counted once.

</details>

---

### 77. Question

Inspect `sql.ipynb` Cell 25:

```python
print(sql("""SELECT order_id,amount FROM orders WHERE amount > (SELECT AVG(amount) FROM orders WHERE status='completed')"""))
```

Which orders are returned by Cell 25, and what subtle edge case explains why `O5` is included?

- [ ] **A.** `O1`, `O4`, and `O5` are returned because the inner subquery restricts `AVG(amount)` to completed orders (`23942.86`), while the outer `WHERE` clause does NOT filter by `status='completed'`, so cancelled order `O5` (`65000.0`) still passes `amount > 23942.86`.
- [ ] **B.** Only `O1` and `O4` are returned because the inner `WHERE status='completed'` automatically filters the outer query too.
- [ ] **C.** `O1, O2, O4, O5, O6, O8` are returned because the average is `10000.0`.
- [ ] **D.** Zero rows are returned because `AVG(amount)` cannot be compared in `WHERE`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `sql.ipynb` Cell 25 output, `O1 (65000.0)`, `O4 (65000.0)`, and `O5 (65000.0)` all appear. The `WHERE status='completed'` inside the scalar subquery applies only to the average computation (`167600 / 7 ≈ 23942.86`), not to the outer `orders` table!
- **Option B (Incorrect):** Subquery `WHERE` filters do not automatically propagate to the outer query.
- **Option C (Incorrect):** `12000.0` is less than `23942.86`, so `O2, O6, O8` are excluded.
- **Option D (Incorrect):** Scalar subqueries returning a single numeric average are completely valid in `WHERE`.

</details>

---

### 78. Question

In `sql.ipynb` Cell 28, the following query runs:

```python
print(sql("""SELECT * FROM orders
where customer_id in (SELECT customer_id FROM customers WHERE tier='Gold')"""))
```

Which statements accurately describe the DataFrame printed by Cell 28? (Select every correct statement.)

- [ ] **A.** It returns 5 rows (`O1, O3, O4, O6, O8`) belonging to `C1` and `C3`.
- [ ] **B.** It includes columns from `orders` (`order_id, customer_id, product_id, amount, status, order_date`) and does NOT include `name` or `city` from `customers`.
- [ ] **C.** If a Gold customer had placed a `cancelled` order, this query would still return it because there is no `status = 'completed'` filter.
- [ ] **D.** It returns 2 rows (`C1` and `C3`) because `IN` automatically performs `GROUP BY customer_id`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `C1` and `C3` are the Gold customers; their orders in `orders` are `O1, O3, O4, O6, O8` (5 rows).
- **Option B (Correct):** `SELECT * FROM orders` projects only columns from `orders`; `WHERE ... IN (SELECT ...)` filters rows without joining columns from `customers`.
- **Option C (Correct):** No `status` filter is present, so any order placed by a Gold customer would match.
- **Option D (Incorrect):** `IN` is a filter, not a grouping operator; it returns all 5 matching order rows.

</details>

---

### 79. Question

Look closely at `sql.ipynb` Cell 30 (which has no output) compared to Cell 31 (which runs successfully):

```sql
-- Cell 30
SELECT city, name, city_total
FROM (
    SELECT c.city, c.name, SUM(o.amount) AS city_total,
    FROM orders o JOIN customers c ON o.customer_id=c.customer_id
    GROUP BY c.city, c.name
)
ORDER BY city, city_total DESC

-- Cell 31
SELECT city, name, city_total
    FROM (
    SELECT c.city, c.name, SUM(o.amount) AS city_total
    FROM orders o JOIN customers c ON o.customer_id=c.customer_id
    GROUP BY c.city, c.name
) ranked
ORDER BY city, city_total DESC
```

Which differences exist between Cell 30 and Cell 31? (Select every correct statement.)

- [ ] **A.** Cell 30 contains a trailing comma after `AS city_total,` right before `FROM`, which is a SQL syntax error.
- [ ] **B.** Cell 31 removes the trailing comma and adds the derived-table alias `ranked` after the closing parenthesis.
- [ ] **C.** In MySQL (such as MySQL Workbench), omitting the alias on a derived table in `FROM (...)` raises an error ("Every derived table must have its own alias"), even though SQLite permits unaliased subqueries as seen in Cell 32.
- [ ] **D.** Cell 30 uses `JOIN` instead of `INNER JOIN`, which is invalid in SQLite.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In Cell 30, `SUM(o.amount) AS city_total,` has an extra trailing comma before `FROM`, causing a syntax error.
- **Option B (Correct):** Cell 31 fixes the comma and names the subquery `ranked`.
- **Option C (Correct):** SQLite allows unaliased `FROM (...)` subqueries (Cell 32 works), whereas MySQL strictly requires every derived table in `FROM` to have an alias like `ranked`.
- **Option D (Incorrect):** `JOIN` without a prefix defaults to `INNER JOIN` and is valid in both SQLite and MySQL.

</details>

---

### 80. Question

In `sql.ipynb` Cell 31, notice the output for `Delhi` and `Bob`:

```rust
        city     name  city_total
0  Bangalore  Charlie     77000.0
1      Delhi      Bob     77000.0
2     Mumbai    Alice     77800.0
3     Mumbai     Dave       800.0
```

Why is `Bob` (`Delhi`) shown with `city_total = 77000.0` in Cell 31, whereas in Cell 19 `Silver` tier (`Bob`) had `total_revenue = 12000.0`?

- [ ] **A.** Cell 31 omits `WHERE o.status = 'completed'`, so Bob's cancelled order `O5` (`65000.0`) is added to his completed order `O2` (`12000.0`) to give `77000.0`.
- [ ] **B.** Cell 31 joins `products` instead of `orders`, adding `unit_price` twice.
- [ ] **C.** `GROUP BY c.city, c.name` multiplies `amount` by the number of cities in `customers`.
- [ ] **D.** SQLite rounds `12000.0` up to `77000.0` when using a `FROM` subquery.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `O2` (`12000.0`, `completed`) + `O5` (`65000.0`, `cancelled`) = `77000.0`. Cell 19 had `WHERE o.status='completed'` (giving `12000.0`), whereas Cell 31 has no `WHERE` clause on `status`.
- **Option B (Incorrect):** `products` is not joined in Cell 31.
- **Option C (Incorrect):** `GROUP BY` sums within each `(city, name)` group without multiplying.
- **Option D (Incorrect):** Subqueries never alter numeric values.

</details>

---

### 81. Question

Inspect `sql.ipynb` Cell 31 again (`Mumbai` has `Alice` `77800.0` and `Dave` `800.0`; `Bangalore` has `Charlie` `77000.0`; `Delhi` has `Bob` `77000.0`). Despite the markdown heading `# Top customer per city`, why does Cell 31 actually return BOTH `Alice` and `Dave` for `Mumbai` (4 rows total)?

- [ ] **A.** Because `GROUP BY c.city, c.name` produces one row per `(city, customer)` pair, and `ORDER BY city, city_total DESC` only sorts rows—it does NOT filter down to the single #1 customer per city.
- [ ] **B.** Because `Mumbai` has two cities with the same name in `customers`.
- [ ] **C.** Because `ORDER BY` automatically enables `LIMIT 2` per city.
- [ ] **D.** Because `Dave` is `Bronze` tier and `Bronze` customers cannot be filtered out.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `sql.ipynb` Cell 31 returns all 4 `(city, name)` rows sorted by `city` ascending and `city_total` descending; to actually filter to only the top 1 customer per city, you would need a window function like `RANK() OVER (PARTITION BY city ORDER BY city_total DESC)` and filter `WHERE rnk = 1`.
- **Option B (Incorrect):** `Mumbai` is one city containing two customers (`Alice` and `Dave`).
- **Option C (Incorrect):** `ORDER BY` only sorts; it never limits rows.
- **Option D (Incorrect):** `Bronze` customers are ordinary rows subject to any `WHERE` or `RANK()` filter.

</details>

---

### 82. Question

In `sql.ipynb` Cell 35, the notebook executes:

```sql
SELECT order_id, customer_id, amount,
       SUM(amount) OVER () AS grand_total,
       SUM(amount) OVER(PARTITION BY customer_id) AS customer_total,
       RANK() OVER(ORDER BY amount DESC) AS overall_rank,
       ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY amount DESC) AS cust_rank
FROM ORDERS
WHERE STATUS='completed'
```

Which statements accurately describe the output values in Cell 35? (Select every correct statement.)

- [ ] **A.** `grand_total` is `167600.0` on all 7 rows.
- [ ] **B.** For `C1` (`O1: 65000`, `O6: 12000`, `O3: 800`), `customer_total` is `77800.0` on each of those 3 rows, and `cust_rank` is `1`, `2`, `3` respectively.
- [ ] **C.** `overall_rank` takes the values `1` (for both `65000` orders), `3` (for all three `12000` orders), and `6` (for both `800` orders), skipping ranks `2`, `4`, and `5`.
- [ ] **D.** Order `O5` (`65000.0`, `cancelled`) gets `overall_rank = 1` in the output.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sum of the 7 completed orders: `65000 + 12000 + 800 + 65000 + 12000 + 800 + 12000 = 167600.0`.
- **Option B (Correct):** `C1`'s completed orders sum to `65000 + 12000 + 800 = 77800.0`, and `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY amount DESC)` assigns `1` (`O1`), `2` (`O6`), `3` (`O3`).
- **Option C (Correct):** `RANK()` ties `O1` and `O4` at `1` (skipping `2`), ties `O2, O6, O8` at `3` (skipping `4, 5`), and ties `O3, O7` at `6`.
- **Option D (Incorrect):** `WHERE STATUS='completed'` removes `O5` before window functions run.

</details>

---

### 83. Question

If you replaced `RANK() OVER(ORDER BY amount DESC)` in `sql.ipynb` Cell 35 with `DENSE_RANK() OVER(ORDER BY amount DESC)`, what would `overall_rank` be for `O3` (`amount = 800.0`)?

- [ ] **A.** `3`
- [ ] **B.** `5`
- [ ] **C.** `6`
- [ ] **D.** `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `DENSE_RANK()`, the distinct completed order amounts in descending order are `65000.0` (rank `1`), `12000.0` (rank `2`), and `800.0` (rank `3`). Thus `O3` gets `3`.
- **Option B (Incorrect):** `5` does not match either `RANK()` or `DENSE_RANK()`.
- **Option C (Incorrect):** `6` is what `RANK()` (not `DENSE_RANK()`) produces for `800.0`.
- **Option D (Incorrect):** `7` would be the maximum `ROW_NUMBER()`, not `DENSE_RANK()`.

</details>

---

### 84. Question

In `sql.ipynb` Cell 7 and Cell 13, `SELECT *` joins `orders` and `customers`, both of which have a `customer_id` column. How does `pandas.read_sql_query` handle the two `customer_id` columns in the printed DataFrame?

- [ ] **A.** It keeps both columns, displaying two columns named `customer_id` in the resulting DataFrame.
- [ ] **B.** It automatically drops the second `customer_id` column.
- [ ] **C.** It raises a `ValueError: duplicate column name` in Pandas.
- [ ] **D.** It merges them into a single column named `customer_id_xy`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Inspecting Cell 7 and Cell 13 outputs directly shows `customer_id` appearing twice in the DataFrame column list (and Cell 8 also shows `product_id` twice).
- **Option B (Incorrect):** Pandas `read_sql_query` preserves duplicate column names returned by SQLite `SELECT *`.
- **Option C (Incorrect):** Pandas allows duplicate column names in a DataFrame returned by `read_sql_query`.
- **Option D (Incorrect):** Suffixes like `_x`/`_y` occur in `pd.merge()`, not `pd.read_sql_query()`.

</details>

---

### 85. Question

Inspect `sql.ipynb` Cell 13 (`SELECT * FROM customers c LEFT JOIN orders o ON c.customer_id=o.customer_id`) vs Cell 2 (`select * from orders`). What is the row order of `order_id` in Cell 13's output, and why?

- [ ] **A.** Rows are grouped sequentially by `c.customer_id` (`C1`: `O1, O3, O6`; `C2`: `O2, O5`; `C3`: `O4, O8`; `C4`: `O7`) because `customers` is the left table iterated over in order (`C1 → C2 → C3 → C4`).
- [ ] **B.** Rows are sorted strictly by `order_id` (`O1` through `O8`) because `orders` has a `PRIMARY KEY`.
- [ ] **C.** Rows are sorted by `amount` descending.
- [ ] **D.** Only 4 rows are returned (one per customer).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 13's printed output, rows `0–2` are `C1` (`O1, O3, O6`), rows `3–4` are `C2` (`O2, O5`), rows `5–6` are `C3` (`O4, O8`), and row `7` is `C4` (`O7`), reflecting SQLite's nested-loop scan from the left table `customers`. (Still, in production SQL, always use `ORDER BY` when a specific order is required.)
- **Option B (Incorrect):** `O3` precedes `O2` in Cell 13 because `C1` precedes `C2`.
- **Option C (Incorrect):** `O3 (800)` precedes `O6 (12000)`, so it is not sorted by `amount`.
- **Option D (Incorrect):** A `LEFT JOIN` still emits one row per matching right-side row (`8` rows total).

</details>

---

### 86. Question

In `sql.ipynb` Cell 1, `conn = sqlite3.connect(':memory:')` is used. What happens to the `customers`, `products`, and `orders` tables if the Jupyter kernel is restarted and Cell 2 (`print(sql("select * from orders"))`) is run *without* re-running Cell 1?

- [ ] **A.** Cell 2 fails with a `NameError` (`sql` is not defined) and an in-memory SQLite database has no persistence across connections/kernel restarts.
- [ ] **B.** Cell 2 still prints the 8 orders because `:memory:` saves tables into `sql.ipynb`.
- [ ] **C.** SQLite automatically connects to MySQL Workbench to fetch the tables.
- [ ] **D.** Cell 2 prints an empty DataFrame with 0 rows and all 6 column headers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `:memory:` creates a transient RAM-only SQLite database tied to `conn`, and `sql()` is defined in Cell 1. After a kernel restart, neither `conn`, the tables, nor `sql()` exist until Cell 1 is executed again.
- **Option B (Incorrect):** `.ipynb` stores source code and cached display outputs, not a live SQLite database.
- **Option C (Incorrect):** `sqlite3` is embedded and completely independent of MySQL Workbench.
- **Option D (Incorrect):** No schema or function exists until Cell 1 runs.

</details>

---

### 87. Question

Suppose in `sql.ipynb` you modify Cell 1 to insert a 5th customer `('C5', 'Eve', 'Pune', 'Gold')` with NO orders in `orders`. Which of the following outputs would change? (Select every correct statement.)

- [ ] **A.** Cell 13 (`customers LEFT JOIN orders`) would increase from 8 rows to 9 rows, adding a row for `C5` with `NULL` (`None`/`NaN`) in `orders` columns.
- [ ] **B.** Cell 15 (`customers LEFT JOIN orders ... WHERE o.order_id IS NULL`) would return 1 row (`C5`, `Eve`) instead of an `Empty DataFrame`.
- [ ] **C.** Cell 19 (`orders INNER JOIN customers ... GROUP BY c.tier`) would increase `Gold` `total_revenue` from `154800.0` to `200000.0`.
- [ ] **D.** Cell 22 (`COUNT(DISTINCT c.customer_id)` in `orders INNER JOIN customers`) would still report `2` for `Gold` because `C5` has no orders in `orders`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `LEFT JOIN` preserves `C5` with `NULL` for order columns, increasing row count from 8 to 9.
- **Option B (Correct):** `WHERE o.order_id IS NULL` matches `C5` cleanly, returning 1 row.
- **Option C (Incorrect):** `C5` placed zero orders, so total revenue remains `154800.0`.
- **Option D (Correct):** Because Cell 22 uses `INNER JOIN` starting from `orders`, `C5` (with 0 orders) does not appear in the joined rows, so `Gold` still counts only `C1` and `C3` (`2`).

</details>

---

### 88. Question

In `sql.ipynb` Cell 33 vs Cell 32:

```sql
-- Cell 32
SELECT city, customer_id, city_total
FROM (
    SELECT c.city, c.customer_id, SUM(o.amount) AS city_total
    FROM orders o JOIN customers c ON o.customer_id=c.customer_id
    GROUP BY c.city, c.customer_id
)
ORDER BY city, city_total DESC

-- Cell 33
SELECT c.city, c.customer_id, SUM(o.amount) AS city_total
FROM orders o JOIN customers c ON o.customer_id=c.customer_id
GROUP BY c.city, c.customer_id
```

Comparing the outputs of Cell 32 and Cell 33 in `sql.ipynb`, which statement is true?

- [ ] **A.** Both return the exact same 4 rows, and because `GROUP BY c.city, c.customer_id` in SQLite happened to scan `(Bangalore, C3)`, `(Delhi, C2)`, `(Mumbai, C1)`, `(Mumbai, C4)`, Cell 33 prints the same order—though only Cell 32 explicitly enforces `ORDER BY city, city_total DESC`.
- [ ] **B.** Cell 33 fails because `SUM(o.amount)` cannot be used without a subquery.
- [ ] **C.** Cell 32 returns 8 rows while Cell 33 returns 4 rows.
- [ ] **D.** Cell 33 returns only 1 row per city (3 rows total).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Looking at the printed outputs of Cell 32 and Cell 33 in `sql.ipynb`, both print the exact 4 rows (`Bangalore/C3/77000`, `Delhi/C2/77000`, `Mumbai/C1/77800`, `Mumbai/C4/800`). However, Cell 33 relies on incidental `GROUP BY` ordering (if `C4` had `90000` instead of `800`, Cell 33 would still put `C1` before `C4`, whereas Cell 32's `ORDER BY city, city_total DESC` would sort `C4` above `C1`).
- **Option B (Incorrect):** Cell 33 runs cleanly without any subquery.
- **Option C (Incorrect):** Both return 4 rows.
- **Option D (Incorrect):** Grouping by `c.city, c.customer_id` produces 4 rows because Mumbai has two customers (`C1` and `C4`).

</details>

---

### 89. Question

In `sql.ipynb` Cell 1, what data types are assigned to `orders.amount` and `products.unit_price` in the `CREATE TABLE` statements, and how do they appear in the Pandas DataFrame outputs?

- [ ] **A.** They are created as `INTEGER`, so Pandas prints them without decimal points (`65000`).
- [ ] **B.** They are created as `REAL`, so Pandas displays them as floats (`65000.0`, `12000.0`, `800.0`).
- [ ] **C.** They are created as `TEXT`, so `SUM(amount)` concatenates strings.
- [ ] **D.** They are created as `BLOB`, so Pandas prints byte arrays.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 1 explicitly defines `unit_price REAL` and `amount REAL`.
- **Option B (Correct):** SQLite `REAL` maps to 64-bit floating-point numbers (`float64` in Pandas), which is why all amounts print as `65000.0`, `12000.0`, `800.0`, `154800.0`, etc.
- **Option C (Incorrect):** Only IDs, names, status, and dates are `TEXT`.
- **Option D (Incorrect):** No `BLOB` columns are defined.

</details>

---

### 90. Question

In `sql.ipynb` Cell 35, look at the `customer_id` ordering in the printed output:

```rust
  order_id customer_id   amount  grand_total  customer_total  overall_rank  cust_rank
0       O1          C1  65000.0     167600.0         77800.0             1          1
1       O6          C1  12000.0     167600.0         77800.0             3          2
2       O3          C1    800.0     167600.0         77800.0             6          3
3       O2          C2  12000.0     167600.0         12000.0             3          1
4       O4          C3  65000.0     167600.0         77000.0             1          1
5       O8          C3  12000.0     167600.0         77000.0             3          2
6       O7          C4    800.0     167600.0           800.0             6          1
```

Why are the rows ordered by `customer_id` (`C1, C1, C1, C2, C3, C3, C4`) and `amount DESC` within each customer even though the outer query has no final `ORDER BY` clause?

- [ ] **A.** Because the last window function evaluated (`ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY amount DESC)`) sorted the rows by `(customer_id ASC, amount DESC)` during SQLite's window execution pass.
- [ ] **B.** Because `orders` was inserted in the order `O1, O6, O3, O2, O4, O8, O7`.
- [ ] **C.** Because `WHERE STATUS='completed'` always sorts alphabetically by `customer_id`.
- [ ] **D.** Because `pd.read_sql_query` automatically sorts DataFrames by the second column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** SQLite evaluates window functions sequentially by sorting for each `OVER` specification; since `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY amount DESC)` is the final window spec, the intermediate stream leaves SQLite ordered by `(customer_id ASC, amount DESC)` (note `O6` before `O3`).
- **Option B (Incorrect):** In Cell 1, `orders` was inserted as `O1, O2, O3, O4, O5, O6, O7, O8`.
- **Option C (Incorrect):** `WHERE` filtering does not sort rows.
- **Option D (Incorrect):** `pd.read_sql_query` preserves the exact row order returned by SQLite.

</details>

---

### 91. Question

In `sql.ipynb` Cell 1, `conn.executescript(...)` is used to create tables and insert rows, whereas `sql(query)` uses `pd.read_sql_query(query, conn)`. Why is `conn.executescript()` used in Cell 1 instead of `pd.read_sql_query()`?

- [ ] **A.** `executescript()` can execute multiple semicolon-separated SQL statements (`CREATE TABLE` / `INSERT`) at once that do not return result sets, whereas `pd.read_sql_query()` expects a single query returning rows.
- [ ] **B.** `pd.read_sql_query()` cannot read from `:memory:` SQLite connections.
- [ ] **C.** `executescript()` converts SQLite syntax automatically into MySQL Workbench `.sql` files.
- [ ] **D.** `executescript()` is required whenever `pandas` is imported.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `sqlite3.Connection.executescript()` executes a batch of multiple DDL/DML statements separated by semicolons (`CREATE TABLE ...; CREATE TABLE ...;`), whereas `pd.read_sql_query()` executes a single `SELECT` query and builds a DataFrame from its result rows.
- **Option B (Incorrect):** `sql(query)` uses `pd.read_sql_query` on `:memory:` in every subsequent cell.
- **Option C (Incorrect):** `executescript()` executes SQLite statements directly; it does not export MySQL files.
- **Option D (Incorrect):** Importing `pandas` does not require `executescript()`.

</details>

---

### 92. Question

Suppose in `sql.ipynb` you run:

```python
print(sql("""
SELECT p.category,
       COUNT(o.order_id) AS completed_orders,
       SUM(o.amount) AS category_revenue
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id AND o.status = 'completed'
GROUP BY p.category
ORDER BY category_revenue DESC
"""))
```

Using the exact data in `sql.ipynb` Cell 1, what rows are printed? (Select every correct statement.)

- [ ] **A.** `Tech` has `completed_orders = 2` and `category_revenue = 130000.0` (because `O5` is cancelled and excluded).
- [ ] **B.** `Furniture` has `completed_orders = 3` and `category_revenue = 36000.0` (`O2, O6, O8`).
- [ ] **C.** `Office` has `completed_orders = 2` and `category_revenue = 1600.0` (`O3, O7`).
- [ ] **D.** `Tech` has `completed_orders = 3` and `category_revenue = 195000.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `P1` (`Tech`) appears in `O1` (completed), `O4` (completed), and `O5` (cancelled). The `ON ... AND o.status = 'completed'` condition matches only `O1` and `O4` → `2` orders, `130000.0`.
- **Option B (Correct):** `P2` (`Furniture`, `12000`) appears in `O2, O6, O8` (all completed) → `3` orders, `36000.0`.
- **Option C (Correct):** `P3` (`Office`, `800`) appears in `O3, O7` (both completed) → `2` orders, `1600.0`.
- **Option D (Incorrect):** Including `O5` (`65000.0`) violates `o.status = 'completed'`.

</details>

---

### 93. Question

In `sql.ipynb` Cell 1, `orders.order_id` is declared `TEXT PRIMARY KEY`. If a user accidentally tries to run `INSERT INTO orders VALUES ('O1', 'C2', 'P3', 800, 'completed', '2025-03-25')`, what happens?

- [ ] **A.** SQLite raises an `IntegrityError: UNIQUE constraint failed: orders.order_id` because `'O1'` already exists as a primary key.
- [ ] **B.** SQLite overwrites the existing `'O1'` row silently.
- [ ] **C.** SQLite inserts `'O1'` as a duplicate row alongside the original `'O1'`.
- [ ] **D.** SQLite automatically renames the new key to `'O9'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Primary keys enforce uniqueness (and non-nullity in standard SQL); inserting a duplicate `'O1'` triggers a `UNIQUE constraint failed` `IntegrityError`.
- **Option B (Incorrect):** Silent replacement only occurs with explicit `INSERT OR REPLACE` / `REPLACE INTO`.
- **Option C (Incorrect):** Primary keys forbid duplicate values.
- **Option D (Incorrect):** `TEXT PRIMARY KEY` never auto-increments or renames string IDs.

</details>

---

### 94. Question

Look at `sql.ipynb` Cell 25 again (`SELECT order_id, amount FROM orders WHERE amount > (SELECT AVG(amount) FROM orders WHERE status='completed')`). If we instead want orders whose `amount` exceeds the average of ALL 8 orders (including cancelled `O5`), how does the threshold change?

- [ ] **A.** The threshold increases from `23942.86` to `29075.0`, and the returned orders (`O1, O4, O5`) remain the same (`65000.0 > 29075.0`).
- [ ] **B.** The threshold decreases from `23942.86` to `12000.0`.
- [ ] **C.** All 8 orders pass the filter.
- [ ] **D.** Zero orders pass the filter.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Completed sum = `167600` (`7` rows → avg `23942.86`). Adding cancelled `O5` (`65000`) makes total sum = `232600` (`8` rows → avg `232600 / 8 = 29075.0`). Since the only amounts in `orders` are `800`, `12000`, and `65000`, the same three `65000.0` orders (`O1, O4, O5`) exceed `29075.0`.
- **Option B (Incorrect):** Including a `65000` order increases, not decreases, the average.
- **Option C (Incorrect):** `12000` and `800` orders are below `29075.0`.
- **Option D (Incorrect):** `65000.0 > 29075.0` is true for three orders.

</details>

---

### 95. Question

An analyst runs this CTE query against the `sql.ipynb` tables:

```sql
WITH CitySpend AS (
    SELECT c.city, c.name, SUM(o.amount) AS total_spend
    FROM orders o
    INNER JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.status = 'completed'
    GROUP BY c.city, c.name
),
RankedCity AS (
    SELECT city, name, total_spend,
           RANK() OVER (PARTITION BY city ORDER BY total_spend DESC) AS rnk
    FROM CitySpend
)
SELECT city, name, total_spend
FROM RankedCity
WHERE rnk = 1
ORDER BY city;
```

What rows does this query return on the `sql.ipynb` dataset?

- [ ] **A.** `('Bangalore', 'Charlie', 77000.0)`, `('Delhi', 'Bob', 12000.0)`, `('Mumbai', 'Alice', 77800.0)`
- [ ] **B.** `('Bangalore', 'Charlie', 77000.0)`, `('Delhi', 'Bob', 77000.0)`, `('Mumbai', 'Alice', 77800.0)`
- [ ] **C.** `('Mumbai', 'Alice', 77800.0)` only
- [ ] **D.** `('Bangalore', 'Charlie', 77000.0)`, `('Delhi', 'Bob', 12000.0)`, `('Mumbai', 'Alice', 77800.0)`, `('Mumbai', 'Dave', 800.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Filtering `o.status = 'completed'` excludes `O5`, so `Bob` (`Delhi`) has `12000.0`, `Charlie` (`Bangalore`) has `77000.0`, `Alice` (`Mumbai`) has `77800.0` (`rnk = 1`), and `Dave` (`Mumbai`) has `800.0` (`rnk = 2`, excluded by `WHERE rnk = 1`).
- **Option B (Incorrect):** `77000.0` for Bob would only occur if `status = 'completed'` were omitted.
- **Option C (Incorrect):** `PARTITION BY city` computes `rnk = 1` separately for each city, returning 3 cities.
- **Option D (Incorrect):** `Dave` gets `rnk = 2` in Mumbai and is filtered out by `WHERE rnk = 1`.

</details>

---

### 96. Question

In `sql.ipynb` Cell 1, `orders` has 8 rows and `products` has 3 rows. What happens if someone accidentally omits the `ON` condition in a join and writes `SELECT * FROM orders CROSS JOIN products` (or `FROM orders, products` without `WHERE`)?

- [ ] **A.** It produces a Cartesian product of `8 × 3 = 24` rows, pairing every order with every product.
- [ ] **B.** It returns `8` rows by automatically matching `product_id`.
- [ ] **C.** It returns `3` rows.
- [ ] **D.** SQLite raises a syntax error because `CROSS JOIN` does not exist.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without a join predicate (`ON` or `WHERE`), a `CROSS JOIN` pairs every row of `orders` (`8`) with every row of `products` (`3`), producing `24` rows.
- **Option B (Incorrect):** Automatic matching on same-named columns only occurs with `NATURAL JOIN`, not `CROSS JOIN` or comma joins.
- **Option C (Incorrect):** It multiplies row counts (`8 × 3`), not `min(8, 3)`.
- **Option D (Incorrect):** `CROSS JOIN` is valid standard SQL supported by both SQLite and MySQL.

</details>

---

### 97. Question

Which of the following modifications to `sql.ipynb` Cell 35 would compute a *running cumulative total* per customer in chronological order (`order_date` ascending) rather than the flat `customer_total`?

- [ ] **A.** Replace `SUM(amount) OVER(PARTITION BY customer_id)` with `SUM(amount) OVER(PARTITION BY customer_id ORDER BY order_date)`.
- [ ] **B.** Replace `PARTITION BY customer_id` with `GROUP BY customer_id`.
- [ ] **C.** Move `SUM(amount)` inside the `WHERE` clause.
- [ ] **D.** Replace `OVER()` with `OVER(ORDER BY grand_total)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Adding `ORDER BY order_date` inside `OVER(PARTITION BY customer_id ...)` activates the default cumulative frame (`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`), computing a chronological running total per customer just like `Pre-Notes.md`'s Running Total example.
- **Option B (Incorrect):** `GROUP BY` cannot replace `PARTITION BY` inside `OVER()`.
- **Option C (Incorrect):** Aggregates and window functions cannot go in `WHERE`.
- **Option D (Incorrect):** `grand_total` is a column alias from the same `SELECT` list and cannot be referenced inside another window's `OVER(...)` clause.

</details>

---

### 98. Question

In `sql.ipynb`, why does Cell 27 (`SELECT ALL_COLUMNS FROM orders where customer_id in (SELECT customer_id FROM customers WHERE tier='Gold')`) have no output, whereas Cell 28 (`SELECT * FROM orders where customer_id in (...)`) prints 5 rows?

- [ ] **A.** Cell 27 is a markdown-style pseudocode illustration using the placeholder `ALL_COLUMNS`, whereas Cell 28 wraps the valid `SELECT *` SQL string inside `print(sql(...))`.
- [ ] **B.** Cell 27 uses lowercase `where` which SQLite rejects.
- [ ] **C.** Cell 27 omits parentheses around `SELECT customer_id ...`.
- [ ] **D.** Cell 28 runs on MySQL while Cell 27 runs on SQLite.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just like Cells 6, 12, and 24, Cell 27 is an unexecuted conceptual draft written in pseudocode (`ALL_COLUMNS`), whereas Cell 28 is the executed Python call `print(sql(...))` using valid `SELECT *`.
- **Option B (Incorrect):** Cell 28 also uses lowercase `where` and executes cleanly.
- **Option C (Incorrect):** Cell 27 actually includes the parentheses around the subquery.
- **Option D (Incorrect):** The entire `sql.ipynb` notebook runs on `sqlite3` in-memory.

</details>

---

### 99. Question

Suppose you execute this query on the `sql.ipynb` tables:

```sql
SELECT c.name, COUNT(o.order_id) AS cancelled_count
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id AND o.status = 'cancelled'
GROUP BY c.customer_id, c.name
ORDER BY cancelled_count DESC, c.name ASC;
```

Which statements accurately describe the output? (Select every correct statement.)

- [ ] **A.** All 4 customers appear in the output (`Bob`, `Alice`, `Charlie`, `Dave`).
- [ ] **B.** `Bob` has `cancelled_count = 1`, while `Alice`, `Charlie`, and `Dave` each have `cancelled_count = 0`.
- [ ] **C.** Using `COUNT(*)` instead of `COUNT(o.order_id)` here would wrongly report `1` for `Alice`, `Charlie`, and `Dave` instead of `0`.
- [ ] **D.** Only `Bob` appears in the output because `LEFT JOIN` drops customers with zero cancelled orders.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `customers` is on the left of `LEFT JOIN`, and `o.status = 'cancelled'` is inside `ON` (not `WHERE`), so all 4 customers remain.
- **Option B (Correct):** Only `O5` (`C2`, `Bob`) has `status = 'cancelled'`. For `Alice`, `Charlie`, and `Dave`, `o.order_id` is `NULL`, so `COUNT(o.order_id)` returns `0`.
- **Option C (Correct):** `COUNT(*)` counts the `NULL`-padded row for `Alice`, `Charlie`, and `Dave` as `1`, whereas `COUNT(o.order_id)` ignores `NULL` and accurately returns `0`.
- **Option D (Incorrect):** `LEFT JOIN` with the condition in `ON` preserves unmatched left rows.

</details>

---

### 100. Question

Which Python snippet using `sql.ipynb`'s `conn` properly prevents SQL injection when filtering `orders` by a user-supplied `tier_input` variable?

- [ ] **A.** `pd.read_sql_query("SELECT o.* FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.tier = ?", conn, params=(tier_input,))`
- [ ] **B.** `pd.read_sql_query(f"SELECT o.* FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.tier = '{tier_input}'", conn)`
- [ ] **C.** `conn.executescript(f"SELECT * FROM customers WHERE tier = {tier_input}")`
- [ ] **D.** `pd.read_sql_query("SELECT * FROM customers WHERE tier = tier_input", conn)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `?` placeholder and `params=(tier_input,)` to `pd.read_sql_query` uses parameterized binding, preventing SQL injection.
- **Option B (Incorrect):** Python f-string interpolation directly embeds user input into SQL, creating a SQL injection vulnerability.
- **Option C (Incorrect):** `executescript()` with f-string interpolation is doubly dangerous against injection and does not return a DataFrame.
- **Option D (Incorrect):** SQL treats `tier_input` as a nonexistent column name rather than the Python variable.

</details>

### 101. Question

```sql
SELECT SUM(o.amount) AS mumbai_completed_revenue
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE c.city = 'Mumbai' AND o.status = 'completed';
```

Using the `sql.ipynb` dataset (`C1` Alice in Mumbai: `O1=65000`, `O3=800`, `O6=12000`; `C4` Dave in Mumbai: `O7=800`, all `completed`), what exact integer value does this query return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `78600`

#### Explanations:
- **Step 1:** Identify customers in `'Mumbai'`: `C1` (`Alice`) and `C4` (`Dave`).
- **Step 2:** Sum completed orders for `C1`: `65000 + 800 + 12000 = 77800`.
- **Step 3:** Add completed orders for `C4`: `800`.
- **Step 4:** Total = `77800 + 800 = 78600`.

</details>

---

### 102. Question

```rust
Table A (column k): 1, 1, 2, 3, NULL   (5 rows)
Table B (column k): 1, 2, 2, 4         (4 rows)
```

```sql
SELECT *
FROM A
INNER JOIN B ON A.k = B.k;
```

How many rows are returned by this `INNER JOIN`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- **Key `1`:** `2` rows in `A` × `1` row in `B` = `2` matched rows.
- **Key `2`:** `1` row in `A` × `2` rows in `B` = `2` matched rows.
- **Key `3` in `A`:** No match in `B` → `0` rows.
- **Key `NULL` in `A`:** `NULL = k` is never true in SQL (`UNKNOWN`) → `0` rows.
- **Key `4` in `B`:** No match in `A` → `0` rows.
- **Total:** `2 + 2 = 4` rows.

</details>

---

### 103. Question

```rust
Table A (column k): 1, 1, 2, 3, NULL   (5 rows)
Table B (column k): 1, 2, 2, 4         (4 rows)
```

```sql
SELECT *
FROM A
LEFT JOIN B ON A.k = B.k;
```

How many rows are returned by this `LEFT JOIN`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
- **Key `1`:** `2` rows in `A` × `1` row in `B` = `2` rows.
- **Key `2`:** `1` row in `A` × `2` rows in `B` = `2` rows.
- **Key `3` in `A`:** Unmatched left row, preserved with `NULL`s for `B` = `1` row.
- **Key `NULL` in `A`:** Unmatched left row (`NULL` never equals `B.k`), preserved with `NULL`s for `B` = `1` row.
- **Total:** `2 + 2 + 1 + 1 = 6` rows.

</details>

---

### 104. Question

```rust
Table A (column k): 1, 1, 2, 3, NULL   (5 rows)
Table B (column k): 1, 2, 2, 4         (4 rows)
```

```sql
SELECT *
FROM A
FULL OUTER JOIN B ON A.k = B.k;
```

How many rows are returned by this `FULL OUTER JOIN` (or its MySQL simulation via `LEFT JOIN` + `UNION` + unmatched `RIGHT JOIN`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
- **Matched rows:** Key `1` (`2 × 1 = 2`) + Key `2` (`1 × 2 = 2`) = `4` rows.
- **Unmatched rows from `A`:** Key `3` (`1` row) + Key `NULL` (`1` row) = `2` rows.
- **Unmatched rows from `B`:** Key `4` (`1` row).
- **Total:** `4 + 2 + 1 = 7` rows.

</details>

---

### 105. Question

```sql
SELECT p.category,
       COUNT(o.order_id) AS order_count,
       SUM(o.amount) AS total_revenue,
       AVG(o.amount) AS avg_amount
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'completed'
GROUP BY p.category;
```

Using the `sql.ipynb` dataset (`O1, O4` are `Tech` completed at `65000`; `O5` is `Tech` cancelled; `O2, O6, O8` are `Furniture` completed at `12000`; `O3, O7` are `Office` completed at `800`), which statements are accurate? (Select every correct statement.)

- [ ] **A.** Exactly 3 category rows are returned (`Tech`, `Furniture`, `Office`).
- [ ] **B.** `Tech` has `order_count = 2`, `total_revenue = 130000.0`, and `avg_amount = 65000.0`.
- [ ] **C.** `Furniture` has `order_count = 3` and `total_revenue = 36000.0`.
- [ ] **D.** `Office` has `order_count = 2` and `avg_amount = 1600.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All three categories have at least one completed order, so `GROUP BY p.category` yields 3 rows.
- **Option B (Correct):** `O1` and `O4` (`O5` is excluded by `WHERE o.status = 'completed'`) sum to `130000.0`, with average `65000.0`.
- **Option C (Correct):** `O2`, `O6`, and `O8` (`3 × 12000.0`) sum to `36000.0`.
- **Option D (Incorrect):** `Office` has `total_revenue = 1600.0` (`800 + 800`), so `avg_amount = 1600.0 / 2 = 800.0`, not `1600.0`.

</details>

---

### 106. Question

```sql
-- Table T has 5 rows for column v:
-- (100), (NULL), (200), (300), (NULL)
SELECT AVG(v) FROM T;
```

What exact integer value does `AVG(v)` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `200`

#### Explanations:
- **Step 1:** `SUM(v)` sums the non-null values: `100 + 200 + 300 = 600`.
- **Step 2:** `COUNT(v)` counts only non-null values: `3` (ignoring the two `NULL` rows).
- **Step 3:** `AVG(v) = 600 / 3 = 200`.

</details>

---

### 107. Question

```sql
-- Table T has 5 rows for column v:
-- (100), (NULL), (200), (300), (NULL)
SELECT COUNT(*) AS total_rows,
       COUNT(v) AS non_null_rows,
       SUM(v) * 1.0 / COUNT(*) AS avg_treating_null_as_zero
FROM T;
```

What values are returned by `total_rows`, `non_null_rows`, and `avg_treating_null_as_zero`?

- [ ] **A.** `5`, `3`, and `120.0`
- [ ] **B.** `5`, `3`, and `200.0`
- [ ] **C.** `3`, `3`, and `200.0`
- [ ] **D.** `5`, `5`, and `120.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `COUNT(*)` counts all `5` rows; `COUNT(v)` counts `3` non-null values; `SUM(v) * 1.0 / COUNT(*) = 600.0 / 5 = 120.0`.
- **Option B (Incorrect):** `200.0` is `AVG(v)` (`600 / 3`), not `SUM(v) / COUNT(*)`.
- **Option C (Incorrect):** `COUNT(*)` includes rows containing `NULL`, so `total_rows` is `5`.
- **Option D (Incorrect):** `COUNT(v)` skips the 2 `NULL` values, returning `3`.

</details>

---

### 108. Question

```sql
SELECT SUM(o.amount)
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
WHERE p.category = 'Tech' AND o.status = 'completed';
```

Using the `sql.ipynb` dataset (`P1` Laptop Pro is the only `Tech` product at `65000`; `O1, O4` are completed and `O5` is cancelled), what whole number is returned? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `130000`

#### Explanations:
- **Step 1:** Only `P1` belongs to `'Tech'`.
- **Step 2:** Orders referencing `P1` are `O1` (`65000`, `completed`), `O4` (`65000`, `completed`), and `O5` (`65000`, `cancelled`).
- **Step 3:** Filtering `o.status = 'completed'` keeps `O1` and `O4`: `65000 + 65000 = 130000`.

</details>

---

### 109. Question

```sql
-- Scores table rows: (E1, 500), (E2, 500), (E3, 400), (E4, 300), (E5, 300), (E6, 100)
SELECT emp, score,
       ROW_NUMBER() OVER (ORDER BY score DESC) AS rn,
       RANK() OVER (ORDER BY score DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY score DESC) AS drnk
FROM Scores;
```

Which statements about the row for `E6` (`score = 100`) and `E4` (`score = 300`) are true? (Select every correct statement.)

- [ ] **A.** For `E6` (`score = 100`), `rn = 6`, `rnk = 6`, and `drnk = 4`.
- [ ] **B.** For `E4` (`score = 300`), `rnk = 4` and `drnk = 3`.
- [ ] **C.** For `E3` (`score = 400`), `rn = 3`, `rnk = 3`, and `drnk = 2`.
- [ ] **D.** For `E6` (`score = 100`), `rnk = 4` and `drnk = 6`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Across `[500, 500, 400, 300, 300, 100]`: `ROW_NUMBER` is `1, 2, 3, 4, 5, 6`; `RANK` is `1, 1, 3, 4, 4, 6`; `DENSE_RANK` is `1, 1, 2, 3, 3, 4`. So `E6` gets `(6, 6, 4)`.
- **Option B (Correct):** Both `300` rows (`E4, E5`) share `RANK = 4` and `DENSE_RANK = 3`.
- **Option C (Correct):** `E3` (`400`) is the 3rd row (`rn = 3, rnk = 3`) and the 2nd distinct score (`drnk = 2`).
- **Option D (Incorrect):** Swaps `RANK` (`6`) and `DENSE_RANK` (`4`).

</details>

---

### 110. Question

```rust
Orders:
| Customer | Order_Date | Amount |
| -------- | ---------- | ------ |
| Aman     | 2024-01-01 | 500    |
| Aman     | 2024-01-05 | 700    |
| Aman     | 2024-01-09 | 300    |
| Priya    | 2024-01-02 | 800    |
| Priya    | 2024-01-08 | 400    |
```

```sql
SELECT Customer, Order_Date, Amount,
       SUM(Amount) OVER (PARTITION BY Customer ORDER BY Order_Date) AS Running_Total
FROM Orders;
```

What is the positive difference between Aman's `Running_Total` on `2024-01-05` and Priya's `Running_Total` on `2024-01-02`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `400`

#### Explanations:
- **Step 1:** Aman's partition running totals: `2024-01-01` → `500`; `2024-01-05` → `500 + 700 = 1200`.
- **Step 2:** Priya's partition running total on her first date `2024-01-02` → `800`.
- **Step 3:** Difference = `1200 - 800 = 400`.

</details>

---

### 111. Question

```rust
Orders:
('A', 400), ('A', 700), ('B', 900), ('C', 300), ('C', 500)
```

```sql
-- Query 1
SELECT Customer, SUM(Amount) AS total_amt
FROM Orders
WHERE Amount >= 500
GROUP BY Customer
HAVING SUM(Amount) > 800;

-- Query 2
SELECT Customer, SUM(Amount) AS total_amt
FROM Orders
GROUP BY Customer
HAVING SUM(Amount) > 800;
```

How do the outputs of Query 1 and Query 2 differ?

- [ ] **A.** Query 1 returns only `B (900)`, whereas Query 2 returns `A (1100)` and `B (900)`.
- [ ] **B.** Both Query 1 and Query 2 return `A (1100)` and `B (900)`.
- [ ] **C.** Query 1 returns `A (700)` and `B (900)`, whereas Query 2 returns `A (1100)`, `B (900)`, and `C (800)`.
- [ ] **D.** Both Query 1 and Query 2 return only `B (900)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Query 1, `WHERE Amount >= 500` drops `('A', 400)` and `('C', 300)` *before* grouping, leaving `A` with sum `700` (fails `> 800`), `B` with `900` (passes), and `C` with `500` (fails `> 800`). In Query 2, no `WHERE` filter runs, so `A` sums to `400 + 700 = 1100` (passes `> 800`), `B` sums to `900` (passes), and `C` sums to `800` (fails strict `> 800`).
- **Option B (Incorrect):** `WHERE Amount >= 500` reduces `A`'s sum in Query 1 below `800`.
- **Option C (Incorrect):** `700` fails `HAVING SUM(Amount) > 800`, and `800` fails strict `> 800`.
- **Option D (Incorrect):** In Query 2, `A` sums to `1100 > 800`.

</details>

---

### 112. Question

```sql
SELECT SUM(amount)
FROM (
    SELECT amount
    FROM orders
    WHERE status = 'completed'
    ORDER BY amount DESC, order_id ASC
    LIMIT 3 OFFSET 2
) sub;
```

On the `sql.ipynb` dataset (7 completed orders: `O1=65000`, `O4=65000`, `O2=12000`, `O6=12000`, `O8=12000`, `O3=800`, `O7=800`), what whole number does this query return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `36000`

#### Explanations:
- **Step 1:** Completed orders sorted by `amount DESC, order_id ASC`:
  `[O1: 65000, O4: 65000, O2: 12000, O6: 12000, O8: 12000, O3: 800, O7: 800]`.
- **Step 2:** `OFFSET 2` skips the first 2 rows (`O1` and `O4`).
- **Step 3:** `LIMIT 3` takes the next 3 rows (`O2: 12000`, `O6: 12000`, `O8: 12000`).
- **Step 4:** `SUM(amount) = 12000 + 12000 + 12000 = 36000`.

</details>

---

### 113. Question

Consider the following multi-step CTE query on the `sql.ipynb` schema:

```sql
WITH CustomerStats AS (
    SELECT c.customer_id, c.tier,
           SUM(o.amount) AS completed_spend,
           COUNT(o.order_id) AS completed_orders
    FROM customers c
    LEFT JOIN orders o
        ON c.customer_id = o.customer_id AND o.status = 'completed'
    GROUP BY c.customer_id, c.tier
)
SELECT tier,
       COUNT(*) AS total_customers,
       SUM(completed_spend) AS tier_spend
FROM CustomerStats
GROUP BY tier
HAVING SUM(completed_spend) > 10000;
```

Which statements accurately trace the execution and output of this query? (Select every correct statement.)

- [ ] **A.** `CustomerStats` produces exactly 4 rows (one per customer `C1`–`C4`), with `C2` (`Silver`) having `completed_spend = 12000` and `completed_orders = 1`.
- [ ] **B.** The outer `GROUP BY tier` aggregates `Gold` (`C1 + C3 = 77800 + 77000 = 154800`) and `Silver` (`12000`).
- [ ] **C.** `Bronze` (`C4`, `completed_spend = 800`) is excluded by `HAVING SUM(completed_spend) > 10000`, leaving 2 output rows (`Gold` and `Silver`).
- [ ] **D.** `C2` is excluded from `CustomerStats` because `O5` was cancelled.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `LEFT JOIN` keeps all 4 customers; `C2` has one completed order `O2 (12000)`.
- **Option B (Correct):** `Gold` sums `C1 (77800)` + `C3 (77000)` = `154800`, and `Silver` has `12000`.
- **Option C (Correct):** `Bronze` totals `800 <= 10000`, so `HAVING` drops `Bronze`, returning 2 rows.
- **Option D (Incorrect):** `C2` has completed order `O2` (`12000`), and `LEFT JOIN` would keep `C2` regardless.

</details>

---

### 114. Question

```sql
SELECT SUM(
    CASE
        WHEN status = 'completed' AND amount >= 12000 THEN amount
        ELSE 0
    END
) AS high_value_completed
FROM orders;
```

Using the 8 rows in `sql.ipynb`'s `orders` table (`O1: 65000 completed`, `O2: 12000 completed`, `O3: 800 completed`, `O4: 65000 completed`, `O5: 65000 cancelled`, `O6: 12000 completed`, `O7: 800 completed`, `O8: 12000 completed`), what exact integer is returned? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `166000`

#### Explanations:
- **Step 1:** Check each order against `status = 'completed' AND amount >= 12000`:
  - `O1`: `65000` (pass)
  - `O2`: `12000` (pass)
  - `O3`: `800` (fail → `0`)
  - `O4`: `65000` (pass)
  - `O5`: `cancelled` (fail → `0`)
  - `O6`: `12000` (pass)
  - `O7`: `800` (fail → `0`)
  - `O8`: `12000` (pass)
- **Step 2:** Sum = `65000 + 12000 + 65000 + 12000 + 12000 = 166000`.

</details>

---

### 115. Question

In `sql.ipynb`, compare `SELECT COUNT(tier) FROM customers` versus `SELECT COUNT(DISTINCT tier) FROM customers` versus `SELECT COUNT(c.tier) FROM orders o INNER JOIN customers c ON o.customer_id = c.customer_id`. What are the three integer results respectively?

- [ ] **A.** `4`, `3`, and `8`
- [ ] **B.** `3`, `3`, and `8`
- [ ] **C.** `4`, `3`, and `4`
- [ ] **D.** `4`, `4`, and `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `customers` has `4` rows (`C1: Gold`, `C2: Silver`, `C3: Gold`, `C4: Bronze`), so `COUNT(tier) = 4`, `COUNT(DISTINCT tier) = 3`, and joining all `8` orders in `orders` produces `8` non-null `c.tier` values (`COUNT(c.tier) = 8`).
- **Option B (Incorrect):** `COUNT(tier)` without `DISTINCT` counts all 4 customer rows.
- **Option C (Incorrect):** Joining with `orders` yields 8 order rows, not 4.
- **Option D (Incorrect):** There are only 3 distinct tiers (`Gold, Silver, Bronze`).

</details>

---

### 116. Question

```sql
SELECT DISTINCT o.customer_id, p.category
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'completed';
```

How many rows does this query return on the `sql.ipynb` dataset?

- [ ] **A.** `4`
- [ ] **B.** `6`
- [ ] **C.** `7`
- [ ] **D.** `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4` is the number of customers, not `(customer_id, category)` pairs.
- **Option B (Incorrect):** Misses one unique pair.
- **Option C (Correct):** Checking each completed order's `(customer_id, category)` pair:
  - `C1`: `O1`→`Tech`, `O3`→`Office`, `O6`→`Furniture` (`3` pairs)
  - `C2`: `O2`→`Furniture` (`1` pair; `O5` is cancelled)
  - `C3`: `O4`→`Tech`, `O8`→`Furniture` (`2` pairs)
  - `C4`: `O7`→`Office` (`1` pair)
  Total unique pairs = `3 + 1 + 2 + 1 = 7` rows.
- **Option D (Incorrect):** `O5` is cancelled, leaving 7 completed orders (all of which happen to represent distinct `(customer_id, category)` combinations).

</details>

---

### 117. Question

Which statements accurately compare `WHERE customer_id IN (SELECT customer_id FROM customers WHERE tier = 'Gold')` with an `INNER JOIN` on `customers` filtered by `c.tier = 'Gold'`? (Select every correct statement.)

- [ ] **A.** When `customers.customer_id` is a unique Primary Key, both approaches match the exact same set of rows from `orders`.
- [ ] **B.** If `customers` accidentally contained two rows with `customer_id = 'C1'` and `tier = 'Gold'`, the `INNER JOIN` would duplicate `C1`'s orders, whereas `WHERE customer_id IN (...)` would NOT duplicate `C1`'s orders.
- [ ] **C.** `INNER JOIN` allows selecting `c.name` and `c.city` in the outer `SELECT` list, whereas `WHERE customer_id IN (...)` cannot expose columns from `customers` in `SELECT`.
- [ ] **D.** `WHERE customer_id IN (...)` automatically includes customers who placed zero orders.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** With unique `customer_id` in `customers`, each order matches at most once, so both select the exact same 5 orders (`O1, O3, O4, O6, O8`).
- **Option B (Correct):** `IN (SELECT ...)` is a semi-join filter evaluated per outer row (never multiplying rows), whereas `INNER JOIN` creates one output row per matching pair.
- **Option C (Correct):** Only `JOIN` brings the inner table's columns into the outer `SELECT` scope.
- **Option D (Incorrect):** Querying `FROM orders` can never emit customers with zero orders.

</details>

---

### 118. Question

Table `X` has 3 rows with join key `k` = `[1, 1, 2]`, and Table `Y` has 4 rows with join key `k` = `[1, 1, 1, 3]`. How many rows does `SELECT * FROM X LEFT JOIN Y ON X.k = Y.k` return?

- [ ] **A.** `6`
- [ ] **B.** `7`
- [ ] **C.** `8`
- [ ] **D.** `12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `6` forgets to keep the unmatched `k = 2` row from `X`.
- **Option B (Correct):** For `k = 1`: `2` rows in `X` × `3` rows in `Y` = `6` rows. For `k = 2`: `0` matches in `Y`, preserved by `LEFT JOIN` as `1` row with `NULL`s for `Y`. Total = `6 + 1 = 7` rows.
- **Option C (Incorrect):** `k = 3` is in `Y` (the right table), so `LEFT JOIN` does NOT retain it.
- **Option D (Incorrect):** `12` is `3 × 4` (`CROSS JOIN`), not `LEFT JOIN`.

</details>

---

### 119. Question

```sql
SELECT ROUND(AVG(amount), 2) AS avg_completed_amount
FROM orders
WHERE status = 'completed';
```

Using `sql.ipynb`'s 7 completed orders (`65000, 12000, 800, 65000, 12000, 800, 12000`), what is the exact result rounded to 2 decimal places? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `23942.86`

#### Explanations:
- **Step 1:** Sum of the 7 completed orders = `65000 + 12000 + 800 + 65000 + 12000 + 800 + 12000 = 167600`.
- **Step 2:** Divide by `7`: `167600 / 7 = 23942.85714...`.
- **Step 3:** Rounded to 2 decimal places = `23942.86`.

</details>

---

### 120. Question

In `sql.ipynb` Cell 35, suppose we add one more column to the `SELECT` list:

```sql
SUM(amount) OVER (PARTITION BY customer_id ORDER BY amount DESC, order_id ASC) AS running_cust_sum
```

For customer `C1` (`O1: 65000`, `O6: 12000`, `O3: 800`) on completed orders, which statements are true? (Select every correct statement.)

- [ ] **A.** On row `O1`, `running_cust_sum` is `65000.0`.
- [ ] **B.** On row `O6`, `running_cust_sum` is `77000.0`.
- [ ] **C.** On row `O3`, `running_cust_sum` is `77800.0`.
- [ ] **D.** On all three rows of `C1`, `running_cust_sum` equals `167600.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sorted by `amount DESC, order_id ASC`, `O1` (`65000`) is first, so cumulative sum = `65000.0`.
- **Option B (Correct):** `O6` (`12000`) is second, so cumulative sum = `65000 + 12000 = 77000.0`.
- **Option C (Correct):** `O3` (`800`) is third, so cumulative sum = `77000 + 800 = 77800.0` (matching `C1`'s `customer_total`).
- **Option D (Incorrect):** `167600.0` is `grand_total` (`SUM(amount) OVER ()`), not `C1`'s partitioned running sum.

</details>

---

### 121. Question

```sql
SELECT
    CASE
        WHEN amount >= 50000 THEN 'High'
        WHEN amount >= 10000 THEN 'Mid'
        ELSE 'Low'
    END AS order_bucket,
    COUNT(*) AS cnt
FROM orders
WHERE status = 'completed'
GROUP BY order_bucket
HAVING COUNT(*) >= 3;
```

On `sql.ipynb`'s `orders` table, how many rows and which `order_bucket` does this query return?

- [ ] **A.** `1` row: `'Mid'` with `cnt = 3`
- [ ] **B.** `2` rows: `'High'` (`cnt = 3`) and `'Mid'` (`cnt = 3`)
- [ ] **C.** `3` rows: `'High'`, `'Mid'`, and `'Low'`
- [ ] **D.** `0` rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Among the 7 completed orders (`O5` is cancelled and excluded by `WHERE`):
  - `'High'` (`>= 50000`): `O1, O4` → `cnt = 2` (fails `HAVING COUNT(*) >= 3`).
  - `'Mid'` (`10000–49999`): `O2, O6, O8` → `cnt = 3` (passes `>= 3`).
  - `'Low'` (`< 10000`): `O3, O7` → `cnt = 2` (fails `>= 3`).
  Thus only `'Mid'` (`cnt = 3`) is returned.
- **Option B (Incorrect):** `O5` is cancelled, so `'High'` only has 2 completed orders, not 3.
- **Option C (Incorrect):** `'High'` and `'Low'` both have `cnt = 2 < 3`.
- **Option D (Incorrect):** `'Mid'` has `3` orders and passes `>= 3`.

</details>

---

### 122. Question

Which statements about executing multi-step CTEs and derived-table subqueries in MySQL Workbench (MySQL 8+) versus SQLite (`sql.ipynb`) are accurate? (Select every correct statement.)

- [ ] **A.** In MySQL, a derived table in `FROM (SELECT ...) alias_name` MUST be given an alias, whereas SQLite allows omitting the alias as seen in `sql.ipynb` Cell 32.
- [ ] **B.** Multiple CTEs in a single query are separated by commas after a single `WITH` keyword (e.g., `WITH A AS (...), B AS (...) SELECT ...`), rather than repeating `WITH`.
- [ ] **C.** A second CTE `B` defined in `WITH A AS (...), B AS (...)` can reference `A` in its `FROM` clause.
- [ ] **D.** In MySQL Workbench, `GROUP BY` aliases defined in `SELECT` (like `order_bucket` from a `CASE` expression) are permitted in `GROUP BY` and `ORDER BY`, though standard SQL evaluates `GROUP BY` logically before `SELECT`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** MySQL raises `Error 1248: Every derived table must have its own alias` when `ranked` is omitted, while SQLite permits unaliased `FROM (...)`.
- **Option B (Correct):** Chained CTEs share one leading `WITH` keyword separated by commas.
- **Option C (Correct):** Subsequent CTEs in the `WITH` list can query earlier CTEs cleanly.
- **Option D (Correct):** Both MySQL and SQLite extend standard SQL to allow `SELECT` aliases in `GROUP BY` and `HAVING`, and all dialects allow `SELECT` aliases in `ORDER BY`.

</details>

---

### 123. Question

Suppose you want to list every product in `products` that has NEVER had a `'cancelled'` order in `orders`. On `sql.ipynb`, which query accurately returns `P2` (`Office Chair`) and `P3` (`Notebook Bundle`) while excluding `P1` (`Laptop Pro`)?

- [ ] **A.**
```sql
SELECT p.product_id, p.product_name
FROM products p
LEFT JOIN orders o
    ON p.product_id = o.product_id AND o.status = 'cancelled'
WHERE o.order_id IS NULL;
```
- [ ] **B.**
```sql
SELECT p.product_id, p.product_name
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id
WHERE o.status != 'cancelled';
```
- [ ] **C.**
```sql
SELECT p.product_id, p.product_name
FROM products p
INNER JOIN orders o ON p.product_id = o.product_id
WHERE o.status != 'cancelled';
```
- [ ] **D.**
```sql
SELECT p.product_id, p.product_name
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id
WHERE o.order_id IS NULL;
```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Putting `o.status = 'cancelled'` in `ON` only joins cancelled orders; `P1` matches `O5`, while `P2` and `P3` have no cancelled orders so `o.order_id` is `NULL`, which `WHERE o.order_id IS NULL` selects.
- **Option B (Incorrect):** `P1` also has completed orders (`O1, O4`), so `WHERE o.status != 'cancelled'` would still return `P1`!
- **Option C (Incorrect):** Same bug as B (`O1, O4` make `P1` match `!= 'cancelled'`), plus it drops products with zero orders.
- **Option D (Incorrect):** Finds products with zero orders of *any* status (returns empty here).

</details>

---

### 124. Question

Revisit `Pre-Notes.md` Planning Ahead Exercise #5: "Find the top 5 cities by revenue during the last quarter, considering only completed orders." Suppose `Orders(order_id, customer_id, status, order_date)` links to `Customers(customer_id, city)` and `Payments(payment_id, order_id, paid_amount)` (one payment per completed order). Which SQL elements are required to answer this cleanly? (Select every correct statement.)

- [ ] **A.** Join `Orders` to `Customers` on `customer_id` and `Orders` to `Payments` on `order_id`.
- [ ] **B.** Filter `WHERE o.status = 'completed'` and `o.order_date BETWEEN ... AND ...` (last quarter range).
- [ ] **C.** Group by `c.city` and compute `SUM(pay.paid_amount) AS revenue`.
- [ ] **D.** Sort with `ORDER BY revenue DESC` and cap with `LIMIT 5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `city` comes from `Customers`, `status`/`order_date` from `Orders`, and `paid_amount` from `Payments`, requiring joins across all three tables.
- **Option B (Correct):** Row-level filters on order status and last-quarter dates belong in `WHERE`.
- **Option C (Correct):** City-level revenue requires `GROUP BY c.city` with `SUM(pay.paid_amount)`.
- **Option D (Correct):** Top 5 cities by revenue requires `ORDER BY revenue DESC LIMIT 5`.

</details>

---

### 125. Question

Trace the final output of this end-to-end analytical query on the `sql.ipynb` dataset:

```sql
WITH TierSummary AS (
    SELECT c.tier,
           COUNT(DISTINCT c.customer_id) AS buyers,
           SUM(o.amount) AS rev
    FROM orders o
    INNER JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.status = 'completed'
    GROUP BY c.tier
)
SELECT tier,
       buyers,
       rev,
       DENSE_RANK() OVER (ORDER BY rev DESC) AS rev_rank
FROM TierSummary
ORDER BY rev_rank ASC;
```

What exact output table does this query produce?

- [ ] **A.** `('Gold', 2, 154800.0, 1)`, `('Silver', 1, 12000.0, 2)`, `('Bronze', 1, 800.0, 3)`
- [ ] **B.** `('Gold', 5, 154800.0, 1)`, `('Silver', 1, 77000.0, 2)`, `('Bronze', 1, 800.0, 3)`
- [ ] **C.** `('Gold', 2, 154800.0, 1)`, `('Silver', 1, 12000.0, 1)`, `('Bronze', 1, 800.0, 1)`
- [ ] **D.** `('Bronze', 1, 800.0, 1)`, `('Silver', 1, 12000.0, 2)`, `('Gold', 2, 154800.0, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `TierSummary` filters `completed` orders, leaving `Gold` (`2` distinct buyers `C1, C3`; `rev = 154800.0`), `Silver` (`1` buyer `C2`; `rev = 12000.0`), and `Bronze` (`1` buyer `C4`; `rev = 800.0`). `DENSE_RANK() OVER (ORDER BY rev DESC)` assigns `1`, `2`, `3` respectively.
- **Option B (Incorrect):** Uses `COUNT` without `DISTINCT` (`5`) and includes cancelled order `O5` in `Silver` (`77000.0`).
- **Option C (Incorrect):** `ORDER BY rev DESC` is present inside `OVER()`, so ranks are `1, 2, 3`, not all `1`.
- **Option D (Incorrect):** Ranks by `rev DESC`, so `Gold` (`154800.0`) gets `rev_rank = 1`, not `3`.

</details>
