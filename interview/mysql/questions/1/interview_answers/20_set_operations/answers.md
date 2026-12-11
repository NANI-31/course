# Technical Interview Answers: Set Operations

---

### Question 1: What is the fundamental difference between relational `JOIN` operations and set operations (`UNION`, `INTERSECT`, `EXCEPT`)?

#### Direct Answer
`JOIN` operations combine tables **horizontally** by appending columns based on key relationships across entities. Set operations combine query results **vertically** by appending rows based on ordinal schema compatibility, producing a unified set.

#### Detailed Technical Explanation
In relational algebra:
- `JOIN` computes a constrained subset of the Cartesian product (`R ⨝ S`), increasing the degree (number of attributes) of the relation.
- Set operations (`R ∪ S`, `R ∩ S`, `R \ S`) operate on relations of identical arity (same number of columns) and compatible domains, altering the cardinality (number of rows) while keeping the degree constant.

---

### Question 2: What is the difference between a mathematical set and a multiset (bag) in relational databases?

#### Direct Answer
A **mathematical set** contains strictly unique elements with no duplicates. A **multiset (bag)** permits duplicate elements to exist multiple times.

#### Detailed Technical Explanation
Standard relational theory assumes sets. However, SQL implements multisets by default for performance reasons (avoiding automatic deduplication).
- `UNION`, `INTERSECT DISTINCT`, and `EXCEPT DISTINCT` enforce pure set semantics (deduplicating rows).
- `UNION ALL`, `INTERSECT ALL`, and `EXCEPT ALL` operate under multiset semantics (preserving row multiplicity).

---

### Question 3: Which set operator implements multiset union without duplicate elimination?

#### Direct Answer
**`UNION ALL`**.

#### Detailed Technical Explanation
`UNION ALL` streams rows from all input query branches directly into the client result pipeline without allocating a temporary table or executing a deduplicating sort pass.

---

### Question 4: When were `INTERSECT` and `EXCEPT` natively introduced in MySQL, and how were they emulated in earlier versions?

#### Direct Answer
`INTERSECT` and `EXCEPT` were natively introduced in **MySQL 8.0.31** (and are fully supported in MySQL 8.4 LTS). Prior to 8.0.31:
- `INTERSECT` was emulated using `INNER JOIN` or `WHERE EXISTS`.
- `EXCEPT` was emulated using `LEFT JOIN ... WHERE right.pk IS NULL` (anti-join) or `WHERE NOT EXISTS`.

#### Detailed Technical Explanation
```sql
-- Emulating A INTERSECT B before 8.0.31:
SELECT a.* FROM table_a a WHERE EXISTS (SELECT 1 FROM table_b b WHERE a.id = b.id);

-- Emulating A EXCEPT B before 8.0.31:
SELECT a.* FROM table_a a LEFT JOIN table_b b ON a.id = b.id WHERE b.id IS NULL;
```

---

### Question 5: How does the relational algebra of `A EXCEPT B` differ from `B EXCEPT A`?

#### Direct Answer
Set difference is **non-commutative**: `A EXCEPT B` returns rows present in `A` that do not exist in `B`, whereas `B EXCEPT A` returns rows present in `B` that do not exist in `A`.

#### Detailed Technical Explanation
If Set A = `{1, 2, 3}` and Set B = `{2, 3, 4}`:
- `A EXCEPT B` evaluates to `{1}`.
- `B EXCEPT A` evaluates to `{4}`.
- In contrast, `UNION` and `INTERSECT` are strictly commutative (`A ∪ B = B ∪ A`).

---

### Question 6: What physical mechanism does MySQL use to eliminate duplicate rows in a standard `UNION`?

#### Direct Answer
MySQL writes the rows from all participating queries into an internal in-memory temporary table (using the `TempTable` storage engine) with an internal hash index across all projected columns. If duplicates exist, the hash collision identifies them, and only distinct rows survive.

#### Detailed Technical Explanation
If the intermediate rowset exceeds `temptable_max_ram` or contains complex types, MySQL switches to an on-disk temporary table and executes an `O(N log N)` filesort deduplication algorithm.

---

### Question 7: Why is `UNION ALL` significantly faster and less resource-intensive than `UNION`?

#### Direct Answer
`UNION ALL` performs zero duplicate checking, eliminating the need to allocate internal temporary tables, compute hash keys, or perform sort operations. It streams rows directly from the storage engine to the network buffer in linear `O(N)` time.

#### Detailed Technical Explanation
For combining two 500,000-row result sets:
- `UNION` reads 1,000,000 rows, hashes or sorts all 1,000,000 rows, dedupes them, and emits the output.
- `UNION ALL` reads and immediately streams 1,000,000 rows with zero buffering, consuming near-zero temporary disk or RAM.

---

### Question 8: Under what circumstances will `UNION` spill from memory to disk during execution?

#### Direct Answer
When the memory required to store intermediate deduplication hash tables exceeds the `temptable_max_ram` system variable (default 1GB in MySQL 8.4) or when rows contain large BLOB/TEXT columns.

#### Detailed Technical Explanation
When memory limits are reached, the `TempTable` engine spills chunks to disk using memory-mapped files or an on-disk InnoDB temporary tablespace, dramatically increasing query latency due to disk I/O.

---

### Question 9: When is it safe and recommended to replace `UNION` with `UNION ALL`?

#### Direct Answer
Whenever the business logic does not require duplicate removal, or when the queries being combined are **mutually exclusive by definition** (e.g., querying separate date ranges or different partitions).

#### Detailed Technical Explanation
```sql
-- Safe: An employee cannot simultaneously have department_id = 1 AND department_id = 2
SELECT * FROM employees WHERE department_id = 1
UNION ALL
SELECT * FROM employees WHERE department_id = 2;
```
Using `UNION` here is pure waste because the row sets are disjoint by construction.

---

### Question 10: How does the Cost-Based Optimizer process `UNION ALL` query branches in parallel or streaming mode?

#### Direct Answer
The query execution engine streams branches sequentially or in interleaved pipelines. In MySQL 8.4, query rewrite optimizations can push down `WHERE` conditions and projections into each union branch, pruning unnecessary partitions before execution.

#### Detailed Technical Explanation
Each branch of a `UNION ALL` has its own isolated query execution plan (as seen in `EXPLAIN`). The engine executes branch 1, delivers results, then executes branch 2, pipeline-streaming results to the client.

---

### Question 11: What error occurs if two queries participating in a set operation have different numbers of projected columns?

#### Direct Answer
MySQL rejects the query at parse time with **`ERROR 1222 (21000): The used SELECT statements have a different number of columns`**.

#### Detailed Technical Explanation
In SQL, set operations require union compatibility: the relations must have identical arity. If Query 1 has 3 columns and Query 2 has 4 columns, MySQL cannot align rows positionally.
- Solution: Explicitly project `NULL` or constant literals for missing columns in the shorter query.

---

### Question 12: How does MySQL handle differing data types between corresponding columns in a set operation?

#### Direct Answer
MySQL resolves differing data types by converting the corresponding column in the final result set to the **highest common compatible data type** according to standard type promotion rules.

#### Detailed Technical Explanation
Type resolution hierarchy:
- Integer + Decimal -> `DECIMAL`
- Integer/Decimal + Float/Double -> `DOUBLE`
- Numeric + String -> `VARCHAR` / string
- String + Binary -> `VARBINARY`

---

### Question 13: If Query 1 projects `INT` and Query 2 projects `VARCHAR`, what is the resolved data type of the result set?

#### Direct Answer
The resolved data type is **`VARCHAR`** (string). All integers from Query 1 are converted to their string representations.

#### Detailed Technical Explanation
```sql
SELECT 42 AS val UNION ALL SELECT 'Text Literal';
```
The output column `val` is typed as `VARCHAR(12)` in the result set metadata, ensuring no data truncation occurs.

---

### Question 14: Which query in a set operation determines the resulting column names and aliases?

#### Direct Answer
The **first `SELECT` query** in the statement exclusively determines all column names, aliases, and display headers in the output.

#### Detailed Technical Explanation
```sql
SELECT employee_id AS staff_id, first_name AS given_name FROM employees
UNION ALL
SELECT department_id AS dept_id, department_name AS dept_name FROM departments;
```
The final result headers will be `staff_id` and `given_name`. The aliases `dept_id` and `dept_name` are parsed but discarded.

---

### Question 15: What happens if a developer attempts to use a column alias defined in the second query in an `ORDER BY` clause?

#### Direct Answer
MySQL raises **`ERROR 1054 (42S22): Unknown column '...' in 'order clause'`**.

#### Detailed Technical Explanation
Because the output relation inherits its schema strictly from the first query, the query engine only recognizes aliases established in the first query. Always reference the first query's aliases or use 1-based ordinal numbers (`ORDER BY 1, 2`).

---

### Question 16: Where must the `ORDER BY` clause be placed to sort the entire consolidated result of a set operation?

#### Direct Answer
At the **very end of the entire statement**, following the final `SELECT` query.

#### Detailed Technical Explanation
```sql
SELECT first_name, salary FROM employees WHERE department_id = 1
UNION ALL
SELECT first_name, salary FROM employees WHERE department_id = 2
ORDER BY salary DESC; -- Sorts the ENTIRE combined result set
```

---

### Question 17: How do you apply `ORDER BY` and `LIMIT` to an individual query branch participating in a `UNION`?

#### Direct Answer
Enclose each individual query branch in **parentheses**:
`(SELECT ... ORDER BY col LIMIT n) UNION ALL (SELECT ... ORDER BY col LIMIT m)`.

#### Detailed Technical Explanation
```sql
(SELECT last_name, salary FROM employees WHERE department_id = 1 ORDER BY salary DESC LIMIT 2)
UNION ALL
(SELECT last_name, salary FROM employees WHERE department_id = 2 ORDER BY salary DESC LIMIT 2);
```

---

### Question 18: Why are parentheses mandatory when combining branch-level `ORDER BY` with set operations?

#### Direct Answer
Without parentheses, the SQL parser interprets an `ORDER BY` or `LIMIT` clause at the end of the query as applying to the **entire unified result set**, causing syntax ambiguity or logic errors.

#### Detailed Technical Explanation
Parentheses establish syntactic boundaries, instructing the parser to treat the enclosed query as an isolated derived relation before passing its output to the set operator.

---

### Question 19: Does a branch-level `ORDER BY` without a `LIMIT` clause have any guaranteed effect on the final set output?

#### Direct Answer
No. The query optimizer is legally permitted to **optimize away and discard** a branch-level `ORDER BY` if it does not contain a `LIMIT`, because relational set operations define inputs as unordered multisets.

#### Detailed Technical Explanation
If you need guaranteed output ordering, you must always specify an `ORDER BY` on the final outer set operation.

---

### Question 20: How do you implement global pagination across a multi-source `UNION ALL` query?

#### Direct Answer
Wrap the entire `UNION ALL` expression inside a derived table or CTE, and apply `ORDER BY`, `LIMIT`, and `OFFSET` in the outer query.

#### Detailed Technical Explanation
```sql
SELECT * FROM (
    SELECT 'Active' AS status, order_id, order_date FROM active_orders
    UNION ALL
    SELECT 'Archived', order_id, order_date FROM archived_orders
) AS combined_orders
ORDER BY order_date DESC
LIMIT 20 OFFSET 40;
```

---

### Question 21: What is the syntax and behavior of `INTERSECT DISTINCT` versus `INTERSECT ALL`?

#### Direct Answer
- `INTERSECT DISTINCT` (or simply `INTERSECT`) returns unique rows common to both queries, eliminating duplicates.
- `INTERSECT ALL` preserves duplicate rows based on row multiplicity: if a row appears `M` times in Query 1 and `N` times in Query 2, `INTERSECT ALL` returns it **`min(M, N)` times**.

#### Detailed Technical Explanation
If Table A has three `'Bob'` rows and Table B has two `'Bob'` rows:
- `INTERSECT DISTINCT` returns one `'Bob'`.
- `INTERSECT ALL` returns two `'Bob'` rows (`min(3, 2) = 2`).

---

### Question 22: How does `INTERSECT` treat `NULL` values when comparing rows between two result sets?

#### Direct Answer
In set operations (`INTERSECT`, `UNION`, `EXCEPT`), two `NULL` values are treated as **identical / equal to each other** (`NULL <=> NULL` semantics).

#### Detailed Technical Explanation
Unlike relational comparisons (`=` where `NULL = NULL` is unknown), set operations adhere to the SQL standard's definition of row equivalence: a row `(1, NULL)` in Query 1 will successfully intersect with a row `(1, NULL)` in Query 2.

---

### Question 23: How does `EXCEPT` treat duplicate rows in the first query when comparing with the second query?

#### Direct Answer
- `EXCEPT DISTINCT` (default) completely eliminates all duplicate rows from the result.
- `EXCEPT ALL` accounts for counts: if a row appears `M` times in Query 1 and `N` times in Query 2, it is returned **`max(M - N, 0)` times**.

#### Detailed Technical Explanation
If Query 1 produces five copies of a row and Query 2 produces two copies:
- `EXCEPT DISTINCT` returns 0 copies (if it exists in Query 2, it is completely removed).
- `EXCEPT ALL` returns `5 - 2 = 3` copies.

---

### Question 24: How can `INTERSECT` be expressed alternatively using an `INNER JOIN` or `EXISTS` subquery?

#### Direct Answer
Using `INNER JOIN ... ON col1 <=> col2` or correlated `WHERE EXISTS (SELECT 1 FROM t2 WHERE t1.c1 <=> t2.c1)`.

#### Detailed Technical Explanation
```sql
SELECT DISTINCT e.first_name, e.last_name
FROM employees e
JOIN senior_staff s 
  ON e.first_name <=> s.first_name 
 AND e.last_name <=> s.last_name;
```

---

### Question 25: How can `EXCEPT` be expressed alternatively using a `LEFT JOIN ... WHERE right.pk IS NULL` anti-join?

#### Direct Answer
Execute a `LEFT JOIN` on all comparing columns and add a `WHERE right_table.primary_key IS NULL` filter.

#### Detailed Technical Explanation
```sql
SELECT a.employee_id
FROM employees a
LEFT JOIN assigned_employees b ON a.employee_id = b.employee_id
WHERE b.employee_id IS NULL;
```

---

### Question 26: How do set operations facilitate partitioning and historical table archiving in high-volume OLTP systems?

#### Direct Answer
They allow application queries to view current hot transactional tables and cold historical archive tables as a single logical relation using `UNION ALL` without requiring manual application merging.

#### Detailed Technical Explanation
```sql
CREATE VIEW view_all_invoices AS
SELECT * FROM current_invoices_2026
UNION ALL
SELECT * FROM archive_invoices_historical;
```
Client code queries `view_all_invoices`, and MySQL pushes partition filters down to the relevant underlying table.

---

### Question 27: How can `UNION ALL` be used to combine heterogeneous entity feeds (e.g., invoices, payments, credits) into a single ledger?

#### Direct Answer
Project common positional attributes (e.g., `transaction_id`, `account_id`, `amount`, `event_date`) across each entity table, using a constant literal column (e.g., `'INVOICE'`, `'PAYMENT'`) to distinguish the event type.

#### Detailed Technical Explanation
```sql
SELECT 'INVOICE' AS type, inv_id AS id, amount, inv_date AS date FROM invoices
UNION ALL
SELECT 'PAYMENT', pmt_id, -amount, pmt_date FROM payments
UNION ALL
SELECT 'CREDIT', cr_id, -amount, cr_date FROM credit_notes
ORDER BY date ASC;
```

---

### Question 28: How is `FULL OUTER JOIN` emulated in MySQL using `LEFT JOIN`, `RIGHT JOIN`, and `UNION ALL`?

#### Direct Answer
Combine a `LEFT JOIN` of the two tables with a `RIGHT JOIN` of the two tables that filters for unmatched records (`WHERE left.id IS NULL`), joined via `UNION ALL`.

#### Detailed Technical Explanation
```sql
SELECT a.*, b.* FROM a LEFT JOIN b ON a.id = b.id
UNION ALL
SELECT a.*, b.* FROM a RIGHT JOIN b ON a.id = b.id WHERE a.id IS NULL;
```

---

### Question 29: How do you write a query to detect whether two tables have identical contents using set operations?

#### Direct Answer
Execute `(SELECT * FROM A EXCEPT SELECT * FROM B) UNION ALL (SELECT * FROM B EXCEPT SELECT * FROM A)`. If the tables are identical, the result set contains **0 rows**.

#### Detailed Technical Explanation
If even a single row exists in Table A that differs from Table B, or in Table B that differs from Table A, the query outputs the discrepancy, making this the standard relational sanity check for database migrations and ETL validation.

---

### Question 30: What memory buffer variables control internal temporary table sizes during massive set operations?

#### Direct Answer
`temptable_max_ram` (controls in-memory allocation for the `TempTable` engine, default 1GB), `temptable_max_mmap`, and `sort_buffer_size`.

#### Detailed Technical Explanation
In MySQL 8.4, the `TempTable` storage engine manages intermediate result sets. If a `UNION` or `INTERSECT` deduplication buffer exceeds `temptable_max_ram`, MySQL spills to disk. Increasing `temptable_max_ram` or switching to `UNION ALL` avoids on-disk temporary tables.
