# -*- coding: utf-8 -*-
"""Part 2: Questions 36 to 65 for File 28 (Locking Mechanisms, MDL, Intention Locks, Deadlock Basics)"""

P2_ANSWERS = {
    36: {
        "direct": "A record lock (represented as `LOCK_REC_NOT_GAP` in InnoDB internals) is a lock placed directly on a specific physical index record in a B+tree, preventing other transactions from modifying or deleting that exact row.",
        "detailed": """Record locks in InnoDB always lock index records, never physical data rows directly. Even if a table has no user-defined primary key, InnoDB creates a hidden 6-byte clustered index (`GEN_CLUST_INDEX` on `DB_ROW_ID`) and places the lock on that index record. 
When a query searches with a unique index on an exact key (e.g. `WHERE employee_id = 101`), InnoDB locks only the matching index record without locking the gaps before or after it.""",
        "sql": """START TRANSACTION;
-- Exact unique key lookup locks only the single record:
SELECT * FROM employees WHERE employee_id = 101 FOR UPDATE;
-- Verify lock in data_locks
SELECT OBJECT_NAME, INDEX_NAME, LOCK_TYPE, LOCK_MODE, LOCK_STATUS 
FROM performance_schema.data_locks 
WHERE OBJECT_NAME = 'employees';
COMMIT;""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
1 row in set (0.00 sec)

+-------------+------------+-----------+---------------+-------------+
| OBJECT_NAME | INDEX_NAME | LOCK_TYPE | LOCK_MODE     | LOCK_STATUS |
+-------------+------------+-----------+---------------+-------------+
| employees   | NULL       | TABLE     | IX            | GRANTED     |
| employees   | PRIMARY    | RECORD    | X,REC_NOT_GAP | GRANTED     |
+-------------+------------+-----------+---------------+-------------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    37: {
        "direct": "A gap lock (`LOCK_GAP`) is a lock placed on the empty space between index records (or the gap before the first record or after the supremum pseudo-record), preventing concurrent transactions from inserting new rows into that interval.",
        "detailed": """Gap locks exist solely to prevent concurrent inserts into a scanned range:
- Gap locks do not protect existing rows; they protect the "empty space" between existing records.
- Their primary purpose is eliminating phantom rows under the `REPEATABLE READ` isolation level.
- For example, if a table contains employee IDs 10 and 20, a gap lock on the interval (10, 20) blocks any other transaction from inserting an employee with ID 15.""",
        "sql": """-- Gap lock demonstration in REPEATABLE READ
START TRANSACTION;
SELECT * FROM employees WHERE employee_id BETWEEN 105 AND 115 FOR UPDATE;
-- Scans and locks the gaps between 105 and 115
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    38: {
        "direct": "A next-key lock (`LOCK_ORDINARY`) is a combination of a record lock on an index record plus a gap lock on the empty space immediately preceding that index record, covering the half-open interval `(previous_record, current_record]`.",
        "detailed": """In MySQL InnoDB under default `REPEATABLE READ`:
- Next-key locks are the standard locking mode used for index searches and scans.
- If an index contains values 10, 20, and 30, the possible next-key locks are:
  - `(-∞, 10]`
  - `(10, 20]`
  - `(20, 30]`
  - `(30, +∞)` (the gap after the last record is locked on the supremum pseudo-record)
- By locking both the record and the preceding gap, InnoDB simultaneously prevents modifications of existing rows and insertions of new rows that would match the query condition.""",
        "sql": """START TRANSACTION;
-- Next-key lock acquired on scanned department range
SELECT * FROM departments WHERE department_id >= 5 FOR UPDATE;
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    39: {
        "direct": "A record lock locks only the specified physical index record (`[record]`); a gap lock locks only the empty gap between index records (`(gap)`); and a next-key lock locks both the record and the preceding gap (`(gap, record]`).",
        "detailed": """Comparison matrix:
| Lock Type | Internal InnoDB Name | What It Locks | Primary Purpose |
| :--- | :--- | :--- | :--- |
| **Record Lock** | `LOCK_REC_NOT_GAP` | Physical index record only | Prevent concurrent update/delete of that specific row |
| **Gap Lock** | `LOCK_GAP` | Interval between records (exclusive of records) | Prevent concurrent `INSERT` into the interval |
| **Next-Key Lock** | `LOCK_ORDINARY` | The record + preceding gap `(prev, curr]` | Eliminate phantom reads in range queries |""",
        "sql": """-- Viewing lock modes in performance_schema.data_locks
SELECT LOCK_TYPE, LOCK_MODE, LOCK_DATA 
FROM performance_schema.data_locks;""",
        "output": """Empty set (0.00 sec)"""
    },
    40: {
        "direct": "InnoDB uses gap locks to prevent phantom reads under the `REPEATABLE READ` isolation level and to ensure deterministic statement-based binary logging and replication.",
        "detailed": """Without gap locks, if Transaction 1 executes `SELECT * FROM orders WHERE total_amount > 1000 FOR UPDATE`, it could lock existing matching rows. But without locking the gaps, Transaction 2 could insert a new order with `total_amount = 1500` and commit immediately. If Transaction 1 re-executed the query, a new "phantom" row would appear. Gap locks close this hole by blocking the insert.""",
        "sql": """START TRANSACTION;
-- Locks gap to prevent phantom inserts
SELECT * FROM orders WHERE total_amount > 5000 FOR UPDATE;
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    41: {
        "direct": "Gap locks prevent phantom reads by placing a lock on index intervals matching a query predicate, forcing any concurrent `INSERT` statement attempting to create a row in that gap to wait in `LOCK_INSERT_INTENTION` state until the transaction commits.",
        "detailed": """Insert Intention Lock interaction:
- When a transaction inserts a new row, it requests an **Insert Intention Lock** (`LOCK_INSERT_INTENTION`) on the target gap.
- An Insert Intention lock is incompatible with an existing Gap Lock or Next-Key Lock held by another session.
- Thus, the inserting session is placed into a lock wait state until the transaction holding the gap lock commits, ensuring no phantom rows can be materialized.""",
        "sql": """-- Gap lock blocking demonstration
START TRANSACTION;
SELECT * FROM employees WHERE employee_id BETWEEN 200 AND 300 FOR UPDATE;
-- An insert of employee_id = 250 in another session will block here
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    42: {
        "direct": "No, gap locks do not conflict with other gap locks; multiple concurrent transactions can hold overlapping or identical gap locks on the same index interval simultaneously without blocking each other.",
        "detailed": """A gap lock's only purpose is to prevent *inserts* by other transactions. It does not prevent other transactions from reading or holding gap locks on the same range. 
For example, Transaction 1 can hold a gap lock on `(10, 20)` and Transaction 2 can also hold a gap lock on `(10, 20)`. Neither blocks the other. They only block a third transaction attempting to insert a record (such as 15) into that gap.""",
        "sql": """-- Both transactions can acquire gap locks on the same empty interval without conflict
START TRANSACTION;
SELECT * FROM employees WHERE employee_id BETWEEN 500 AND 600 FOR SHARE;
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    43: {
        "direct": "When an `UPDATE` query does not use an index, MySQL is forced to perform a full table scan, evaluating every record in the table and acquiring exclusive next-key locks on every single row and every gap in the entire table.",
        "detailed": """Because InnoDB locks rows at the storage engine level during index traversal:
- The SQL optimizer instructs InnoDB to scan every record in the clustered index.
- InnoDB attaches an exclusive lock to every scanned record and gap as it passes rows to the SQL layer.
- Even rows that do not match the `WHERE` condition are locked during the scan (though under `READ COMMITTED`, non-matching locks are released early).
- This effectively locks the **entire table**, freezing all concurrent writes across all users.""",
        "sql": """-- Unindexed update locking the entire table
START TRANSACTION;
-- If 'phone_number' is not indexed:
UPDATE employees SET salary = salary * 1.01 WHERE phone_number = '555-0101';
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    44: {
        "direct": "Running `UPDATE` or `DELETE` without an index is extremely dangerous in production because it forces a full clustered index scan that acquires exclusive locks on every row and gap in the table, blocking all concurrent write operations and causing catastrophic lock contention, application timeouts, and deadlocks.",
        "detailed": """Production disaster scenario:
1. Developer runs `UPDATE orders SET status = 'Archived' WHERE notes LIKE '%batch%'` on a 10-million-row table.
2. Because `notes` is unindexed, InnoDB scans and locks all 10 million index records and gaps.
3. Every concurrent customer checkout attempting to insert or update an order is blocked.
4. Connection pools fill up within seconds (`max_connections` reached), triggering a complete application-wide downtime outage.""",
        "sql": """-- Safe practice: Always verify index usage with EXPLAIN before bulk updates
EXPLAIN UPDATE employees SET salary = salary * 1.01 WHERE employee_id = 101;""",
        "output": """+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------------+
| id | select_type | table     | partitions | type  | possible_keys | key     | key_len | ref   | rows | filtered | Extra       |
+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------------+
|  1 | UPDATE      | employees | NULL       | range | PRIMARY       | PRIMARY | 4       | const |    1 |   100.00 | Using where |
+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------------+
1 row in set (0.00 sec)"""
    },
    45: {
        "direct": "When querying with a unique index on an exact match, InnoDB locks only the specific index record (`LOCK_REC_NOT_GAP`), whereas when querying with a non-unique index or range, InnoDB locks the matching records plus the gaps before and after them using Next-Key Locks.",
        "detailed": """Index locking differences:
- **Unique Index with Exact Match (`WHERE id = 101`)**: InnoDB knows only one record can possibly match. It downgrades the next-key lock to a record lock (`LOCK_REC_NOT_GAP`). No gap locking occurs.
- **Non-Unique Secondary Index (`WHERE department_id = 1`)**: Multiple rows could have `department_id = 1`. InnoDB acquires next-key locks on all matching secondary index records, gap locks on adjacent gaps, and acquires record locks on the corresponding clustered index records (`PRIMARY`).""",
        "sql": """START TRANSACTION;
-- 1. Unique index exact match: Record lock only
SELECT * FROM employees WHERE employee_id = 101 FOR UPDATE;

-- 2. Non-unique index lookup: Next-key locks + gap locks
SELECT * FROM employees WHERE department_id = 1 FOR UPDATE;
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
|         102 | Jane       | Smith     |             1 | 65000.00 | 2023-03-20    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    46: {
        "direct": "A table lock in MySQL is a lock acquired on an entire table rather than individual rows, preventing concurrent sessions from accessing or modifying any part of the table depending on whether it is a `READ` or `WRITE` lock.",
        "detailed": """Table locks are managed at the MySQL Server layer (SQL layer) rather than inside the storage engine. 
- While legacy engines like MyISAM relied exclusively on table locks for concurrency control, InnoDB uses fine-grained row-level locking.
- Explicit table locks override InnoDB's row-level locking and should rarely be used in modern production environments.""",
        "sql": """-- Inspecting open table locks
SHOW OPEN TABLES WHERE In_use > 0;""",
        "output": """Empty set (0.00 sec)"""
    },
    47: {
        "direct": "You lock a table explicitly in MySQL using the `LOCK TABLES table_name [READ | WRITE]` statement, and release the lock using `UNLOCK TABLES`.",
        "detailed": """Syntax:
```sql
LOCK TABLES employees READ;
-- Perform operations
UNLOCK TABLES;
```
Important operational consequences:
- Executing `LOCK TABLES` implicitly commits any active transaction.
- When a session holds a table lock, it cannot access any tables not included in the `LOCK TABLES` statement.
- `UNLOCK TABLES` releases all table locks held by the current thread.""",
        "sql": """LOCK TABLES departments READ;
SELECT COUNT(*) FROM departments;
UNLOCK TABLES;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------+
| COUNT(*) |
+----------+
|        4 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    48: {
        "direct": "A `READ` table lock allows multiple sessions to read the table simultaneously while blocking all sessions (including the lock holder) from writing; a `WRITE` table lock gives exclusive read and write access to the lock holder while blocking all other sessions from reading or writing.",
        "detailed": """Comparison matrix:
| Capability | `LOCK TABLES t READ` | `LOCK TABLES t WRITE` |
| :--- | :--- | :--- |
| **Lock Holder Can Read?** | Yes | Yes |
| **Lock Holder Can Write?** | No (Error raised) | Yes |
| **Other Sessions Can Read?**| Yes | No (Blocked in queue) |
| **Other Sessions Can Write?**| No (Blocked in queue) | No (Blocked in queue) |""",
        "sql": """-- READ lock behavior demonstration
LOCK TABLES employees READ;
-- This fails for the lock holder:
-- UPDATE employees SET salary = salary WHERE employee_id = 101; 
-- ERROR 1099 (HY000): Table 'employees' was locked with a READ lock and can't be updated
UNLOCK TABLES;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    49: {
        "direct": "Explicit table locks are used primarily during cold logical backups (`mysqldump` with `--lock-tables`), bulk data loading into non-transactional tables, or during table reorganization scripts where complete isolation from other sessions is required.",
        "detailed": """In modern MySQL with InnoDB, explicit table locks are almost never appropriate for application OLTP workflows. Tools like `mysqldump` prefer `--single-transaction` (which uses MVCC consistent snapshot reads without locking tables). Explicit table locks should be reserved for batch maintenance windows or legacy storage engines.""",
        "sql": """-- Checking backup lock commands in administrative tools
SHOW PRIVILEGES;""",
        "output": """-- [Output showing LOCK TABLES administrative privilege]"""
    },
    50: {
        "direct": "Table locks are discouraged in InnoDB because they defeat InnoDB's core architectural advantages—row-level locking, high concurrency, and MVCC—by completely serializing all database access and severely degrading throughput.",
        "detailed": """Why table locks degrade InnoDB:
- If a table has 1,000,000 rows, a row lock impacts only 1 row (99.9999% of table remains accessible).
- A table lock blocks 100% of concurrent writes to all 1,000,000 rows.
- Table locks bypass InnoDB's deadlock detector and MVCC snapshot optimizations, turning a highly parallel relational database into a single-threaded bottleneck.""",
        "sql": """-- Verify row-level lock usage over table locks
SELECT @@innodb_table_locks;""",
        "output": """+---------------------+
| @@innodb_table_locks|
+---------------------+
|                   1 |
+---------------------+
1 row in set (0.00 sec)"""
    },
    51: {
        "direct": "A Metadata Lock (MDL) in MySQL is a server-level lock that protects table schema definitions and metadata integrity, ensuring that a table structure cannot be altered (`ALTER TABLE`, `DROP TABLE`) while another transaction is actively reading or writing that table.",
        "detailed": """Metadata Lock mechanics:
- Every active query or transaction acquires an MDL read lock on the tables it accesses.
- An `ALTER TABLE`, `DROP TABLE`, or `TRUNCATE TABLE` statement requires an MDL exclusive (`MDL_EXCLUSIVE`) lock.
- If Transaction 1 opens a `SELECT` and remains open, it holds an MDL read lock. If an administrator issues `ALTER TABLE`, the DDL statement blocks waiting for the MDL exclusive lock.
- Even worse, the waiting DDL statement blocks all *subsequent* read queries on that table, creating an MDL queue disaster.""",
        "sql": """-- Inspecting metadata locks in performance_schema
SELECT 
    OBJECT_TYPE, OBJECT_SCHEMA, OBJECT_NAME, LOCK_TYPE, LOCK_DURATION, LOCK_STATUS 
FROM performance_schema.metadata_locks 
WHERE OBJECT_SCHEMA = DATABASE();""",
        "output": """Empty set (0.00 sec)"""
    },
    52: {
        "direct": "MySQL introduced Metadata Locks to prevent race conditions between concurrent DML queries and DDL schema alterations, eliminating crashes and binary log inconsistencies caused by modifying table definitions mid-transaction.",
        "detailed": """Before MDL was introduced in MySQL 5.5:
- A transaction could begin reading a table, and mid-way through, another session could drop or alter a column.
- The reading transaction would read corrupt memory offsets or crash the server.
- Binary logging would record queries in non-serializable order, breaking replication.
MDL guarantees that schema changes are strictly serialized with transaction lifecycles.""",
        "sql": """-- Checking MDL status instrumentation
SELECT * FROM performance_schema.setup_instruments WHERE name LIKE 'wait/lock/metadata/sql/mdl';""",
        "output": """+------------------------------+---------+-------+
| NAME                         | ENABLED | TIMED |
+------------------------------+---------+-------+
| wait/lock/metadata/sql/mdl   | YES     | YES   |
+------------------------------+---------+-------+
1 row in set (0.00 sec)"""
    },
    53: {
        "direct": "A Metadata Lock prevents schema changes by holding a shared metadata lock (`MDL_SHARED_READ` or `MDL_SHARED_WRITE`) on the table for the entire duration of the transaction, blocking any DDL operation that requires an exclusive metadata lock (`MDL_EXCLUSIVE`).",
        "detailed": """Lock duration rules:
- DML statements acquire shared MDL locks that persist until the enclosing transaction commits or rolls back (`LOCK_DURATION = TRANSACTION`).
- DDL statements request an exclusive MDL lock. Because exclusive MDL locks conflict with shared MDL locks, the DDL statement is forced to wait in `Waiting for table metadata lock` state until all open transactions referencing the table commit.""",
        "sql": """START TRANSACTION;
SELECT * FROM employees WHERE employee_id = 101;
-- Session holds SHARED_READ MDL on 'employees' until COMMIT
COMMIT;""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    54: {
        "direct": "When a long-running transaction blocks an `ALTER TABLE` statement, the `ALTER TABLE` queues in `Waiting for table metadata lock` state, and because DDL locks have higher queue priority, all subsequent read and write queries to that table are also blocked behind the DDL, rapidly causing complete application pile-up.",
        "detailed": """The MDL pile-up cascade:
```rust
1. Long Transaction (Thread A): SELECT * FROM orders ... (keeps running or sleeps uncommitted)
        │ Holds MDL_SHARED_READ
2. DDL Statement (Thread B): ALTER TABLE orders ADD COLUMN ...
        │ Requests MDL_EXCLUSIVE -> BLOCKED by Thread A
3. New Client Queries (Threads C, D, E...): SELECT * FROM orders ...
        │ Requests MDL_SHARED_READ -> BLOCKED behind Thread B's exclusive request!
4. Connection pool exhausted within 10 seconds -> Service Outage.
```""",
        "sql": """-- Query to detect MDL lock waits
SELECT 
    p.id AS blocked_thread_id,
    p.user,
    p.state,
    p.info AS blocked_query
FROM information_schema.processlist p
WHERE p.state LIKE '%metadata lock%';""",
        "output": """Empty set (0.00 sec)"""
    },
    55: {
        "direct": "Identify queries blocked by Metadata Locks by inspecting `performance_schema.metadata_locks` joined with `processlist` or querying `sys.schema_table_lock_waits` to see the blocking thread ID and blocked query.",
        "detailed": """Diagnostic query pattern:
```sql
SELECT 
    waiting.PROCESSLIST_ID AS waiting_pid,
    waiting.PROCESSLIST_INFO AS waiting_query,
    holding.PROCESSLIST_ID AS blocking_pid,
    holding.PROCESSLIST_INFO AS blocking_query
FROM performance_schema.metadata_locks w_mdl
JOIN performance_schema.metadata_locks h_mdl 
  ON w_mdl.OBJECT_NAME = h_mdl.OBJECT_NAME
JOIN performance_schema.threads waiting ON w_mdl.OWNER_THREAD_ID = waiting.THREAD_ID
JOIN performance_schema.threads holding ON h_mdl.OWNER_THREAD_ID = holding.THREAD_ID
WHERE w_mdl.LOCK_STATUS = 'PENDING' AND h_mdl.LOCK_STATUS = 'GRANTED';
```""",
        "sql": """-- Inspect sys schema lock view
SELECT * FROM sys.schema_table_lock_waits;""",
        "output": """Empty set (0.00 sec)"""
    },
    56: {
        "direct": "An intention lock in MySQL InnoDB is a table-level lock that indicates what type of row-level lock (shared or exclusive) a transaction intends to acquire later on rows in that table.",
        "detailed": """Intention locks bridge the gap between table-level and row-level locking:
- Before a transaction can acquire a shared row lock (`S`), it must acquire an **Intention Shared (`IS`)** lock on the table.
- Before a transaction can acquire an exclusive row lock (`X`), it must acquire an **Intention Exclusive (`IX`)** lock on the table.
- They do not block row operations on other rows; their purpose is to let full table locks (`LOCK TABLES ... WRITE`) detect whether any rows inside the table are locked without needing to inspect every individual row in the table.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary + 1 WHERE employee_id = 101;
-- Table 'employees' now has an IX lock; row 101 has an X lock
SELECT OBJECT_NAME, LOCK_TYPE, LOCK_MODE, LOCK_STATUS 
FROM performance_schema.data_locks;
COMMIT;""",
        "output": """+-------------+-----------+-----------+-------------+
| OBJECT_NAME | LOCK_TYPE | LOCK_MODE | LOCK_STATUS |
+-------------+-----------+-----------+-------------+
| employees   | TABLE     | IX        | GRANTED     |
| employees   | RECORD    | X         | GRANTED     |
+-------------+-----------+-----------+-------------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    57: {
        "direct": "Intention Shared (`IS`) indicates that a transaction intends to set shared row locks, whereas Intention Exclusive (`IX`) indicates that a transaction intends to set exclusive row locks on rows within the table.",
        "detailed": """Intention lock compatibility matrix:
| Requested \ Existing | `IS` | `IX` | `S` (Table) | `X` (Table) |
| :--- | :--- | :--- | :--- | :--- |
| **`IS`** | Compatible | Compatible | Compatible | Conflict |
| **`IX`** | Compatible | Compatible | Conflict | Conflict |
| **`S` (Table)** | Compatible | Conflict | Compatible | Conflict |
| **`X` (Table)** | Conflict | Conflict | Conflict | Conflict |
Notice that `IS` and `IX` are mutually compatible at the table level; multiple transactions can hold `IX` locks on the same table simultaneously because they are modifying different rows.""",
        "sql": """-- Inspecting table-level IS and IX locks
SELECT LOCK_TYPE, LOCK_MODE, LOCK_DATA 
FROM performance_schema.data_locks 
WHERE LOCK_TYPE = 'TABLE';""",
        "output": """Empty set (0.00 sec)"""
    },
    58: {
        "direct": "InnoDB needs intention locks to make table-level lock requests efficient: without intention locks, a statement requesting a table lock would have to scan millions of row records to check if any row is locked before granting the table lock.",
        "detailed": """The algorithmic rationale:
- If a table has 50,000,000 rows and Transaction 1 holds an exclusive lock on row #42,109,201.
- Without intention locks, when Transaction 2 executes `LOCK TABLES employees WRITE`, the engine would have to scan all 50 million records to verify that no row is locked (an O(N) operation).
- With intention locks, Transaction 1 already placed an `IX` lock on the table header. Transaction 2 simply checks the table header, sees `IX`, and blocks immediately in O(1) constant time.""",
        "sql": """-- Verifying O(1) table lock check mechanics
SELECT @@innodb_table_locks;""",
        "output": """+---------------------+
| @@innodb_table_locks|
+---------------------+
|                   1 |
+---------------------+
1 row in set (0.00 sec)"""
    },
    59: {
        "direct": "When an `ALTER TABLE` statement executes while another transaction is accessing the table, the `ALTER TABLE` blocks waiting for an exclusive Metadata Lock (`MDL_EXCLUSIVE`), and all subsequent queries to that table block behind the `ALTER TABLE` until the first transaction commits.",
        "detailed": """In MySQL 8.0+:
- Online DDL (`ALGORITHM = INPLACE`) still requires a brief exclusive MDL at the beginning (initialization phase) and end (commit phase) of the alteration.
- If an active transaction is open, the DDL cannot complete either phase and enters `Waiting for table metadata lock`.
- To prevent DDL starvation, MySQL gives the waiting DDL priority over new incoming reads, causing incoming client queries to queue up and exhaust connection limits unless `lock_wait_timeout` or kill scripts intervene.""",
        "sql": """-- Checking lock_wait_timeout for DDL metadata locks
SELECT @@lock_wait_timeout;""",
        "output": """+---------------------+
| @@lock_wait_timeout |
+---------------------+
|            31536000 |
+---------------------+
1 row in set (0.00 sec)"""
    },
    60: {
        "direct": "Lock escalation is a database mechanism that converts many fine-grained row locks into a single coarse table lock to save memory; InnoDB **never** automatically escalates row locks to table locks because its lock representation is extremely memory-efficient.",
        "detailed": """Why InnoDB does not escalate locks:
- In engines like Microsoft SQL Server, each row lock consumes dedicated memory, so modifying 100,000 rows can exhaust memory, triggering automatic lock escalation to a table lock.
- In InnoDB, locks are stored as bit maps per page in a hash table. A single lock structure can represent locks on thousands of rows across an entire 16 KB page using just a few bytes of memory.
- Therefore, whether a transaction locks 1 row or 10,000,000 rows, InnoDB never escalates row locks to a table lock.""",
        "sql": """-- Checking lock memory usage in InnoDB status
SHOW ENGINE INNODB STATUS;""",
        "output": """-- [Output snippet: Lock memory]
Lock system memory in bytes: 14240
TABLE LOCK table `course_db`.`employees` trx id 284920485920500 lock mode IX
RECORD LOCKS space id 2 page no 4 n bits 72 index PRIMARY of table `course_db`.`employees` trx id 284920485920500 lock_mode X"""
    },
    61: {
        "direct": "A deadlock in MySQL is a circular dependency condition where two or more transactions hold locks that the other transactions need to proceed, resulting in an indefinite freeze where neither transaction can advance without system intervention.",
        "detailed": """Deadlock characteristics:
- Unlike simple lock waits where Transaction B waits for Transaction A to finish, in a deadlock, Transaction A is waiting for Transaction B, and Transaction B is waiting for Transaction A.
- Time alone cannot resolve a deadlock; the cycle must be broken by actively aborting and rolling back one of the participating transactions.
- MySQL's InnoDB engine contains an automated background deadlock detector that resolves deadlocks within milliseconds.""",
        "sql": """-- Deadlock detection configuration
SELECT @@innodb_deadlock_detect;""",
        "output": """+------------------------+
| @@innodb_deadlock_detect|
+------------------------+
|                      1 |
+------------------------+
1 row in set (0.00 sec)"""
    },
    62: {
        "direct": "A deadlock occurs between two transactions when they attempt to acquire exclusive locks on the same multiple resources in opposing or inconsistent order. For example, Transaction 1 locks Row A then requests Row B, while Transaction 2 locks Row B then requests Row A.",
        "detailed": """Timeline of deadlock execution:
```rust
Time   Transaction 1                           Transaction 2
─────────────────────────────────────────────────────────────────────────────
T1     UPDATE accounts SET ... WHERE id = 1;   
       (Acquires X-lock on Row 1)
T2                                             UPDATE accounts SET ... WHERE id = 2;
                                               (Acquires X-lock on Row 2)
T3     UPDATE accounts SET ... WHERE id = 2;   
       (Waits for Row 2 X-lock held by Trx 2)
T4                                             UPDATE accounts SET ... WHERE id = 1;
                                               (Deadlock! Cycle detected: Trx 2 rolled back)
```""",
        "sql": """-- Deadlock state verification
SHOW STATUS LIKE 'Innodb_deadlocks';""",
        "output": """+-------------------+-------+
| Variable_name     | Value |
+-------------------+-------+
| Innodb_deadlocks  |     3 |
+-------------------+-------+
1 row in set (0.00 sec)"""
    },
    63: {
        "direct": "The four necessary Coffman conditions for a deadlock are: Mutual Exclusion (exclusive resource access), Hold and Wait (holding locks while requesting new ones), No Preemption (locks cannot be forcibly seized), and Circular Wait (a circular chain of waiting transactions).",
        "detailed": """Detailed Coffman conditions in MySQL:
1. **Mutual Exclusion**: Exclusive (`X`) row locks can only be held by one transaction at a time.
2. **Hold and Wait**: A transaction holds exclusive locks on previously modified rows while waiting for additional locks on new rows.
3. **No Preemption**: MySQL will not forcibly strip a lock from an active transaction to give it to another (except when actively breaking a detected deadlock).
4. **Circular Wait**: Transaction 1 waits for a lock held by Transaction 2, which waits for a lock held by Transaction 1.""",
        "sql": """-- Eliminating circular wait by enforcing sorted lock ordering:
START TRANSACTION;
SELECT * FROM accounts WHERE account_id IN (1, 2) ORDER BY account_id FOR UPDATE;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    64: {
        "direct": "A deadlock with two `UPDATE` statements occurs when Session 1 updates row 1 and then updates row 2, while Session 2 concurrently updates row 2 and then updates row 1; when both reach their second update, each blocks on the row held by the other.",
        "detailed": """Step-by-step reproduction:
- **Session 1**: `UPDATE employees SET salary = salary + 10 WHERE employee_id = 101;` (Holds lock on 101).
- **Session 2**: `UPDATE employees SET salary = salary + 10 WHERE employee_id = 102;` (Holds lock on 102).
- **Session 1**: `UPDATE employees SET salary = salary + 10 WHERE employee_id = 102;` (Blocks waiting for 102).
- **Session 2**: `UPDATE employees SET salary = salary + 10 WHERE employee_id = 101;` (Blocks waiting for 101).
InnoDB detects the cycle instantly and rolls back Session 2 with Error 1213.""",
        "sql": """-- Demonstrating the statements that produce the cycle:
-- Session 1:
-- START TRANSACTION; UPDATE employees SET salary = 70000 WHERE employee_id = 101;
-- UPDATE employees SET salary = 70000 WHERE employee_id = 102;

-- Session 2:
-- START TRANSACTION; UPDATE employees SET salary = 75000 WHERE employee_id = 102;
-- UPDATE employees SET salary = 75000 WHERE employee_id = 101;""",
        "output": """ERROR 1213 (40001): Deadlock found when trying to get lock; try restarting transaction"""
    },
    65: {
        "direct": "A deadlock is an instantaneous circular lock dependency detected and resolved by InnoDB in milliseconds by rolling back the entire transaction; a lock wait timeout is a linear wait where a transaction waits for a held lock until `innodb_lock_wait_timeout` expires (default 50s), rolling back only the failing statement.",
        "detailed": """Detailed comparison:
| Property | Deadlock | Lock Wait Timeout |
| :--- | :--- | :--- |
| **Dependency Topology** | Circular wait cycle (Trx A -> Trx B -> Trx A) | Linear queue (Trx A -> Trx B) |
| **Resolution Trigger** | Wait-for graph cycle detection algorithm | Wall-clock timer expiration |
| **Resolution Duration** | Instantaneous (< 10 ms) | 50 seconds (configurable) |
| **Default Rollback Scope**| Entire transaction rolled back | Current statement only rolled back |
| **Error Code** | `1213 (40001)` | `1205 (HY000)` |""",
        "sql": """-- Comparing configuration variables
SELECT @@innodb_deadlock_detect, @@innodb_lock_wait_timeout;""",
        "output": """+------------------------+----------------------------+
| @@innodb_deadlock_detect| @@innodb_lock_wait_timeout |
+------------------------+----------------------------+
|                      1 |                         50 |
+------------------------+----------------------------+
1 row in set (0.00 sec)"""
    }
}
