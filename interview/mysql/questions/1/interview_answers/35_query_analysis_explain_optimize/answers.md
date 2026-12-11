# **Topic 35: Query Analysis, EXPLAIN, and Optimization — Interview Answers & Explanations**

---

### **Q1: What is the MySQL Cost-Based Optimizer (CBO), and how does it calculate the cost of competing query execution plans?**
**Direct Answer:**  
The Cost-Based Optimizer is the core query compilation engine that analyzes all logically equivalent physical execution paths for a declarative SQL statement and selects the plan with the lowest estimated total cost. The cost model assigns weights to physical disk block reads (I/O cost, default 1.0 per page) and in-memory row comparisons / evaluations (CPU cost, default 0.2 per row). The optimizer chooses the plan that minimizes `Total Cost = I/O Cost + CPU Cost`.

**Detailed Technical Explanation:**  
The optimizer evaluates access paths using statistical metadata stored in `mysql.innodb_table_stats` and `mysql.innodb_index_stats`. It estimates how many pages will be fetched from disk vs. the buffer pool, how many rows will be examined, and whether sorting or temporary tables are required. In complex multi-table joins, the optimizer evaluates join order permutations (`N!`) to choose the driving table that minimizes intermediate Cartesian row production.

---

### **Q2: What are the three distinct output formats of `EXPLAIN` in MySQL 8.4 (`TRADITIONAL`, `JSON`, and `TREE`), and what unique diagnostic information does each expose?**
**Direct Answer:**  
1. **`TRADITIONAL` (Default tabular format)**: Displays table-by-table access methods (`type`), chosen index (`key`), key length (`key_len`), estimated rows (`rows`), filtering selectivity (`filtered`), and operational notes (`Extra`).
2. **`JSON` (`EXPLAIN FORMAT=JSON`)**: Provides granular cost details (`query_cost`, `read_cost`, `eval_cost`, `prefix_cost`), used key parts, and subquery materialization details not visible in tabular output.
3. **`TREE` (`EXPLAIN FORMAT=TREE`)**: Represents the physical execution pipeline as a hierarchical Volcano iterator tree, displaying exact operator nesting, join algorithms (nested loop vs hash join), and filtering stages.

**Detailed Technical Explanation:**  
Tabular `EXPLAIN` can be deceptive because it represents multi-table queries linearly, obscuring the true hierarchical execution flow. `FORMAT=TREE` (and its execution counterpart `EXPLAIN ANALYZE`) clearly shows the parent-child relationships between operators:
```sql
EXPLAIN FORMAT=TREE SELECT * FROM employees WHERE department_id = 1;
-- -> Index lookup on employees using idx_dept (department_id=1)  (cost=0.70 rows=2)
```

---

### **Q3: How does `EXPLAIN ANALYZE` fundamentally differ from standard `EXPLAIN`, and why is it superior for diagnosing production performance regressions?**
**Direct Answer:**  
Standard `EXPLAIN` only **estimates** query execution based on static statistical approximations without actually executing the query. **`EXPLAIN ANALYZE` actually executes the query**, instrumenting every iterator in the execution tree to measure actual wall-clock execution time (in milliseconds), actual rows returned, and actual loop counts. It allows DBAs to immediately spot discrepancies between optimizer estimates and physical reality.

**Detailed Technical Explanation:**  
If the optimizer estimates `rows: 10`, it might select a Nested Loop Join. But if due to stale statistics or parameter skew the table actually contains `rows: 1,000,000`, the nested loop will take hours. Standard `EXPLAIN` will show `rows: 10` and look harmless; `EXPLAIN ANALYZE` reveals `(actual time=0.05..12450.2 rows=1000000 loops=1)`, immediately exposing the estimation failure.

---

### **Q4: What do the `actual time=start..end`, `rows=N`, and `loops=L` metrics represent inside an `EXPLAIN ANALYZE` iterator block?**
**Direct Answer:**  
- **`actual time=start..end`**: `start` is the average time (in milliseconds) taken by this iterator to return its **very first row**; `end` is the average time taken to return **all rows**.
- **`rows=N`**: The average number of rows returned by this iterator per loop iteration.
- **`loops=L`**: The number of times this iterator was invoked by its parent iterator. The total rows produced across the entire query is `N * L`.

**Detailed Technical Explanation:**  
In a nested loop join where the inner table lookup iterator has `rows=2 loops=500`:
- The inner table was searched 500 times (once for each driving row).
- On each search, it returned an average of 2 rows.
- Total rows produced by that iterator: `2 * 500 = 1,000` rows.
If `start` time is very high, the iterator spent significant time setting up (e.g. building a hash table or sorting); if `start` is low but `end` is high, the iterator spent time streaming many rows.

---

### **Q5: How does the MySQL 8.4 Volcano-iterator execution model process rows through query execution trees?**
**Direct Answer:**  
The Volcano-iterator model is a demand-driven (pull-based) pipelining model. Every relational operator (table scan, index seek, filter, sort, join) is implemented as an iterator object with an `Init()`, `Read()`, and `Close()` interface. The top-level root iterator calls `Read()` on its child iterator, which pulls a single tuple from its own child, cascading down to the physical storage engine leaf reader.

**Detailed Technical Explanation:**  
Instead of materializing entire intermediate tables in memory at each step, tuples are streamed upward row-by-row through the pipeline. A row is read from InnoDB, filtered by `WHERE`, joined with the right table, and sent across the client socket immediately. Non-streaming iterators (such as `Sort` or `Materialize`) are "pipeline breakers" that must consume all input rows before returning their first output row (`start` time increases).

---

### **Q6: Explain the access type (`type`) hierarchy in `EXPLAIN` from fastest to slowest (`const`, `eq_ref`, `ref`, `range`, `index`, `ALL`).**
**Direct Answer:**  
1. **`system` / `const`**: Single-row lookup on a primary key or `UNIQUE NOT NULL` index. Constant `O(1)` memory lookup.
2. **`eq_ref`**: One row read from this table for each row combination from the preceding table via a unique index. The optimal join access type.
3. **`ref`**: Multiple matching rows retrieved via a non-unique secondary index seek (`O(log N)` + row hits).
4. **`range`**: Index range scan traversing B+ tree leaf chains within bounded keys (`<`, `>`, `BETWEEN`, `IN`).
5. **`index`**: Full Index Scan scanning the entire B+ tree leaf chain from end to end (`O(N)` scan).
6. **`ALL`**: Full Table Scan reading every data page in the clustered table from disk (`O(N)` scan).

**Detailed Technical Explanation:**  
| Access Type | Index Used? | Seek or Scan? | Rows Evaluated |
| :--- | :--- | :--- | :--- |
| **`const`** | Yes (Unique/PK) | Point Seek | Exactly 1 |
| **`eq_ref`** | Yes (Unique/PK) | Point Seek per outer row | Exactly 1 per driving row |
| **`ref`** | Yes (Non-Unique) | Range Seek | Matches condition |
| **`range`** | Yes | Bounded Range Scan | Slice of index entries |
| **`index`** | Yes | Full Leaf Chain Scan | All index entries in table |
| **`ALL`** | No | Full Clustered Page Scan | Every single row in table |

---

### **Q7: What is the operational difference between `type: const` and `type: eq_ref`?**
**Direct Answer:**  
- **`const`**: Occurs when the primary table is queried directly with constant literal values on its primary key or unique index (`WHERE id = 5`). MySQL evaluates this once at query start and treats column values as constants throughout query execution.
- **`eq_ref`**: Occurs in a **JOIN** where the joined table is accessed via its primary key or unique index using values from the driving table (`ON a.user_id = b.id`). For every row in `a`, exactly one row is fetched from `b`.

**Detailed Technical Explanation:**  
Both represent the fastest possible single-row lookups. However, `const` executes exactly once for the entire query, whereas `eq_ref` executes once *for every candidate row* emitted by the preceding table in the join order.

---

### **Q8: What is the critical distinction between `type: index` and `type: ALL`? Why is `type: index` still considered an inefficient linear scan?**
**Direct Answer:**  
`type: ALL` scans every page of the clustered base table containing all columns. `type: index` scans every page of a secondary index B+ tree leaf chain. While `type: index` reads fewer total megabytes because secondary index entries are narrower than full rows, it is still an **`O(N)` Full Linear Scan** of every entry in the index, NOT an `O(log N)` index seek.

**Detailed Technical Explanation:**  
Developers often celebrate seeing a non-null `key` in `EXPLAIN`, missing that `type: index` means MySQL had to scan 10,000,000 index entries to evaluate the query. While faster than `ALL`, it consumes substantial CPU and memory bandwidth and should be optimized with sargable range predicates or composite indexes.

---

### **Q9: What does the `filtered` percentage in `EXPLAIN` represent, and why is a low `filtered` percentage (e.g. 10%) alarming on a high-row table?**
**Direct Answer:**  
The `filtered` column estimates the percentage of examined table rows that will satisfy the remaining `WHERE` conditions and be passed to the next join stage or client result set. A low `filtered` percentage (e.g. 10% on 1,000,000 examined rows) means the storage engine read 1,000,000 rows into server memory, only for the server layer to discard 900,000 rows (90%), indicating a severe lack of filtering indexes.

**Detailed Technical Explanation:**  
`Rows Passed to Next Step = rows * (filtered / 100)`. If `rows: 500000` and `filtered: 1.00`, MySQL reads 500,000 rows to produce just 5,000 rows. The 495,000 wasted row reads generate massive buffer pool churn and CPU overhead. Adding a composite index on the filtering columns eliminates the wasted reads.

---

### **Q10: What does `Extra: Using where` signify, and how does it relate to the boundary between the storage engine and the MySQL server layer?**
**Direct Answer:**  
`Extra: Using where` indicates that the MySQL Server layer is evaluating predicate filtering conditions on rows **after** they have been retrieved from the storage engine (InnoDB). It highlights the architectural boundary: the storage engine returned raw candidate records, and the server layer had to inspect row column values in memory to filter out non-matching rows.

**Detailed Technical Explanation:**  
When an index satisfies the entire condition directly at the engine level (or via Index Condition Pushdown), `Using where` may be absent or accompanied by `Using index condition`. If `Using where` appears alongside `type: ALL`, the engine read every physical row and passed it to the server to check the condition.

---

### **Q11: What causes MySQL to output `Extra: Using filesort`, and does filesort always involve writing temporary files to disk?**
**Direct Answer:**  
`Extra: Using filesort` occurs when MySQL cannot use an index to satisfy an `ORDER BY` clause, forcing the engine to sort rows in memory using an internal sorting algorithm. **No, filesort does not always write files to disk.** If the sort dataset fits within the memory threshold configured by `sort_buffer_size`, the sort executes purely in RAM (quicksort/merge sort). It spills to disk temporary files only when the dataset exceeds `sort_buffer_size`.

**Detailed Technical Explanation:**  
To check if filesort spilled to disk, monitor server status variables:
```sql
SHOW STATUS LIKE 'Sort_merge_passes';
```
If `Sort_merge_passes > 0`, the sort exceeded `sort_buffer_size` and performed multi-pass disk merges, introducing severe disk I/O latency.

---

### **Q12: What system variable controls the memory allocated for sorting, and what occurs when the sort size exceeds this buffer?**
**Direct Answer:**  
The session/global variable **`sort_buffer_size`** controls the per-thread memory buffer dedicated to filesort operations (default is 256 KiB). When the sort dataset exceeds `sort_buffer_size`, MySQL divides the data into chunks, sorts each chunk in memory, writes them to temporary disk files, and performs an external merge sort across disk chunks, significantly slowing down query completion.

**Detailed Technical Explanation:**  
`sort_buffer_size` is allocated per thread. Setting it excessively high (e.g. 64 MB) in a system with 1,000 concurrent connections can cause operating system Out-Of-Memory (OOM) crashes. It is best increased selectively for specific analytical batch sessions: `SET SESSION sort_buffer_size = 16 * 1024 * 1024;`.

---

### **Q13: What is the difference between single-pass and two-pass sorting in MySQL's filesort algorithm?**
**Direct Answer:**  
- **Single-Pass Sorting**: MySQL reads the sort key *plus all projected columns* into the sort buffer. After sorting, the result set is returned directly from the sort buffer with zero secondary disk lookups.
- **Two-Pass Sorting**: MySQL reads *only the sort key and row ID (primary key)* into the sort buffer. After sorting the keys, it performs a second pass reading each full row from the clustered table in sorted order.

**Detailed Technical Explanation:**  
MySQL automatically chooses Single-Pass if the total row width is less than `max_length_for_sort_data` (default 4096 bytes). Single-Pass uses more sort buffer memory but avoids random I/O. Two-Pass uses less sort buffer memory but incurs massive random I/O during the second row-fetching pass.

---

### **Q14: What conditions trigger `Extra: Using temporary`, and how does MySQL choose between the in-memory `TempTable` engine and on-disk InnoDB temporary tables?**
**Direct Answer:**  
`Extra: Using temporary` occurs when the optimizer must create an intermediate internal table to evaluate a query (common with `GROUP BY` on non-indexed columns, `DISTINCT`, `UNION`, or joins where `ORDER BY` columns belong to a non-driving table). MySQL 8.4 first creates the temporary table in RAM using the **`TempTable`** storage engine. If the table size exceeds `temptable_max_ram` (default 1 GiB), MySQL spills it to disk as an internal InnoDB temporary table.

**Detailed Technical Explanation:**  
In-memory `TempTable` allocations are fast, but spilling to on-disk InnoDB temporary tables creates heavy tablespace writes and redo logging. DBAs monitor this via `Created_tmp_disk_tables`. Eliminating `Using temporary` through composite indexes or query refactoring is a top tuning priority.

---

### **Q15: How can multi-table queries with `ORDER BY` or `GROUP BY` be restructured to eliminate temporary tables and filesort?**
**Direct Answer:**  
In a join query, MySQL can use an index for `ORDER BY` **strictly if the sort columns belong entirely to the first (driving) table in the join order**. If the query sorts by columns from the second table, MySQL is forced to buffer the intermediate join result into a temporary table and run filesort. To eliminate filesort:
1. Ensure the driving table has an index matching the `ORDER BY` columns.
2. Or rewrite the query using a deferred join / subquery that sorts the driving table before joining.

**Detailed Technical Explanation:**  
```sql
-- FORCES TEMPORARY TABLE AND FILESORT:
-- d is driving table, but sorting by e.salary (second table)
SELECT d.name, e.salary FROM departments d JOIN employees e ON d.id = e.dept_id ORDER BY e.salary DESC;

-- ELIMINATES TEMPORARY TABLE:
-- Drive from employees using index on salary, join departments second:
SELECT /*+ JOIN_ORDER(e, d) */ d.name, e.salary 
FROM employees e JOIN departments d ON e.dept_id = d.id ORDER BY e.salary DESC;
```

---

### **Q16: What is a "Sargable" (Search Argument Able) condition, and what mathematical property allows the B+ tree to execute an index seek?**
**Direct Answer:**  
A Sargable condition is a query predicate that isolates the indexed column on one side of a comparison operator without wrapping it in functions or transformations, allowing the engine to exploit the strict monotonic ordering of the B+ tree. The mathematical property is **monotonic order preservation**: for any two keys `k₁ < k₂`, their physical page locations in the B+ tree satisfy `Loc(k₁) < Loc(k₂)`. When an arbitrary function `f(k)` is applied to the column, monotonicity is broken, rendering tree traversal impossible.

**Detailed Technical Explanation:**  
In `f(col) = constant`, the B+ tree stores `col`, not `f(col)`. Because `f()` can be non-monotonic or arbitrary (e.g. `MD5()`, `YEAR()`), the database cannot binary-search the tree for the target hash. It must evaluate `f()` for every row in the table (`O(N)` scan).

---

### **Q17: Why does wrapping an indexed column in a function (such as `WHERE YEAR(created_at) = 2023` or `WHERE LOWER(email) = 'x'`) render the condition non-sargable?**
**Direct Answer:**  
Because the B+ tree index is constructed over the raw column values (`created_at`, `email`), not the evaluated output of the function. To test whether `YEAR(created_at) = 2023`, the storage engine cannot jump to an index entry because the index entries are timestamps (e.g. `'2023-05-12 14:32:00'`). The engine must evaluate the function for every row in the table, degrading the query into a full table scan.

**Detailed Technical Explanation:**  
To restore sargability:
- Rewrite the date filter into a bounded range: `WHERE created_at >= '2023-01-01' AND created_at < '2024-01-01'`.
- Or create a **Functional Index** in MySQL 8.4: `CREATE INDEX idx_hire_year ON employees ((YEAR(created_at)));`.

---

### **Q18: How should non-sargable arithmetic predicates (e.g. `WHERE salary * 1.10 > 100000.00`) be rewritten to restore index seeks?**
**Direct Answer:**  
Isolate the indexed column on one side of the operator by performing basic algebraic inversion on the constant literal:
`WHERE salary > 100000.00 / 1.10;` (evaluates to `WHERE salary > 90909.09`).
This leaves the indexed column `salary` naked, allowing the optimizer to perform an `O(log N)` index range seek directly to `90909.09`.

**Detailed Technical Explanation:**  
The MySQL optimizer does not perform algebraic rearrangement of variables inside predicates. If a column is multiplied, added, or divided, the optimizer treats the expression as an opaque black box and falls back to a full table scan. The developer must ensure the column identifier stands alone.

---

### **Q19: How does leading-wildcard pattern matching (`LIKE '%term'`) invalidate B+ tree seeks, and what architectural alternatives (such as fulltext or suffix indexing) solve it?**
**Direct Answer:**  
B+ tree string keys are sorted from left to right (lexicographically). A trailing wildcard (`LIKE 'term%'`) has a known starting prefix, allowing the B+ tree to binary-search directly to `'term'` and scan until the prefix changes (`range` scan). A leading wildcard (`LIKE '%term'`) has an unknown starting character; because matching words could start with any letter from A to Z, the tree cannot be searched and requires a full table scan.

**Detailed Technical Explanation:**  
**Architectural Solutions:**
1. **Full-Text Inverted Index**: For natural language search, use `FULLTEXT` indexing with `MATCH(col) AGAINST('term')`.
2. **Reverse / Suffix Index**: If searching for file extensions or suffixes (e.g. `LIKE '%.pdf'`), store a reversed functional index `((REVERSE(col)))` and query `WHERE REVERSE(col) LIKE REVERSE('%.pdf')` (`'fdp.%'`), enabling a fast index range scan.

---

### **Q20: Why does implicit character set or collation mismatch between joined tables disable index usage and force full table scans?**
**Direct Answer:**  
When joining two tables on string columns where Table A uses `utf8mb4_0900_ai_ci` and Table B uses `latin1` (or `utf8mb4_bin`), MySQL must convert one column's character encoding to match the other for every row comparison (e.g. `CONVERT(col USING utf8mb4)`). This internal conversion wraps the column in a function, rendering the join condition non-sargable and forcing a full table scan on the converted table.

**Detailed Technical Explanation:**  
In `EXPLAIN`, this appears as `type: ALL` on the joined table with `Using where`, even though an index exists on the join column! Ensure all relational foreign keys and join columns share identical data types, character sets, and collations across the entire schema.

---

### **Q21: What join algorithms does MySQL 8.4 support, and when does the optimizer choose a Hash Join over an Indexed Nested Loop Join?**
**Direct Answer:**  
MySQL 8.4 supports **Indexed Nested Loop Joins** and **Hash Joins** (Block Nested Loop was completely removed in MySQL 8.0.20 in favor of Hash Join). The optimizer chooses an Indexed Nested Loop Join when an index exists on the join column of the inner table (`type: ref` or `eq_ref`). When **no index exists** on an equi-join condition (`ON a.id = b.id`), the optimizer chooses a **Hash Join**.

**Detailed Technical Explanation:**  
Hash Join is significantly faster than the old Block Nested Loop join for unindexed joins. Instead of scanning the inner table repeatedly for every block of outer rows (`O(N * M)`), Hash Join builds an in-memory hash table on the smaller table and probes it in `O(N + M)` linear time.

---

### **Q22: How does an in-memory Hash Join operate mechanically during the Build and Probe phases?**
**Direct Answer:**  
1. **Build Phase**: The optimizer designates the smaller table as the build input. It reads all matching rows and builds an in-memory hash table in RAM (using join keys as hash keys) inside `join_buffer_size`.
2. **Probe Phase**: The optimizer streams rows from the larger table (probe input), hashes each row's join key, and performs an `O(1)` hash table lookup into the build table to emit matching joined rows.

**Detailed Technical Explanation:**  
If the build table exceeds `join_buffer_size`, MySQL spills the operation to disk using an On-Disk Hash Join algorithm (grace hash join), partitioning both tables into matching bucket files on disk using a hash function and joining each pair of bucket files sequentially.

---

### **Q23: What are Semi-Join transformations, and how does MySQL optimize `IN` and `EXISTS` subqueries into flat joins?**
**Direct Answer:**  
A Semi-Join is a relational operation that returns rows from an outer table if and only if there is at least one matching row in an inner subquery table, without duplicating outer rows when multiple matches exist. MySQL 8.4 automatically rewrites `WHERE col IN (SELECT ...)` and `WHERE EXISTS (SELECT ...)` subqueries into flattened semi-join execution strategies (Duplicate Weedout, FirstMatch, LooseScan, or Materialization).

**Detailed Technical Explanation:**  
In older MySQL versions, `WHERE id IN (SELECT ...)` was evaluated naively as a correlated subquery for every outer row. In MySQL 8.4, the optimizer flattens the subquery into the outer join graph, enabling join reordering, index lookups, and hash joins, eliminating the classic subquery performance penalty.

---

### **Q24: What is Subquery Materialization, and when does MySQL materialize non-correlated subqueries?**
**Direct Answer:**  
Subquery Materialization is an optimization where the MySQL engine executes an independent, non-correlated subquery once, stores its result set in an internal temporary in-memory hash index table, and then performs fast hash index lookups against that materialized table during the outer query execution.

**Detailed Technical Explanation:**  
Materialization is chosen when the subquery produces a moderate result set that is queried repeatedly by outer table rows. The in-memory hash table provides `O(1)` point lookups, avoiding re-evaluating the subquery or scanning underlying tables multiple times.

---

### **Q25: Explain the "High-Offset Pagination Trap" (`LIMIT 1000000, 20`) and how Keyset Pagination (Seek Method) solves it in `O(1)` time.**
**Direct Answer:**  
In `LIMIT 1000000, 20`, MySQL must fetch and scan all 1,000,020 rows from the storage engine, sort them, and discard the first 1,000,000 rows to return only 20 rows (`O(N)` cost). **Keyset Pagination** (Seek Method) avoids scanning previous pages by filtering on the last seen unique record identifier:
`WHERE id > 1000000 ORDER BY id ASC LIMIT 20;`
This performs an `O(log N)` B+ tree seek directly to `id = 1000000` and reads exactly 20 contiguous rows in constant `O(1)` time, completely independent of page depth.

**Detailed Technical Explanation:**  
Keyset pagination scales infinitely without latency degradation. For multi-column sorting (e.g. `ORDER BY created_at DESC, id DESC`), the seek predicate uses tuple comparison: `WHERE (created_at, id) < ('2023-01-01', 500) ORDER BY created_at DESC, id DESC LIMIT 20`.

---

### **Q26: How do you configure and monitor the MySQL Slow Query Log using `slow_query_log`, `long_query_time`, and `log_output`?**
**Direct Answer:**  
```sql
-- Enable slow query logging dynamically
SET GLOBAL slow_query_log = 'ON';
-- Log queries taking longer than 200 milliseconds (0.2s)
SET GLOBAL long_query_time = 0.2;
-- Log queries that perform full table scans
SET GLOBAL log_queries_not_using_indexes = 'ON';
-- Set output destination to FILE (standard) or TABLE (mysql.slow_log)
SET GLOBAL log_output = 'FILE';
```

**Detailed Technical Explanation:**  
The slow query log records execution timestamp, user host, query execution time, lock wait time, rows sent, rows examined, and the raw SQL text. It is the premier data source for identifying slow queries across production fleets.

---

### **Q27: What is the danger of setting `log_output = 'TABLE'` in high-throughput production environments?**
**Direct Answer:**  
Setting `log_output = 'TABLE'` directs MySQL to insert every slow query into the `mysql.slow_log` table inside the database instance itself. In high-traffic systems, this turns logging into a transactional bottleneck, causing lock contention, table locks, and disk I/O competition on the system tablespace. In production, always set `log_output = 'FILE'` and process log files asynchronously on disk.

**Detailed Technical Explanation:**  
The `mysql.slow_log` table uses the `CSV` storage engine by default, which does not support indexes or concurrent row-level locking. Inserting into it locks the file, slowing down the very queries you are attempting to diagnose.

---

### **Q28: What diagnostic views are provided by the `sys` schema (such as `sys.statement_analysis` and `sys.statements_with_full_table_scans`), and how do they aggregate performance metrics?**
**Direct Answer:**  
The `sys` schema is a collection of views built over `performance_schema` that aggregates and formats raw instrumentation timers into actionable metrics:
- **`sys.statement_analysis`**: Displays normalized query digests, total execution counts, total latency, average latency, rows examined, and full scan percentages.
- **`sys.statements_with_full_table_scans`**: Lists queries performing unindexed table scans, ranked by execution count and latency.
- **`sys.schema_unused_indexes`**: Identifies indexes that have received zero read lookups since server boot.

**Detailed Technical Explanation:**  
Queries in `statement_analysis` are "normalized digests" (literal values replaced with `?`). This groups millions of individual query executions (e.g. `SELECT * FROM users WHERE id = 1`, `WHERE id = 2`) into a single aggregated digest line, allowing DBAs to see which query patterns consume the highest total cluster CPU.

---

### **Q29: What server status variables (such as `Handler_read_rnd_next` and `Created_tmp_disk_tables`) provide immediate indicators of missing indexes across the entire instance?**
**Direct Answer:**  
- **`Handler_read_rnd_next`**: Increments every time MySQL reads the next row in a table scan. A high value relative to total queries indicates widespread full table scans across the instance.
- **`Created_tmp_disk_tables`**: Counts how many internal temporary tables spilled to disk. A high rate indicates large unindexed `GROUP BY` or `DISTINCT` operations exceeding `temptable_max_ram`.
- **`Sort_merge_passes`**: Indicates filesort operations spilling to disk due to insufficient `sort_buffer_size`.

**Detailed Technical Explanation:**  
```sql
SHOW GLOBAL STATUS WHERE Variable_name IN (
  'Handler_read_rnd_next', 
  'Handler_read_key', 
  'Created_tmp_disk_tables', 
  'Sort_merge_passes'
);
```
A healthy database will show `Handler_read_key` (index seeks) orders of magnitude higher than `Handler_read_rnd_next`.

---

### **Q30: How does `ANALYZE TABLE` update optimizer statistics, and what happens if a production table suffers from severely stale index statistics?**
**Direct Answer:**  
`ANALYZE TABLE` triggers InnoDB to resample the table's index B+ tree pages and rewrite persistent key distributions in `mysql.innodb_table_stats` and `mysql.innodb_index_stats`. If statistics become stale (common after massive data deletes or batch imports), the optimizer operates on outdated cardinality estimates and can catastrophically choose a Full Table Scan over an index seek, or select an inverted join order, turning a 5-millisecond query into a 30-second outage.

**Detailed Technical Explanation:**  
InnoDB uses background automatic statistics recalculation (`innodb_stats_auto_recalc = ON`), which triggers when more than 10% of rows in a table are modified. However, on multi-million row tables, 10% can be millions of rows before auto-recalc fires. Explicitly scheduling `ANALYZE TABLE` during maintenance windows ensures the optimizer's cost estimates remain accurate.
