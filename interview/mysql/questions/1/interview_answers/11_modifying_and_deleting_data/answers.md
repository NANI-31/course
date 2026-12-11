# Topic 11: Modifying & Deleting Data — Interview Answers & Explanations

> **Category**: Relational Modeling & Core DML (Phase 2, Section 11)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Questions Companion**: [Topic 11 Questions](file:///d:/Data/Github/course/mysql/interview/11_modifying_and_deleting_data/questions.md)  
> **Database Environment**: MySQL 8.4 LTS / 8.0 (`course_db`)

---

## 1. UPDATE Statements & Expression Mutations

### Question 1: What occurs physically inside the InnoDB storage engine when an `UPDATE` statement executes on a single row?
- **Direct Answer**: InnoDB acquires an Exclusive Row Lock (`LOCK_X`) on the primary clustered index record, writes the previous row image to the Undo Log, mutates the columns in the Buffer Pool page, appends mini-transaction change vectors to the Redo Log Buffer, and delete-marks/inserts secondary index entries if any indexed column values changed.
- **Detailed Explanation**: If the update is committed, the Redo Log is flushed to disk according to `innodb_flush_log_at_trx_commit`. The modified clustered page remains dirty in the Buffer Pool until flushed asynchronously by background page cleaner threads.

---

### Question 2: How does an in-place update differ from a delete-and-insert update within an InnoDB 16KB leaf page?
- **Direct Answer**:
  - *In-Place Update*: Occurs when the new data size is less than or equal to the previous data size, and no indexed columns are modified. InnoDB overwrites the page bytes directly in place without moving neighboring records.
  - *Delete-and-Insert*: Occurs when variable-length columns (`VARCHAR`, `TEXT`) expand in byte length, or when indexed columns are modified. InnoDB delete-marks the old record and inserts the new record elsewhere in the page (or splits the page if free space is exhausted).
- **Detailed Explanation**: In-place updates produce minimal undo logs and cause zero fragmentation. Delete-and-insert updates generate larger undo logs, fragment leaf pages, and require background purge threads to reclaim the delete-marked space.

---

### Question 3: What is the difference between setting a column to an absolute literal value versus updating with a relative expression?
- **Direct Answer**: Setting an absolute value (`SET status = 'ACTIVE'`) overwrites the column with a static literal. Updating with a relative expression (`SET salary = salary * 1.05` or `SET balance = balance - 50.00`) reads the row's existing value and computes a new value dynamically based on current state.
- **Detailed Explanation**: Relative updates are atomic at the row lock level. If two concurrent transactions execute `SET counter = counter + 1`, InnoDB row locks ensure both increments are applied sequentially without losing counts, whereas application-level `read-calculate-write` cycles cause race conditions without optimistic locking.

---

### Question 4: How do you update structured JSON documents in MySQL 8.0+ using `JSON_SET()`, `JSON_REPLACE()`, and `JSON_REMOVE()`?
- **Direct Answer**:
  - `JSON_SET(doc, path, val)`: Inserts new keys or replaces existing keys.
  - `JSON_REPLACE(doc, path, val)`: Replaces existing keys only (ignores non-existent paths).
  - `JSON_REMOVE(doc, path)`: Deletes specified keys or array elements from the document.
- **Detailed Explanation**: In MySQL 8.0+, InnoDB performs in-place partial updates on JSON binary documents when modifying existing values without expanding length, avoiding rewriting the entire document.

---

### Question 5: How can you update multiple columns conditionally within a single `UPDATE` statement using a `CASE` expression?
- **Direct Answer**: By embedding a `CASE` expression in the `SET` clause for each column, allowing different values to be assigned depending on row-specific conditions within a single atomic query.
- **Detailed Explanation**:
```sql
UPDATE employees
SET salary = salary * (
    CASE 
        WHEN performance_rating = 5 THEN 1.10
        WHEN performance_rating = 4 THEN 1.05
        ELSE 1.00
    END
),
bonus = (
    CASE 
        WHEN performance_rating = 5 THEN 10000.00
        ELSE 2500.00
    END
)
WHERE is_active = TRUE;
```
This avoids executing multiple separate `UPDATE` queries and combines all mutations into a single transaction.

---

### Question 6: When updating a table with millions of rows, why should you append an explicit `LIMIT` clause?
- **Direct Answer**: Appending `LIMIT N` bounds the transaction size, preventing the query from locking millions of rows simultaneously, exhausting the InnoDB Undo Tablespace, filling the Redo Log, or causing excessive replication lag on read replicas.
- **Detailed Explanation**: In large production environments, big updates are broken into manageable batches (e.g., `LIMIT 2000` inside a loop) with brief pauses to allow buffer pool cleaner threads and replication streams to stay healthy.

---

## 2. Multi-Table Mutations (UPDATE & DELETE with JOIN)

### Question 7: How does an `UPDATE ... JOIN` statement work, and what syntax specifies which joined table gets modified?
- **Direct Answer**: `UPDATE ... JOIN` performs a relational join across two or more tables and allows mutating columns in one or more of the joined tables. The tables to be updated are specified by prefixing column names with table aliases in the `SET` clause (`SET t1.status = 'ARCHIVED'`).
- **Detailed Explanation**:
```sql
UPDATE customers c
INNER JOIN accounts a ON c.customer_id = a.customer_id
SET c.is_vip = TRUE, a.interest_rate = 0.05
WHERE a.balance > 100000.00;
```
MySQL executes the join and mutates columns in both `customers` and `accounts` within a single atomic statement.

---

### Question 8: What dangerous non-deterministic bug occurs when updating a parent table joined to a 1:N child table without pre-aggregation?
- **Direct Answer**: When a parent table is joined to a 1:N child table in an `UPDATE` statement, MySQL updates the parent row once for every matching child row. The final state of the parent row depends arbitrarily on whichever child row happened to be evaluated last, producing corrupt or non-deterministic data.
- **Detailed Explanation**:
```sql
-- DANGEROUS: If order 101 has 3 items, total_amount is overwritten 3 times, NOT summed!
UPDATE orders o
INNER JOIN order_items oi ON o.order_id = oi.order_id
SET o.total_amount = oi.line_total;

-- CORRECT: Pre-aggregate child items into a 1:1 derived table first:
UPDATE orders o
INNER JOIN (
    SELECT order_id, SUM(line_total) AS total FROM order_items GROUP BY order_id
) agg ON o.order_id = agg.order_id
SET o.total_amount = agg.total;
```

---

### Question 9: How do you delete rows from one table based on matching or non-matching records in another table using `DELETE with JOIN`?
- **Direct Answer**: Use multi-table `DELETE` syntax placing the target table alias between `DELETE` and `FROM`. For non-matching records, perform a `LEFT JOIN` and filter `WHERE child.id IS NULL` (anti-join).
- **Detailed Explanation**:
```sql
-- Delete all orphan customers who have no orders:
DELETE c
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```
The alias `c` immediately following `DELETE` tells MySQL to delete rows strictly from `customers` while keeping `orders` untouched.

---

### Question 10: In `DELETE t1 FROM table_1 t1 INNER JOIN table_2 t2 ...`, why must the target alias `t1` appear before the `FROM` keyword?
- **Direct Answer**: The alias list between `DELETE` and `FROM` explicitly declares which tables in the join should have their rows deleted. If you write `DELETE t1, t2 FROM ...`, MySQL deletes rows from both tables simultaneously.
- **Detailed Explanation**: Unlike single-table `DELETE FROM table`, multi-table joins involve multiple participating tables. Placing target aliases before `FROM` informs the parser which relations are deletion targets and which are merely join criteria.

---

### Question 11: How can you update or delete records based on subqueries, and why does MySQL throw `ERROR 1093 (HY000)` if you target the same table in a subquery?
- **Direct Answer**: MySQL throws `ERROR 1093 (HY000): You can't specify target table '...' for update in FROM clause` because the query engine cannot safely modify rows in a table while simultaneously reading from that same table within an un-materialized subquery without risking read inconsistency and concurrency anomalies.
- **Detailed Explanation**:
```sql
-- FAILS with ERROR 1093:
DELETE FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);
```

---

### Question 12: What workaround resolves MySQL error 1093 when updating a table based on an aggregate subquery on the same table?
- **Direct Answer**: Nest the subquery inside a derived table (inline view) with an alias (`SELECT * FROM (SELECT AVG(...) ...) AS temp`). This forces MySQL to materialize the subquery into a temporary table in memory before the mutation begins, decoupling the reader from the writer.
- **Detailed Explanation**:
```sql
DELETE FROM employees 
WHERE salary > (
    SELECT avg_sal FROM (
        SELECT AVG(salary) AS avg_sal FROM employees
    ) AS materialized_temp
);
```

---

## 3. DELETE vs TRUNCATE vs DROP Deep-Dive

### Question 13: What are the fundamental differences between `DELETE`, `TRUNCATE TABLE`, and `DROP TABLE` in terms of SQL category, transactions, and rollback?
- **Direct Answer**:
  - `DELETE`: DML. Row-level, fully transactional, can be rolled back via `ROLLBACK`.
  - `TRUNCATE TABLE`: DDL. Deallocates all table data pages and creates a new root page; executes an implicit `COMMIT` and **cannot be rolled back**.
  - `DROP TABLE`: DDL. Destroys table definition, metadata, indexes, and deletes the `.ibd` file; cannot be rolled back.
- **Detailed Explanation**: Because DDL statements issue an implicit commit before and after execution, any open transaction is immediately committed when `TRUNCATE` or `DROP` is called.

---

### Question 14: Why is `TRUNCATE TABLE` substantially faster than `DELETE FROM table` on tables containing tens of millions of rows?
- **Direct Answer**: `DELETE` scans every row, acquires row-level locks, writes complete before-images to the Undo Log, records mutations in the Redo Log, and fires triggers (`O(N)` cost). `TRUNCATE TABLE` bypasses row processing entirely by deallocating B+tree index pages in the tablespace metadata (`O(1)` constant-time cost).
- **Detailed Explanation**: Truncating a 50-million-row table takes ~0.05 seconds, whereas deleting 50 million rows can take over an hour and exhaust available disk space with transaction logs.

---

### Question 15: What happens to the `AUTO_INCREMENT` sequence counter after executing `DELETE FROM table` versus `TRUNCATE TABLE`?
- **Direct Answer**:
  - `DELETE`: Preserves the `AUTO_INCREMENT` counter. The next inserted row will continue from the highest allocated ID.
  - `TRUNCATE TABLE`: Resets the `AUTO_INCREMENT` counter back to 1 (or the table's defined initial value).
- **Detailed Explanation**: If a table had rows up to ID 100, deleting all rows and inserting a new row yields ID 101. Truncating the table and inserting a new row yields ID 1.

---

### Question 16: How do `DELETE` and `TRUNCATE TABLE` handle database triggers (`BEFORE DELETE` / `AFTER DELETE`)?
- **Direct Answer**: `DELETE` evaluates and fires `BEFORE DELETE` and `AFTER DELETE` triggers for every deleted row. `TRUNCATE TABLE` **completely bypasses all triggers**, and no trigger code is ever executed.
- **Detailed Explanation**: If an application relies on `AFTER DELETE` triggers to maintain an audit trail or decrement cached counters, using `TRUNCATE TABLE` will bypass those triggers, leaving audit logs out of sync.

---

### Question 17: Why does `TRUNCATE TABLE` fail with `ERROR 1701` on tables referenced by a foreign key, even if both tables are empty?
- **Direct Answer**: InnoDB restricts `TRUNCATE TABLE` on any table that is referenced by a `FOREIGN KEY` constraint in another table (`ERROR 1701: Cannot truncate a table referenced in a foreign key constraint`) because `TRUNCATE` operates at the tablespace page level and cannot check child rows or cascade deletions.
- **Detailed Explanation**: To truncate such tables during development or migrations, you must temporarily disable foreign key checks:
```sql
SET foreign_key_checks = 0;
TRUNCATE TABLE parent_table;
TRUNCATE TABLE child_table;
SET foreign_key_checks = 1;
```

---

### Question 18: Does running `DELETE FROM table` reclaim physical disk space back to the operating system filesystem?
- **Direct Answer**: No. Running `DELETE` marks the index records and pages as reusable within the InnoDB tablespace, but the physical `.ibd` file on the operating system filesystem does not shrink.
- **Detailed Explanation**: To return unallocated pages from an `.ibd` file back to the operating system, you must rebuild the table after deleting data using:
```sql
OPTIMIZE TABLE table_name; 
-- Or: ALTER TABLE table_name ENGINE = InnoDB;
```

---

## 4. Engine Internals: Row Locks, Undo Logs & Rollback Mechanics

### Question 19: What lock types does InnoDB acquire during an `UPDATE` or `DELETE` statement, and how does index usage affect lock granularity?
- **Direct Answer**: InnoDB acquires an Intention Exclusive lock (`IX`) at the table level and **Exclusive Locks (`LOCK_X`)** on individual matching index records (record locks) and gaps between records (gap locks / next-key locks). If the `WHERE` clause uses an index, locks are acquired only on matching index keys. If the `WHERE` clause is unindexed, InnoDB locks **every row and gap in the entire table**.
- **Detailed Explanation**: Unindexed `UPDATE` or `DELETE` statements cause severe lock escalation, blocking all concurrent write operations on the entire table until the transaction commits.

---

### Question 20: Why does updating an unindexed column under `REPEATABLE READ` lock every row in the table?
- **Direct Answer**: Under `REPEATABLE READ` isolation, InnoDB must perform a full table scan to evaluate unindexed conditions. Because it reads every row via the clustered index, it acquires next-key locks on every record and gap to prevent phantom inserts, effectively locking the entire table against concurrent writes.
- **Detailed Explanation**: Under `READ COMMITTED`, InnoDB can evaluate semi-consistent reads and release locks on non-matching rows after evaluation, but under `REPEATABLE READ`, all acquired locks are held until transaction commit.

---

### Question 21: What information is recorded in the Undo Log during an `UPDATE` versus a `DELETE`?
- **Direct Answer**:
  - For `UPDATE`: Records the previous values of all modified columns (and primary key pointer) so previous values can be restored on rollback or read by concurrent MVCC snapshots.
  - For `DELETE`: Records the entire row image and sets the delete-mark flag on the clustered index record.
- **Detailed Explanation**: Undo logs for updates and deletes are stored in the update undo log segment and remain preserved until the oldest active transaction in the database commits, at which point background purge threads physically clean them up.

---

### Question 22: How does `ROLLBACK` reconstruct previous row states using the Undo Log after an erroneous `DELETE` or `UPDATE`?
- **Direct Answer**: InnoDB traverses the transaction's undo log records in reverse chronological order. For each modified row, it reads the stored before-image from the undo log, applies the inverse byte operations to the clustered index page in the Buffer Pool, and un-marks delete flags, restoring exact previous row states.
- **Detailed Explanation**: Once rollback finishes, InnoDB writes compensation records to the Redo Log and releases all held row-level locks.

---

### Question 23: Why does rolling back an `INSERT` or `UPDATE` never restore or reset the `AUTO_INCREMENT` sequence counter?
- **Direct Answer**: The `AUTO_INCREMENT` counter is managed by a lightweight in-memory mutex, completely separate from the transactional Undo Log. Rolling back a sequence counter would create race conditions and duplicate key errors for other concurrent transactions that allocated IDs in the interim.
- **Detailed Explanation**: If Transaction 1 allocates ID 5 and Transaction 2 allocates ID 6, rolling back Transaction 1 cannot reset the counter back to 5 because ID 6 is already in active use by Transaction 2.

---

### Question 24: What causes deadlocks between concurrent `UPDATE` statements running on the same table?
- **Direct Answer**: Deadlocks occur when two concurrent transactions attempt to update the same set of rows in different chronological orders: Transaction 1 holds a lock on Row A and requests a lock on Row B, while Transaction 2 holds a lock on Row B and requests a lock on Row A.
- **Detailed Explanation**: InnoDB detects the circular lock wait graph via its internal deadlock detector and aborts one transaction with `ERROR 1213 (40001): Deadlock found when trying to get lock`. Applications must catch error 1213 and implement retry loops, or enforce strict sorting order (`ORDER BY primary_key`) in application update logic.

---

## 5. Defensive Operational Practices & High-Risk Mitigation

### Question 25: What is safe update mode (`sql_safe_updates`), and what specific query patterns does it block?
- **Direct Answer**: `sql_safe_updates` is a MySQL session guardrail that blocks:
  1. Any `UPDATE` or `DELETE` that does not restrict rows using a key column (Primary Key or indexed column) in its `WHERE` clause.
  2. Any `UPDATE` or `DELETE` lacking a `WHERE` clause unless an explicit `LIMIT` clause is specified.
- **Detailed Explanation**:
```sql
SET sql_safe_updates = 1;
-- Blocks catastrophic full table updates:
UPDATE employees SET salary = 50000;
-- ERROR 1175 (HY000): You are using safe update mode...
```

---

### Question 26: What is the pre-mutation "Dry Run" verification protocol, and why must you run `SELECT COUNT(*)` before any manual `UPDATE` or `DELETE`?
- **Direct Answer**: A Dry Run protocol requires copying the exact `WHERE` clause of a proposed `UPDATE` or `DELETE` into a `SELECT COUNT(*)` statement first to verify that the affected row count matches expectations before modifying data.
- **Detailed Explanation**: If you intend to delete 5 expired sessions but `SELECT COUNT(*) ...` returns 50,000, you have identified a predicate error *before* committing data corruption.

---

### Question 27: Why should database administrators and engineers disable autocommit (`START TRANSACTION;`) before performing manual data patching?
- **Direct Answer**: Disabling autocommit ensures that executed modifications are held in temporary memory buffers and undo logs. If a query affects more rows than expected or causes syntax errors, the engineer can execute `ROLLBACK;` to restore the database to an undamaged state.
- **Detailed Explanation**: Under `autocommit = 1`, pressing Enter commits changes immediately to persistent disk; there is no second chance.

---

### Question 28: How does `ON DELETE RESTRICT` protect parent records from accidental deletion when child dependencies exist?
- **Direct Answer**: `ON DELETE RESTRICT` checks the child table's secondary index in real-time. If any child row references the parent's primary key, the delete operation aborts immediately with `ERROR 1451 (23000)`, preventing orphan rows.
- **Detailed Explanation**: This ensures that critical master records (like bank accounts or departments) cannot be deleted while dependent records (like ledger entries or employees) still reference them.

---

### Question 29: How should massive data purge operations (e.g. deleting 10 million old logs) be structured to prevent lock escalation and replication lag?
- **Direct Answer**: Break the deletion into small indexed batches (e.g., 2,000 to 5,000 rows) using a `WHERE` clause on the primary key with `LIMIT`, committed in a procedural loop with small sleep intervals:
```sql
REPEAT
    DELETE FROM audit_logs 
    WHERE created_at < '2023-01-01' 
    LIMIT 2000;
    DO SLEEP(0.05);
UNTIL ROW_COUNT() = 0 END REPEAT;
```
- **Detailed Explanation**: Chunked deletions prevent undo log exhaustion, allow buffer pool cleaner threads to flush dirty pages, and prevent replica threads from falling minutes or hours behind the primary node.

---

### Question 30: What is a "Soft Delete" pattern (`deleted_at TIMESTAMP NULL`), and what are its trade-offs compared to physical `DELETE`?
- **Direct Answer**:
  - *Pattern*: Soft delete updates a timestamp column (`SET deleted_at = CURRENT_TIMESTAMP`) instead of executing a physical `DELETE`. Queries filter `WHERE deleted_at IS NULL`.
  - *Advantages*: Complete audit trail; accidental deletions can be un-deleted via `SET deleted_at = NULL`; avoids cascading foreign key deletions.
  - *Disadvantages*: Bloats primary table size; complicates unique constraints (e.g. unique email); requires filtering `deleted_at IS NULL` on every query; eventually requires archiving historical rows.
- **Detailed Explanation**: Soft deletes are ideal for user-facing applications where users may need to restore accidentally deleted items. Physical deletes are preferred for high-throughput transactional logging and privacy compliance (GDPR "Right to be Forgotten").
