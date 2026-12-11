# Technical Interview Answers: Subqueries (Scalar, Multi-Row, and Correlated)

---

### Question 1: What is the technical definition of a subquery in MySQL, and where can subqueries be placed within a `SELECT` statement?

#### Direct Answer
A subquery is a `SELECT` query nested inside another SQL statement. It can be placed in the `SELECT` projection list (scalar subquery), the `FROM` clause (derived table), the `WHERE` or `HAVING` clauses (filtering predicate), and the `JOIN ... ON` condition.

#### Detailed Technical Explanation
In relational algebra, subqueries represent intermediate relation expressions.
- In `SELECT`: Must return at most 1 row and 1 column.
- In `FROM`: Evaluated as a derived table relation (must have an alias).
- In `WHERE`: Participates in scalar comparisons (`=`), set membership (`IN`), or existential tests (`EXISTS`).

---

### Question 2: What is a "Scalar Subquery", and what error occurs if a scalar subquery returns multiple rows?

#### Direct Answer
A Scalar Subquery is a subquery that evaluates to exactly **one value** (one row and one column). If it evaluates to multiple rows in a scalar context, MySQL aborts execution with **`ERROR 1242 (21000): Subquery returns more than 1 row`**.

#### Detailed Technical Explanation
```sql
-- Crashes with Error 1242 if multiple employees earn > 90000:
SELECT * FROM employees WHERE salary = (SELECT salary FROM employees WHERE salary > 90000);

-- If a scalar subquery returns 0 rows, it evaluates gracefully to NULL:
SELECT (SELECT salary FROM employees WHERE employee_id = 9999) AS non_existent_val; -- Returns NULL
```

---

### Question 3: What is a "Row Subquery" (multi-column subquery), and how is it used with tuple comparison syntax `(a, b) = (SELECT x, y ...)`?

#### Direct Answer
A Row Subquery returns a single row containing multiple columns, which is compared against an explicit tuple constructor in the outer query: `WHERE (col1, col2) = (SELECT x, y FROM ...)`.

#### Detailed Technical Explanation
```sql
SELECT employee_id, first_name, last_name 
FROM employees 
WHERE (department_id, salary) = (
    SELECT department_id, MAX(salary) 
    FROM employees 
    WHERE department_id = 1 
    GROUP BY department_id
);
```
Tuple comparisons allow evaluating multi-attribute keys in a single unified operation.

---

### Question 4: What is a "Derived Table" (table subquery in the `FROM` clause), and why must it always be given an explicit table alias?

#### Direct Answer
A Derived Table is a subquery appearing in the `FROM` clause that produces a temporary relational table. It **must always have an explicit table alias** so the query parser and outer clauses can reference its columns unambiguously.

#### Detailed Technical Explanation
Omitting the alias causes parse error `ERROR 1248 (42000): Every derived table must have its own alias`. In MySQL 8.4, derived tables are either merged into the outer query block or materialized into an in-memory `TempTable`.

---

### Question 5: How does MySQL 8.4's optimizer decide whether to merge a derived table into the outer query or materialize it?

#### Direct Answer
The optimizer automatically merges the derived table if the query contains no constructs that prevent merging (such as `GROUP BY`, `DISTINCT`, aggregate functions, `LIMIT`, or `UNION`). If any of these constructs are present, MySQL materializes the derived table.

#### Detailed Technical Explanation
Merging flattens the query into a single `SELECT` block, enabling index access on underlying tables. You can control this behavior via `SET optimizer_switch = 'derived_merge=on'` or with query hints (`/*+ MERGE(alias) */` vs `/*+ NO_MERGE(alias) */`).

---

### Question 6: What is the fundamental difference in execution mechanics between a Correlated Subquery and a Non-Correlated Subquery?

#### Direct Answer
A **Non-Correlated Subquery** is independent of the outer query; it is executed **once** prior to outer execution and its scalar value or result set is cached. A **Correlated Subquery** references columns from the outer query table, executing **once per candidate row** of the outer query.

#### Detailed Technical Explanation
- Non-Correlated: Evaluated upfront in `O(1)` or `O(M)` time.
- Correlated: Evaluated iteratively in `O(N · M)` time, where `N` is the number of outer rows and `M` is the complexity of the inner query, unless unnested or decorrelated by the optimizer.

---

### Question 7: Why are correlated subqueries in `SELECT` or `WHERE` clauses traditionally prone to quadratic `O(N · M)` execution bottlenecks?

#### Direct Answer
Because for every row inspected in the outer table, the database must execute the inner query anew, performing repeated index lookups or table scans, leading to exponential CPU and I/O degradation on large datasets.

#### Detailed Technical Explanation
If an outer query scans 100,000 rows and the correlated subquery performs a 1,000-row scan, the database performs 100,000,000 row inspections! Correlated subqueries should be refactored into `JOIN`s against pre-aggregated derived tables or window functions.

---

### Question 8: What is "Subquery Decorrelation", and how does the MySQL query optimizer automatically transform correlated subqueries into joins?

#### Direct Answer
Subquery Decorrelation is an optimization transformation where the CBO rewrites a correlated `EXISTS` or `IN` subquery into an internal **Semijoin** or **Anti-Join**, allowing the inner table to be scanned once and joined via indexes.

#### Detailed Technical Explanation
Decorrelation transforms an iterative nested loop into a set-based Hash Join or Index Nested-Loop Join, dropping the execution complexity from `O(N · M)` down to `O(N + M)`.

---

### Question 9: Can a correlated subquery reference outer query tables that are nested more than one level above it?

#### Direct Answer
Yes. A deeply nested subquery can legally reference columns from any enclosing query block at higher levels in the query tree.

#### Detailed Technical Explanation
```sql
SELECT * FROM table_1 t1 WHERE EXISTS (
    SELECT * FROM table_2 t2 WHERE EXISTS (
        SELECT * FROM table_3 t3 WHERE t3.id = t2.id AND t3.foreign_key = t1.id -- References t1!
    )
);
```

---

### Question 10: How do you rewrite a correlated subquery calculating departmental averages into a high-performance join against a derived table?

#### Direct Answer
Pre-aggregate the departmental averages once in a derived subquery inside the `FROM` clause, and join it back to the outer table on `department_id`.

#### Detailed Technical Explanation
```sql
-- SLOW (Correlated subquery runs for every employee):
SELECT e.* FROM employees e 
WHERE e.salary > (SELECT AVG(sub.salary) FROM employees sub WHERE sub.dept_id = e.dept_id);

-- FAST (Pre-aggregated derived table runs ONCE):
SELECT e.* 
FROM employees e
JOIN (
    SELECT dept_id, AVG(salary) AS avg_sal 
    FROM employees 
    GROUP BY dept_id
) d ON e.dept_id = d.dept_id
WHERE e.salary > d.avg_sal;
```

---

### Question 11: How does the `IN` operator evaluate a subquery, and what is its relationship to `= ANY`?

#### Direct Answer
`expression IN (subquery)` tests whether `expression` is equal to any value in the multiset returned by the subquery. In MySQL and the SQL standard, `IN` is **100% syntactically and semantically identical to `= ANY (subquery)`**.

#### Detailed Technical Explanation
During parsing, MySQL's query rewriter translates `IN` directly into an `Item_in_subselect` node, which evaluates identically to `= ANY`.

---

### Question 12: What is the difference between `ANY` (or `SOME`) and `ALL` when applied to inequality operators (`>`, `<`)?

#### Direct Answer
- `> ANY (subquery)` evaluates to `TRUE` if the outer value is greater than **at least one** value in the subquery (equivalent to `> MIN(subquery)`).
- `> ALL (subquery)` evaluates to `TRUE` if the outer value is greater than **every single value** in the subquery (equivalent to `> MAX(subquery)`).

#### Detailed Technical Explanation
`SOME` is an exact ANSI synonym for `ANY`. Both operators allow multi-row quantitative comparisons without requiring explicit aggregate subqueries.

---

### Question 13: What does `WHERE salary > ALL (SELECT salary FROM employees WHERE dept_id = 3)` evaluate to?

#### Direct Answer
It returns rows where `salary` is strictly greater than the **maximum salary** found in Department 3.

#### Detailed Technical Explanation
If Department 3 salaries are `(68000, 72000)`, `> ALL` requires `salary > 72000`. Any employee earning 72,001 or higher satisfies the condition.

---

### Question 14: How does `> ALL` behave when the subquery returns zero rows (an empty set)?

#### Direct Answer
`> ALL (empty set)` evaluates to **`TRUE`**.

#### Detailed Technical Explanation
In formal predicate logic, universal quantification over an empty set is vacuously true. Because there are no values in the subquery to violate the condition "greater than all", the expression evaluates to `TRUE` for all rows.

---

### Question 15: How does `> ALL` behave when the subquery returns a single `NULL` value among valid numbers?

#### Direct Answer
It evaluates to **`UNKNOWN`** (or `FALSE` in `WHERE`), returning **zero rows**.

#### Detailed Technical Explanation
`val > ALL (10, 20, NULL)` expands to `val > 10 AND val > 20 AND val > NULL`. Because `val > NULL` evaluates to `UNKNOWN`, the entire conjunction evaluates to `UNKNOWN`, failing the `WHERE` filter.

---

### Question 16: How does the `EXISTS` operator evaluate a correlated subquery? Does the column projection in `SELECT 1` versus `SELECT *` affect performance?

#### Direct Answer
`EXISTS` evaluates whether the subquery returns at least one row. The column projection (`SELECT 1`, `SELECT *`, `SELECT NULL`) has **zero performance impact** because MySQL optimizes away the select list entirely, inspecting only row presence.

#### Detailed Technical Explanation
By convention, database engineers write `EXISTS (SELECT 1 FROM ...)` to make it clear to human readers that specific column values are ignored.

---

### Question 17: Why is `NOT EXISTS` strictly preferred over `NOT IN` when the subquery column permits `NULL` values?

#### Direct Answer
Because if the subquery returns even a single `NULL` value, `NOT IN` evaluates to `UNKNOWN` for all candidate rows, causing the query to return zero rows. `NOT EXISTS` is completely immune to `NULL` values.

#### Detailed Technical Explanation
`NOT EXISTS` tests row counts (`count > 0`), not three-valued value equality, making it robust against dirty data and missing foreign keys.

---

### Question 18: What is the "FirstMatch" strategy in MySQL's semijoin execution engine?

#### Direct Answer
FirstMatch scans the outer table and probes the inner table; as soon as the **first matching record** is found in the inner table, it terminates scanning the inner table for that row and outputs the outer record immediately.

#### Detailed Technical Explanation
This avoids duplicate row evaluation without requiring a deduplication hash table or distinct sorting pass.

---

### Question 19: How does MySQL's optimizer transform an `IN` or `EXISTS` subquery into a "MaterializeScan" or "MaterializeLookup"?

#### Direct Answer
MySQL executes the inner subquery once, writes the distinct keys into an in-memory temporary table with a hash index, and probes the hash table using outer table keys (`MaterializeLookup`) or scans the hash table (`MaterializeScan`).

#### Detailed Technical Explanation
In `EXPLAIN`, this appears as `<subquery2>` in the `table` column with `Extra: Materialize`.

---

### Question 20: What is "LooseScan" semijoin execution, and what index structure is required to trigger it?

#### Direct Answer
LooseScan traverses an index on the inner table, jumping directly from one distinct key value to the next (skips duplicate keys in the index), joining each unique key with the outer table.

#### Detailed Technical Explanation
It requires a composite or single-column B+Tree index on the inner table's joining column.

---

### Question 21: Why can't aggregate functions like `AVG()` or `MAX()` be placed directly in a `WHERE` clause without a subquery?

#### Direct Answer
Because the `WHERE` clause is evaluated before rows are aggregated into groups. Aggregate functions do not yet exist at the `WHERE` stage; a subquery is required to compute the aggregate in an isolated query pass.

#### Detailed Technical Explanation
`WHERE salary > AVG(salary)` throws `ERROR 1111 (HY000): Invalid use of group function`. The correct pattern is `WHERE salary > (SELECT AVG(salary) FROM employees)`.

---

### Question 22: How do you write a query to retrieve the single employee record holding the maximum salary across an enterprise?

#### Direct Answer
Filter where `salary = (SELECT MAX(salary) FROM employees)` or sort `ORDER BY salary DESC LIMIT 1`.

#### Detailed Technical Explanation
```sql
SELECT employee_id, first_name, last_name, salary
FROM employees
WHERE salary = (SELECT MAX(salary) FROM employees);
```
Using the subquery pattern correctly returns ties (if multiple employees share the peak salary).

---

### Question 23: How do you locate duplicate records in a table using a subquery with `GROUP BY` and `HAVING COUNT(*) > 1`?

#### Direct Answer
Filter the main table where the composite business key is `IN` a subquery grouping by that key with `HAVING COUNT(*) > 1`.

#### Detailed Technical Explanation
```sql
SELECT * FROM employees
WHERE email IN (
    SELECT email 
    FROM employees 
    GROUP BY email 
    HAVING COUNT(*) > 1
);
```

---

### Question 24: How do you find "orphaned" child records whose foreign key does not exist in a parent table using subqueries?

#### Direct Answer
Query the child table `WHERE NOT EXISTS (SELECT 1 FROM parent WHERE parent.id = child.parent_id)`.

#### Detailed Technical Explanation
```sql
SELECT ep.*
FROM employee_projects ep
WHERE NOT EXISTS (
    SELECT 1 FROM projects p WHERE p.project_id = ep.project_id
);
```

---

### Question 25: How do you construct a multi-level nested subquery to find employees working in departments whose average salary exceeds the overall company average?

#### Direct Answer
Nest an inner scalar subquery calculating overall company average inside a `HAVING` clause of an intermediate subquery calculating department averages, which in turn filters outer employee records.

#### Detailed Technical Explanation
```sql
SELECT employee_id, last_name, department_id, salary
FROM employees
WHERE department_id IN (
    SELECT department_id 
    FROM employees 
    GROUP BY department_id 
    HAVING AVG(salary) > (SELECT AVG(salary) FROM employees)
);
```

---

### Question 26: When is a `JOIN` architecturally superior to a subquery, and when is an `EXISTS` subquery superior to an `INNER JOIN`?

#### Direct Answer
A `JOIN` is superior when the query needs to **project attributes from both tables**. An `EXISTS` subquery is superior when filtering parent rows based on child row existence without risking duplicate row multiplication (fan-out).

#### Detailed Technical Explanation
Using `INNER JOIN` purely for filtering duplicates parent rows if a parent has multiple children, requiring an expensive `DISTINCT` pass. `EXISTS` eliminates duplicates naturally at the engine level.

---

### Question 27: Why does using an `INNER JOIN` purely for existential filtering risk the "Fan-Out Problem" (duplicate row inflation)?

#### Direct Answer
Because an `INNER JOIN` preserves the Cartesian multiplicity of the relationship: if a customer has 10 orders, joining `customers` with `orders` produces 10 identical customer rows.

#### Detailed Technical Explanation
`SELECT DISTINCT c.*` must sort all rows in a temporary table to deduplicate. `WHERE EXISTS` avoids the fan-out completely.

---

### Question 28: What is MySQL `ERROR 1093 (HY000): You can't specify target table for update in FROM clause`, and how is it bypassed using a derived subquery?

#### Direct Answer
MySQL prevents a query from modifying a table while simultaneously reading from that same table in a subquery to avoid race conditions and locking deadlocks. It is bypassed by nesting the subquery inside a derived table, forcing MySQL to materialize the intermediate result into memory before executing the update.

#### Detailed Technical Explanation
```sql
-- Fails with Error 1093:
-- UPDATE employees SET salary = salary * 1.05 WHERE salary < (SELECT AVG(salary) FROM employees);

-- Bypassed via derived table materialization:
UPDATE employees 
SET salary = salary * 1.05 
WHERE salary < (SELECT avg_sal FROM (SELECT AVG(salary) AS avg_sal FROM employees) AS tmp);
```

---

### Question 29: How does `EXPLAIN` represent subquery execution strategies (e.g., `<subquery2>`, `DEPENDENT SUBQUERY`, `MATERIALIZED`)?

#### Direct Answer
- `SUBQUERY`: Non-correlated subquery evaluated once.
- `DEPENDENT SUBQUERY`: Correlated subquery evaluated per outer row.
- `MATERIALIZED`: Subquery executed once and cached in an internal hash table.
- `<subqueryN>`: Refers to the materialized table produced by subquery `N`.

#### Detailed Technical Explanation
`DEPENDENT SUBQUERY` indicates potential performance degradation and should be investigated for join rewrite or decorrelation.

---

### Question 30: How do Common Table Expressions (CTEs) compare in readability, reusability, and optimizer treatment to complex nested subqueries?

#### Direct Answer
CTEs define named temporary result sets upfront using the `WITH` clause, drastically improving readability by eliminating deeply nested parenthesis hierarchies. In MySQL 8.4, CTEs and derived subqueries share identical optimizer treatment (both can be merged or materialized).

#### Detailed Technical Explanation
Additionally, a CTE can be referenced multiple times within the same statement without duplicating subquery text, allowing clean modular analytical SQL.
