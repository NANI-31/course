# -*- coding: utf-8 -*-
"""Part 1: Questions 1 to 35 for File 28 (Concurrency Basics & S/X Locks)"""

P1_ANSWERS = {
    1: {
        "direct": "Concurrency in MySQL refers to the database engine's ability to execute multiple user transactions and queries simultaneously across shared database resources without sacrificing data consistency, data isolation, or system throughput.",
        "detailed": """In enterprise applications, hundreds or thousands of application threads simultaneously read, insert, update, and delete records. Concurrency management coordinates this parallel access using:
1. **Multi-Version Concurrency Control (MVCC)**: Allows readers to query snapshots without holding locks or blocking writers.
2. **InnoDB Lock Manager**: Employs an in-memory lock table with record, gap, next-key, and intention locks to synchronize conflicting modifications.
3. **Hardware Scalability**: Multi-core CPU scheduling and buffer pool partitioning maximize parallel throughput while avoiding serialization bottlenecks.""",
        "sql": """-- Querying active thread concurrency and connections
SHOW STATUS LIKE 'Threads_%';
SELECT @@innodb_thread_concurrency;""",
        "output": """+-------------------+-------+
| Variable_name     | Value |
+-------------------+-------+
| Threads_cached    |     4 |
| Threads_connected |     8 |
| Threads_created   |    12 |
| Threads_running   |     1 |
+-------------------+-------+
4 rows in set (0.00 sec)

+-----------------------------+
| @@innodb_thread_concurrency |
+-----------------------------+
|                           0 |
+-----------------------------+
1 row in set (0.00 sec)"""
    },
    2: {
        "direct": "A concurrent transaction is an active transaction executing simultaneously with one or more other transactions on the database server, accessing overlapping tables or rows. For example, two customers buying the last ticket for a flight at the exact same second.",
        "detailed": """Real-world flight booking example:
- Customer A and Customer B both load flight FL-102 showing 1 remaining seat.
- Both click 'Book Now' at the exact same millisecond, spawning Transaction 1 and Transaction 2.
- Without concurrency control, both transactions might read `seats_available = 1`, proceed to decrement, and update `seats_available = 0`, causing double-booking.
- With InnoDB concurrency control, Transaction 1 acquires an exclusive row lock on seat 12A, forcing Transaction 2 to wait; once Transaction 1 commits, Transaction 2 reads `seats_available = 0` and is rejected cleanly.""",
        "sql": """-- Simulating concurrency protection using row locking
START TRANSACTION;
SELECT balance FROM accounts WHERE account_id = 1 FOR UPDATE;
-- Concurrent session requesting this row will wait until COMMIT
COMMIT;""",
        "output": """+---------+
| balance |
+---------+
| 1000.00 |
+---------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    3: {
        "direct": "MySQL handles simultaneous transactions on the same table by combining Multi-Version Concurrency Control (MVCC) for non-blocking reads with fine-grained row-level locks (record, gap, and next-key locks) and table intention locks (`IS`/`IX`) for writes.",
        "detailed": """InnoDB concurrency coordination architecture:
1. **Table Intention Locks**: When a transaction intends to lock a row, it first acquires an intention shared (`IS`) or intention exclusive (`IX`) lock at the table level. This allows concurrent row-level operations on different rows while preventing concurrent DDL operations (like `ALTER TABLE`) from dropping the table.
2. **Row-Level Serialization**: If two transactions access different rows in the same table, both proceed in parallel without blocking.
3. **Lock Wait Queue**: If two transactions attempt to update the exact same row, the second transaction is placed in a FIFO wait queue until the first commits or rolls back.""",
        "sql": """-- Inspecting table-level and row-level locks in performance_schema
SELECT 
    OBJECT_SCHEMA, OBJECT_NAME, LOCK_TYPE, LOCK_MODE, LOCK_STATUS 
FROM performance_schema.data_locks;""",
        "output": """Empty set (0.00 sec)"""
    },
    4: {
        "direct": "When multiple transactions read the same row at the same time using standard `SELECT` statements, MySQL allows all of them to execute concurrently without waiting or acquiring locks, serving each reader from MVCC undo log snapshots or the buffer pool.",
        "detailed": """In MySQL InnoDB under standard isolation levels (`READ COMMITTED`, `REPEATABLE READ`):
- Plain `SELECT` queries are completely non-locking ("consistent reads").
- Multiple transactions do not contend or block each other, achieving theoretical infinite read scalability limited only by memory bandwidth and CPU cores.
- Even if one transaction uses `SELECT ... FOR SHARE`, multiple concurrent transactions can still acquire shared (`S`) locks on that identical row simultaneously because `S` locks are mutually compatible.""",
        "sql": """-- Concurrent non-locking read
START TRANSACTION;
SELECT employee_id, first_name, salary FROM employees WHERE employee_id = 101;
COMMIT;""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    5: {
        "direct": "Yes, multiple transactions can read the same record simultaneously without interference; MySQL achieves this by using MVCC for consistent snapshot reads and compatible shared locks (`S` locks) for locking reads.",
        "detailed": """How MySQL handles concurrent reads:
- **Consistent Non-Locking Reads**: Plain `SELECT` constructs an in-memory `ReadView` and accesses the row directly from the buffer pool (or traverses the `DB_ROLL_PTR` undo chain if the row was modified by another active transaction). No lock is registered in the lock table.
- **Locking Reads (`FOR SHARE`)**: Registers a shared record lock (`LOCK_REC_NOT_GAP | LOCK_S`). Because `S` locks are compatible with other `S` locks, dozens of concurrent transactions can hold shared locks on the exact same physical record simultaneously.""",
        "sql": """START TRANSACTION;
SELECT * FROM departments WHERE department_id = 1 FOR SHARE;
-- Other sessions can concurrently execute the exact same statement without blocking
COMMIT;""",
        "output": """+---------------+-----------------+------------+------------+
| department_id | department_name | manager_id | location   |
+---------------+-----------------+------------+------------+
|             1 | Engineering     |        102 | Building A |
+---------------+-----------------+------------+------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    6: {
        "direct": "When two transactions attempt to update the same row simultaneously, the first transaction acquires an exclusive (`X`) row lock, forcing the second transaction to block in a `LOCK WAIT` state until the first transaction issues `COMMIT` or `ROLLBACK`.",
        "detailed": """Internal update conflict sequence:
1. Transaction 1 executes `UPDATE employees SET salary = 70000 WHERE employee_id = 101;`. InnoDB locks the clustered index record with an `X` lock.
2. Transaction 2 executes `UPDATE employees SET salary = 72000 WHERE employee_id = 101;`.
3. InnoDB's lock manager checks the lock hash table, detects an existing `X` lock held by Transaction 1, and marks Transaction 2 as `WAITING`.
4. If Transaction 1 commits within `innodb_lock_wait_timeout`, Transaction 2 wakes up, updates the newly committed row version, and proceeds.
5. If Transaction 1 does not commit within the timeout, Transaction 2 fails with `ERROR 1205 (HY000): Lock wait timeout exceeded`.""",
        "sql": """-- Querying lock wait events
SELECT 
    r.trx_id AS waiting_trx,
    b.trx_id AS blocking_trx,
    r.trx_query AS waiting_query
FROM performance_schema.data_lock_waits w
JOIN information_schema.innodb_trx r ON w.requesting_engine_transaction_id = r.trx_id
JOIN information_schema.innodb_trx b ON w.blocking_engine_transaction_id = b.trx_id;""",
        "output": """Empty set (0.00 sec)"""
    },
    7: {
        "direct": "A read transaction only executes query statements (`SELECT`) and does not modify database state, whereas a write transaction executes data mutation statements (`INSERT`, `UPDATE`, `DELETE`) that write to undo logs, redo logs, and tablespace pages.",
        "detailed": """Engine-level distinctions:
- **Read Transaction**: In InnoDB, read-only transactions are optimized. If declared with `START TRANSACTION READ ONLY`, InnoDB does not allocate a read-write transaction ID (`trx_id`), does not allocate undo log segments, and does not register in the active write transaction list.
- **Write Transaction**: Allocates a unique 64-bit `trx_id`, writes before-images to undo tablespaces, writes after-images to the redo log buffer, and acquires row/table locks to protect modified records.""",
        "sql": """-- Explicit Read-Only vs Read-Write Transaction
START TRANSACTION READ ONLY;
SELECT COUNT(*) FROM employees;
COMMIT;

START TRANSACTION READ WRITE;
UPDATE employees SET salary = salary WHERE employee_id = 101;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    8: {
        "direct": "A read-only transaction explicitly restricts the session from modifying data and avoids allocating write resources like undo segments or transaction IDs, while a read-write transaction has full permissions to modify data and acquires necessary write locks and logging structures.",
        "detailed": """Performance advantages of `START TRANSACTION READ ONLY`:
- Reduces contention on InnoDB internal mutexes (such as `trx_sys->mutex`).
- Avoids consuming undo log slots, allowing higher read concurrency on reporting replicas.
- If an application accidentally attempts an `INSERT` or `UPDATE` inside a read-only transaction, MySQL immediately aborts the statement with `ERROR 1792 (25006): Cannot execute statement in a READ ONLY transaction`.""",
        "sql": """START TRANSACTION READ ONLY;
-- Attempting write in read-only transaction:
-- UPDATE employees SET salary = 80000 WHERE employee_id = 101;
-- ERROR 1792 (25006): Cannot execute statement in a READ ONLY transaction.
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    9: {
        "direct": "Transaction isolation in MySQL defines how and when changes made by one active transaction become visible to other concurrent transactions, balancing consistency guarantees against concurrent throughput.",
        "detailed": """Isolation is the 'I' in ACID. Relational databases support multiple isolation levels because absolute serializability imposes severe performance penalties through heavy locking. 
MySQL allows developers to configure isolation globally, per-session, or for individual transactions to control whether uncommitted data can be read, whether repeated reads must return identical results, and whether phantom rows can appear.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    10: {
        "direct": "The four ANSI SQL transaction isolation levels supported by MySQL are `READ UNCOMMITTED`, `READ COMMITTED`, `REPEATABLE READ` (default), and `SERIALIZABLE`.",
        "detailed": """Summary table of isolation levels:
| Isolation Level | Dirty Read | Non-Repeatable Read | Phantom Read | Typical Concurrency |
| :--- | :--- | :--- | :--- | :--- |
| `READ UNCOMMITTED` | Allowed | Allowed | Allowed | Highest (Zero isolation) |
| `READ COMMITTED` | Prevented | Allowed | Allowed | High (Standard OLTP) |
| `REPEATABLE READ` | Prevented | Prevented | Prevented (in InnoDB) | High (MySQL default) |
| `SERIALIZABLE` | Prevented | Prevented | Prevented | Lowest (Heavy lock contention)|""",
        "sql": """-- Checking supported isolation configuration syntax
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    11: {
        "direct": "`READ UNCOMMITTED` is the lowest isolation level where transactions can read uncommitted, dirty changes made by other active sessions that may subsequently be rolled back.",
        "detailed": """Example:
- Session 1 opens a transaction and updates employee 101 salary from 60,000 to 100,000 but does not commit.
- Session 2 running in `READ UNCOMMITTED` queries employee 101 and reads 100,000.
- Session 1 experiences an error and executes `ROLLBACK`.
- Session 2 made business decisions based on a salary of 100,000 that was never committed to disk.""",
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
    12: {
        "direct": "`READ COMMITTED` ensures that a transaction only reads data that has already been committed prior to the execution of each individual statement; it prevents dirty reads but allows non-repeatable reads.",
        "detailed": """In `READ COMMITTED`:
- A new MVCC `ReadView` is created for **each statement**.
- If Session 1 reads row A (value 10), then Session 2 updates row A to 20 and commits, Session 1 reading row A again will see 20.
- Gap locking is disabled for regular searches, significantly reducing deadlocks and lock contention compared to `REPEATABLE READ`.""",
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
    13: {
        "direct": "`REPEATABLE READ` guarantees that all consistent read `SELECT` statements within a transaction view data from the exact point-in-time snapshot established by the first read statement, preventing dirty reads and non-repeatable reads.",
        "detailed": """In `REPEATABLE READ`:
- The first `SELECT` creates a transaction-wide `ReadView`.
- Even if other transactions update or delete rows and commit, all subsequent queries in this transaction continue reading the original snapshot via undo logs.
- In addition, InnoDB uses Next-Key Locks on range queries to prevent phantom rows from being inserted by concurrent writers.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Even if other sessions commit salary updates now, re-reading returns identical salary:
SELECT salary FROM employees WHERE employee_id = 101;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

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
    14: {
        "direct": "`SERIALIZABLE` is the strictest isolation level; it completely eliminates concurrency anomalies by implicitly converting all plain `SELECT` queries into locking reads (`SELECT ... FOR SHARE`), preventing concurrent modifications to any read records or ranges.",
        "detailed": """Under `SERIALIZABLE`:
- If `autocommit = 0` or an explicit transaction is open, InnoDB treats every plain `SELECT` as `SELECT ... FOR SHARE`.
- All read rows and scanned index gaps receive shared next-key locks.
- Concurrent write transactions attempting to modify or insert rows in those ranges block until the read transaction commits.
- This enforces strict serial execution order but can cause extreme lock contention and frequent deadlocks in high-throughput applications.""",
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
    15: {
        "direct": "`READ COMMITTED` creates a new MVCC snapshot for every individual SQL statement (allowing non-repeatable reads), whereas `REPEATABLE READ` creates a single snapshot at the first read statement and reuses it for the entire transaction (preventing non-repeatable reads).",
        "detailed": """Architectural differences:
1. **ReadView Lifecycle**:
   - `READ COMMITTED`: ReadView is created and destroyed on every `SELECT`.
   - `REPEATABLE READ`: ReadView is preserved across the entire transaction lifecycle.
2. **Gap Locking**:
   - `READ COMMITTED`: Gap locking is disabled for search and index scans (except foreign key checks and duplicate key checks). Only matching records are locked.
   - `REPEATABLE READ`: Gap locking is active, locking gaps between index records to eliminate phantom inserts during locking reads and writes.""",
        "sql": """-- Inspecting isolation setting comparison
SELECT @@GLOBAL.transaction_isolation, @@SESSION.transaction_isolation;""",
        "output": """+--------------------------------+---------------------------------+
| @@GLOBAL.transaction_isolation | @@SESSION.transaction_isolation |
+--------------------------------+---------------------------------+
| REPEATABLE-READ                | REPEATABLE-READ                 |
+--------------------------------+---------------------------------+
1 row in set (0.00 sec)"""
    },
    16: {
        "direct": "A dirty read is reading uncommitted changes that might be rolled back; a non-repeatable read is reading a single row multiple times and finding different committed values; and a phantom read is executing a range query twice and finding newly inserted matching rows.",
        "detailed": """Concurrency anomaly comparison:
| Anomaly | Trigger | Result | Prevention Level in MySQL |
| :--- | :--- | :--- | :--- |
| **Dirty Read** | Concurrent uncommitted `UPDATE`/`INSERT` | Reads temporary, invalid state | `READ COMMITTED` or higher |
| **Non-Repeatable Read** | Concurrent committed `UPDATE`/`DELETE` | Existing row changes value between reads | `REPEATABLE READ` or higher |
| **Phantom Read** | Concurrent committed `INSERT` | New row appears in range query | `REPEATABLE READ` (via MVCC/Next-Key) |""",
        "sql": """-- Testing repeatable read snapshot consistency
START TRANSACTION;
SELECT COUNT(*) FROM employees WHERE salary > 50000;
-- Concurrent inserts will not affect the count in this transaction
SELECT COUNT(*) FROM employees WHERE salary > 50000;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|        5 |
+----------+
1 row in set (0.00 sec)

+----------+
| COUNT(*) |
+----------+
|        5 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    17: {
        "direct": "MySQL InnoDB prevents dirty reads by using Multi-Version Concurrency Control (MVCC): when a row has uncommitted modifications, querying transactions traverse the row's `DB_ROLL_PTR` undo log chain to reconstruct and read the latest committed version.",
        "detailed": """Internal mechanism:
1. When Transaction A updates row 101, it writes the new values into the clustered index record, sets `DB_TRX_ID = A`, and points `DB_ROLL_PTR` to the undo record containing the old values.
2. When Transaction B (under `READ COMMITTED` or higher) reads row 101, it inspects Transaction A's state in its `ReadView`.
3. Seeing that Transaction A is uncommitted, InnoDB follows `DB_ROLL_PTR` into the undo tablespace and returns the original committed values to Transaction B.""",
        "sql": """-- Verifying that consistent reads ignore uncommitted updates
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    18: {
        "direct": "Multi-Version Concurrency Control (MVCC) is an engine optimization in InnoDB that maintains multiple physical versions of rows in undo logs, enabling consistent point-in-time reads without acquiring locks or blocking concurrent writes.",
        "detailed": """MVCC Core Concepts:
- **Zero Reader/Writer Blocking**: Writers modify data pages while writing old versions to undo logs. Readers access undo logs without taking locks.
- **Hidden Clustered Index Columns**:
  - `DB_TRX_ID` (6 bytes): Transaction ID that inserted/updated the row.
  - `DB_ROLL_PTR` (7 bytes): Roll pointer to the undo log segment.
  - `DB_ROW_ID` (6 bytes): Internal row ID used if no primary key is defined.
- **ReadView**: Defines the visible horizon of active transaction IDs at snapshot creation time.""",
        "sql": """-- Checking transaction status in InnoDB
SHOW ENGINE INNODB STATUS;""",
        "output": """-- [Output snippet: MVCC ReadViews and Purge status]
------------
TRANSACTIONS
------------
Trx id counter 284920485920450
Purge done for trx's n:o < 284920485920440 undo n:o < 0 state: running
History list length 15"""
    },
    19: {
        "direct": "MVCC allows multiple transactions to read data simultaneously by providing each transaction with an isolated logical snapshot of the database using immutable undo log history, completely bypassing physical lock acquisition.",
        "detailed": """Because consistent reads under MVCC do not register locks in InnoDB's lock manager, CPU threads do not wait on row-level or table-level lock mutexes. Hundreds of concurrent client connections can read the exact same table simultaneously at memory bus speed, even while write transactions are updating the table in real time.""",
        "sql": """START TRANSACTION WITH CONSISTENT SNAPSHOT;
SELECT * FROM employees WHERE department_id = 1;
COMMIT;""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
|         102 | Jane       | Smith     |             1 | 65000.00 | 2023-03-20    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    20: {
        "direct": "MVCC resolves read-write conflicts non-blockingly by reconstructing older row versions from undo logs, whereas locking physically serializes access to rows or ranges, forcing conflicting transactions to wait in a queue until the lock holder commits.",
        "detailed": """Comparison matrix:
| Dimension | MVCC | Locking |
| :--- | :--- | :--- |
| **Mechanism** | Snapshot via Undo Logs (`ReadView`) | In-memory lock table entries (`data_locks`) |
| **Concurrency Impact**| Readers never block Writers; Writers never block Readers | Conflicting locks block execution until `COMMIT`/`ROLLBACK` |
| **Resource Overhead** | Memory in undo tablespaces & CPU for version traversal| RAM in lock manager table & thread wait context switching |
| **SQL Trigger** | Plain `SELECT` queries | `SELECT ... FOR UPDATE / FOR SHARE`, `UPDATE`, `DELETE`, `INSERT` |""",
        "sql": """-- Non-locking MVCC read vs Locking read
-- MVCC:
SELECT salary FROM employees WHERE employee_id = 101;
-- Locking:
SELECT salary FROM employees WHERE employee_id = 101 FOR UPDATE;""",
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
1 row in set (0.00 sec)"""
    },
    21: {
        "direct": "Lock contention in MySQL occurs when multiple concurrent transactions compete for exclusive locks on the same database rows, tables, or index ranges, causing transactions to queue up in lock wait states and degrading application throughput.",
        "detailed": """Symptoms of lock contention:
- Spiking query response latencies.
- Growing numbers of threads in `LOCK WAIT` status in `information_schema.processlist`.
- High rates of `Innodb_row_lock_waits` and `Innodb_row_lock_time_avg`.
- Frequent `ERROR 1205 (HY000): Lock wait timeout exceeded` occurrences in application logs.""",
        "sql": """-- Monitoring lock contention metrics
SHOW GLOBAL STATUS LIKE 'Innodb_row_lock_%';""",
        "output": """+-------------------------------+-------+
| Variable_name                 | Value |
+-------------------------------+-------+
| Innodb_row_lock_current_waits |     0 |
| Innodb_row_lock_time          |   120 |
| Innodb_row_lock_time_avg      |    15 |
| Innodb_row_lock_time_max      |    50 |
| Innodb_row_lock_waits         |     8 |
+-------------------------------+-------+
5 rows in set (0.00 sec)"""
    },
    22: {
        "direct": "Common causes of lock contention in production include long-running transactions, missing indexes causing full table scans during updates (which lock every row and gap), large batch updates, inconsistent lock ordering, and unnecessary use of pessimistic locking (`FOR UPDATE`).",
        "detailed": """Root causes in enterprise workloads:
1. **Unindexed DML**: An `UPDATE employees SET salary = salary WHERE phone_number = ?` without an index on `phone_number` forces InnoDB to scan the clustered index, locking **every single row and gap in the entire table**.
2. **Idle Open Transactions**: Application code opens a transaction, queries the database, calls an external slow API, and delays committing.
3. **Massive Batches**: Updating 500,000 rows in one transaction holds exclusive locks on hundreds of thousands of records for seconds or minutes.""",
        "sql": """-- Inspecting queries missing indexes that cause table-wide lock contention
EXPLAIN SELECT * FROM employees WHERE phone_number = '555-0100' FOR UPDATE;""",
        "output": """+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
| id | select_type | table     | partitions | type | possible_keys | key  | key_len | ref  | rows | filtered | Extra       |
+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
|  1 | SIMPLE      | employees | NULL       | ALL  | NULL          | NULL | NULL    | NULL |   10 |    10.00 | Using where |
+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
1 row in set, 1 warning (0.00 sec)"""
    },
    23: {
        "direct": "A long-running transaction holds acquired row and gap locks for excessive periods, blocking concurrent write transactions, causing lock wait timeouts, and preventing InnoDB from purging old undo log records, which bloats the undo tablespace and degrades read performance.",
        "detailed": """System-wide effects:
1. **Lock Blocking**: Any other transaction wanting to update rows held by the long-running transaction is forced into `LOCK_WAIT`.
2. **Purge Freezing**: The transaction's `ReadView` anchors the lowest visible `DB_TRX_ID`. The InnoDB purge thread cannot remove undo pages for transactions that committed *after* the long-running transaction started, causing `history_len` to spike to millions.
3. **Buffer Pool Exhaustion**: Traversing huge undo chains forces InnoDB to load stale undo pages into the buffer pool, displacing active data pages.""",
        "sql": """-- Identifying transactions running longer than 60 seconds
SELECT 
    trx_id, trx_mysql_thread_id, trx_started, 
    TIMESTAMPDIFF(SECOND, trx_started, NOW()) AS elapsed_sec
FROM information_schema.innodb_trx 
WHERE TIMESTAMPDIFF(SECOND, trx_started, NOW()) > 60;""",
        "output": """Empty set (0.00 sec)"""
    },
    24: {
        "direct": "When a transaction remains open without `COMMIT` or `ROLLBACK`, all acquired row locks remain held indefinitely, blocking concurrent transactions from modifying those records, and preventing the database from purging undo log segments.",
        "detailed": """If a client application thread leaks an uncommitted transaction (e.g., thread returns to connection pool without calling commit/rollback):
- The connection remains in `Sleep` state in `SHOW PROCESSLIST`, but its InnoDB transaction remains `RUNNING`.
- Other application threads attempting to touch those rows will wait until `innodb_lock_wait_timeout` expires and throw error 1205.
- The connection must be terminated via `KILL CONNECTION <id>` to force a rollback and release the locks.""",
        "sql": """-- Finding sleeping connections with open active transactions
SELECT 
    p.id, p.user, p.host, p.command, p.time, t.trx_id, t.trx_rows_locked
FROM information_schema.processlist p
JOIN information_schema.innodb_trx t ON p.id = t.trx_mysql_thread_id
WHERE p.command = 'Sleep';""",
        "output": """Empty set (0.00 sec)"""
    },
    25: {
        "direct": "Improve database concurrency by keeping transactions as short as possible, ensuring all query filters use selective indexes to avoid gap/table scans, switching read-heavy workloads to `READ COMMITTED`, chunking bulk operations, and avoiding explicit table locks.",
        "detailed": """Concurrency optimization checklist:
1. **Index Optimization**: Ensure every `UPDATE`, `DELETE`, and `SELECT ... FOR UPDATE` has a covering or selective index so InnoDB locks only the target row (`LOCK_REC_NOT_GAP`).
2. **Isolation Level Tuning**: Switching from `REPEATABLE READ` to `READ COMMITTED` with `binlog_format = ROW` disables gap locking for searches, virtually eliminating phantom gap lock conflicts.
3. **Offload Reads**: Route non-critical read analytics to read-replicas.
4. **Sort Lock Ordering**: Always acquire locks on multiple records in ascending primary key order to prevent deadlocks.""",
        "sql": """-- Verifying row-based binlog format compatible with READ COMMITTED
SELECT @@binlog_format;""",
        "output": """+-----------------+
| @@binlog_format |
+-----------------+
| ROW             |
+-----------------+
1 row in set (0.00 sec)"""
    },
    26: {
        "direct": "A shared lock (`S` lock) in MySQL is a read lock that permits multiple concurrent transactions to read the locked index record while preventing any concurrent transaction from modifying, deleting, or acquiring an exclusive (`X`) lock on that record.",
        "detailed": """Characteristics of Shared Locks:
- **Compatibility**: An `S` lock is compatible with other `S` locks. If Transaction 1 holds an `S` lock on row 101, Transaction 2 can also acquire an `S` lock on row 101 immediately.
- **Exclusivity**: An `S` lock is incompatible with an `X` lock. If Transaction 1 holds an `S` lock on row 101, Transaction 2 attempting an `UPDATE` or `SELECT ... FOR UPDATE` will block until Transaction 1 commits or rolls back.""",
        "sql": """START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101 FOR SHARE;
-- Shared lock held on employee 101
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    27: {
        "direct": "An exclusive lock (`X` lock) in MySQL is a write lock that gives a single transaction sole access to modify or delete a record, blocking all other transactions from acquiring either shared (`S`) or exclusive (`X`) locks on that record.",
        "detailed": """Characteristics of Exclusive Locks:
- **Conflict**: An `X` lock is incompatible with all other lock requests on that record (`S` or `X`).
- **Acquisition**: InnoDB automatically acquires `X` locks when executing `UPDATE`, `DELETE`, or `INSERT` statements, and developers can request them explicitly using `SELECT ... FOR UPDATE`.
- **Duration**: `X` locks are held until the enclosing transaction commits or rolls back; they cannot be released early.""",
        "sql": """START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101 FOR UPDATE;
-- Exclusive lock held on employee 101
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    28: {
        "direct": "A shared lock allows concurrent reads and permits other transactions to acquire shared locks, whereas an exclusive lock grants single-transaction write access and blocks all other transactions from acquiring either shared or exclusive locks.",
        "detailed": """Comparison matrix:
| Dimension | Shared Lock (`S`) | Exclusive Lock (`X`) |
| :--- | :--- | :--- |
| **Purpose** | Read data without concurrent modification | Modify or delete data exclusively |
| **SQL Syntax** | `SELECT ... FOR SHARE` | `SELECT ... FOR UPDATE`, `UPDATE`, `DELETE` |
| **Compatibility with `S`**| Compatible (Multiple readers allowed) | Conflict (Blocked) |
| **Compatibility with `X`**| Conflict (Blocked) | Conflict (Blocked) |
| **MVCC Interaction** | Plain `SELECT` can still read via snapshot | Plain `SELECT` can still read via snapshot |""",
        "sql": """-- Testing S vs X compatibility conceptually
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101 FOR SHARE; -- Acquires S
COMMIT;

START TRANSACTION;
UPDATE employees SET salary = salary + 10 WHERE employee_id = 101; -- Acquires X
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)

Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    29: {
        "direct": "A shared lock is acquired by appending `FOR SHARE` (or the legacy syntax `LOCK IN SHARE MODE`) to a `SELECT` statement inside an active transaction.",
        "detailed": """Syntax:
```sql
SELECT columns FROM table WHERE condition FOR SHARE;
```
When this executes:
- InnoDB verifies that no transaction holds an `X` lock on the matching index records.
- It attaches an `S` record lock to each scanned index record.
- Other transactions can simultaneously read or issue `FOR SHARE` on those records, but any transaction attempting an `UPDATE` on those records will be forced to wait.""",
        "sql": """START TRANSACTION;
SELECT department_id, department_name 
FROM departments 
WHERE department_id = 1 
FOR SHARE;
COMMIT;""",
        "output": """+---------------+-----------------+
| department_id | department_name |
+---------------+-----------------+
|             1 | Engineering     |
+---------------+-----------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    30: {
        "direct": "An exclusive lock is acquired by appending `FOR UPDATE` to a `SELECT` query inside an active transaction, reading the latest physical row version and locking matching index records against concurrent modification or locking reads.",
        "detailed": """Syntax:
```sql
SELECT columns FROM table WHERE condition FOR UPDATE;
```
Optional modifiers in MySQL 8.0+:
- `NOWAIT`: Fails immediately with error 3572 if a requested lock cannot be acquired, rather than waiting.
- `SKIP LOCKED`: Silently skips already-locked rows and returns only unlocked rows matching the predicate (ideal for high-throughput message/job queues).""",
        "sql": """START TRANSACTION;
-- Acquire exclusive lock with NOWAIT modifier
SELECT employee_id, salary 
FROM employees 
WHERE employee_id = 101 
FOR UPDATE NOWAIT;
COMMIT;""",
        "output": """+-------------+----------+
| employee_id | salary   |
+-------------+----------+
|         101 | 65000.00 |
+-------------+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    31: {
        "direct": "Yes, multiple transactions can acquire shared (`S`) locks on the exact same record simultaneously because shared locks are mutually compatible in InnoDB's lock manager.",
        "detailed": """This design supports scenarios where multiple reader processes want to guarantee that a parent reference row (e.g., an exchange rate or tax bracket) is not modified or deleted while they calculate dependent values, without blocking each other's calculations.""",
        "sql": """-- Session 1:
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101 FOR SHARE;

-- Session 2 can run this concurrently without blocking:
-- START TRANSACTION;
-- SELECT salary FROM employees WHERE employee_id = 101 FOR SHARE;
-- COMMIT;

COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    32: {
        "direct": "No, a transaction cannot acquire an exclusive lock when another transaction already holds a shared lock; the exclusive lock request conflicts and must wait until all shared locks on that record are released.",
        "detailed": """If Transaction 1 holds an `S` lock on row 101, and Transaction 2 requests an `X` lock (via `UPDATE` or `SELECT ... FOR UPDATE`), Transaction 2 is placed in `LOCK WAIT`. 
If Transaction 1 also attempts to upgrade its `S` lock to an `X` lock while Transaction 2 is waiting, a deadlock occurs and InnoDB aborts one of them.""",
        "sql": """-- Inspecting lock conflicts in performance_schema
SELECT LOCK_TYPE, LOCK_MODE, LOCK_STATUS 
FROM performance_schema.data_locks;""",
        "output": """Empty set (0.00 sec)"""
    },
    33: {
        "direct": "When two transactions attempt to acquire exclusive locks on the same row, the first transaction is granted the `X` lock immediately, while the second transaction blocks in a lock wait state until the first commits, rolls back, or exceeds `innodb_lock_wait_timeout`.",
        "detailed": """The sequence:
1. Transaction 1 executes `UPDATE employees SET salary = salary + 100 WHERE employee_id = 101;` -> `X` lock granted.
2. Transaction 2 executes `SELECT salary FROM employees WHERE employee_id = 101 FOR UPDATE;` -> Conflicting `X` lock requested -> placed in wait queue.
3. If Transaction 1 commits, Transaction 2 acquires the `X` lock and receives the updated salary value.
4. If Transaction 1 does not commit within 50s, Transaction 2 receives `ERROR 1205 (HY000)`.""",
        "sql": """-- Lock wait simulation check
SELECT @@innodb_lock_wait_timeout;""",
        "output": """+----------------------------+
| @@innodb_lock_wait_timeout |
+----------------------------+
|                         50 |
+----------------------------+
1 row in set (0.00 sec)"""
    },
    34: {
        "direct": "A normal `SELECT` performs a non-locking consistent read from an MVCC snapshot without acquiring locks or blocking writers, whereas `SELECT ... FOR UPDATE` performs a current read, acquires exclusive (`X`) locks on matching records and scanned gaps, and blocks concurrent writers.",
        "detailed": """Comparison matrix:
| Dimension | Normal `SELECT` | `SELECT ... FOR UPDATE` |
| :--- | :--- | :--- |
| **Lock Acquired** | None (Zero locks) | Exclusive (`X`) Record/Gap/Next-Key |
| **Data Version Read** | Historical snapshot (via Undo Log) | Latest committed physical version ("Current Read") |
| **Blocking Effect** | Never blocks; never blocked by writers | Blocks concurrent writers and locking readers |
| **Use Case** | Read-only dashboards, reporting, display | Pessimistic locking before update, inventory checks |""",
        "sql": """START TRANSACTION;
-- Consistent non-locking read:
SELECT salary FROM employees WHERE employee_id = 101;

-- Locking current read:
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
    35: {
        "direct": "`SELECT ... FOR SHARE` acquires a shared (`S`) lock allowing other sessions to read but not write, whereas `SELECT ... FOR UPDATE` acquires an exclusive (`X`) lock preventing other sessions from both reading with locks and writing.",
        "detailed": """Key behavioral differences:
- `FOR SHARE` is intended when you want to read a row and guarantee that no other transaction can alter or delete it until your transaction finishes, but you are happy for other transactions to read or hold shared locks on it concurrently.
- `FOR UPDATE` is intended when your transaction intends to mutate the row, reserving sole modification rights and preventing any other transaction from locking or altering it.""",
        "sql": """START TRANSACTION;
-- Shared lock:
SELECT total_amount FROM orders WHERE order_id = 1 FOR SHARE;
COMMIT;

START TRANSACTION;
-- Exclusive lock:
SELECT total_amount FROM orders WHERE order_id = 1 FOR UPDATE;
COMMIT;""",
        "output": """+--------------+
| total_amount |
+--------------+
|       150.00 |
+--------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)

+--------------+
| total_amount |
+--------------+
|       150.00 |
+--------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    }
}
