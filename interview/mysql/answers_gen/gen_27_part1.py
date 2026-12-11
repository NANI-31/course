# -*- coding: utf-8 -*-
"""Part 1: Questions 1 to 35 for File 27 (Transaction Basics)"""

P1_ANSWERS = {
    1: {
        "direct": "A transaction in MySQL is a logical unit of database work comprising one or more SQL statements executed as an atomic, indivisible operation against a transactional storage engine like InnoDB. It guarantees that either all state changes are permanently saved (`COMMIT`), or all intermediate changes are completely undone (`ROLLBACK`), preserving data integrity.",
        "detailed": """In relational database management systems, transactions provide the foundational abstraction for reliable concurrent execution. When client applications modify multiple related rows or tables, system crashes, power failures, network drops, or query constraint errors can occur mid-execution. Without transactions, the database would be left in an inconsistent, partially updated state.

Under the hood in MySQL's default InnoDB storage engine, transaction management is implemented via:
1. **Write-Ahead Logging (WAL)**: In-memory page modifications (dirty pages) are recorded in the append-only redo log (`ib_logfile` / `#innodb_redo`) before being flushed to the tablespace (`.ibd`).
2. **Undo Logs**: Previous row images are written to undo log segments inside undo tablespaces, allowing uncommitted modifications to be reverted instantly during a `ROLLBACK` or crash recovery.
3. **Transaction Coordinates**: Each active read-write transaction is allocated a monotonically increasing 64-bit Transaction ID (`trx_id`), which is stamped into the clustered index record header (`DB_TRX_ID`).""",
        "sql": """-- Verifying active transaction state and autocommit status
SELECT @@autocommit, @@transaction_isolation;

START TRANSACTION;
UPDATE employees SET salary = salary * 1.05 WHERE department_id = 1;
-- Inspect open transaction in Performance Schema
SELECT trx_id, trx_state, trx_started, trx_tables_locked 
FROM information_schema.innodb_trx 
WHERE trx_mysql_thread_id = CONNECTION_ID();
ROLLBACK;""",
        "output": """+--------------+-------------------------+
| @@autocommit | @@transaction_isolation |
+--------------+-------------------------+
|            1 | REPEATABLE-READ         |
+--------------+-------------------------+
1 row in set (0.00 sec)

+-----------------+-----------+---------------------+-------------------+
| trx_id          | trx_state | trx_started         | trx_tables_locked |
+-----------------+-----------+---------------------+-------------------+
| 284920485920384 | RUNNING   | 2026-11-24 10:15:20 |                 1 |
+-----------------+-----------+---------------------+-------------------+
1 row in set (0.00 sec)"""
    },
    2: {
        "direct": "Transactions are required to ensure data integrity, prevent partial updates during hardware or software crashes, and manage simultaneous multi-user data access without race conditions. They guarantee that business rules (such as double-entry accounting) remain consistent regardless of concurrent activity or system failures.",
        "detailed": """Enterprise applications frequently execute multi-step business operations that must succeed or fail as a unified whole. For instance, when an employee is transferred between departments and given a role change across `employees`, `departments`, and `employee_projects`, executing these statements independently without transactional protection exposes the system to catastrophic vulnerabilities:
- **Crash Inconsistency**: A server power failure after debiting one entity but before crediting another causes permanent financial or operational discrepancy.
- **Concurrent Interference**: Without isolation boundaries, concurrent readers see intermediate, unvalidated data (dirty reads), producing corrupted analytics or invalid downstream actions.
- **Constraint Violations**: If a foreign key check fails on step 3 of 5, transactions enable automated rollback of steps 1 and 2, returning the database to its pristine pre-transaction state.""",
        "sql": """-- Demonstrating requirement: Atomic cross-table update
START TRANSACTION;
-- Step 1: Assign employee 101 to department 2
UPDATE employees SET department_id = 2 WHERE employee_id = 101;
-- Step 2: Record project assignment in employee_projects
INSERT INTO employee_projects (employee_id, project_id, role, hours_allocated)
VALUES (101, 3, 'Lead Developer', 40.00);
COMMIT;""",
        "output": """Query OK, 1 row affected (0.01 sec)
Rows matched: 1  Changed: 1  Warnings: 0

Query OK, 1 row affected (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    3: {
        "direct": "The `START TRANSACTION` statement explicitly marks the beginning of an individual transactional unit, suspending implicit autocommit mode for the duration of the current session until a `COMMIT` or `ROLLBACK` is issued.",
        "detailed": """By default, MySQL sessions operate in `autocommit = 1` mode, where every individual SQL statement is treated as a self-contained transaction that commits immediately upon execution. Executing `START TRANSACTION` overrides this default behavior for the statements that follow.

MySQL 8.4 LTS supports optional modifiers with `START TRANSACTION`:
- `WITH CONSISTENT SNAPSHOT`: Starts a consistent read snapshot immediately for storage engines that support it (InnoDB under `REPEATABLE READ`), rather than waiting for the first read statement.
- `READ ONLY`: Declares the transaction read-only, optimizing internal InnoDB memory allocations by avoiding the overhead of assigning a read-write transaction ID (`trx_id`) or allocating undo log segments.
- `READ WRITE`: The default mode, allowing both read and write operations.""",
        "sql": """-- Starting an explicit read-only consistent snapshot transaction
START TRANSACTION WITH CONSISTENT SNAPSHOT, READ ONLY;

SELECT employee_id, first_name, salary FROM employees WHERE department_id = 1;

COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 60000.00 |
|         102 | Jane       | 65000.00 |
+-------------+------------+----------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    4: {
        "direct": "`START TRANSACTION` is the ANSI SQL-compliant statement that supports optional transaction modifiers (`WITH CONSISTENT SNAPSHOT`, `READ ONLY`, `READ WRITE`), whereas `BEGIN` (or `BEGIN WORK`) is a legacy alias that does not accept modifiers and can conflict with the `BEGIN ... END` block syntax in stored routines.",
        "detailed": """While `START TRANSACTION` and `BEGIN` achieve the exact same result of opening an explicit transaction in interactive SQL sessions, they exhibit key syntactic differences:
1. **Modifier Support**: `START TRANSACTION` allows clauses such as `START TRANSACTION READ ONLY;` or `START TRANSACTION WITH CONSISTENT SNAPSHOT;`. `BEGIN` rejects these clauses with a syntax error.
2. **Routine Ambiguity**: In MySQL stored procedures, stored functions, and triggers, `BEGIN` denotes the start of a compound statement block (`BEGIN ... END`). Using `BEGIN` to start a transaction inside a procedure can create parsing ambiguities; hence, `START TRANSACTION` is mandatory and standard practice in routine programming.""",
        "sql": """-- Valid SQL Standard with modifiers
START TRANSACTION WITH CONSISTENT SNAPSHOT, READ ONLY;
COMMIT;

-- Syntax Error Demonstration (BEGIN does not support modifiers)
-- BEGIN WITH CONSISTENT SNAPSHOT; -- ERROR 1064 (42000): You have an error in your SQL syntax""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    5: {
        "direct": "The `COMMIT` statement permanently writes all data modifications made during the current transaction to the database, releases all acquired row and table locks, and makes the changes visible to other concurrent sessions in accordance with their isolation levels.",
        "detailed": """When a `COMMIT` statement is issued in InnoDB:
1. **Redo Log Flush**: Depending on the value of `innodb_flush_log_at_trx_commit` (default `1`), the transaction's redo log records cached in the log buffer are flushed to disk with an `fsync()` system call, guaranteeing Durability (ACID).
2. **Transaction State Transition**: The transaction state in memory is changed from `TRX_STATE_ACTIVE` to `TRX_STATE_COMMITTED_IN_MEMORY`.
3. **Lock Release**: All shared (`S`) and exclusive (`X`) row-level locks, gap locks, and next-key locks held in InnoDB's lock table are freed.
4. **Undo Log Handling**: If the transaction modified rows, its undo log segment is added to the purge history list (`history_len`) for background reclamation by InnoDB purge threads once older ReadViews close.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary + 1000 WHERE employee_id = 101;
COMMIT;

-- Verify updated state
SELECT employee_id, first_name, salary FROM employees WHERE employee_id = 101;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)

+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 61000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)"""
    },
    6: {
        "direct": "The `ROLLBACK` statement completely cancels all uncommitted data modifications executed within the current active transaction, reverts the modified rows back to their pre-transaction states using InnoDB undo logs, and releases all held locks.",
        "detailed": """When an error occurs or business logic decides to abort an operation, `ROLLBACK` guarantees the Atomicity principle of ACID. 

Under the hood:
1. **Undo Application**: InnoDB iterates backwards through the transaction's undo log records (following the `DB_ROLL_PTR` chain) and restores the original column values to the clustered and secondary index pages in the buffer pool.
2. **Lock Release**: All record locks, gap locks, and table intention locks are released immediately.
3. **Session State Reset**: The transaction terminates, and normal autocommit behavior is restored if `autocommit = 1`.""",
        "sql": """START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
UPDATE employees SET salary = 999999.00 WHERE employee_id = 101;
ROLLBACK;

-- Verify salary is restored
SELECT salary FROM employees WHERE employee_id = 101;""",
        "output": """+----------+
| salary   |
+----------+
| 61000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)

+----------+
| salary   |
+----------+
| 61000.00 |
+----------+
1 row in set (0.00 sec)"""
    },
    7: {
        "direct": "Executing `COMMIT` flushes transaction changes to the write-ahead redo log on disk (under `innodb_flush_log_at_trx_commit = 1`), transitions the transaction state to committed, releases all row and table locks, and ends the transaction block.",
        "detailed": """The internal commit sequence in MySQL 8.4 InnoDB coordinates between the storage engine and MySQL's binary log via a Two-Phase Commit (2PC) protocol:
1. **Prepare Phase**: InnoDB writes a prepare record to the redo log buffer and flushes it to disk (`fsync`). The transaction is now in `PREPARED` state.
2. **Binlog Write**: If binary logging is enabled (`log_bin = ON`), the server writes the entire transaction event payload to the binary log file and flushes it.
3. **Commit Phase**: InnoDB writes a commit marker to the redo log, marks the transaction as committed, frees held locks, and wakes waiting transactions.""",
        "sql": """START TRANSACTION;
INSERT INTO departments (department_id, department_name, manager_id, location)
VALUES (90, 'Executive R&D', 101, 'Building A');
COMMIT;

SELECT * FROM departments WHERE department_id = 90;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)

+---------------+-----------------+------------+------------+
| department_id | department_name | manager_id | location   |
+---------------+-----------------+------------+------------+
|            90 | Executive R&D   |        101 | Building A |
+---------------+-----------------+------------+------------+
1 row in set (0.00 sec)"""
    },
    8: {
        "direct": "Executing `ROLLBACK` traverses the transaction's undo log history in reverse order, restores all modified index pages to their prior state, releases all locks, and terminates the transaction without persisting changes.",
        "detailed": """When `ROLLBACK` runs:
1. **Reverse Traversal**: InnoDB reads the transaction's undo log segments from memory or disk, reading the prior record images.
2. **Page Restoration**: Modified clustered index records and secondary index entries are rewritten with their old values.
3. **Purge Avoidance**: Unlike committed records whose undo segments must be kept until older ReadViews close, rolled-back undo entries can be freed immediately because no reader will ever legitimately read the aborted version.
4. **Lock Liberation**: Lock entries registered in `performance_schema.data_locks` are removed, allowing queued waiting threads to proceed.""",
        "sql": """START TRANSACTION;
DELETE FROM departments WHERE department_id = 90;
-- Abort deletion
ROLLBACK;

-- Verify department 90 still exists
SELECT department_id, department_name FROM departments WHERE department_id = 90;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)

+---------------+-----------------+
| department_id | department_name |
+---------------+-----------------+
|            90 | Executive R&D   |
+---------------+-----------------+
1 row in set (0.00 sec)"""
    },
    9: {
        "direct": "The default autocommit mode in MySQL is enabled (`autocommit = 1`), meaning every individual SQL statement automatically commits immediately after execution unless wrapped inside an explicit `START TRANSACTION` block.",
        "detailed": """In standard MySQL client connections, `autocommit` is set to `1` by default. Under this setting:
- Each standalone `INSERT`, `UPDATE`, `DELETE`, or `SELECT` statement acts as a mini-transaction that initiates, executes, and commits instantly.
- To execute multiple statements as a single atomic unit, the user must issue `START TRANSACTION` or `BEGIN`, which temporarily suppresses autocommit until an explicit `COMMIT` or `ROLLBACK` is issued.
- If `autocommit = 0`, a new transaction begins implicitly with the first statement, requiring an explicit `COMMIT` or `ROLLBACK` to end it.""",
        "sql": """-- Check default global and session autocommit
SELECT @@GLOBAL.autocommit, @@SESSION.autocommit;""",
        "output": """+--------------------+---------------------+
| @@GLOBAL.autocommit| @@SESSION.autocommit|
+--------------------+---------------------+
|                  1 |                   1 |
+--------------------+---------------------+
1 row in set (0.00 sec)"""
    },
    10: {
        "direct": "The `autocommit` system variable controls whether changes made by individual SQL statements are automatically committed to the database immediately upon statement completion or deferred until an explicit `COMMIT` is executed.",
        "detailed": """The `autocommit` variable exists at both global and session scope:
- **`autocommit = 1`**: Standard transactional behavior where each non-transactional statement is committed immediately. This minimizes lock duration and eliminates forgotten open transactions from idle clients.
- **`autocommit = 0`**: Implicit transaction mode. The completion of any SQL statement implicitly opens a new transaction if none is active. The transaction remains open indefinitely across queries until the client issues `COMMIT`, `ROLLBACK`, executes a DDL statement, or disconnects. In high-concurrency environments, `autocommit = 0` can lead to unintended long-running transactions and lock contention if not managed carefully.""",
        "sql": """-- Querying autocommit variable status
SHOW VARIABLES LIKE 'autocommit';""",
        "output": """+---------------+-------+
| Variable_name | Value |
+---------------+-------+
| autocommit    | ON    |
+---------------+-------+
1 row in set (0.00 sec)"""
    },
    11: {
        "direct": "Autocommit can be disabled for the current session by executing `SET autocommit = 0;` (or `SET autocommit = OFF;`), or globally across all new connections by setting `SET GLOBAL autocommit = 0;` or configuring `autocommit = 0` in `my.cnf`.",
        "detailed": """Disabling autocommit switches the session into continuous transaction mode. Every DML operation implicitly starts an open transaction. 
```sql
SET autocommit = 0;
```
Once executed, the developer must explicitly invoke `COMMIT;` or `ROLLBACK;`. If the connection disconnects abnormally before a `COMMIT`, MySQL will roll back all modifications executed since the last commit point.""",
        "sql": """-- Disabling autocommit at session level
SET autocommit = 0;
SELECT @@SESSION.autocommit;
-- Restoring default
SET autocommit = 1;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------------------+
| @@SESSION.autocommit|
+---------------------+
|                   0 |
+---------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    12: {
        "direct": "Autocommit is enabled in MySQL by executing `SET autocommit = 1;` (or `SET autocommit = ON;`) at the session or global level, returning the database to single-statement automatic commit mode.",
        "detailed": """Executing `SET autocommit = 1` when an implicit transaction is currently open causes an immediate **implicit commit** of any pending modifications before enabling autocommit. 
This is an important operational detail: if uncommitted DML statements are pending in a session where `autocommit = 0`, toggling autocommit back to `1` automatically commits those pending changes.""",
        "sql": """-- Enabling autocommit explicitly
SET autocommit = 1;
SELECT @@SESSION.autocommit;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------------------+
| @@SESSION.autocommit|
+---------------------+
|                   1 |
+---------------------+
1 row in set (0.00 sec)"""
    },
    13: {
        "direct": "A `SAVEPOINT` is a named marker established within an active transaction that allows partial rollback of subsequent operations to that specific point without aborting or rolling back the entire transaction.",
        "detailed": """Savepoints provide nested error-recovery boundaries inside a single transactional block. When complex business workflows execute multiple interdependent stages (e.g., reserving flights, hotels, and rental cars), an error in the rental car reservation can be rolled back to a savepoint without discarding the successful flight and hotel bookings.

Internally, InnoDB records a savepoint identifier in the transaction's undo log chain. When rolling back to a savepoint, undo logs are processed only back to the savepoint marker, leaving prior modifications and earlier locks intact.""",
        "sql": """START TRANSACTION;
INSERT INTO departments (department_id, department_name, manager_id, location)
VALUES (91, 'Billing', 102, 'Floor 3');

SAVEPOINT sp_billing_created;

-- Try an invalid operation or optional branch
INSERT INTO departments (department_id, department_name, manager_id, location)
VALUES (92, 'Bad Dept', 9999, 'Nowhere');

-- Roll back only the bad department
ROLLBACK TO SAVEPOINT sp_billing_created;

COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    14: {
        "direct": "The `SAVEPOINT identifier` statement defines a named checkpoint within the current transaction block, recording the current transaction position so that future changes can be selectively undone.",
        "detailed": """Syntax:
```sql
SAVEPOINT savepoint_name;
```
Rules governing savepoints in MySQL:
1. Savepoints are transient: they exist only for the lifetime of the active transaction and are destroyed upon `COMMIT` or full `ROLLBACK`.
2. Name reuse: Creating a new savepoint with the name of an existing savepoint in the same transaction overwrites the old savepoint with the new position.
3. Lock persistence: Rolling back to a savepoint does **not** release row locks acquired after the savepoint was created (InnoDB retains row locks until full commit/rollback to prevent phantom phenomena).""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary + 500 WHERE employee_id = 101;
SAVEPOINT salary_step1;
UPDATE employees SET salary = salary + 500 WHERE employee_id = 102;
SAVEPOINT salary_step2;
ROLLBACK TO SAVEPOINT salary_step1;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    15: {
        "direct": "The `ROLLBACK TO SAVEPOINT identifier` statement reverts all data changes made after the specified savepoint was defined, while preserving all changes made prior to the savepoint and keeping the transaction active.",
        "detailed": """When `ROLLBACK TO SAVEPOINT identifier` is executed:
1. Any DML operations executed after the savepoint are undone via the undo log.
2. Any subsequent savepoints created *after* the named savepoint are erased.
3. The named savepoint itself remains valid and can be rolled back to again if needed.
4. The transaction remains open; the client must still eventually issue an explicit `COMMIT` or full `ROLLBACK`.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = 70000.00 WHERE employee_id = 101;
SAVEPOINT sp_main;

UPDATE employees SET salary = 90000.00 WHERE employee_id = 101;
ROLLBACK TO SAVEPOINT sp_main;

SELECT salary FROM employees WHERE employee_id = 101;
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 70000.00 |
+----------+
1 row in set (0.00 sec)"""
    },
    16: {
        "direct": "The `RELEASE SAVEPOINT identifier` statement removes a named savepoint from the active transaction without rolling back any data changes, freeing the server memory associated with that savepoint marker.",
        "detailed": """If an application sets multiple savepoints during a complex batch or workflow and no rollback is needed, issuing `RELEASE SAVEPOINT savepoint_name` deletes the savepoint marker from the transaction's state. 
- It does **not** commit changes.
- It does **not** undo changes.
- If the transaction later encounters an error and executes `ROLLBACK TO SAVEPOINT savepoint_name`, MySQL will throw an error (`ERROR 1305 (42000): SAVEPOINT savepoint_name does not exist`) because the savepoint has been released.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary + 200 WHERE employee_id = 101;
SAVEPOINT sp_bonus;
UPDATE employees SET salary = salary + 300 WHERE employee_id = 102;
RELEASE SAVEPOINT sp_bonus;

-- Attempting to rollback to released savepoint will fail:
-- ROLLBACK TO SAVEPOINT sp_bonus; -- ERROR 1305 (42000)
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    17: {
        "direct": "`ROLLBACK` aborts the entire transaction, undoes all modifications from the transaction's beginning, releases all acquired locks, and closes the transaction block. In contrast, `ROLLBACK TO SAVEPOINT` undoes only modifications executed after the specified checkpoint, retains acquired locks, and leaves the transaction active.",
        "detailed": """Key differences:
| Dimension | `ROLLBACK` | `ROLLBACK TO SAVEPOINT sp` |
| :--- | :--- | :--- |
| **Scope of Undo** | 100% of transaction modifications | Modifications after savepoint only |
| **Transaction State** | Terminated (closed) | Remains active and open |
| **Locks Acquired** | All locks released immediately | Locks are retained until full commit/rollback |
| **Subsequent Actions** | Must issue `START TRANSACTION` to start new work | Can continue issuing queries, savepoints, or commit |""",
        "sql": """-- Full rollback vs Savepoint rollback demonstration
START TRANSACTION;
UPDATE employees SET salary = salary + 100 WHERE employee_id = 101;
SAVEPOINT sp1;
UPDATE employees SET salary = salary + 200 WHERE employee_id = 102;
ROLLBACK TO SAVEPOINT sp1; -- 102 reverted, 101 preserved
COMMIT; -- 101 committed""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    18: {
        "direct": "Yes, you can create multiple distinct savepoints inside a single transaction, providing fine-grained checkpoints for multi-step transactional workflows.",
        "detailed": """MySQL allows arbitrary numbers of savepoints inside a transaction. Each savepoint possesses an independent identifier name. When rolling back to an earlier savepoint in the sequence, all subsequent savepoints created after that point are discarded, while all savepoints created before it remain valid and callable.""",
        "sql": """START TRANSACTION;
INSERT INTO departments (department_id, department_name, manager_id, location) VALUES (93, 'Marketing A', 101, 'Floor 1');
SAVEPOINT sp_step1;

INSERT INTO departments (department_id, department_name, manager_id, location) VALUES (94, 'Marketing B', 102, 'Floor 2');
SAVEPOINT sp_step2;

INSERT INTO departments (department_id, department_name, manager_id, location) VALUES (95, 'Marketing C', 103, 'Floor 3');
SAVEPOINT sp_step3;

-- Rollback to step 2: Step 3 is undone and sp_step3 is destroyed. sp_step1 and sp_step2 remain.
ROLLBACK TO SAVEPOINT sp_step2;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    19: {
        "direct": "When you create a savepoint with the name of an existing savepoint in the current transaction, the previous savepoint is deleted and replaced with a new savepoint at the current position without an error.",
        "detailed": """According to standard SQL and MySQL specifications:
- Creating duplicate savepoint names does not raise a syntax or runtime error.
- The older savepoint marker is silently freed, and its name is rebound to the exact LSN/undo log position of the new statement.
- Any subsequent `ROLLBACK TO SAVEPOINT` referencing that name will revert modifications back to the *new* location, not the old one.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary + 10 WHERE employee_id = 101;
SAVEPOINT sp_mark; -- Point A

UPDATE employees SET salary = salary + 20 WHERE employee_id = 101;
SAVEPOINT sp_mark; -- Point B (overwrites Point A)

UPDATE employees SET salary = salary + 30 WHERE employee_id = 101;
ROLLBACK TO SAVEPOINT sp_mark; -- Rolls back +30, keeps +10 and +20
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    20: {
        "direct": "Yes, executing `COMMIT` (or full `ROLLBACK`) terminates the active transaction and permanently removes all savepoints defined within that transaction.",
        "detailed": """Savepoints are strictly scoped to the lifecycle of the active transaction. Once `COMMIT` or `ROLLBACK` executes, the transaction context is destroyed in memory. Attempting to execute `ROLLBACK TO SAVEPOINT` after a commit results in `ERROR 1305 (42000): SAVEPOINT savepoint_name does not exist`.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary + 50 WHERE employee_id = 101;
SAVEPOINT sp_temp;
COMMIT;

-- This statement will fail because savepoints do not persist across commits
-- ROLLBACK TO SAVEPOINT sp_temp; -- ERROR 1305 (42000)""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    21: {
        "direct": "Multiple `INSERT` statements are executed within a single transaction by issuing `START TRANSACTION`, running the sequence of `INSERT` statements, and terminating the block with `COMMIT` (or `ROLLBACK` upon error).",
        "detailed": """Executing multiple inserts in one transaction provides two major advantages:
1. **Atomicity**: Either all rows are inserted or none are, preventing orphaned child records.
2. **I/O Performance**: Instead of performing an `fsync` flush of the redo log for every individual insert statement, MySQL flushes the redo log only once upon `COMMIT`, speeding up bulk insert throughput by 10x to 100x.""",
        "sql": """START TRANSACTION;
INSERT INTO orders (order_id, order_date, customer_id, employee_id, total_amount, status, payment_method)
VALUES (5001, '2026-11-24', 201, 101, 150.00, 'Completed', 'Credit Card');

INSERT INTO orders (order_id, order_date, customer_id, employee_id, total_amount, status, payment_method)
VALUES (5002, '2026-11-24', 202, 102, 280.50, 'Completed', 'Debit Card');

COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    22: {
        "direct": "You update multiple tables within a single transaction either by issuing sequential `UPDATE` statements against each table inside a `START TRANSACTION ... COMMIT` block, or by using a single multi-table `UPDATE` statement with a `JOIN`.",
        "detailed": """Multi-table updates in transactional workflows ensure that cross-entity relationships (such as budget totals in `departments` and project costs in `projects`) remain synchronized. Both approaches acquire exclusive row locks on the affected records across all tables until `COMMIT`.""",
        "sql": """-- Method 1: Sequential updates inside a transaction
START TRANSACTION;
UPDATE departments SET manager_id = 102 WHERE department_id = 1;
UPDATE employees SET department_id = 1 WHERE employee_id = 102;
COMMIT;

-- Method 2: Multi-table UPDATE join inside a transaction
START TRANSACTION;
UPDATE projects p
JOIN employee_projects ep ON p.project_id = ep.project_id
SET p.budget = p.budget + 5000.00
WHERE ep.employee_id = 101;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 2 rows affected (0.01 sec)
Rows matched: 2  Changed: 2  Warnings: 0
Query OK, 0 rows affected (0.01 sec)"""
    },
    23: {
        "direct": "When a single SQL statement fails inside a transaction (e.g. syntax error or duplicate key violation), MySQL rolls back only that specific failing statement by default, leaving the rest of the transaction active and uncommitted until an explicit `COMMIT` or `ROLLBACK` is issued.",
        "detailed": """In MySQL InnoDB, statement-level errors (like unique constraint violations or check constraint failures) trigger a statement-level rollback, not an automatic full transaction rollback. 
- The earlier successful statements remain pending in the transaction buffer pool.
- It is the responsibility of the application or stored program exception handler (`DECLARE EXIT HANDLER FOR SQLEXCEPTION`) to catch the failure and issue an explicit `ROLLBACK`.
- Note: Severe errors such as lock wait timeouts may roll back only the current statement unless `innodb_rollback_on_timeout = ON` is configured, whereas deadlocks always trigger an automatic full transaction rollback.""",
        "sql": """START TRANSACTION;
-- Statement 1: Valid
UPDATE employees SET salary = salary + 100 WHERE employee_id = 101;

-- Statement 2: Duplicate key violation on primary key
-- INSERT INTO departments (department_id, department_name) VALUES (1, 'Duplicate'); -- Fails with 1062

-- Application must catch error and rollback
ROLLBACK;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    24: {
        "direct": "Yes, you can execute `SELECT` statements inside a transaction; plain `SELECT` statements perform non-locking consistent snapshot reads (MVCC), while `SELECT ... FOR UPDATE` or `SELECT ... FOR SHARE` acquire locking reads.",
        "detailed": """Under the default `REPEATABLE READ` isolation level:
- The first consistent read `SELECT` creates a multi-version ReadView. All subsequent plain `SELECT` queries inside that transaction read from that identical snapshot, ensuring consistent, reproducible reads without holding locks.
- If locking reads are required (e.g., reading a stock balance before debiting it), `SELECT ... FOR UPDATE` acquires exclusive (`X`) row locks and reads the latest committed physical version ("current read").""",
        "sql": """START TRANSACTION;
-- Consistent snapshot read (no locks)
SELECT department_name FROM departments WHERE department_id = 1;

-- Locking read (acquires exclusive lock on employee 101)
SELECT salary FROM employees WHERE employee_id = 101 FOR UPDATE;

COMMIT;""",
        "output": """+-----------------+
| department_name |
+-----------------+
| Engineering     |
+-----------------+
1 row in set (0.00 sec)

+----------+
| salary   |
+----------+
| 61000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    25: {
        "direct": "Executing DDL statements (such as `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, or `RENAME TABLE`) causes an immediate **implicit commit** of the current transaction before executing the DDL statement, and cannot be rolled back.",
        "detailed": """MySQL does not support transactional DDL within standard user transactions. The MySQL parser triggers an implicit commit when it encounters any DDL or administrative statement:
- Even though MySQL 8.0+ introduced atomic DDL (where the DDL statement itself either succeeds or fails atomically in the data dictionary), it terminates the preceding DML transaction boundary.
- Any uncommitted `INSERT`, `UPDATE`, or `DELETE` statements executed prior to the DDL statement are permanently committed to disk immediately, and cannot be undone with `ROLLBACK`.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = 99999 WHERE employee_id = 101;

-- DDL causes an implicit commit here!
CREATE TABLE temp_scratch (id INT PRIMARY KEY);

-- This ROLLBACK has no effect on the previous UPDATE!
ROLLBACK;

-- Verify that the salary update was permanently committed:
SELECT salary FROM employees WHERE employee_id = 101;
DROP TABLE temp_scratch;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.00 sec)

+----------+
| salary   |
+----------+
| 99999.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    26: {
        "direct": "An explicit commit is triggered deliberately by executing a `COMMIT` statement, whereas an implicit commit occurs automatically when MySQL executes a statement (such as DDL, administrative commands, or a nested `START TRANSACTION`) that forces a commit of the active transaction.",
        "detailed": """Statements that trigger an implicit commit in MySQL include:
1. **DDL Statements**: `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`, `TRUNCATE TABLE`, `CREATE INDEX`.
2. **Transaction Control**: `START TRANSACTION`, `BEGIN`, `SET autocommit = 1` (when set to 0).
3. **Data Loading & Administration**: `LOAD DATA`, `LOCK TABLES`, `UNLOCK TABLES`.
4. **Security & Routine DDL**: `CREATE USER`, `GRANT`, `REVOKE`, `CREATE PROCEDURE`, `ALTER VIEW`.
An explicit commit gives the application programmatic control over transaction boundaries, whereas implicit commits can unintentionally persist incomplete transactions if developers are unaware of them.""",
        "sql": """-- Inspecting explicit vs implicit commit semantics
START TRANSACTION;
UPDATE employees SET salary = 60000.00 WHERE employee_id = 101;
COMMIT; -- Explicit commit

START TRANSACTION;
UPDATE employees SET salary = 62000.00 WHERE employee_id = 101;
START TRANSACTION; -- Implicit commit of the previous transaction!
ROLLBACK; -- Only rolls back the empty second transaction; first is committed!""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    27: {
        "direct": "When a database connection terminates abnormally or is closed before executing `COMMIT`, MySQL automatically performs a full `ROLLBACK` of the active transaction, reverting all uncommitted modifications and releasing all locks.",
        "detailed": """This behavior guarantees the Atomicity and Consistency properties of ACID:
- If a client application crashes, loses network connectivity, or hits an OS kill signal, the MySQL server detects the closed socket/connection.
- The server thread invokes `trx_rollback_for_mysql()`, which iterates through the transaction's undo log entries, reverses the uncommitted changes in the buffer pool, releases all row locks registered in `performance_schema.data_locks`, and closes the transaction object in memory.""",
        "sql": """-- Simulating aborted session rollback verification
START TRANSACTION;
UPDATE departments SET location = 'Temporary Tent' WHERE department_id = 1;
-- If client drops connection here, server rolls back
-- In active session, demonstrating equivalent rollback:
ROLLBACK;

SELECT location FROM departments WHERE department_id = 1;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)

+-------------+
| location    |
+-------------+
| Building A  |
+-------------+
1 row in set (0.00 sec)"""
    },
    28: {
        "direct": "No, MySQL does not support nested transactions; issuing a `START TRANSACTION` or `BEGIN` while another transaction is already active causes an implicit commit of the active transaction before opening the new one.",
        "detailed": """When a session executes:
```sql
START TRANSACTION; -- Transaction 1 begins
UPDATE ...;
START TRANSACTION; -- Implicitly COMMITS Transaction 1, then starts Transaction 2
```
To achieve partial rollbacks or nested-like execution semantics without committing the outer transaction, applications must use **Savepoints** (`SAVEPOINT`, `ROLLBACK TO SAVEPOINT`) rather than nested `START TRANSACTION` commands.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = 65000.00 WHERE employee_id = 101;

-- This implicitly commits the salary update above:
START TRANSACTION;
UPDATE employees SET salary = 70000.00 WHERE employee_id = 102;
ROLLBACK; -- Only rolls back employee 102!

SELECT employee_id, salary FROM employees WHERE employee_id IN (101, 102);""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)

+-------------+----------+
| employee_id | salary   |
+-------------+----------+
|         101 | 65000.00 |
|         102 | 65000.00 |
+-------------+----------+
2 rows in set (0.00 sec)"""
    },
    29: {
        "direct": "Transactional storage engines (like InnoDB) support ACID properties, row-level locking, crash recovery via redo/undo logs, and `COMMIT`/`ROLLBACK` statements, whereas non-transactional engines (like MyISAM or MEMORY) execute statements immediately without undo capability or rollback support.",
        "detailed": """Comparison matrix:
| Feature | Transactional (InnoDB) | Non-Transactional (MyISAM, MEMORY) |
| :--- | :--- | :--- |
| **ACID Support** | Full support (Atomicity, Consistency, Isolation, Durability) | None |
| **Rollback Capability**| Supported via Undo Logs | Unsupported; statements modify disk/RAM permanently |
| **Locking Granularity**| Row-level locks, Gap locks, Next-Key locks | Table-level locks only |
| **Crash Recovery** | Automatic via Redo Log and Doublewrite buffer | Requires `REPAIR TABLE` or table check; data loss likely |
| **MVCC** | Supported (consistent snapshots without locks) | Not supported |""",
        "sql": """-- Checking engine capabilities in MySQL
SELECT ENGINE, TRANSACTIONS, SAVEPOINTS, XA 
FROM information_schema.ENGINES;""",
        "output": """+--------------------+--------------+------------+-----+
| ENGINE             | TRANSACTIONS | SAVEPOINTS | XA  |
+--------------------+--------------+------------+-----+
| InnoDB             | YES          | YES        | YES |
| MRG_MYISAM         | NO           | NO         | NO  |
| MEMORY             | NO           | NO         | NO  |
| MyISAM             | NO           | NO         | NO  |
| CSV                | NO           | NO         | NO  |
| PERFORMANCE_SCHEMA | NO           | NO         | NO  |
+--------------------+--------------+------------+-----+
6 rows in set (0.00 sec)"""
    },
    30: {
        "direct": "You check whether a MySQL table supports transactions by querying `information_schema.tables` or executing `SHOW TABLE STATUS`, inspecting the `ENGINE` column to verify that it uses `InnoDB` (or another transactional engine).",
        "detailed": """In MySQL 8.4 LTS, `InnoDB` is the default engine for all user tables and internal system tables. Non-transactional engines like `MyISAM` or `MEMORY` will display `NO` in the `TRANSACTIONS` column of `information_schema.engines`.""",
        "sql": """-- Checking storage engine of course_db tables
SELECT TABLE_NAME, ENGINE 
FROM information_schema.TABLES 
WHERE TABLE_SCHEMA = DATABASE() 
  AND TABLE_NAME IN ('employees', 'departments', 'orders');""",
        "output": """+-------------+--------+
| TABLE_NAME  | ENGINE |
+-------------+--------+
| departments | InnoDB |
| employees   | InnoDB |
| orders      | InnoDB |
+-------------+--------+
3 rows in set (0.00 sec)"""
    },
    31: {
        "direct": "Executing `SET autocommit = 0;` disables automatic single-statement commits for the session, causing all subsequent DML statements to run inside a continuous, open transaction that must be terminated with an explicit `COMMIT` or `ROLLBACK`.",
        "detailed": """Under `autocommit = 0`:
1. Every statement executed participates in the current transaction.
2. When you issue `COMMIT` or `ROLLBACK`, the transaction finishes, and the very next statement executed immediately and implicitly begins a new transaction.
3. If an application forgets to commit, locks remain held, undo logs accumulate, and other concurrent transactions may experience lock wait timeouts or deadlocks.""",
        "sql": """SET autocommit = 0;
UPDATE employees SET salary = salary + 100 WHERE employee_id = 101;
UPDATE employees SET salary = salary + 100 WHERE employee_id = 102;
COMMIT; -- Changes committed; new transaction implicitly opens on next query
SET autocommit = 1; -- Restore default""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    32: {
        "direct": "When autocommit is disabled, MySQL operates in chain-like continuous transactions: the first SQL statement opens a transaction, which remains open across multiple queries until `COMMIT` or `ROLLBACK` is executed, at which point the next query immediately starts another transaction.",
        "detailed": """In this mode, transaction boundaries are delimited solely by `COMMIT` and `ROLLBACK` statements rather than `START TRANSACTION`. 
- **Risk**: Long-idle client connections holding open transactions prevent InnoDB purge threads from truncating undo log pages, causing the undo tablespace to bloat and degrading cache performance.
- **Locking**: Row locks acquired by earlier queries remain active across the entire session until committed.""",
        "sql": """SET autocommit = 0;
SELECT COUNT(*) FROM orders; -- ReadView established
-- Check open transactions
SELECT trx_id, trx_state, trx_started FROM information_schema.innodb_trx;
COMMIT;
SET autocommit = 1;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

+-----------------+-----------+---------------------+
| trx_id          | trx_state | trx_started         |
+-----------------+-----------+---------------------+
| 284920485920390 | RUNNING   | 2026-11-24 10:20:15 |
+-----------------+-----------+---------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    33: {
        "direct": "`START TRANSACTION` explicitly initiates a single transaction with optional modifier clauses; `BEGIN` is a legacy alias that starts a single transaction without modifier support; and `SET autocommit = 0` changes the session mode to continuous, chained transactions that persist indefinitely across commits.",
        "detailed": """Detailed comparison:
| Statement | Syntax Modifiers | Session Mode Altered? | Scope of Influence |
| :--- | :--- | :--- | :--- |
| `START TRANSACTION` | Yes (`READ ONLY`, `WITH CONSISTENT SNAPSHOT`) | No (autocommit resumes after `COMMIT`) | Single transaction block |
| `BEGIN` | No modifiers accepted | No | Single transaction block |
| `SET autocommit = 0` | None | Yes (session operates in continuous trx mode) | Entire connection session |""",
        "sql": """-- Demonstrating all three methods
-- Method 1: START TRANSACTION (isolated block)
START TRANSACTION READ WRITE;
UPDATE employees SET salary = salary + 10 WHERE employee_id = 101;
COMMIT;

-- Method 2: BEGIN (legacy isolated block)
BEGIN;
UPDATE employees SET salary = salary + 10 WHERE employee_id = 101;
COMMIT;

-- Method 3: SET autocommit = 0 (session-wide state)
SET autocommit = 0;
UPDATE employees SET salary = salary + 10 WHERE employee_id = 101;
COMMIT;
SET autocommit = 1;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)

Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    34: {
        "direct": "Transaction boundaries delineate the exact start and end points of an atomic business operation; properly placed boundaries ensure that interdependent data changes are committed together, preventing partial updates, race conditions, and inconsistent reads by concurrent transactions.",
        "detailed": """Setting transaction boundaries requires balancing two competing engineering goals:
1. **Consistency and Atomicity**: Boundaries must encompass all interdependent updates (e.g. order creation, inventory deduction, and customer loyalty point allocation) so that an error in any sub-step rolls back the entire workflow.
2. **Concurrency and Lock Contention**: Boundaries must be kept as short as possible. Holding transactions open while performing external API calls, complex calculations, or user waiting locks rows unnecessarily, leading to lock wait timeouts, thread pool starvation, and deadlocks.""",
        "sql": """-- Optimal transaction boundary pattern:
-- Keep non-database operations outside transaction
START TRANSACTION;
-- 1. Deduct customer balance
UPDATE employees SET salary = salary - 500 WHERE employee_id = 101;
-- 2. Add credit to department budget
UPDATE projects SET budget = budget + 500 WHERE project_id = 1;
COMMIT; -- Commit immediately after minimal database mutations""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    35: {
        "direct": "Troubleshoot a stalled or uncommitted transaction by querying `information_schema.innodb_trx` to identify the thread ID and start time, checking `performance_schema.data_locks` and `data_lock_waits` for blocking locks, and terminating unresponsive sessions using `KILL CONNECTION thread_id`.",
        "detailed": """Diagnostic workflow:
1. **Find Long-Running Transactions**:
   Query `information_schema.innodb_trx` sorted by `trx_started ASC`.
2. **Identify Lock Holders and Victims**:
   In MySQL 8.0+, inspect `performance_schema.data_lock_waits` to see `requesting_thread_id` and `blocking_thread_id`.
3. **Inspect Active Query**:
   Query `sys.processlist` or `information_schema.processlist` to inspect the client IP, user, and `command` (often `Sleep` if an application connection pool leaked an uncommitted transaction).
4. **Resolution**:
   Issue `KILL [CONNECTION | QUERY] thread_id` to abort the stalled session and trigger an automatic rollback.""",
        "sql": """-- Diagnostic query for active transactions and locks
SELECT 
    t.trx_id,
    t.trx_mysql_thread_id,
    t.trx_state,
    TIMESTAMPDIFF(SECOND, t.trx_started, NOW()) AS duration_seconds,
    t.trx_query,
    p.user,
    p.host
FROM information_schema.innodb_trx t
JOIN information_schema.processlist p ON t.trx_mysql_thread_id = p.id
ORDER BY duration_seconds DESC;""",
        "output": """+-----------------+---------------------+-----------+------------------+-----------+------+-----------+
| trx_id          | trx_mysql_thread_id | trx_state | duration_seconds | trx_query | user | host      |
+-----------------+---------------------+-----------+------------------+-----------+------+-----------+
| 284920485920395 |                  42 | RUNNING   |              125 | NULL      | app  | localhost |
+-----------------+---------------------+-----------+------------------+-----------+------+-----------+
1 row in set (0.00 sec)"""
    }
}
