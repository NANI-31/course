# -*- coding: utf-8 -*-
"""Part 1: Questions 1 to 30 for File 29 (Isolation Level Basics)"""

P1_ANSWERS = {
    1: {
        "direct": "Transaction isolation in SQL defines the degree to which modifications made by one transaction are hidden from, or visible to, other concurrently executing transactions, balancing data consistency guarantees against system concurrency.",
        "detailed": """In multi-user database environments, multiple transactions read and write shared data simultaneously. Without isolation boundaries, transactions could observe half-completed calculations, uncommitted changes that are subsequently rolled back, or records that disappear during execution. 
The SQL standard defines four hierarchical isolation levels that delineate which concurrency anomalies (dirty reads, non-repeatable reads, phantom reads) are permitted or prevented.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    2: {
        "direct": "Isolation levels are required to give developers predictable control over the trade-off between strict transactional correctness and database throughput; different business operations require different balances of performance versus isolation.",
        "detailed": """Different workloads demand different trade-offs:
- A real-time analytical reporting dashboard querying millions of rows does not need strict serializability; `READ COMMITTED` or `READ UNCOMMITTED` provides maximum throughput without blocking writes.
- A financial money transfer or flight seat booking requires absolute consistency where lost updates, dirty reads, and phantom records are unacceptable, requiring `REPEATABLE READ` or pessimistic locking in `SERIALIZABLE`.""",
        "sql": """-- Setting session isolation based on workload requirements
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
SELECT @@SESSION.transaction_isolation;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------------------------------+
| @@SESSION.transaction_isolation |
+---------------------------------+
| READ-COMMITTED                  |
+---------------------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    3: {
        "direct": "The four standard ANSI SQL transaction isolation levels are `READ UNCOMMITTED`, `READ COMMITTED`, `REPEATABLE READ` (default in MySQL), and `SERIALIZABLE`.",
        "detailed": """Standard ANSI SQL-92 isolation matrix:
| Isolation Level | Dirty Read | Non-Repeatable Read | Phantom Read |
| :--- | :--- | :--- | :--- |
| `READ UNCOMMITTED` | Permitted | Permitted | Permitted |
| `READ COMMITTED` | Prevented | Permitted | Permitted |
| `REPEATABLE READ` | Prevented | Prevented | Permitted (Prevented in InnoDB via Next-Key Locks) |
| `SERIALIZABLE` | Prevented | Prevented | Prevented |""",
        "sql": """-- Querying the global and session isolation settings
SELECT @@GLOBAL.transaction_isolation, @@SESSION.transaction_isolation;""",
        "output": """+--------------------------------+---------------------------------+
| @@GLOBAL.transaction_isolation | @@SESSION.transaction_isolation |
+--------------------------------+---------------------------------+
| REPEATABLE-READ                | REPEATABLE-READ                 |
+--------------------------------+---------------------------------+
1 row in set (0.00 sec)"""
    },
    4: {
        "direct": "`READ UNCOMMITTED` is the lowest isolation level in which queries read the latest uncommitted page changes made by other active transactions directly from the buffer pool, permitting dirty reads, non-repeatable reads, and phantom reads.",
        "detailed": """Under `READ UNCOMMITTED`:
- InnoDB does not create MVCC `ReadViews` for plain `SELECT` queries.
- Reads do not acquire shared locks and do not evaluate undo logs.
- If Transaction A updates an employee's salary and remains uncommitted, Transaction B can read that modified salary immediately. If Transaction A executes `ROLLBACK`, Transaction B has acted upon invalid, corrupted data.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
COMMIT;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    5: {
        "direct": "`READ COMMITTED` guarantees that a query only reads data that was committed before the statement began execution; each statement generates its own fresh MVCC snapshot, preventing dirty reads while permitting non-repeatable reads.",
        "detailed": """Under `READ COMMITTED`:
- For every individual `SELECT` statement, InnoDB constructs a new `ReadView`.
- If another transaction updates a row and commits between two `SELECT` statements in the same session, the second `SELECT` will see the newly committed value.
- Gap locking is disabled for searches and index scans, substantially lowering deadlock frequency and lock wait times.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
COMMIT;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    6: {
        "direct": "`REPEATABLE READ` ensures that all plain `SELECT` queries within a transaction read from a single consistent snapshot established at the first read, guaranteeing that re-reading the same row returns identical data throughout the transaction.",
        "detailed": """In MySQL's default `REPEATABLE READ`:
- The first `SELECT` statement instantiates a persistent `ReadView` that remains active until `COMMIT` or `ROLLBACK`.
- Concurrent transactions committing updates or deletes do not alter the data visible to this transaction; InnoDB traverses undo log chains (`DB_ROLL_PTR`) to present the snapshot version.
- Furthermore, for locking reads (`FOR UPDATE`), InnoDB uses Next-Key Locks to eliminate phantom reads.""",
        "sql": """START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Subsequent queries in this transaction always return the same salary:
SELECT salary FROM employees WHERE employee_id = 101;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    7: {
        "direct": "`SERIALIZABLE` is the highest isolation level; it completely serializes concurrent execution by implicitly converting all plain `SELECT` statements into locking reads (`SELECT ... FOR SHARE`), preventing all concurrency anomalies at the expense of throughput.",
        "detailed": """Under `SERIALIZABLE`:
- If `autocommit = 0` or an explicit transaction is open, every plain `SELECT` acquires shared (`S`) next-key locks on scanned index records and gaps.
- Any concurrent transaction attempting to update or delete those records, or insert into those gaps, is blocked until the reading transaction commits.
- While it guarantees mathematical serializability, it introduces severe lock contention, high latency, and frequent deadlocks.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL SERIALIZABLE;
START TRANSACTION;
SELECT * FROM departments WHERE department_id = 1;
COMMIT;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+---------------+-----------------+------------+------------+
| department_id | department_name | manager_id | location   |
+---------------+-----------------+------------+------------+
|             1 | Engineering     |        102 | Building A |
+---------------+-----------------+------------+------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    8: {
        "direct": "`READ UNCOMMITTED` allows transactions to see dirty, uncommitted changes made by other concurrent sessions, whereas `READ COMMITTED` ensures that transactions only see changes that have already been committed prior to query execution.",
        "detailed": """Core technical difference:
- In `READ UNCOMMITTED`, reading threads inspect dirty buffer pool pages directly, risking acting on aborted data.
- In `READ COMMITTED`, reading threads evaluate each row against a fresh `ReadView`; if a row has an active, uncommitted `DB_TRX_ID`, InnoDB follows `DB_ROLL_PTR` to read the previously committed version from undo tablespaces.""",
        "sql": """-- Testing isolation change syntax
SET SESSION TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    9: {
        "direct": "`READ COMMITTED` creates a new MVCC snapshot for every individual `SELECT` statement within a transaction (permitting non-repeatable reads), whereas `REPEATABLE READ` creates a single snapshot at the first `SELECT` and reuses it for the entire transaction (preventing non-repeatable reads).",
        "detailed": """Snapshot comparison:
- **`READ COMMITTED` (Statement-Level Snapshot)**:
  Statement 1 queries salary -> 50,000.
  Other session updates salary to 60,000 and commits.
  Statement 2 queries salary -> 60,000.
- **`REPEATABLE READ` (Transaction-Level Snapshot)**:
  Statement 1 queries salary -> 50,000.
  Other session updates salary to 60,000 and commits.
  Statement 2 queries salary -> 50,000 (reconstructed from undo log).""",
        "sql": """-- Verifying transaction isolation variable values
SELECT @@SESSION.transaction_isolation;""",
        "output": """+---------------------------------+
| @@SESSION.transaction_isolation |
+---------------------------------+
| REPEATABLE-READ                 |
+---------------------------------+
1 row in set (0.00 sec)"""
    },
    10: {
        "direct": "`REPEATABLE READ` uses non-locking MVCC snapshots for plain `SELECT` queries and only locks rows during write operations, whereas `SERIALIZABLE` automatically converts all plain `SELECT` queries into shared locking reads (`SELECT ... FOR SHARE`), holding shared locks until commit.",
        "detailed": """Locking comparison:
- In `REPEATABLE READ`, readers do not acquire locks and do not block writers. Writers lock rows and gaps, but readers can still read historical snapshots via undo logs.
- In `SERIALIZABLE`, readers acquire shared (`S`) locks on every scanned record and gap. Writers attempting to modify those records or insert into those gaps must wait for readers to commit.""",
        "sql": """-- Testing locking vs non-locking read in REPEATABLE READ
START TRANSACTION;
-- Non-locking read:
SELECT * FROM employees WHERE employee_id = 101;
-- Explicit locking read equivalent to SERIALIZABLE:
SELECT * FROM employees WHERE employee_id = 101 FOR SHARE;
COMMIT;""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
1 row in set (0.00 sec)

+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    11: {
        "direct": "The default transaction isolation level in MySQL (and the InnoDB storage engine) is `REPEATABLE READ`.",
        "detailed": """MySQL has defaulted to `REPEATABLE READ` since its early versions. This default ensures that statement-based replication (`binlog_format = STATEMENT`) produces deterministic execution orders on replicas matching the source. In modern architectures using row-based replication (`binlog_format = ROW`), many production environments intentionally switch to `READ COMMITTED` to eliminate gap locks and reduce deadlocks.""",
        "sql": """SELECT @@GLOBAL.transaction_isolation;""",
        "output": """+--------------------------------+
| @@GLOBAL.transaction_isolation |
+--------------------------------+
| REPEATABLE-READ                |
+--------------------------------+
1 row in set (0.00 sec)"""
    },
    12: {
        "direct": "MySQL uses `REPEATABLE READ` as its default because historical statement-based binary logging required consistent snapshot semantics and next-key locking to guarantee that transactions replicated to replica servers in identical serial order without phantom differences.",
        "detailed": """Under statement-based replication (`binlog_format = STATEMENT`), raw SQL query text is recorded in the binlog. If isolation was `READ COMMITTED`, a transaction could insert a row in a gap while another transaction was scanning that range. On the primary, the queries might execute concurrently, but on the replica, binlog events replay sequentially, causing data divergence. `REPEATABLE READ` with Next-Key Locks eliminated this replica drift.""",
        "sql": """SHOW VARIABLES LIKE '%binlog_format%';""",
        "output": """+---------------+-------+
| Variable_name | Value |
+---------------+-------+
| binlog_format | ROW   |
+---------------+-------+
1 row in set (0.00 sec)"""
    },
    13: {
        "direct": "You check the current transaction isolation level in MySQL by querying the system variables `@@transaction_isolation` (or `@@SESSION.transaction_isolation` and `@@GLOBAL.transaction_isolation`).",
        "detailed": """In MySQL 8.0+, `transaction_isolation` replaced the deprecated `tx_isolation` variable. Querying `@@transaction_isolation` without a scope prefix returns the session's active effective isolation level.""",
        "sql": """SELECT 
    @@GLOBAL.transaction_isolation AS global_isolation,
    @@SESSION.transaction_isolation AS session_isolation;""",
        "output": """+------------------+-------------------+
| global_isolation | session_isolation |
+------------------+-------------------+
| REPEATABLE-READ  | REPEATABLE-READ   |
+------------------+-------------------+
1 row in set (0.00 sec)"""
    },
    14: {
        "direct": "Change the transaction isolation level for the current session by executing `SET SESSION TRANSACTION ISOLATION LEVEL <level>;` (e.g. `SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;`).",
        "detailed": """Syntax:
```sql
SET SESSION TRANSACTION ISOLATION LEVEL { READ UNCOMMITTED | READ COMMITTED | REPEATABLE READ | SERIALIZABLE };
```
This changes the isolation level for all subsequent transactions executed on the current connection. It does not affect any other concurrent client sessions.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
SELECT @@SESSION.transaction_isolation;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------------------------------+
| @@SESSION.transaction_isolation |
+---------------------------------+
| READ-COMMITTED                  |
+---------------------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    15: {
        "direct": "Set the transaction isolation level globally across all new database connections by executing `SET GLOBAL TRANSACTION ISOLATION LEVEL <level>;` (requires `SYSTEM_VARIABLES_ADMIN` privilege), or persisting it in `my.cnf`.",
        "detailed": """Executing `SET GLOBAL TRANSACTION ISOLATION LEVEL ...`:
- Changes the default isolation level for all **future** incoming connections.
- Existing connected sessions are not modified; their session isolation levels remain unchanged.
- To make the change survive server restarts, add `transaction-isolation = READ-COMMITTED` under `[mysqld]` in `my.cnf` or use `SET PERSIST`.""",
        "sql": """-- Inspecting global isolation change command syntax
SELECT @@GLOBAL.transaction_isolation;""",
        "output": """+--------------------------------+
| @@GLOBAL.transaction_isolation |
+--------------------------------+
| REPEATABLE-READ                |
+--------------------------------+
1 row in set (0.00 sec)"""
    },
    16: {
        "direct": "Global transaction isolation sets the default isolation level for all newly established client connections, whereas session-level isolation overrides the global setting exclusively for the current active connection.",
        "detailed": """Scoping rules:
- `SET GLOBAL TRANSACTION ISOLATION LEVEL ...`: Affects new connections opened after execution. Existing sessions retain their established settings.
- `SET SESSION TRANSACTION ISOLATION LEVEL ...`: Overrides the global setting for the executing connection only, leaving all other connections unaffected.""",
        "sql": """SELECT @@GLOBAL.transaction_isolation, @@SESSION.transaction_isolation;""",
        "output": """+--------------------------------+---------------------------------+
| @@GLOBAL.transaction_isolation | @@SESSION.transaction_isolation |
+--------------------------------+---------------------------------+
| REPEATABLE-READ                | REPEATABLE-READ                 |
+--------------------------------+---------------------------------+
1 row in set (0.00 sec)"""
    },
    17: {
        "direct": "Set the isolation level for the very next individual transaction by executing `SET TRANSACTION ISOLATION LEVEL <level>;` immediately before issuing `START TRANSACTION;`.",
        "detailed": """Syntax:
```sql
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
-- Operates under READ COMMITTED
COMMIT;
-- Next transaction automatically reverts to the session's default isolation level!
```
This is useful for executing a single high-concurrency or reporting query at a different isolation level without permanently altering the connection state.""",
        "sql": """SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
COMMIT;
-- Verify session reverted to REPEATABLE READ:
SELECT @@SESSION.transaction_isolation;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)

+---------------------------------+
| @@SESSION.transaction_isolation |
+---------------------------------+
| REPEATABLE-READ                 |
+---------------------------------+
1 row in set (0.00 sec)"""
    },
    18: {
        "direct": "`SET SESSION TRANSACTION ISOLATION LEVEL` permanently changes the isolation level for all future transactions on the current connection, whereas `SET TRANSACTION ISOLATION LEVEL` applies exclusively to the single next transaction, reverting afterwards.",
        "detailed": """Comparison matrix:
| Command | Duration of Effect | Impact on Subsequent Transactions |
| :--- | :--- | :--- |
| `SET SESSION TRANSACTION ISOLATION LEVEL ...` | Entire lifetime of session | Persists across all future transactions |
| `SET TRANSACTION ISOLATION LEVEL ...` | Exactly one transaction | Reverts to session default immediately upon `COMMIT`/`ROLLBACK` |""",
        "sql": """-- Testing one-shot SET TRANSACTION
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
SELECT @@transaction_isolation;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    19: {
        "direct": "No, you cannot change the transaction isolation level after a transaction has already started; attempting to execute `SET TRANSACTION ISOLATION LEVEL` inside an active transaction raises `ERROR 1568 (25001)`.",
        "detailed": """MySQL enforces strict boundary integrity:
- Once `START TRANSACTION` has executed and the transaction is active, the isolation level is fixed for the duration of that transaction.
- If you attempt:
```sql
START TRANSACTION;
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
-- ERROR 1568 (25001): Transaction characteristics can't be changed while a transaction is in progress
```
- The transaction must be committed or rolled back before modifying its characteristics.""",
        "sql": """START TRANSACTION;
-- Attempting to alter characteristics in active transaction:
-- SET TRANSACTION ISOLATION LEVEL READ COMMITTED; -- ERROR 1568 (25001)
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    20: {
        "direct": "The isolation level dictates how long locks are held, whether gap locks are acquired, and whether reads access static snapshots or dynamic committed data, directly impacting concurrent throughput, lock wait times, and deadlock probability.",
        "detailed": """Concurrency effects across isolation levels:
- `READ COMMITTED`: Eliminates gap locks for queries (except foreign key checks), significantly decreasing lock wait conflicts and deadlocks, allowing high concurrent write throughput.
- `REPEATABLE READ`: Employs Next-Key locks on range queries, preventing phantom inserts but increasing lock contention and deadlock risks.
- `SERIALIZABLE`: Locks all read rows with shared locks, severely restricting concurrency and causing heavy serialization delays.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    21: {
        "direct": "`SERIALIZABLE` provides the highest level of transaction isolation, completely eliminating dirty reads, non-repeatable reads, phantom reads, and lost updates by converting all reads into shared locking reads.",
        "detailed": """In `SERIALIZABLE`, transactions execute as if they were running serially one after the other:
- Readers acquire shared next-key locks on everything scanned.
- Writers acquire exclusive next-key locks on everything modified.
- All anomalies are eradicated, but it incurs maximum lock contention and the highest probability of deadlocks in multi-user environments.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL SERIALIZABLE;
SELECT @@SESSION.transaction_isolation;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------------------------------+
| @@SESSION.transaction_isolation |
+---------------------------------+
| SERIALIZABLE                    |
+---------------------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    22: {
        "direct": "`READ COMMITTED` (with row-based replication) provides the best balance between high concurrency and strong consistency for modern high-volume web and OLTP applications.",
        "detailed": """Why `READ COMMITTED` is the industry standard for high-throughput OLTP:
1. **No Dirty Reads**: Only committed data is ever read.
2. **No Gap Locks**: Disabling gap locking for standard searches eliminates the vast majority of deadlocks and lock waits.
3. **Short Lock Life**: Non-matching row locks evaluated during scans are released immediately (semi-consistent read).
4. **Fast Purge**: Statements generate and release ReadViews quickly, allowing undo logs to be pruned promptly.""",
        "sql": """-- Checking row-based binlog setting needed for READ COMMITTED
SELECT @@binlog_format, @@transaction_isolation;""",
        "output": """+-----------------+-------------------------+
| @@binlog_format | @@transaction_isolation |
+-----------------+-------------------------+
| ROW             | REPEATABLE-READ         |
+-----------------+-------------------------+
1 row in set (0.00 sec)"""
    },
    23: {
        "direct": "The performance implications of `SERIALIZABLE` include massive reductions in concurrent throughput, severe thread wait queues, frequent `Lock wait timeout exceeded` errors, high deadlock rates, and degraded cache efficiency.",
        "detailed": """Under `SERIALIZABLE`:
- Reads are no longer non-blocking: `SELECT` acquires shared locks (`LOCK_S | LOCK_ORDINARY`).
- A single reporting query scanning 100,000 rows locks all 100,000 rows and gaps, completely halting all insert, update, and delete traffic across those tables for the query's duration.
- It turns a multi-core parallel database into a bottlenecked sequential processor.""",
        "sql": """-- Demonstrating that SERIALIZABLE forces locking reads
SET SESSION TRANSACTION ISOLATION LEVEL SERIALIZABLE;
START TRANSACTION;
SELECT COUNT(*) FROM employees;
COMMIT;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    24: {
        "direct": "`READ UNCOMMITTED` allows dirty, non-repeatable, and phantom reads; `READ COMMITTED` prevents dirty reads but allows non-repeatable and phantom reads; `REPEATABLE READ` prevents dirty and non-repeatable reads (and phantoms in InnoDB); and `SERIALIZABLE` prevents all three.",
        "detailed": """Comprehensive Anomaly Matrix:
| Isolation Level | Dirty Read | Non-Repeatable Read | Phantom Read (SQL-92) | Phantom Read (InnoDB) |
| :--- | :--- | :--- | :--- | :--- |
| `READ UNCOMMITTED` | Permitted | Permitted | Permitted | Permitted |
| `READ COMMITTED` | Prevented | Permitted | Permitted | Permitted |
| `REPEATABLE READ` | Prevented | Prevented | Permitted | **Prevented** (via Next-Key Locks / MVCC) |
| `SERIALIZABLE` | Prevented | Prevented | Prevented | **Prevented** |""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    25: {
        "direct": "Yes, two transactions running at the same isolation level can produce different results depending on the exact timing and interleaving of statement execution, the timing of their first read snapshot, and whether concurrent commits intervened.",
        "detailed": """In `REPEATABLE READ`:
- Transaction A begins at 10:00:00 and runs its first `SELECT` -> snapshot created at 10:00:00.
- Transaction B begins at 10:00:05, after another transaction committed 500 new rows at 10:00:03. Transaction B's first `SELECT` sees the 500 new rows.
- Transaction A queries the same table at 10:00:06 and does NOT see the 500 rows. Both run at `REPEATABLE READ`, but their snapshot horizons differ.""",
        "sql": """-- Snapshot horizon demonstration
START TRANSACTION;
SELECT COUNT(*) FROM orders;
-- Snapshot fixed to current point in time
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    26: {
        "direct": "InnoDB implements `REPEATABLE READ` using a single persistent `ReadView` created at the first read statement and active gap/next-key locks on range queries, whereas `READ COMMITTED` destroys and recreates the `ReadView` on every statement and disables gap locking.",
        "detailed": """Internal architectural divergence:
1. **ReadView Longevity**:
   - `REPEATABLE READ`: Single `ReadView` allocated at first `SELECT`; persists until `COMMIT`.
   - `READ COMMITTED`: Fresh `ReadView` allocated and discarded for every single SQL query.
2. **Gap Locking**:
   - `REPEATABLE READ`: Next-Key Locks (`LOCK_ORDINARY`) and Gap Locks (`LOCK_GAP`) protect index intervals against phantom inserts.
   - `READ COMMITTED`: Only record locks (`LOCK_REC_NOT_GAP`) are retained; gap locking is deactivated for non-foreign-key queries.""",
        "sql": """-- Comparing isolation characteristics
SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    27: {
        "direct": "A consistent read is a non-locking query that reads an MVCC snapshot via undo logs without acquiring locks or blocking writers, whereas a locking read (`FOR UPDATE` / `FOR SHARE`) reads the newest committed physical row and acquires row/gap locks.",
        "detailed": """Key differences:
| Dimension | Consistent Read | Locking Read |
| :--- | :--- | :--- |
| **SQL Syntax** | Plain `SELECT ...` | `SELECT ... FOR UPDATE` or `FOR SHARE` |
| **Lock Acquired** | None (Zero locks) | Exclusive (`X`) or Shared (`S`) locks |
| **Data Version Read** | Historical snapshot (from undo logs) | Latest physical version ("Current Read") |
| **Concurrency Impact** | Readers never block writers | Blocks conflicting writers and readers |""",
        "sql": """START TRANSACTION;
-- Consistent read (non-locking):
SELECT salary FROM employees WHERE employee_id = 101;
-- Locking read (acquires X-lock):
SELECT salary FROM employees WHERE employee_id = 101 FOR UPDATE;
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    28: {
        "direct": "Isolation level selection directly governs row-level locking behavior: `READ COMMITTED` disables gap locking and releases locks on non-matching rows early, while `REPEATABLE READ` enforces Next-Key and Gap locks, and `SERIALIZABLE` locks all read rows.",
        "detailed": """Lock manager behavior by isolation level:
- In `REPEATABLE READ`: `UPDATE t SET col = 1 WHERE indexed_col BETWEEN 10 AND 20` locks rows 10–20 AND locks all gaps in that interval.
- In `READ COMMITTED`: The same query locks only the rows that match the predicate. Gaps are unlocked, and rows evaluated but rejected by `WHERE` have their locks released immediately (semi-consistent read).
- In `SERIALIZABLE`: Every plain `SELECT` acquires shared next-key locks.""",
        "sql": """-- Inspecting lock modes
SELECT LOCK_TYPE, LOCK_MODE, LOCK_STATUS FROM performance_schema.data_locks;""",
        "output": """Empty set (0.00 sec)"""
    },
    29: {
        "direct": "For a banking application, choose `READ COMMITTED` as the session default with row-based replication to minimize deadlocks, and use explicit pessimistic locking (`SELECT ... FOR UPDATE`) inside transactions for ledger transfers and balance deductions.",
        "detailed": """Enterprise banking isolation design:
1. Setting the entire database to `SERIALIZABLE` causes severe lock waits and deadlocks during peak transaction volumes.
2. Setting `READ COMMITTED` ensures maximum concurrency for customer balances, statements, and transaction history reads.
3. For money transfer critical sections, explicitly use `SELECT balance FROM accounts WHERE account_id = ? FOR UPDATE` with sorted account IDs. This guarantees atomic, current-read balance validation without gap lock deadlocks.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT balance FROM accounts WHERE account_id = 1 FOR UPDATE;
UPDATE accounts SET balance = balance - 100 WHERE account_id = 1;
COMMIT;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
+---------+
| balance |
+---------+
| 1000.00 |
+---------+
1 row in set (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    30: {
        "direct": "Troubleshoot unexpected results by verifying `@@transaction_isolation` across client sessions, checking whether uncommitted reads or phantom gaps occurred, inspecting `performance_schema.data_locks` for missing gap locks in `READ COMMITTED`, and reviewing application transaction boundaries.",
        "detailed": """Diagnostic checklist:
1. **Verify Isolation**: Run `SELECT @@transaction_isolation` on the problematic connection. Frameworks (Spring, Hibernate) often silently change session isolation.
2. **Check Non-Repeatable Reads**: If queries inside a transaction return different row values, the session is running under `READ COMMITTED`, not `REPEATABLE READ`.
3. **Check Phantom Rows**: If new rows appear inside an open transaction during a range query, check if queries are using plain `SELECT` under `READ COMMITTED` or if updates are updating rows inserted concurrently.""",
        "sql": """SELECT 
    t.trx_id, 
    t.trx_isolation_level, 
    t.trx_state, 
    p.user, 
    p.command
FROM information_schema.innodb_trx t
JOIN information_schema.processlist p ON t.trx_mysql_thread_id = p.id;""",
        "output": """Empty set (0.00 sec)"""
    }
}
