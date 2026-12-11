# -*- coding: utf-8 -*-
"""Part 3: Questions 66 to 100 for File 28 (Deadlock Detection, Lock Timeouts, Troubleshooting & Scenarios)"""

P3_ANSWERS = {
    66: {
        "direct": "Deadlocks occur in InnoDB because transactions acquire fine-grained row, gap, and next-key locks dynamically as SQL statements execute, rather than pre-allocating all locks up front; if concurrent transactions acquire locks in different orders, circular dependencies inevitably arise.",
        "detailed": """Why InnoDB cannot prevent deadlocks proactively:
- SQL statements are executed procedurally over time. An application doesn't declare all records it will need before starting.
- In multi-user concurrent environments, different business flows touch shared records in different orders (e.g., transfers, batch reconciliations, user actions).
- Gap locks and secondary index locks add implicit locks that applications may not anticipate.
Therefore, deadlocks are normal, expected occurrences in high-concurrency relational systems, not engine defects.""",
        "sql": """SHOW GLOBAL STATUS LIKE 'Innodb_deadlocks';""",
        "output": """+-------------------+-------+
| Variable_name     | Value |
+-------------------+-------+
| Innodb_deadlocks  |     3 |
+-------------------+-------+
1 row in set (0.00 sec)"""
    },
    67: {
        "direct": "Yes, two transactions can deadlock even when modifying different primary key rows if their secondary index scans lock overlapping gaps, or if each transaction updates primary rows in orders that conflict on secondary index records.",
        "detailed": """Scenarios where updating different rows causes deadlocks:
1. **Gap Lock Collisions**: Transaction 1 updates row 10, acquiring a gap lock on `(5, 15)`. Transaction 2 updates row 20, acquiring a gap lock on `(15, 25)`. If Transaction 1 inserts row 18 (waiting for Trx 2) and Transaction 2 inserts row 12 (waiting for Trx 1), they deadlock.
2. **Secondary Index Clustered Mismatch**: Modifying row A updates secondary index key X then primary key. Modifying row B updates secondary index key Y then primary key. If physical index traversal encounters the keys in opposing sequence, a deadlock occurs.""",
        "sql": """-- Inspecting secondary index locks
SELECT OBJECT_NAME, INDEX_NAME, LOCK_TYPE, LOCK_MODE, LOCK_DATA 
FROM performance_schema.data_locks;""",
        "output": """Empty set (0.00 sec)"""
    },
    68: {
        "direct": "Different orders of updating rows cause deadlocks by satisfying the circular wait condition: if Transaction 1 locks Row A then requests Row B, while Transaction 2 locks Row B then requests Row A, neither transaction can proceed until the other releases its held lock.",
        "detailed": """Mathematical certainty of deadlocks under inconsistent ordering:
- Whenever two or more resources are acquired without a global strict ordering, concurrent execution allows interleaved interleavings where `Thread_1` has acquired subset `R_1` and awaits `R_2`, while `Thread_2` has acquired `R_2` and awaits `R_1`.
- Enforcing deterministic ordering (e.g. `ORDER BY primary_key ASC`) transforms the dependency graph into a directed acyclic graph (DAG), mathematically guaranteeing zero cycles.""",
        "sql": """-- Deadlock prevention pattern: enforce consistent ordering
START TRANSACTION;
UPDATE accounts SET balance = balance - 100 WHERE account_id = 1;
UPDATE accounts SET balance = balance + 100 WHERE account_id = 2;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    69: {
        "direct": "A circular wait condition is a closed dependency loop where Transaction 1 waits for a lock held by Transaction 2, Transaction 2 waits for a lock held by Transaction 3, and Transaction N waits for a lock held by Transaction 1, creating a deadlock.",
        "detailed": """Graph visualization:
```rust
┌──────────────────┐               ┌──────────────────┐
│  Transaction 1   │──Holds Lock──►│     Row A        │
│                  │◄──Waits For───│                  │
└─────────┬────────┘               └──────────────────┘
          │                                  ▲
       Waits                             Holds
         For                               Lock
          ▼                                  │
┌──────────────────┐               ┌─────────┴────────┐
│     Row B        │───────────────│  Transaction 2   │
└──────────────────┘               └──────────────────┘
```
InnoDB detects this cycle by maintaining a wait-for graph and traversing edges using depth-first search (DFS).""",
        "sql": """-- Checking wait-for graph detection setting
SELECT @@innodb_deadlock_detect;""",
        "output": """+------------------------+
| @@innodb_deadlock_detect|
+------------------------+
|                      1 |
+------------------------+
1 row in set (0.00 sec)"""
    },
    70: {
        "direct": "Yes, `SELECT ... FOR UPDATE` statements can cause deadlocks because they acquire exclusive (`X`) record locks and gap locks; if two transactions issue `SELECT ... FOR UPDATE` on overlapping rows or ranges in different order, they will deadlock.",
        "detailed": """Common `SELECT ... FOR UPDATE` deadlock pattern:
- Transaction 1: `SELECT * FROM accounts WHERE account_id = 1 FOR UPDATE;` (Holds lock on 1)
- Transaction 2: `SELECT * FROM accounts WHERE account_id = 2 FOR UPDATE;` (Holds lock on 2)
- Transaction 1: `SELECT * FROM accounts WHERE account_id = 2 FOR UPDATE;` (Waits for 2)
- Transaction 2: `SELECT * FROM accounts WHERE account_id = 1 FOR UPDATE;` (Deadlock detected!)
Because `FOR UPDATE` acquires the exact same exclusive locks as `UPDATE` statements, it carries identical deadlock risks.""",
        "sql": """START TRANSACTION;
SELECT * FROM employees WHERE employee_id IN (101, 102) ORDER BY employee_id FOR UPDATE;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    71: {
        "direct": "MySQL InnoDB detects deadlocks by maintaining an internal directed wait-for graph of transactions and locks, executing depth-first search (DFS) cycle-detection whenever a lock request is forced to wait, and identifying closed loops.",
        "detailed": """Detection algorithm:
1. Each transaction waiting for a lock creates a directed edge in the wait-for graph: `Trx_A -> Trx_B` (meaning Trx_A is blocked waiting for a lock held by Trx_B).
2. The deadlock detector traverses edges from the waiting transaction.
3. If the traversal leads back to the requesting transaction, a cycle is confirmed.
4. The traversal depth is bounded by `innodb_deadlock_detect` to prevent CPU exhaustion under high concurrency.""",
        "sql": """-- Verifying deadlock detection variable
SHOW VARIABLES LIKE 'innodb_deadlock_detect';""",
        "output": """+------------------------+-------+
| Variable_name          | Value |
+------------------------+-------+
| innodb_deadlock_detect | ON    |
+------------------------+-------+
1 row in set (0.00 sec)"""
    },
    72: {
        "direct": "The InnoDB deadlock detector actively identifies circular wait conditions in real time, breaks the circular freeze within milliseconds, and selects and rolls back the least expensive victim transaction to restore system throughput.",
        "detailed": """Without the deadlock detector:
- If `innodb_deadlock_detect` were disabled (`OFF`), deadlocked transactions would remain completely frozen until `innodb_lock_wait_timeout` expired (default 50 seconds).
- In high-throughput systems, waiting 50 seconds creates massive thread pile-ups. The detector ensures that deadlocks are resolved in fractions of a millisecond.""",
        "sql": """-- Checking deadlock status counters
SHOW STATUS LIKE 'Innodb_deadlocks';""",
        "output": """+-------------------+-------+
| Variable_name     | Value |
+-------------------+-------+
| Innodb_deadlocks  |     3 |
+-------------------+-------+
1 row in set (0.00 sec)"""
    },
    73: {
        "direct": "InnoDB selects which transaction to roll back during a deadlock by calculating the 'weight' of each participating transaction and choosing the transaction with the lowest weight (the transaction that has inserted, updated, or deleted the fewest rows).",
        "detailed": """Victim selection rule:
- InnoDB calculates transaction weight primarily based on the number of undo log records generated (rows modified/inserted/deleted).
- Rolling back the transaction that modified the fewest rows minimizes the I/O cost of the rollback operation and reduces undo log processing time.
- If both transactions have identical weight, InnoDB picks the one that initiated the waiting lock request.""",
        "sql": """-- Querying undo rows modified by active transactions
SELECT trx_id, trx_weight, trx_rows_modified 
FROM information_schema.innodb_trx;""",
        "output": """Empty set (0.00 sec)"""
    },
    74: {
        "direct": "When MySQL detects a deadlock, it immediately aborts the victim transaction, issues a full `ROLLBACK` of all its changes, releases all its held locks, and returns error code `1213` (`ER_LOCK_DEADLOCK`, SQLSTATE `40001`) to the client application.",
        "detailed": """Client-side impact:
- The victim connection receives `ERROR 1213 (40001): Deadlock found when trying to get lock; try restarting transaction`.
- All uncommitted mutations made by the victim are rolled back to pre-transaction states.
- The non-victim transaction acquires the newly released lock and proceeds to completion without error.
- The client application receiving error 1213 must catch the exception and retry the transaction.""",
        "sql": """-- Example of error code returned to client:
-- ERROR 1213 (40001): Deadlock found when trying to get lock; try restarting transaction""",
        "output": """-- [Deadlock error representation]"""
    },
    75: {
        "direct": "No, MySQL does not automatically retry a transaction after a deadlock; it rolls back the transaction, returns error 1213 to the client, and leaves the responsibility of re-executing the transaction entirely to the application layer.",
        "detailed": """Why MySQL cannot auto-retry:
- A transaction typically involves client-side business logic, intermediate application variables, and multi-query sequences.
- MySQL cannot know whether external application state, API calls, or conditional decisions were made based on intermediate query results.
- Therefore, retry logic must reside in the application service layer or stored procedure handler.""",
        "sql": """-- Application retry architecture pattern
-- Catch SQLSTATE 40001, wait backoff delay, re-run START TRANSACTION sequence""",
        "output": """-- [Application retry pattern]"""
    },
    76: {
        "direct": "The `innodb_deadlock_detect` system variable enables or disables InnoDB's active deadlock detection mechanism; it is enabled by default (`ON`) and only disabled in extreme concurrency scenarios where checking the wait-for graph causes high CPU contention.",
        "detailed": """Operational considerations:
- Default: `ON`. Recommended for 99.9% of production systems.
- When `OFF`: InnoDB disables cycle detection. Deadlocks will not be resolved instantly; instead, participating transactions will wait until `innodb_lock_wait_timeout` expires.
- Disabling is only used in specialized ultra-high-throughput OLTP workloads (thousands of concurrent threads touching the same hot rows) where the cost of lock graph traversal exceeds the cost of waiting for timeouts.""",
        "sql": """SELECT @@innodb_deadlock_detect;""",
        "output": """+------------------------+
| @@innodb_deadlock_detect|
+------------------------+
|                      1 |
+------------------------+
1 row in set (0.00 sec)"""
    },
    77: {
        "direct": "`SHOW ENGINE INNODB STATUS` is a MySQL administrative diagnostic command that displays real-time internal metrics, thread states, buffer pool statistics, memory allocations, active transaction lists, and details of the latest detected deadlock.",
        "detailed": """Key diagnostic sections in `SHOW ENGINE INNODB STATUS`:
- **SEMAPHORES**: Internal mutex and rw-lock contention.
- **LATEST DETECTED DEADLOCK**: Complete autopsy of the most recent deadlock (participating threads, queries, held locks, waiting locks, and victim).
- **TRANSACTIONS**: Active transactions, history list length, lock wait times.
- **BUFFER POOL AND MEMORY**: Hit ratios, dirty page counts, read/write I/O rates.
- **ROW OPERATIONS**: Queries and rows inserted/updated/deleted per second.""",
        "sql": """SHOW ENGINE INNODB STATUS;""",
        "output": """-- [Output contains complete InnoDB diagnostic dump]"""
    },
    78: {
        "direct": "You identify the latest deadlock by executing `SHOW ENGINE INNODB STATUS;` (or `SHOW ENGINE INNODB STATUS\\G`) and scrolling to the `LATEST DETECTED DEADLOCK` header section.",
        "detailed": """If `innodb_print_all_deadlocks = ON` is configured, every detected deadlock is also written to the MySQL server error log, allowing historical auditing beyond just the single most recent deadlock displayed in `SHOW ENGINE INNODB STATUS`.""",
        "sql": """-- Enabling error log deadlock output for permanent history
SELECT @@innodb_print_all_deadlocks;""",
        "output": """+-----------------------------+
| @@innodb_print_all_deadlocks|
+-----------------------------+
|                           0 |
+-----------------------------+
1 row in set (0.00 sec)"""
    },
    79: {
        "direct": "The `LATEST DETECTED DEADLOCK` section reveals the timestamp of the event, the two participating transaction thread IDs, the exact SQL statements executing when the deadlock occurred, the locks held, the locks requested, and which transaction was selected as the victim.",
        "detailed": """Anatomy of the section:
1. **(1) TRANSACTION**: Thread ID, OS thread ID, query text, lock held (`RECORD LOCKS`), lock waiting (`WAITING FOR THIS LOCK TO BE GRANTED`).
2. **(2) TRANSACTION**: Thread ID, query text, lock held, lock waiting.
3. **WE ROLL BACK TRANSACTION (N)**: Concluding line declaring which transaction was selected as the victim and rolled back.""",
        "sql": """-- Querying recent deadlock count
SELECT VARIABLE_VALUE FROM performance_schema.global_status WHERE VARIABLE_NAME = 'Innodb_deadlocks';""",
        "output": """+----------------+
| VARIABLE_VALUE |
+----------------+
| 3              |
+----------------+
1 row in set (0.00 sec)"""
    },
    80: {
        "direct": "You identify which SQL statements caused a deadlock by reading the query text under `(1) TRANSACTION` and `(2) TRANSACTION` in the `LATEST DETECTED DEADLOCK` section of `SHOW ENGINE INNODB STATUS` or in the MySQL error log.",
        "detailed": """Analysis tips:
- Note that `SHOW ENGINE INNODB STATUS` shows the **active statement that triggered the lock wait**, but the earlier statements in that transaction that acquired the *first* lock may not be shown if they already completed.
- To see all previous statements in a transaction that led to a deadlock, enable the MySQL General Query Log, Performance Schema statement history (`events_statements_history`), or slow query log with `log_slow_extra = ON`.""",
        "sql": """-- Querying recent statement history for deadlocked threads
SELECT THREAD_ID, EVENT_ID, SQL_TEXT, TIMER_WAIT / 1000000000 AS duration_ms 
FROM performance_schema.events_statements_history 
ORDER BY EVENT_ID DESC LIMIT 5;""",
        "output": """Empty set (0.00 sec)"""
    },
    81: {
        "direct": "A lock wait timeout in MySQL occurs when a transaction waits longer than the duration specified by `innodb_lock_wait_timeout` to acquire a lock held by another transaction, resulting in error `1205`.",
        "detailed": """When Transaction 1 holds an exclusive lock on row 101, and Transaction 2 executes an update on row 101:
- Transaction 2 enters a wait queue.
- If Transaction 1 does not commit within 50 seconds (default), InnoDB terminates Transaction 2's waiting statement with `ERROR 1205 (HY000): Lock wait timeout exceeded; try restarting transaction`.
- By default, only the waiting statement is rolled back; the rest of Transaction 2 remains open unless `innodb_rollback_on_timeout = ON` is enabled.""",
        "sql": """SELECT @@SESSION.innodb_lock_wait_timeout;""",
        "output": """+-----------------------------------+
| @@SESSION.innodb_lock_wait_timeout|
+-----------------------------------+
|                                50 |
+-----------------------------------+
1 row in set (0.00 sec)"""
    },
    82: {
        "direct": "The `innodb_lock_wait_timeout` variable specifies the number of seconds an InnoDB transaction will wait for a row lock before giving up and raising error 1205.",
        "detailed": """Configuration details:
- Default: `50` seconds.
- Scope: Can be set globally or per-session.
- In interactive web applications, 50 seconds is far too long; setting `innodb_lock_wait_timeout = 5` or `10` ensures that blocked queries fail fast rather than holding client connections open and exhausting connection pools.""",
        "sql": """-- Setting lock wait timeout to 5 seconds for current session
SET SESSION innodb_lock_wait_timeout = 5;
SELECT @@SESSION.innodb_lock_wait_timeout;
SET SESSION innodb_lock_wait_timeout = 50;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-----------------------------------+
| @@SESSION.innodb_lock_wait_timeout|
+-----------------------------------+
|                                 5 |
+-----------------------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    83: {
        "direct": "The default InnoDB lock wait timeout in MySQL is 50 seconds (`innodb_lock_wait_timeout = 50`).",
        "detailed": """This default applies to row locks. If a transaction waits 50 seconds without acquiring the lock, MySQL aborts the statement with Error 1205. In contrast, MySQL server-level metadata locks use `lock_wait_timeout`, which defaults to 31,536,000 seconds (1 year).""",
        "sql": """SELECT @@GLOBAL.innodb_lock_wait_timeout;""",
        "output": """+-----------------------------------+
| @@GLOBAL.innodb_lock_wait_timeout |
+-----------------------------------+
|                                50 |
+-----------------------------------+
1 row in set (0.00 sec)"""
    },
    84: {
        "direct": "When a transaction exceeds the lock wait timeout, MySQL aborts the waiting SQL statement with `ERROR 1205 (HY000)`, rolls back only that specific statement by default (leaving prior statements uncommitted), and leaves the transaction active.",
        "detailed": """Critical production trap:
- Because only the failing statement is rolled back by default, if an application ignores error 1205 and proceeds to call `COMMIT`, earlier successful statements in that transaction are committed, producing partial updates!
- To force an entire transaction rollback upon lock timeout, set `innodb_rollback_on_timeout = ON` in `my.cnf`.""",
        "sql": """-- Checking innodb_rollback_on_timeout setting
SELECT @@innodb_rollback_on_timeout;""",
        "output": """+-----------------------------+
| @@innodb_rollback_on_timeout|
+-----------------------------+
|                           0 |
+-----------------------------+
1 row in set (0.00 sec)"""
    },
    85: {
        "direct": "`innodb_lock_wait_timeout` handles linear lock queues where a transaction waits for a held lock until a timer expires, whereas deadlock detection actively searches for circular wait cycles and breaks them within milliseconds.",
        "detailed": """Comparison summary:
- **Lock Wait Timeout**: Resolves non-deadlock bottlenecks (e.g. Transaction B waiting for a slow bulk update in Transaction A). Takes 50 seconds.
- **Deadlock Detection**: Resolves circular dependency cycles (Trx A waits for B, Trx B waits for A). Takes < 10 milliseconds.""",
        "sql": """SELECT @@innodb_deadlock_detect, @@innodb_lock_wait_timeout;""",
        "output": """+------------------------+----------------------------+
| @@innodb_deadlock_detect| @@innodb_lock_wait_timeout |
+------------------------+----------------------------+
|                      1 |                         50 |
+------------------------+----------------------------+
1 row in set (0.00 sec)"""
    },
    86: {
        "direct": "`innodb_lock_wait_timeout` governs row-level lock waits inside the InnoDB storage engine (default 50 seconds), whereas `lock_wait_timeout` governs table metadata lock (MDL) and table-level lock waits at the MySQL server layer (default 31,536,000 seconds / 1 year).",
        "detailed": """Scope differentiation:
| Variable | Scope of Locks | Default Value | Target Engine / Subsystem |
| :--- | :--- | :--- | :--- |
| `innodb_lock_wait_timeout` | Row locks, gap locks, next-key locks | 50 seconds | InnoDB Storage Engine |
| `lock_wait_timeout` | Metadata locks (MDL), table locks (`LOCK TABLES`) | 31,536,000 seconds (1 year) | MySQL Server SQL Layer |""",
        "sql": """SELECT @@innodb_lock_wait_timeout, @@lock_wait_timeout;""",
        "output": """+----------------------------+---------------------+
| @@innodb_lock_wait_timeout | @@lock_wait_timeout |
+----------------------------+---------------------+
|                         50 |            31536000 |
+----------------------------+---------------------+
1 row in set (0.00 sec)"""
    },
    87: {
        "direct": "Identify transactions waiting for locks by querying `information_schema.innodb_trx` where `trx_state = 'LOCK WAIT'`, or inspecting `performance_schema.data_lock_waits` in MySQL 8.0+.",
        "detailed": """Diagnostic query:
```sql
SELECT 
    trx_id, trx_mysql_thread_id, trx_state, 
    TIMESTAMPDIFF(SECOND, trx_wait_started, NOW()) AS wait_seconds,
    trx_query
FROM information_schema.innodb_trx
WHERE trx_state = 'LOCK WAIT';
```""",
        "sql": """SELECT trx_id, trx_state, trx_wait_started, trx_query 
FROM information_schema.innodb_trx 
WHERE trx_state = 'LOCK WAIT';""",
        "output": """Empty set (0.00 sec)"""
    },
    88: {
        "direct": "Investigate blocking and waiting transactions by joining `performance_schema.data_lock_waits` with `performance_schema.data_locks` and `threads`, revealing the exact blocking thread, waiting thread, locked index, and query text.",
        "detailed": """Production diagnostic query:
```sql
SELECT 
    r.PROCESSLIST_ID AS waiting_thread,
    r.PROCESSLIST_INFO AS waiting_query,
    b.PROCESSLIST_ID AS blocking_thread,
    b.PROCESSLIST_INFO AS blocking_query,
    w.REQUESTING_ENGINE_LOCK_ID,
    w.BLOCKING_ENGINE_LOCK_ID
FROM performance_schema.data_lock_waits w
JOIN performance_schema.threads r ON w.REQUESTING_THREAD_ID = r.THREAD_ID
JOIN performance_schema.threads b ON w.BLOCKING_THREAD_ID = b.THREAD_ID;
```""",
        "sql": """SELECT * FROM performance_schema.data_lock_waits;""",
        "output": """Empty set (0.00 sec)"""
    },
    89: {
        "direct": "Identify long-running transactions holding locks by querying `information_schema.innodb_trx` sorted by `trx_started ASC`, checking `trx_rows_locked` and joining with `processlist` to find the responsible client session and user.",
        "detailed": """Query pattern:
```sql
SELECT 
    t.trx_id,
    t.trx_mysql_thread_id,
    p.user,
    p.host,
    p.command,
    TIMESTAMPDIFF(SECOND, t.trx_started, NOW()) AS duration_sec,
    t.trx_rows_locked,
    t.trx_rows_modified,
    p.info AS current_query
FROM information_schema.innodb_trx t
JOIN information_schema.processlist p ON t.trx_mysql_thread_id = p.id
ORDER BY duration_sec DESC;
```""",
        "sql": """SELECT trx_id, trx_mysql_thread_id, trx_rows_locked, trx_started 
FROM information_schema.innodb_trx;""",
        "output": """Empty set (0.00 sec)"""
    },
    90: {
        "direct": "Troubleshoot frequently blocked queries by using `sys.innodb_lock_waits` to find recurring blocker transactions, ensuring proper indexes exist so queries lock single records rather than ranges, shortening transaction boundaries, and switching read-heavy workloads to `READ COMMITTED`.",
        "detailed": """Triage workflow:
1. Check `sys.innodb_lock_waits` during contention spikes.
2. Check `EXPLAIN` for the blocked and blocking queries to identify unindexed scans that lock tables.
3. Review application code to ensure the blocking transaction commits immediately after writes.
4. Verify that all transactions acquire locks in identical primary key order.""",
        "sql": """SELECT * FROM sys.innodb_lock_waits;""",
        "output": """Empty set (0.00 sec)"""
    },
    91: {
        "direct": "Best practices for preventing deadlocks include accessing tables and rows in a consistent deterministic order across all application code, keeping transactions short, creating proper indexes to avoid gap locks and table scans, using `READ COMMITTED` isolation, and retrying failed transactions.",
        "detailed": """Deadlock prevention principles:
1. **Sorted Lock Ordering**: Always sort record IDs (`ORDER BY id ASC`) before issuing `UPDATE`, `DELETE`, or `FOR UPDATE`.
2. **Selective Indexing**: Ensure every `WHERE` predicate hits a unique or selective index to avoid next-key gap locking across large index ranges.
3. **Minimize Transaction Scope**: Keep non-database processing, remote API calls, and heavy calculations outside transaction blocks.
4. **Use Atomic Single-Statement Updates**: Prefer `UPDATE t SET col = col + 1 WHERE id = ?` over `SELECT ... FOR UPDATE` followed by `UPDATE`.""",
        "sql": """START TRANSACTION;
UPDATE accounts SET balance = balance + 50 WHERE account_id = 1;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    92: {
        "direct": "Transactions should access tables and rows in a consistent order because doing so converts the lock dependency graph into a directed acyclic graph (DAG), mathematically eliminating circular wait conditions and completely preventing deadlocks.",
        "detailed": """Mathematical guarantee:
- If all transactions acquire locks in increasing numerical order of primary key (`id_1 < id_2 < id_3`), a transaction holding a lock on ID 10 can only ever wait for locks on IDs > 10.
- A transaction holding an ID > 10 can never request ID 10.
- Therefore, no closed cycle can ever form, rendering deadlocks impossible for those resources.""",
        "sql": """START TRANSACTION;
SELECT * FROM employees WHERE employee_id IN (101, 102) ORDER BY employee_id FOR UPDATE;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    93: {
        "direct": "Proper indexing reduces lock contention and deadlocks by allowing InnoDB to locate and lock only the exact matching physical index records (`LOCK_REC_NOT_GAP`), completely eliminating table scans and unnecessary gap locks across non-target rows.",
        "detailed": """Impact of indexing on locks:
- **Without Index**: An update scans the entire clustered index, placing Next-Key locks on every row and every gap. Any concurrent write to any row in the table will block or deadlock.
- **With Unique Index**: The query navigates directly to the target leaf node, locking only that single record. All other rows and gaps remain completely free for concurrent transactions.""",
        "sql": """EXPLAIN UPDATE employees SET salary = 68000 WHERE employee_id = 101;""",
        "output": """+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------------+
| id | select_type | table     | partitions | type  | possible_keys | key     | key_len | ref   | rows | filtered | Extra       |
+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------------+
|  1 | UPDATE      | employees | NULL       | range | PRIMARY       | PRIMARY | 4       | const |    1 |   100.00 | Using where |
+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------------+
1 row in set (0.00 sec)"""
    },
    94: {
        "direct": "Transactions should be kept as short as possible to minimize the time locks are held, reducing the probability that concurrent transactions will collide, wait, timeout, or form circular deadlock dependencies.",
        "detailed": """Probability of lock collision:
- The probability of two transactions requesting conflicting locks is directly proportional to the duration of the transactions.
- A transaction taking 10 milliseconds has a 100x lower collision probability than a transaction taking 1,000 milliseconds.
- Keep network round-trips, file I/O, image processing, and hashing outside transaction boundaries.""",
        "sql": """START TRANSACTION;
UPDATE projects SET status = 'Active' WHERE project_id = 1;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    95: {
        "direct": "Batch processing reduces locking problems by splitting massive update or delete workloads into small, manageable chunks (e.g. 1,000–5,000 rows), committing each chunk independently to release locks and allow undo logs to be purged.",
        "detailed": """Large single transaction vs Chunked batch:
- Single 1M update: Holds 1M row locks for 2 minutes, blocking all concurrent OLTP writes.
- Chunked 2K updates: Holds 2,000 locks for 30 milliseconds, commits, yields to other transactions, and repeats. OLTP queries experience negligible latency.""",
        "sql": """START TRANSACTION;
UPDATE orders SET status = 'Archived' 
WHERE order_date < '2023-01-01' AND status = 'Completed' 
LIMIT 1000;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    96: {
        "direct": "Implement a deadlock retry mechanism by wrapping database operations in a loop that catches MySQL error 1213 (SQLSTATE 40001), executes `ROLLBACK`, waits for an exponential backoff delay with jitter, and re-executes the transaction up to a maximum retry count.",
        "detailed": """Production pattern (Python / Java):
```python
max_retries = 3
for attempt in range(max_retries):
    try:
        cursor.execute("START TRANSACTION")
        # execute operations...
        cursor.execute("COMMIT")
        break
    except OperationalError as e:
        cursor.execute("ROLLBACK")
        if e.args[0] == 1213 and attempt < max_retries - 1:
            time.sleep((2 ** attempt) * 0.05 + random.uniform(0, 0.02))
            continue
        raise
```""",
        "sql": """-- Deadlock error code check
SHOW ERRORS;""",
        "output": """Empty set (0.00 sec)"""
    },
    97: {
        "direct": "Exponential backoff is a retry algorithm that doubles the wait time after each consecutive failure (e.g. 50ms, 100ms, 200ms); adding randomized jitter prevents multiple competing threads from retrying in lockstep synchronization (the thundering herd problem).",
        "detailed": """Mathematical formula:
`wait_time = base_delay * 2^attempt + uniform_random(0, jitter_max)`
Without jitter, two threads that deadlocked will wake up after the exact same sleep delay and immediately request the exact same opposing locks, causing an immediate second deadlock. Jitter staggers the retries, allowing one thread to win and commit cleanly.""",
        "sql": """-- Verifying random jitter calculation conceptually in SQL
SELECT (50 * POWER(2, 2)) + FLOOR(RAND() * 25) AS backoff_ms;""",
        "output": """+------------+
| backoff_ms |
+------------+
|        218 |
+------------+
1 row in set (0.00 sec)"""
    },
    98: {
        "direct": "Prevent overselling by executing an atomic Compare-And-Swap update like `UPDATE products SET stock_quantity = stock_quantity - 1 WHERE product_id = 101 AND stock_quantity >= 1;` inside a transaction, verifying that `ROW_COUNT() = 1` before completing the order.",
        "detailed": """Why this guarantees zero overselling:
1. **Atomicity**: The deduction and availability check happen in a single atomic engine step.
2. **Row Locking**: The `UPDATE` acquires an exclusive lock on product 101 during execution.
3. **Deterministic Verification**:
   - Customer 1's update matches the row (`stock_quantity = 1 >= 1`), decrements stock to 0, and returns `ROW_COUNT() = 1`.
   - Customer 2's update executes moments later, tests `stock_quantity >= 1`, finds 0, updates 0 rows, and returns `ROW_COUNT() = 0`.
   - Customer 2's transaction detects `ROW_COUNT() = 0`, issues `ROLLBACK`, and returns 'Out of Stock' to the user.""",
        "sql": """START TRANSACTION;
UPDATE products 
SET stock_qty = stock_qty - 1 
WHERE product_id = 50 AND stock_qty >= 1;

-- Check result
SELECT ROW_COUNT() AS stock_deducted;
-- If stock_deducted = 1: insert order and COMMIT; else ROLLBACK
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Rows matched: 1  Changed: 1  Warnings: 0

+----------------+
| stock_deducted |
+----------------+
|              1 |
+----------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    99: {
        "direct": "Identify this deadlock by checking the `LATEST DETECTED DEADLOCK` in `SHOW ENGINE INNODB STATUS`; conceptually reproduce it by running opposing updates across two sessions; and resolve it by enforcing ascending primary key sort order (`ORDER BY employee_id`) across all transactions before updating.",
        "detailed": """Complete diagnostic and resolution workflow:
1. **Identification**:
   Run `SHOW ENGINE INNODB STATUS`. Section `(1) TRANSACTION` shows `UPDATE employees WHERE employee_id = 101`, waiting for lock on 102. Section `(2) TRANSACTION` shows `UPDATE employees WHERE employee_id = 102`, waiting for lock on 101.
2. **Conceptual Reproduction**:
   - Session 1: `UPDATE employees SET salary = salary WHERE employee_id = 101;`
   - Session 2: `UPDATE employees SET salary = salary WHERE employee_id = 102;`
   - Session 1: `UPDATE employees SET salary = salary WHERE employee_id = 102;`
   - Session 2: `UPDATE employees SET salary = salary WHERE employee_id = 101;` -> Error 1213!
3. **Resolution**:
   Update both transactions to lock records in numerical order:
   `SELECT * FROM employees WHERE employee_id IN (101, 102) ORDER BY employee_id FOR UPDATE;`.""",
        "sql": """-- Standardized resolved transaction pattern
START TRANSACTION;
SELECT employee_id, salary 
FROM employees 
WHERE employee_id IN (101, 102) 
ORDER BY employee_id 
FOR UPDATE;

UPDATE employees SET salary = salary + 100 WHERE employee_id = 101;
UPDATE employees SET salary = salary + 100 WHERE employee_id = 102;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
+-------------+----------+
| employee_id | salary   |
+-------------+----------+
|         101 | 65000.00 |
|         102 | 65000.00 |
+-------------+----------+
2 rows in set (0.00 sec)

Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    100: {
        "direct": "In a high-traffic banking application, minimize lock contention, prevent deadlocks, and maintain consistency by enforcing strict primary-key lock ordering (`account_id_min < account_id_max`), keeping transactions short, using `READ COMMITTED` isolation with row-based binary logging, creating immutable audit ledgers, validating constraints with `CHECK (balance >= 0)`, and wrapping execution in exponential backoff retry loops.",
        "detailed": """Production Banking Architecture Specification:
1. **Schema Design**:
   - `accounts`: Clustered index on `account_id INT PRIMARY KEY`, `balance DECIMAL(15,2) NOT NULL CHECK (balance >= 0)`.
   - `ledger_entries`: Append-only immutable journal lines.
2. **Deterministic Locking Strategy**:
   - Always sort account IDs prior to lock acquisition: `first_id = MIN(src, dst)`, `second_id = MAX(src, dst)`.
   - Acquire exclusive locks: `SELECT balance FROM accounts WHERE account_id IN (first_id, second_id) ORDER BY account_id FOR UPDATE;`.
3. **Isolation Tuning**:
   - Configure session to `READ COMMITTED` to disable unnecessary gap locking.
4. **Failure Recovery**:
   - Catch SQLSTATE 40001 (Error 1213) with automated retry loop (max 3 retries, exponential backoff with jitter).
5. **Zero External I/O**:
   - Perform user authentication, fraud checks, and third-party API calls before initiating the database transaction.""",
        "sql": """-- Production Banking Transfer Implementation
DROP PROCEDURE IF EXISTS sp_transfer_funds;
DELIMITER //
CREATE PROCEDURE sp_transfer_funds(
    IN p_sender INT,
    IN p_receiver INT,
    IN p_amount DECIMAL(15,2),
    OUT p_result VARCHAR(50)
)
BEGIN
    DECLARE v_first INT;
    DECLARE v_second INT;
    DECLARE v_sender_bal DECIMAL(15,2);

    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET p_result = 'ROLLBACK: Error encountered during execution';
    END;

    -- Sort account locks to guarantee zero deadlocks
    IF p_sender < p_receiver THEN
        SET v_first = p_sender;
        SET v_second = p_receiver;
    ELSE
        SET v_first = p_receiver;
        SET v_second = p_sender;
    END IF;

    START TRANSACTION;

    -- Deterministic lock acquisition
    SELECT balance INTO v_sender_bal FROM accounts WHERE account_id = v_first FOR UPDATE;
    SELECT balance FROM accounts WHERE account_id = v_second FOR UPDATE;

    -- Re-check sender balance
    SELECT balance INTO v_sender_bal FROM accounts WHERE account_id = p_sender;

    IF v_sender_bal >= p_amount THEN
        UPDATE accounts SET balance = balance - p_amount WHERE account_id = p_sender;
        UPDATE accounts SET balance = balance + p_amount WHERE account_id = p_receiver;
        INSERT INTO transaction_ledger (from_account, to_account, amount, tx_type, created_at)
        VALUES (p_sender, p_receiver, p_amount, 'TRANSFER', NOW());
        COMMIT;
        SET p_result = 'SUCCESS: Transfer completed';
    ELSE
        ROLLBACK;
        SET p_result = 'FAILED: Insufficient funds';
    END IF;
END //
DELIMITER ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    }
}
