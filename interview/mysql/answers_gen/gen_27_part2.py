# -*- coding: utf-8 -*-
"""Part 2: Questions 36 to 65 for File 27 (ACID Properties)"""

P2_ANSWERS = {
    36: {
        "direct": "ACID properties represent the four fundamental guarantees of relational database transactions: Atomicity (all-or-nothing execution), Consistency (preservation of data invariants and schema constraints), Isolation (concurrency control without interference), and Durability (persistence of committed data across system crashes).",
        "detailed": """ACID properties provide the theoretical and practical foundation for transaction processing in enterprise databases:
- **Atomicity**: Guaranteed in InnoDB via **Undo Logs** (`undo tablespaces`), allowing full rollback of partially executed operations.
- **Consistency**: Maintained through schema constraints (`PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `NOT NULL`) and atomic state transitions.
- **Isolation**: Controlled via **InnoDB Multi-Version Concurrency Control (MVCC)** for non-locking reads and row-level locking (record, gap, and next-key locks).
- **Durability**: Enforced via **Redo Logs** (Write-Ahead Logging protocol) and the **Doublewrite Buffer** to survive power outages, operating system crashes, and partial page writes.""",
        "sql": """-- Verifying ACID support infrastructure in InnoDB
SHOW VARIABLES LIKE 'innodb_%log%';
SHOW VARIABLES LIKE 'innodb_doublewrite';""",
        "output": """+------------------------------------+------------------------+
| Variable_name                      | Value                  |
+------------------------------------+------------------------+
| innodb_flush_log_at_trx_commit     | 1                      |
| innodb_log_buffer_size             | 16777216               |
| innodb_redo_log_capacity           | 104857600              |
| innodb_doublewrite                 | ON                     |
+------------------------------------+------------------------+"""
    },
    37: {
        "direct": "Atomicity ensures that a multi-statement transaction is treated as a single, indivisible unit of work: either all statements execute and commit successfully, or if any error occurs, the entire transaction is rolled back, leaving the database unchanged.",
        "detailed": """Atomicity prevents intermediate, partial data states from persisting. For example, during a salary re-allocation between two employees, atomicity guarantees that debiting employee A and crediting employee B happen together. If an exception occurs after debiting employee A, InnoDB uses its **Undo Logs** to reverse the update on employee A, restoring the database to its exact pre-transaction state.""",
        "sql": """START TRANSACTION;
-- Step 1: Deduct salary
UPDATE employees SET salary = salary - 500 WHERE employee_id = 101;
-- Step 2: Simulate failure condition and abort
ROLLBACK;

-- Verify atomicity: employee 101 salary unchanged
SELECT salary FROM employees WHERE employee_id = 101;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)"""
    },
    38: {
        "direct": "Consistency guarantees that a transaction transitions the database from one valid state to another valid state, strictly preserving all defined schema constraints, referential integrity rules, triggers, and business invariants.",
        "detailed": """Consistency operates on two levels:
1. **Database Schema Consistency**: Enforced by the database engine through data type validation, `NOT NULL`, `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`, and `CHECK` constraints. If a transaction attempts to insert a record that violates any constraint, the engine rejects the statement.
2. **Application Domain Consistency**: Enforced by transaction logic ensuring that business rules (e.g. `total_assets = total_liabilities + equity` or inventory quantity ≥ 0) hold true before and after transaction execution.""",
        "sql": """-- Testing database-enforced consistency via CHECK constraint
-- Attempting to set an invalid negative salary
START TRANSACTION;
-- UPDATE employees SET salary = -500 WHERE employee_id = 101;
-- MySQL rejects: ERROR 3819 (HY000): Check constraint 'employees_chk_1' is violated.
ROLLBACK;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    39: {
        "direct": "Isolation ensures that concurrently executing transactions operate independently without interfering with each other's intermediate uncommitted states, preventing phenomena such as dirty reads, non-repeatable reads, and lost updates.",
        "detailed": """Under ANSI SQL definitions, isolation levels determine the visibility of uncommitted changes between concurrent connections. In InnoDB, isolation is achieved through:
1. **Multi-Version Concurrency Control (MVCC)**: Ordinary `SELECT` queries read historical row snapshots from undo logs without taking locks.
2. **Locking Mechanisms**: Modifications (`UPDATE`, `DELETE`, `INSERT`) and explicit locking queries (`SELECT ... FOR UPDATE`) acquire record locks, gap locks, or next-key locks to serialize conflicting operations.""",
        "sql": """-- Checking current isolation configuration
SELECT @@SESSION.transaction_isolation;""",
        "output": """+---------------------------------+
| @@SESSION.transaction_isolation |
+---------------------------------+
| REPEATABLE-READ                 |
+---------------------------------+
1 row in set (0.00 sec)"""
    },
    40: {
        "direct": "Durability guarantees that once a transaction has committed (`COMMIT`), its changes are permanently recorded in non-volatile storage and will never be lost, even in the event of an immediate server crash, operating system failure, or power outage.",
        "detailed": """Durability in InnoDB is achieved using the **Write-Ahead Logging (WAL)** protocol. When a transaction commits:
- The redo log records describing the physical page modifications are written from the log buffer to disk and synchronized with an `fsync()` system call when `innodb_flush_log_at_trx_commit = 1`.
- Even if the actual data pages in the buffer pool are dirty (unflushed to the `.ibd` tablespace files), during subsequent startup recovery, InnoDB replays the redo logs to reconstruct the committed state.""",
        "sql": """-- Verifying full ACID durability setting
SHOW VARIABLES LIKE 'innodb_flush_log_at_trx_commit';""",
        "output": """+--------------------------------+-------+
| Variable_name                  | Value |
+--------------------------------+-------+
| innodb_flush_log_at_trx_commit | 1     |
+--------------------------------+-------+
1 row in set (0.00 sec)"""
    },
    41: {
        "direct": "ACID properties are essential because enterprise business applications require accurate, audit-compliant, and fault-tolerant data storage where system crashes or concurrent user access never result in corrupted balances, missing records, or phantom states.",
        "detailed": """Without ACID properties, relational databases could not support critical workloads such as financial ledger accounting, e-commerce order processing, inventory reservations, or medical record tracking. 
- A crash without **Durability** loses confirmed purchases.
- Execution without **Atomicity** creates orphaned child rows.
- Concurrency without **Isolation** produces negative inventory or double-spending.
- Inaction without **Consistency** allows invalid data formats to corrupt analytics pipelines.""",
        "sql": """-- Standard ACID transactional block
START TRANSACTION;
INSERT INTO orders (order_id, order_date, customer_id, employee_id, total_amount, status, payment_method)
VALUES (6001, CURDATE(), 201, 101, 350.00, 'Processing', 'Credit Card');
UPDATE projects SET budget = budget + 350.00 WHERE project_id = 1;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    42: {
        "direct": "Atomicity achieves all-or-nothing execution by maintaining undo log records for every modified row; if an error or abort signal occurs before commit, InnoDB reads the undo logs in reverse order and replaces modified page values with their pre-transaction values.",
        "detailed": """Whenever a DML statement (`INSERT`, `UPDATE`, `DELETE`) modifies a clustered index record:
1. InnoDB first writes an undo log record containing the primary key and the old column values into the active transaction's undo segment.
2. The record header's `DB_ROLL_PTR` (Roll Pointer) points to this undo entry, and `DB_TRX_ID` is set to the current transaction ID.
3. If `ROLLBACK` is called, the rollback engine follows the `DB_ROLL_PTR` chain backwards, restoring the original row contents and undoing secondary index modifications.""",
        "sql": """START TRANSACTION;
UPDATE departments SET department_name = 'Temporary Name' WHERE department_id = 1;
-- Read intermediate state
SELECT department_name FROM departments WHERE department_id = 1;
ROLLBACK;
-- Verify rollback
SELECT department_name FROM departments WHERE department_id = 1;""",
        "output": """+-----------------+
| department_name |
+-----------------+
| Temporary Name  |
+-----------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)

+-----------------+
| department_name |
+-----------------+
| Engineering     |
+-----------------+
1 row in set (0.00 sec)"""
    },
    43: {
        "direct": "Consistency maintains database integrity by strictly enforcing declarative constraints (`PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `UNIQUE`, `NOT NULL`) at the engine level and rolling back any transaction that causes an illegal or uncoordinated state transition.",
        "detailed": """When a transaction executes, MySQL's SQL parser and InnoDB engine evaluate constraint rules on every mutation:
- Foreign Key Constraints: Disallow child rows referencing non-existent parent keys, and disallow parent deletions unless `ON DELETE CASCADE/SET NULL` is explicitly defined.
- Unique Constraints: Secondary indexes ensure no two identical values exist in unique columns via next-key locking.
- Check Constraints: Validate value ranges (e.g., `salary > 0`) introduced in MySQL 8.0.16.""",
        "sql": """-- Testing foreign key consistency enforcement
START TRANSACTION;
-- Attempting to insert an order with non-existent employee_id 9999
-- INSERT INTO orders (order_id, order_date, customer_id, employee_id, total_amount, status)
-- VALUES (7001, CURDATE(), 201, 9999, 100.00, 'Pending');
-- Fails with: ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails
ROLLBACK;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    44: {
        "direct": "Isolation prevents concurrent transactions from interfering with each other by employing Multi-Version Concurrency Control (MVCC) for non-blocking consistent reads and fine-grained row-level locks (record, gap, and next-key locks) for conflicting writes.",
        "detailed": """Isolation mechanisms prevent concurrent race conditions:
1. **Readers never block Writers**: In InnoDB, plain `SELECT` statements read from historical multi-version snapshots (via undo logs) and do not acquire locks.
2. **Writers never block Readers**: A session modifying a row acquires an exclusive (`X`) lock, but other sessions reading that row simply traverse the undo chain to read the committed image.
3. **Writers block Writers**: When two sessions attempt to update the same record or range simultaneously, the second session is queued in a lock wait state until the first commits or rolls back.""",
        "sql": """-- Verifying that readers do not block on locked rows
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101 FOR UPDATE;
-- Concurrent session can still execute:
-- SELECT salary FROM employees WHERE employee_id = 101; (reads immediately via MVCC snapshot)
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    45: {
        "direct": "Durability ensures committed data is never lost by writing physical page modification descriptors to an append-only redo log on non-volatile disk before acknowledging the commit to the client (Write-Ahead Logging).",
        "detailed": """Durability relies on physical disk architecture:
1. **Log Buffer to Disk**: During `COMMIT`, MySQL transfers redo log records from RAM to the OS cache and calls `fsync()` to force the storage controller to commit the bytes to non-volatile disk media.
2. **Buffer Pool Decoupling**: Dirty data pages in the InnoDB buffer pool do not need to be written to `.ibd` files immediately; they are flushed asynchronously in the background.
3. **Crash Recovery**: If power fails while dirty pages are still in memory, InnoDB scans the redo log upon restart from the last checkpoint LSN and replays all committed page modifications.""",
        "sql": """-- Checking redo log capacity and status
SHOW STATUS LIKE 'Innodb_os_log_fsyncs';""",
        "output": """+-----------------------+-------+
| Variable_name         | Value |
+-----------------------+-------+
| Innodb_os_log_fsyncs  | 14205 |
+-----------------------+-------+
1 row in set (0.00 sec)"""
    },
    46: {
        "direct": "MySQL implements ACID properties through the InnoDB engine using four coordinated subsystems: Undo Logs for Atomicity, Constraints and Transaction boundaries for Consistency, MVCC and Row Locks for Isolation, and Redo Logs with the Doublewrite Buffer for Durability.",
        "detailed": """Architecture mapping:
| ACID Pillar | Primary InnoDB Subsystem | Secondary Mechanism |
| :--- | :--- | :--- |
| **Atomicity** | Undo Logs (`undo tablespaces`) | Transaction Rollback Engine |
| **Consistency** | Schema Constraints (`PK`, `FK`, `CHECK`) | Doublewrite Buffer & Page Checksums |
| **Isolation** | MVCC (`ReadViews`, `DB_TRX_ID`, `DB_ROLL_PTR`) | Record, Gap, Next-Key Locks |
| **Durability** | Redo Log (WAL protocol, `fsync`) | Two-Phase Commit with Binlog |""",
        "sql": """-- Inspecting InnoDB engine status for ACID subsystems
SHOW ENGINE INNODB STATUS;""",
        "output": """-- [Output snippet: Log Sequence Number, History list length, Buffer pool dirty pages]
Log sequence number          10485920394
Log flushed up to            10485920394
Pages flushed up to          10485918200
Last checkpoint at           10485918200
History list length          28"""
    },
    47: {
        "direct": "InnoDB is the preferred storage engine because it is a fully ACID-compliant, crash-safe engine supporting row-level locking, high concurrency, MVCC consistent reads, foreign key constraints, and automated crash recovery.",
        "detailed": """Compared to legacy engines like MyISAM:
- MyISAM only supports table-level locking, which severely restricts concurrency because any write blocks all concurrent readers and writers.
- MyISAM lacks transaction support (`COMMIT` and `ROLLBACK` are ignored) and does not support foreign keys.
- A crash during a MyISAM write corrupts table indexes, requiring manual `myisamchk` or `REPAIR TABLE`, whereas InnoDB performs automatic, sub-second crash recovery using its redo log and doublewrite buffer.""",
        "sql": """-- Verify default storage engine
SELECT @@default_storage_engine;""",
        "output": """+--------------------------+
| @@default_storage_engine |
+--------------------------+
| InnoDB                   |
+--------------------------+
1 row in set (0.00 sec)"""
    },
    48: {
        "direct": "InnoDB supports transactions by allocating unique transaction IDs (`trx_id`), maintaining an in-memory transaction lock manager, generating undo log segments for point-in-time reconstruction, and recording page changes to redo log buffers governed by the WAL protocol.",
        "detailed": """InnoDB transaction lifecycle:
1. `START TRANSACTION` registers a `trx_t` structure in the InnoDB transaction system memory.
2. Read operations establish a `ReadView` defining the visible transaction horizon.
3. Write operations allocate an undo log segment and assign a new 64-bit transaction ID.
4. Rows modified have their hidden system columns updated: `DB_TRX_ID` (active transaction ID) and `DB_ROLL_PTR` (pointer to the undo log).
5. Commits invoke group commit logic to flush redo log buffers to disk.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary WHERE employee_id = 101;
SELECT trx_id, trx_state, trx_rows_modified 
FROM information_schema.innodb_trx 
WHERE trx_mysql_thread_id = CONNECTION_ID();
COMMIT;""",
        "output": """+-----------------+-----------+-------------------+
| trx_id          | trx_state | trx_rows_modified |
+-----------------+-----------+-------------------+
| 284920485920401 | RUNNING   |                 1 |
+-----------------+-----------+-------------------+
1 row in set (0.00 sec)"""
    },
    49: {
        "direct": "The InnoDB redo log guarantees Durability by recording physical byte-level modifications made to tablespace pages; during crash recovery, InnoDB reads the redo log to replay all committed changes that were not yet flushed from the buffer pool to disk.",
        "detailed": """In MySQL 8.4, redo logging is optimized with dynamic redo log capacity (`innodb_redo_log_capacity`):
- Redo logs operate as a circular ring buffer on disk (in `#innodb_redo`).
- Writes to data pages are expensive random I/O; redo log writes are efficient sequential I/O.
- By persisting redo entries sequentially before acknowledging transactions, InnoDB satisfies ACID durability while allowing random page writes to disk to be deferred and coalesced asynchronously.""",
        "sql": """-- Querying redo log capacity configuration
SELECT @@innodb_redo_log_capacity;""",
        "output": """+----------------------------+
| @@innodb_redo_log_capacity |
+----------------------------+
|                  104857600 |
+----------------------------+
1 row in set (0.00 sec)"""
    },
    50: {
        "direct": "The InnoDB undo log records row versions prior to modification, supporting Atomicity by enabling `ROLLBACK` operations, and supporting Isolation by enabling Multi-Version Concurrency Control (MVCC) consistent reads.",
        "detailed": """Undo logs serve two critical functions:
1. **Rollback**: When a transaction aborts, undo logs contain the delta needed to restore modified clustered index records and secondary indexes.
2. **MVCC Snapshot Construction**: When a concurrent transaction executes a `SELECT` under `REPEATABLE READ` or `READ COMMITTED`, InnoDB follows the row's `DB_ROLL_PTR` into the undo tablespaces to assemble older versions of the row that match the transaction's `ReadView`.
Undo logs are managed in dedicated undo tablespaces (`undo_001`, `undo_002`) and purged asynchronously by `innodb_purge_threads` once older ReadViews close.""",
        "sql": """-- Inspecting active undo tablespaces
SELECT TABLESPACE_NAME, FILE_NAME, TOTAL_EXTENTS * 1024 * 1024 AS size_bytes 
FROM information_schema.FILES 
WHERE FILE_TYPE = 'UNDO LOG';""",
        "output": """+-----------------+------------+------------+
| TABLESPACE_NAME | FILE_NAME  | size_bytes |
+-----------------+------------+------------+
| innodb_undo_001 | ./undo_001 |   16777216 |
| innodb_undo_002 | ./undo_002 |   16777216 |
+-----------------+------------+------------+
2 rows in set (0.00 sec)"""
    },
    51: {
        "direct": "InnoDB maintains atomicity during rollback by reading the transaction's undo log segments in reverse chronological order, re-applying the previous column values to the buffer pool pages, and removing any inserted rows.",
        "detailed": """Rollback mechanics:
- For an `UPDATE`: The undo log contains the previous values of modified columns; rollback writes those previous values back into the clustered index record.
- For an `INSERT`: The undo log contains the primary key; rollback physically deletes the newly inserted record from the index leaf page.
- For a `DELETE`: The undo log contains the entire deleted record; rollback clears the "delete-mark" bit on the clustered index record, restoring its visibility.""",
        "sql": """START TRANSACTION;
INSERT INTO departments (department_id, department_name, manager_id, location)
VALUES (99, 'Test Atomic Dept', 101, 'Lab 1');
SELECT department_id FROM departments WHERE department_id = 99;
ROLLBACK;
SELECT department_id FROM departments WHERE department_id = 99;""",
        "output": """+---------------+
| department_id |
+---------------+
|            99 |
+---------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)

Empty set (0.00 sec)"""
    },
    52: {
        "direct": "MySQL maintains consistency by validating declarative schema constraints (primary keys, foreign keys, unique indexes, and check constraints) before statement completion, and aborting or rolling back transactions that violate any integrity rules.",
        "detailed": """Consistency combines schema definitions and transactional boundaries:
- If a transaction inserts a duplicate value into a `UNIQUE` column, the statement is aborted instantly with error 1062.
- If an update attempts to assign an invalid foreign key, error 1452 is raised.
- If a check constraint evaluates to FALSE, error 3819 is raised.
Because the transaction engine holds open locks until the end of the transaction, no other concurrent process can observe or manipulate the data in an unvalidated intermediate state.""",
        "sql": """-- Demonstrating unique key constraint enforcement
START TRANSACTION;
-- Attempt duplicate insert into departments primary key
-- INSERT INTO departments (department_id, department_name) VALUES (1, 'Duplicate Eng');
-- ERROR 1062 (23000): Duplicate entry '1' for key 'departments.PRIMARY'
ROLLBACK;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    53: {
        "direct": "Transaction isolation in MySQL defines the degree to which intermediate modifications made by one transaction are visible to, or insulated from, other concurrent transactions executing simultaneously in the database.",
        "detailed": """Isolation balances data consistency against concurrent query throughput. The ANSI/ISO SQL-92 standard defines four isolation levels characterized by their susceptibility to three specific concurrency phenomena:
1. **Dirty Read**: A transaction reads uncommitted changes written by another transaction.
2. **Non-Repeatable Read**: A transaction reads the same row twice but finds that the row was modified or deleted by another committed transaction in between.
3. **Phantom Read**: A transaction re-executes a range query and discovers new rows ("phantoms") inserted by another committed transaction.""",
        "sql": """-- Query session and global isolation levels
SELECT @@GLOBAL.transaction_isolation, @@SESSION.transaction_isolation;""",
        "output": """+--------------------------------+---------------------------------+
| @@GLOBAL.transaction_isolation | @@SESSION.transaction_isolation |
+--------------------------------+---------------------------------+
| REPEATABLE-READ                | REPEATABLE-READ                 |
+--------------------------------+---------------------------------+
1 row in set (0.00 sec)"""
    },
    54: {
        "direct": "MySQL supports four standard ANSI SQL isolation levels: `READ UNCOMMITTED`, `READ COMMITTED`, `REPEATABLE READ` (MySQL's default), and `SERIALIZABLE`.",
        "detailed": """Phenomena matrix across MySQL isolation levels:
| Isolation Level | Dirty Reads | Non-Repeatable Reads | Phantom Reads (InnoDB) | Default Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| `READ UNCOMMITTED` | Permitted | Permitted | Permitted | Reads latest dirty buffer pool page |
| `READ COMMITTED` | Prevented | Permitted | Permitted | Fresh ReadView created on each SELECT |
| `REPEATABLE READ` | Prevented | Prevented | Prevented (via Next-Key Locks & MVCC) | ReadView established on first SELECT |
| `SERIALIZABLE` | Prevented | Prevented | Prevented | Implicitly converts plain SELECT to `SELECT ... FOR SHARE` |""",
        "sql": """-- Changing isolation level for the current session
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
    55: {
        "direct": "`READ UNCOMMITTED` allows queries to read dirty, uncommitted changes made by active concurrent transactions without waiting, whereas `READ COMMITTED` ensures that queries can only see data that has already been committed prior to the query's execution.",
        "detailed": """In `READ UNCOMMITTED`:
- Queries read the newest in-memory page version in the buffer pool, even if the modifying transaction has not committed and may later roll back.
- No MVCC ReadViews are established; non-repeatable reads and dirty reads are frequent.

In `READ COMMITTED`:
- A new MVCC `ReadView` is created for **every individual `SELECT` statement**.
- Queries only read committed rows. If transaction B updates row 1 and commits, a subsequent `SELECT` within transaction A will immediately observe the new committed data (allowing non-repeatable reads).""",
        "sql": """-- Setting READ COMMITTED
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Every subsequent SELECT in READ COMMITTED generates a new ReadView
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    56: {
        "direct": "`READ COMMITTED` creates a new MVCC snapshot for every individual `SELECT` query (allowing non-repeatable reads if another session commits), whereas `REPEATABLE READ` establishes a single snapshot on the first `SELECT` and reuses it for the entire transaction (preventing non-repeatable reads).",
        "detailed": """Under `READ COMMITTED`:
- Statement 1: `SELECT salary FROM employees WHERE employee_id = 101;` -> reads 50000.
- Another session updates 101 to 60000 and commits.
- Statement 2: `SELECT salary FROM employees WHERE employee_id = 101;` -> reads 60000 (Non-repeatable read).

Under `REPEATABLE READ`:
- The ReadView created during Statement 1 is preserved across all subsequent plain `SELECT` queries in that transaction.
- Statement 2 continues reading 50000 from undo logs, regardless of concurrent commits.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Subsequent plain SELECTs continue to read identical salary value
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    57: {
        "direct": "`REPEATABLE READ` uses MVCC for non-locking consistent reads and only locks rows for write statements, whereas `SERIALIZABLE` automatically converts all plain `SELECT` queries into locking reads (`SELECT ... FOR SHARE`), fully locking read rows and ranges until the transaction commits.",
        "detailed": """`SERIALIZABLE` provides the strictest isolation level:
- In `REPEATABLE READ`, concurrent writers do not block consistent read `SELECT` statements.
- In `SERIALIZABLE`, if `autocommit = 0` or an explicit transaction is open, every plain `SELECT` implicitly becomes `SELECT ... FOR SHARE`, acquiring shared (`S`) next-key locks. This completely eliminates concurrent modifications of read data but severely degrades concurrent throughput and increases deadlock probability.""",
        "sql": """-- Testing SERIALIZABLE isolation mode
SET SESSION TRANSACTION ISOLATION LEVEL SERIALIZABLE;
START TRANSACTION;
-- This SELECT automatically acquires shared (S) next-key locks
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
    58: {
        "direct": "The default transaction isolation level in MySQL (and the InnoDB engine) is `REPEATABLE READ`.",
        "detailed": """MySQL chose `REPEATABLE READ` as its default primarily because of historical replication requirements:
- In early MySQL versions, statement-based binary logging (`binlog_format = STATEMENT`) required `REPEATABLE READ` with Next-Key Locks to guarantee that statements executed in the exact same serial order on replicas as on the source.
- While modern systems frequently use row-based logging (`binlog_format = ROW`) and sometimes configure `READ COMMITTED` to reduce gap lock contention, `REPEATABLE READ` remains MySQL's default.""",
        "sql": """-- Verifying the active default isolation level
SELECT @@GLOBAL.transaction_isolation;""",
        "output": """+--------------------------------+
| @@GLOBAL.transaction_isolation |
+--------------------------------+
| REPEATABLE-READ                |
+--------------------------------+
1 row in set (0.00 sec)"""
    },
    59: {
        "direct": "A dirty read occurs when a transaction reads uncommitted data written by a concurrent transaction that might subsequently be rolled back; it is prevented by configuring isolation level `READ COMMITTED`, `REPEATABLE READ`, or `SERIALIZABLE`.",
        "detailed": """Dirty read anomaly flow:
1. Transaction A updates an employee's salary from 5000 to 10000 but has not committed.
2. Transaction B reads the salary under `READ UNCOMMITTED` and observes 10000.
3. Transaction A encounters an error and issues `ROLLBACK`.
4. Transaction B has acted upon phantom data that never officially existed in the database.
Under `READ COMMITTED` or higher, InnoDB constructs an MVCC snapshot using undo logs, ensuring Transaction B reads only the prior committed value of 5000.""",
        "sql": """-- Demonstrating isolation against dirty reads:
-- Session 1 issues: UPDATE employees SET salary = 90000 WHERE employee_id = 101; (uncommitted)
-- In Session 2 under default REPEATABLE READ:
SELECT salary FROM employees WHERE employee_id = 101;
-- Output reflects committed salary (65000), completely ignoring uncommitted 90000""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)"""
    },
    60: {
        "direct": "A non-repeatable read occurs when a transaction reads the same row multiple times during its lifecycle and observes different values because a concurrent transaction modified or deleted that row and committed in the interim.",
        "detailed": """Non-repeatable read scenario:
- Session A begins and queries employee 101: salary is 65000.
- Session B updates employee 101 salary to 75000 and executes `COMMIT`.
- Session A queries employee 101 again within the same transaction.
Under `READ COMMITTED`, Session A sees 75000 (a non-repeatable read). Under MySQL's default `REPEATABLE READ`, Session A's ReadView preserves the snapshot established at the first query, returning 65000 repeatedly until Session A terminates.""",
        "sql": """-- Demonstrating repeatable read consistency
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Even if concurrent transactions commit updates, this query returns identical results:
SELECT salary FROM employees WHERE employee_id = 101;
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

Query OK, 0 rows affected (0.00 sec)"""
    },
    61: {
        "direct": "A phantom read occurs when a transaction queries a range of rows twice and finds newly inserted rows matching the predicate on the second read; InnoDB prevents phantom reads in snapshot reads via MVCC and in locking reads via Next-Key Locks.",
        "detailed": """InnoDB's unique defense against phantom reads:
1. **Consistent Reads (MVCC)**: In `REPEATABLE READ`, plain `SELECT ... WHERE salary > 50000` evaluates against the initial transaction ReadView. Any rows inserted by other transactions have a `DB_TRX_ID` higher than the ReadView limit and are filtered out via undo logs.
2. **Current Reads (Locking)**: When executing `SELECT ... FOR UPDATE`, `UPDATE`, or `DELETE`, InnoDB employs **Next-Key Locks** (combining a record lock on the index record and a gap lock on the space before it). This physically prevents concurrent sessions from inserting new rows into the scanned index gaps.""",
        "sql": """-- Range locking preventing phantom inserts
START TRANSACTION;
SELECT * FROM employees WHERE department_id = 1 FOR UPDATE;
-- Concurrent sessions attempting:
-- INSERT INTO employees (..., department_id) VALUES (..., 1);
-- will block on the gap lock until this transaction commits!
COMMIT;""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
|         102 | Jane       | Smith     |             1 | 65000.00 | 2023-03-20    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    62: {
        "direct": "A dirty read involves reading uncommitted data that may be rolled back; a non-repeatable read involves reading modified or deleted data committed by another transaction; and a phantom read involves discovering new records inserted into a range query by a committed transaction.",
        "detailed": """Comparison matrix:
| Anomaly | Type of Mutation | Target Scope | ANSI Prevention Level | InnoDB Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **Dirty Read** | Uncommitted write | Single row | `READ COMMITTED` | MVCC undo chain reading |
| **Non-Repeatable Read** | Committed `UPDATE` / `DELETE` | Single row | `REPEATABLE READ` | Reusable ReadView snapshot |
| **Phantom Read** | Committed `INSERT` | Range of rows | `SERIALIZABLE` (SQL-92) | Next-Key Locks (InnoDB `REPEATABLE READ`) |""",
        "sql": """-- Verifying transaction isolation level preventing all three in InnoDB
SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    63: {
        "direct": "MVCC in InnoDB works by attaching hidden system columns (`DB_TRX_ID`, `DB_ROLL_PTR`) to every clustered index record and creating an in-memory `ReadView` that determines which row versions in the undo log history are visible to a querying transaction.",
        "detailed": """MVCC Mechanics:
1. **Hidden Columns**:
   - `DB_TRX_ID` (6 bytes): Identifies the transaction ID that last inserted or updated the row.
   - `DB_ROLL_PTR` (7 bytes): Points to the undo log record containing the prior version of the row.
2. **ReadView Structure**:
   - `m_low_limit_id`: Highest trx_id allocated + 1. Any record with `DB_TRX_ID >= m_low_limit_id` was modified after the snapshot and is invisible.
   - `m_up_limit_id`: Smallest trx_id that was active when ReadView was created. Any `DB_TRX_ID < m_up_limit_id` is visible.
   - `m_ids`: Array of active transaction IDs when the ReadView was taken. If `DB_TRX_ID` is in `m_ids`, it was uncommitted and is invisible.
3. **Version Traversal**: If the current record is invisible, InnoDB follows `DB_ROLL_PTR` to older undo records until it finds a visible version.""",
        "sql": """-- Demonstrating non-blocking MVCC read
START TRANSACTION WITH CONSISTENT SNAPSHOT;
SELECT COUNT(*) FROM orders;
-- Even if other sessions insert 1000 orders right now, this query reads the snapshot:
SELECT COUNT(*) FROM orders;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    64: {
        "direct": "MVCC relies directly on undo logs to reconstruct historical row versions for active ReadViews, enabling isolation levels like `READ COMMITTED` and `REPEATABLE READ` to provide non-blocking reads without acquiring shared row locks.",
        "detailed": """The relationship between MVCC, undo logs, and isolation:
- **`READ COMMITTED`**: Destroys and recreates the `ReadView` on every SQL statement. As soon as a transaction commits, its modifications become visible to the next statement's ReadView.
- **`REPEATABLE READ`**: Preserves the single `ReadView` created during the first `SELECT` across the entire transaction. Undo logs are traversed to present data exactly as it existed at the snapshot point.
- **Purge Impact**: Undo log records cannot be purged by background threads as long as an active transaction's `ReadView` might still need to traverse them. Hence, long-running transactions prevent undo log pruning and inflate tablespace size.""",
        "sql": """-- Inspecting undo log purge history length
SELECT name, count 
FROM information_schema.innodb_metrics 
WHERE name = 'trx_rseg_history_len';""",
        "output": """+-----------------------+-------+
| name                  | count |
+-----------------------+-------+
| trx_rseg_history_len  |    24 |
+-----------------------+-------+
1 row in set (0.00 sec)"""
    },
    65: {
        "direct": "Crash recovery uses the Redo Log to roll forward all committed changes (redo phase), Undo Logs to roll back uncommitted transactions active at the time of the crash (undo phase), and the Doublewrite Buffer to recover from partial page writes (torn pages) caused by power failure.",
        "detailed": """InnoDB 3-Step Crash Recovery Algorithm:
1. **Torn Page Repair (Doublewrite Buffer)**:
   - Operating system page writes (typically 4 KB) do not align with InnoDB pages (16 KB). If power dies mid-write, a "torn page" occurs.
   - Before writing pages to `.ibd` files, InnoDB writes them contiguously to the doublewrite buffer.
   - On crash recovery, if a page's checksum fails, InnoDB restores the pristine page from the doublewrite buffer.
2. **Redo Phase (Roll Forward)**:
   - InnoDB reads the redo log from the last checkpoint LSN to the end of the log and replays all physical page updates.
3. **Undo Phase (Roll Back)**:
   - Transactions that were in `ACTIVE` state when the crash occurred are identified and rolled back using the undo logs.""",
        "sql": """-- Checking doublewrite buffer and recovery metrics
SHOW GLOBAL STATUS LIKE 'Innodb_dblwr_%';""",
        "output": """+----------------------------+-------+
| Variable_name              | Value |
+----------------------------+-------+
| Innodb_dblwr_pages_written |  1248 |
| Innodb_dblwr_writes        |    84 |
+----------------------------+-------+
2 rows in set (0.00 sec)"""
    }
}
