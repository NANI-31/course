# Technical Interview Answers: NULL Handling and Three-Valued Logic

---

### Question 1: What is `NULL` in relational database management systems, and how does it differ from zero `0` and an empty string `''`?

#### Direct Answer
`NULL` represents the complete absence of a value or an unknown state of information. In contrast, `0` is a known, concrete numeric integer, and `''` (empty string) is a known character string of length 0. `NULL` is not equal to zero, not equal to an empty string, and not equal to another `NULL`.

#### Detailed Technical Explanation
In relational algebra, `NULL` is a marker, not a value. It participates in Three-Valued Logic (3VL). 
- `0` and `''` occupy actual physical data payload space in table records and evaluate to known booleans in comparisons.
- `NULL` requires 0 bytes in the column data payload in InnoDB; instead, its presence is recorded as a single bit in the record's null-byte bitmap header.

```sql
SELECT 
    (NULL IS NULL) AS null_is_null,
    (0 IS NULL) AS zero_is_null,
    ('' IS NULL) AS empty_is_null,
    (NULL = 0) AS null_eq_zero,
    (NULL = '') AS null_eq_empty;
```

```rust
+--------------+--------------+---------------+--------------+---------------+
| null_is_null | zero_is_null | empty_is_null | null_eq_zero | null_eq_empty |
+--------------+--------------+---------------+--------------+---------------+
|            1 |            0 |             0 |         NULL |          NULL |
+--------------+--------------+---------------+--------------+---------------+
```

---

### Question 2: How does the InnoDB storage engine physically store `NULL` values inside table pages and record headers?

#### Direct Answer
InnoDB stores `NULL` values by setting a bit flag in the **Null Bitmap** of the physical record header (preamble). When a column's bit is set to `1`, the column value is `NULL`, and InnoDB allocates **0 bytes** for that column in the record's data payload.

#### Detailed Technical Explanation
In the `COMPACT`, `DYNAMIC`, and `COMPRESSED` row formats, each record contains a header starting with variable-length field offsets, followed by the Null Bitmap. The Null Bitmap allocates `ceil(N / 8)` bytes, where `N` is the number of nullable columns in the table schema. If all nullable columns in a row are `NULL`, the entire data payload for those columns is omitted from disk, saving physical space.

---

### Question 3: Does declaring a column `NOT NULL` save physical disk space in InnoDB?

#### Direct Answer
Yes. Declaring columns `NOT NULL` can reduce or completely eliminate the Null Bitmap in the record header, and saves memory in execution buffers and secondary indexes.

#### Detailed Technical Explanation
If a table has zero nullable columns, InnoDB eliminates the Null Bitmap bytes entirely from the record header. Furthermore, in secondary B+tree index entries, nullable columns require an extra null-indicator byte. Declaring columns `NOT NULL` allows the optimizer to make cleaner cardinality estimations and avoid null-check branching during index scans.

---

### Question 4: How does Three-Valued Logic (3VL) work, and what are its three truth values?

#### Direct Answer
Three-Valued Logic extends traditional boolean logic (`TRUE`, `FALSE`) by introducing a third state: `UNKNOWN`. In SQL, comparisons involving `NULL` evaluate to `UNKNOWN`. In `WHERE` and `HAVING` filters, a row is returned only if the expression evaluates strictly to `TRUE`; rows evaluating to `FALSE` or `UNKNOWN` are filtered out.

#### Detailed Technical Explanation
Truth tables in 3VL:
- **AND**: `TRUE AND UNKNOWN = UNKNOWN`, `FALSE AND UNKNOWN = FALSE`, `UNKNOWN AND UNKNOWN = UNKNOWN`
- **OR**: `TRUE OR UNKNOWN = TRUE`, `FALSE OR UNKNOWN = UNKNOWN`, `UNKNOWN OR UNKNOWN = UNKNOWN`
- **NOT**: `NOT(TRUE) = FALSE`, `NOT(FALSE) = TRUE`, `NOT(UNKNOWN) = UNKNOWN`

---

### Question 5: Why does `col = NULL` or `col != NULL` always evaluate to `UNKNOWN` instead of `TRUE` or `FALSE`?

#### Direct Answer
Because `NULL` represents an unknown entity. In formal logic, asking whether an unknown value is equal or unequal to another unknown value cannot be determined, so the result is inherently `UNKNOWN`.

#### Detailed Technical Explanation
Because `col = NULL` evaluates to `UNKNOWN`, a filter like `WHERE col = NULL` will never return any rows, even for rows where `col` is physically `NULL`. To test for the presence of `NULL`, SQL provides the unary predicates `IS NULL` and `IS NOT NULL`.

---

### Question 6: What is the operational purpose of `IS NULL` and `IS NOT NULL`?

#### Direct Answer
`IS NULL` and `IS NOT NULL` are dedicated SQL operators that test the nullity of an expression. Unlike `=` and `!=`, they return a definitive boolean result: strictly `TRUE` (`1`) or `FALSE` (`0`), never `UNKNOWN`.

#### Detailed Technical Explanation
```sql
SELECT 
    employee_id,
    department_id,
    department_id IS NULL AS is_missing_dept,
    department_id IS NOT NULL AS has_dept
FROM employees
LIMIT 3;
```

```rust
+-------------+---------------+-----------------+----------+
| employee_id | department_id | is_missing_dept | has_dept |
+-------------+---------------+-----------------+----------+
|           1 |             1 |               0 |        1 |
|           2 |             1 |               0 |        1 |
|           3 |             2 |               0 |        1 |
+-------------+---------------+-----------------+----------+
```

---

### Question 7: What is the MySQL NULL-safe equality operator `<=>`, and how does its truth table differ from standard `=`?

#### Direct Answer
The `<=>` operator (NULL-safe equal) performs equality comparison like `=`, but returns `TRUE` (`1`) if both operands are `NULL`, and `FALSE` (`0`) if one operand is `NULL` and the other is not. It **never evaluates to `UNKNOWN`**.

#### Detailed Technical Explanation
| Left Operand | Right Operand | Standard `=` | NULL-Safe `<=>` |
| :--- | :--- | :--- | :--- |
| `10` | `10` | `1` (`TRUE`) | `1` (`TRUE`) |
| `10` | `20` | `0` (`FALSE`) | `0` (`FALSE`) |
| `10` | `NULL` | `NULL` (`UNKNOWN`) | `0` (`FALSE`) |
| `NULL` | `NULL` | `NULL` (`UNKNOWN`) | `1` (`TRUE`) |

---

### Question 8: What does `NULL = NULL` return versus `NULL <=> NULL`?

#### Direct Answer
`NULL = NULL` returns `NULL` (`UNKNOWN`). `NULL <=> NULL` returns `1` (`TRUE`).

#### Detailed Technical Explanation
In SQL standard relational theory, two unknown values cannot be asserted as equal. However, for programmatic joins, triggers, and change-data-capture (CDC) comparisons where detecting whether two nullable variables match is needed, `<=>` provides a binary true/false response.

---

### Question 9: In boolean expressions, what does `TRUE AND UNKNOWN`, `FALSE AND UNKNOWN`, and `TRUE OR UNKNOWN` evaluate to?

#### Direct Answer
- `TRUE AND UNKNOWN` evaluates to `UNKNOWN` (`NULL`).
- `FALSE AND UNKNOWN` evaluates to `FALSE` (`0`).
- `TRUE OR UNKNOWN` evaluates to `TRUE` (`1`).

#### Detailed Technical Explanation
The logic follows short-circuit principles:
- For `AND`, if one operand is `FALSE`, the outcome is guaranteed `FALSE` regardless of what the unknown value might be. If one operand is `TRUE`, the outcome depends on the unknown, remaining `UNKNOWN`.
- For `OR`, if one operand is `TRUE`, the outcome is guaranteed `TRUE` regardless of the unknown value.

---

### Question 10: What does `NOT (UNKNOWN)` evaluate to, and why does inverting a failed `WHERE` condition still not match `NULL` rows?

#### Direct Answer
`NOT (UNKNOWN)` evaluates to `UNKNOWN`. Therefore, neither `WHERE col = 10` nor `WHERE NOT (col = 10)` will match rows where `col IS NULL`.

#### Detailed Technical Explanation
Because `WHERE` filters out any row whose condition evaluates to `UNKNOWN`, a row with `col IS NULL` fails both the original predicate and the logically inverted predicate. To include missing values when filtering against a value, an explicit `OR col IS NULL` clause must be added.

---

### Question 11: What is the classic "NOT IN with NULL" trap in SQL subqueries?

#### Direct Answer
If the set returned by an `IN` subquery contains even a single `NULL` value, `WHERE col NOT IN (subquery)` evaluates to `UNKNOWN` or `FALSE` for every candidate row in the outer table, causing the query to return **zero rows**.

#### Detailed Technical Explanation
`x NOT IN (1, 2, NULL)` expands logically to:
`x != 1 AND x != 2 AND x != NULL`
Since `x != NULL` evaluates to `UNKNOWN`, the entire conjunction evaluates to `UNKNOWN` (or `FALSE` if `x` is 1 or 2). Because `UNKNOWN` never passes a `WHERE` filter, no rows can ever be returned.

---

### Question 12: Why does `WHERE id NOT IN (SELECT foreign_id FROM t2)` return 0 rows if `t2` contains even a single `NULL` value?

#### Direct Answer
Because the equality comparison against the `NULL` row produces `UNKNOWN`, turning the chained `AND` condition into `... AND UNKNOWN`, which guarantees the predicate cannot evaluate to `TRUE`.

#### Detailed Technical Explanation
```sql
-- Suppose department_id in employees contains values (1, 2, NULL)
SELECT * FROM departments 
WHERE department_id NOT IN (SELECT department_id FROM employees);
-- Returns 0 rows, even though department 3 has no employees!
```

---

### Question 13: How does `NOT EXISTS` avoid the NULL poisoning issue inherent in `NOT IN`?

#### Direct Answer
`NOT EXISTS` checks whether the correlated subquery returns at least one row, ignoring the nullity of the column values selected within the subquery.

#### Detailed Technical Explanation
`EXISTS` evaluates to `TRUE` if the inner query produces 1 or more rows, and `FALSE` if 0 rows are returned. It is purely an existence check, completely avoiding 3VL evaluation:
```sql
SELECT d.department_id, d.department_name
FROM departments d
WHERE NOT EXISTS (
    SELECT 1 FROM employees e WHERE e.department_id = d.department_id
);
```

---

### Question 14: How does an anti-join using `LEFT JOIN ... WHERE right_table.id IS NULL` compare in performance and safety to `NOT EXISTS`?

#### Direct Answer
Both are 100% safe against NULL poisoning. In MySQL 8.4's Cost-Based Optimizer, `LEFT JOIN ... WHERE right.id IS NULL` and `NOT EXISTS` are rewritten internally into identical anti-join execution plans (using hash anti-joins or nested loop anti-joins).

#### Detailed Technical Explanation
The anti-join plan scans the outer table, probes the inner table's index, and terminates the inner scan as soon as a single matching key is found, discarding matching rows.

---

### Question 15: How does MySQL evaluate `ALL` and `ANY` operators when the subquery contains `NULL` values?

#### Direct Answer
For `> ALL (subquery)`, if any row in the subquery is `NULL`, the condition can never evaluate to `TRUE`, returning 0 rows. For `= ANY (subquery)` (which is equivalent to `IN`), non-null matches still evaluate to `TRUE`.

#### Detailed Technical Explanation
`x > ALL (10, 20, NULL)` translates to `x > 10 AND x > 20 AND x > NULL`. Because `x > NULL` is `UNKNOWN`, the conjunction is `UNKNOWN`, failing the `WHERE` clause.

---

### Question 16: What is the difference between `IFNULL()` and `COALESCE()` in MySQL?

#### Direct Answer
`IFNULL(expr1, expr2)` is a MySQL-proprietary function accepting **exactly two arguments**. `COALESCE(expr1, expr2, ...)` is an ANSI SQL standard function accepting **any arbitrary number of arguments** (`1 to N`).

#### Detailed Technical Explanation
Both functions return the first non-`NULL` expression. `COALESCE()` evaluates expressions from left to right and short-circuits upon reaching the first non-NULL value. For cross-database portability (PostgreSQL, Oracle, SQL Server), `COALESCE()` is strongly preferred.

---

### Question 17: What standard defines `COALESCE()`, and how does it handle variable numbers of arguments?

#### Direct Answer
`COALESCE()` is defined in ANSI SQL-92. It evaluates arguments sequentially and returns the first non-`NULL` value. If all arguments evaluate to `NULL`, it returns `NULL`.

#### Detailed Technical Explanation
```sql
SELECT COALESCE(NULL, NULL, 'Third Choice', 'Fourth Choice') AS result;
-- Returns 'Third Choice'
```
Internally, `COALESCE(a, b, c)` is equivalent to:
`CASE WHEN a IS NOT NULL THEN a WHEN b IS NOT NULL THEN b ELSE c END`.

---

### Question 18: What is `NULLIF(expr1, expr2)`, and what is its most common real-world use case?

#### Direct Answer
`NULLIF(expr1, expr2)` returns `NULL` if `expr1 = expr2`; otherwise it returns `expr1`. Its most common use case is preventing **division-by-zero errors** by converting zero denominators into `NULL`.

#### Detailed Technical Explanation
```sql
-- Safe division using NULLIF
SELECT total_revenue / NULLIF(total_units, 0) AS safe_unit_price;
-- Also used to convert empty strings or sentinel codes to NULL
SELECT NULLIF(TRIM(user_input), '') AS sanitized_null;
```

---

### Question 19: How does `IF(expr1, expr2, expr3)` evaluate when `expr1` evaluates to `NULL`?

#### Direct Answer
When `expr1` is `NULL` (which evaluates to `UNKNOWN` in a boolean context), `IF()` takes the **false branch** and returns `expr3`.

#### Detailed Technical Explanation
MySQL's `IF(condition, true_val, false_val)` treats `UNKNOWN` identically to `FALSE`:
```sql
SELECT IF(NULL, 'Is True', 'Is False') AS if_null_eval;
-- Output: 'Is False'
```

---

### Question 20: How do you design a cascading fallback priority hierarchy across multiple contact phone numbers using `COALESCE()`?

#### Direct Answer
Supply the columns in order of descending preference as arguments to `COALESCE()`:
`COALESCE(mobile_phone, work_phone, home_phone, switchboard_phone)`.

#### Detailed Technical Explanation
The engine inspects the columns from left to right. The first non-NULL phone number encountered is immediately returned, skipping remaining columns.

---

### Question 21: What happens when an arithmetic operator (`+`, `-`, `*`, `/`) encounters a `NULL` operand?

#### Direct Answer
The operation evaluates to `NULL`. Any calculation involving an unknown value yields an unknown result.

#### Detailed Technical Explanation
`100 + NULL = NULL`, `50 * NULL = NULL`, `NULL / 10 = NULL`. To prevent `NULL` propagation from zeroing out calculations, always wrap nullable operands in `COALESCE(col, 0)`.

---

### Question 22: How does `COUNT(*)` differ from `COUNT(column_name)` when a table contains rows with `NULL`?

#### Direct Answer
`COUNT(*)` counts the total number of physical rows matching the query, regardless of whether columns contain `NULL`. `COUNT(column_name)` counts only rows where the specified column is **`NOT NULL`**.

#### Detailed Technical Explanation
```sql
-- Table with 5 rows, where 2 rows have department_id IS NULL:
SELECT 
    COUNT(*) AS total_rows,            -- 5
    COUNT(department_id) AS dept_rows; -- 3
```

---

### Question 23: How do aggregate functions like `SUM()`, `AVG()`, `MIN()`, and `MAX()` handle `NULL` values within a group?

#### Direct Answer
All aggregate functions (except `COUNT(*)`) silently **ignore and discard `NULL` values** prior to computing the aggregate result.

#### Detailed Technical Explanation
If a group has values `(10, 20, NULL, 30)`:
- `SUM()` computes `10 + 20 + 30 = 60`
- `AVG()` computes `60 / 3 = 20` (dividing by 3 non-null values, NOT 4!)
- `MIN()` returns `10`
- `MAX()` returns `30`

---

### Question 24: What does `SUM(col)` return for a table group that contains exclusively `NULL` values? How does that compare to `COUNT(col)`?

#### Direct Answer
`SUM(col)` returns **`NULL`**. In contrast, `COUNT(col)` returns **`0`**.

#### Detailed Technical Explanation
When no non-null values exist, `SUM()` cannot compute a number, returning `NULL`. In financial ledgers, wrap sums with `COALESCE(SUM(col), 0.00)` to ensure queries return numeric zero rather than `NULL` when tables are empty.

---

### Question 25: Why can computing an unshielded average `AVG(bonus)` lead to inflated or misleading business statistics?

#### Direct Answer
Because `AVG()` divides the sum only by the count of employees who actually received a bonus (`COUNT(bonus)`), rather than the total employee population (`COUNT(*)`).

#### Detailed Technical Explanation
If 1 out of 10 employees received a \$10,000 bonus and 9 have `bonus = NULL`:
- `AVG(bonus)` returns `$10,000` (misleading average recipient bonus)
- `AVG(COALESCE(bonus, 0.00))` returns `$1,000` (true workforce per-capita bonus)

---

### Question 26: Can `NULL` values be indexed in MySQL InnoDB B+Tree indexes?

#### Direct Answer
Yes. InnoDB fully indexes `NULL` values in both primary, secondary, and composite B+tree indexes.

#### Detailed Technical Explanation
In a B+tree index, `NULL` keys are placed at the lowest possible position in the sorted key sequence. When executing `WHERE col IS NULL`, InnoDB performs an efficient index point-seek or index range scan directly on the B+tree.

---

### Question 27: How does MySQL enforce a `UNIQUE` constraint on a column that permits `NULL` values?

#### Direct Answer
MySQL permits **multiple `NULL` values** in a column protected by a `UNIQUE` constraint. A unique index does not consider one `NULL` equal to another `NULL`.

#### Detailed Technical Explanation
According to ANSI SQL specifications, `NULL = NULL` is not true, so two rows each containing `NULL` in a unique column do not violate uniqueness. (Exception: In MySQL's NDB Cluster engine or certain other RDBMS configurations, behavior can differ, but in standard InnoDB, multiple NULLs are unconditionally allowed).

---

### Question 28: How does `ORDER BY column ASC` versus `ORDER BY column DESC` treat `NULL` values in MySQL?

#### Direct Answer
In MySQL:
- `ORDER BY col ASC` sorts `NULL` values **first** (at the top).
- `ORDER BY col DESC` sorts `NULL` values **last** (at the bottom).

#### Detailed Technical Explanation
MySQL considers `NULL` to be smaller than any non-null value during sorting. (Note: PostgreSQL defaults to `NULLS LAST` for ASC unless overridden; MySQL does not support the `NULLS FIRST / NULLS LAST` clause natively, requiring expression-based sorting).

---

### Question 29: How can you force `NULL` values to sort last in an ascending (`ASC`) query without changing the column collation?

#### Direct Answer
Order by `ISNULL(column) ASC, column ASC` (or `CASE WHEN col IS NULL THEN 1 ELSE 0 END ASC, col ASC`).

#### Detailed Technical Explanation
`ISNULL(col)` returns `0` for non-null values and `1` for `NULL`. Sorting `ISNULL(col) ASC` causes all non-null values (`0`) to appear first, and all `NULL` values (`1`) to be pushed to the bottom:
```sql
SELECT employee_id, department_id 
FROM employees 
ORDER BY ISNULL(department_id) ASC, department_id ASC;
```

---

### Question 30: How do relational `JOIN` operations behave when foreign key columns on both sides contain `NULL`?

#### Direct Answer
They will **not match**. In standard `INNER JOIN`, the join condition `table_a.key = table_b.key` evaluates to `UNKNOWN` when both keys are `NULL`, filtering the row out.

#### Detailed Technical Explanation
If matching records on `NULL` keys is explicitly required by the business logic, you must use the NULL-safe equality operator `<=>`:
```sql
SELECT * 
FROM staging_records s
JOIN production_records p ON s.legacy_code <=> p.legacy_code;
```
