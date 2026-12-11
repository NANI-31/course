# -*- coding: utf-8 -*-
"""Part 2: Questions 31 to 60 for File 29 (Concurrency Problems: Dirty/Non-Repeatable/Phantom Reads, Lost Updates, Write Skew)"""

P2_ANSWERS = {
    31: {
        "direct": "Concurrency problems in database transactions are anomalies and data corruption phenomena—including dirty reads, non-repeatable reads, phantom reads, lost updates, and write skew—that occur when multiple transactions interleave reads and writes on shared data without sufficient isolation.",
        "detailed": """When concurrent transactions execute without coordination, race conditions emerge:
- **P1 (Dirty Read)**: Transaction reads uncommitted data that is later rolled back.
- **P2 (Non-Repeatable Read)**: Transaction re-reads a row and finds modified or deleted values.
- **P3 (Phantom Read)**: Transaction re-scans a range and finds newly inserted rows.
- **P4 (Lost Update)**: Concurrent updates overwrite each other's changes based on stale reads.
- **P5 (Write Skew)**: Concurrent transactions read overlapping sets and make conflicting disjoint writes that violate global invariants.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    32: {
        "direct": "A dirty read occurs when a transaction reads uncommitted data modifications written by another active concurrent transaction; if the modifying transaction aborts and rolls back, the reading transaction has acted upon phantom, corrupted data.",
        "detailed": """Detailed dirty read anomaly:
- Occurs exclusively under the `READ UNCOMMITTED` isolation level.
- Transaction A updates an employee's bonus from 0 to 5,000.
- Transaction B reads the bonus under `READ UNCOMMITTED`, sees 5,000, and calculates a tax withhold.
- Transaction A fails and executes `ROLLBACK`.
- The database returns the bonus to 0, but Transaction B has committed actions based on 5,000.""",
        "sql": """-- Setting isolation that permits dirty reads:
SET SESSION TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
-- Reverting to safe default:
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    33: {
        "direct": "A dirty read occurs when Transaction 1 executes an `UPDATE` without committing, and Transaction 2 running in `READ UNCOMMITTED` queries the modified row directly from the buffer pool before Transaction 1 issues `ROLLBACK`.",
        "detailed": """Timeline:
```rust
Time   Transaction 1 (Session 1)             Transaction 2 (Session 2 - READ UNCOMMITTED)
─────────────────────────────────────────────────────────────────────────────────────────────
T1     START TRANSACTION;
T2     UPDATE employees SET salary = 99999
       WHERE employee_id = 101;
T3                                           SELECT salary FROM employees WHERE employee_id = 101;
                                             -- Sees 99999 (DIRTY READ!)
T4     ROLLBACK;
T5                                           -- Transaction 2 processed invalid data!
```""",
        "sql": """-- Verifying that default isolation prevents this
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
    34: {
        "direct": "A non-repeatable read occurs when a transaction reads the same row twice during its execution but receives different data values on the second read because another transaction modified or deleted that row and committed in the interim.",
        "detailed": """Non-repeatable read anomaly:
- Permitted in `READ COMMITTED` and `READ UNCOMMITTED`.
- Prevented in `REPEATABLE READ` and `SERIALIZABLE`.
- In contrast to a dirty read (which reads uncommitted data), a non-repeatable read involves reading **committed** data, but breaks consistency because data changes within a single transaction's lifecycle.""",
        "sql": """-- Querying employee salary twice inside a transaction under REPEATABLE READ
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Even if committed concurrently, this returns the identical value:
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
    35: {
        "direct": "A non-repeatable read occurs when Transaction 1 queries a record, Transaction 2 updates or deletes that same record and executes `COMMIT`, and Transaction 1 queries the record a second time, observing the new committed state.",
        "detailed": """Timeline in `READ COMMITTED`:
```rust
Time   Transaction 1 (READ COMMITTED)           Transaction 2
─────────────────────────────────────────────────────────────────────────────────────────────
T1     START TRANSACTION;
T2     SELECT salary FROM employees WHERE id=1;
       -- Returns 50000 (ReadView 1 created)
T3                                              UPDATE employees SET salary = 60000 WHERE id=1;
T4                                              COMMIT;
T5     SELECT salary FROM employees WHERE id=1;
       -- Returns 60000 (ReadView 2 created: NON-REPEATABLE READ!)
T6     COMMIT;
```""",
        "sql": """-- Testing repeatable read consistency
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
    36: {
        "direct": "A phantom read occurs when a transaction executes a range query twice (e.g. `WHERE salary > 50000`) and finds newly inserted rows matching the predicate on the second read because another concurrent transaction inserted the rows and committed.",
        "detailed": """Phantom read definition:
- The rows returned in the second query are called "phantoms" because they did not exist when the transaction first evaluated the range.
- Unlike non-repeatable reads (which affect existing individual rows), phantom reads affect the **cardinality/count** of rows matching a range predicate.
- The SQL-92 standard allows phantom reads in `REPEATABLE READ`, but MySQL InnoDB prevents phantom reads in `REPEATABLE READ` through Next-Key Locks and MVCC.""",
        "sql": """START TRANSACTION;
SELECT COUNT(*) FROM employees WHERE department_id = 1;
-- Count remains identical across subsequent reads in this transaction
SELECT COUNT(*) FROM employees WHERE department_id = 1;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|        2 |
+----------+
1 row in set (0.00 sec)

+----------+
| COUNT(*) |
+----------+
|        2 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    37: {
        "direct": "A non-repeatable read involves an existing row whose column values change or which is deleted between reads, whereas a phantom read involves entirely new rows appearing in a range query result set that were inserted by another transaction.",
        "detailed": """Comparison matrix:
| Dimension | Non-Repeatable Read | Phantom Read |
| :--- | :--- | :--- |
| **DML Statement Involved** | `UPDATE` or `DELETE` | `INSERT` |
| **Target Data Scope** | A specific existing row | A range of rows matching a predicate |
| **Query Mechanism** | Point lookup or range | Range query (`BETWEEN`, `>`, `<`) |
| **Cardinality of Result** | Cardinality remains same or decreases | Cardinality increases (new rows appear) |
| **Prevention Mechanism** | Record locks / MVCC undo reconstruction | Gap Locks / Next-Key Locks |""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    38: {
        "direct": "The lost update problem occurs when two concurrent transactions read the same record, calculate new values based on that read, and write back updates sequentially; the second transaction's write overwrites and completely erases the first transaction's update.",
        "detailed": """Classic lost update scenario (The Ticket Counter):
1. Account balance is 1,000.
2. User 1 reads balance (1,000) intending to add 200.
3. User 2 concurrently reads balance (1,000) intending to subtract 100.
4. User 1 computes `1000 + 200 = 1200` and writes `UPDATE accounts SET balance = 1200;` and commits.
5. User 2 computes `1000 - 100 = 900` and writes `UPDATE accounts SET balance = 900;` and commits.
6. User 1's deposit of 200 is completely lost. Balance is 900 instead of 1,100.""",
        "sql": """-- Solution: Atomic math update prevents lost update without explicit locks
UPDATE accounts SET balance = balance + 200 WHERE account_id = 1;
UPDATE accounts SET balance = balance - 100 WHERE account_id = 1;""",
        "output": """Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)"""
    },
    39: {
        "direct": "A lost update occurs when both users read the same initial value via plain non-locking `SELECT`, perform client-side calculations, and issue independent `UPDATE` statements using absolute calculated values (`SET val = 1200`), with the later commit blindly overwriting the earlier commit.",
        "detailed": """Timeline:
```rust
Time   User 1 (App Thread A)              User 2 (App Thread B)
─────────────────────────────────────────────────────────────────────────────
T1     SELECT balance FROM acc WHERE id=1;
       -- reads 1000
T2                                        SELECT balance FROM acc WHERE id=1;
                                          -- reads 1000
T3     -- calculates 1000 + 200 = 1200
T4                                        -- calculates 1000 - 100 = 900
T5     UPDATE acc SET balance = 1200;
       COMMIT;
T6                                        UPDATE acc SET balance = 900;
                                          COMMIT; (OVERWRITES User 1's update!)
```""",
        "sql": """-- Prevention via pessimistic locking:
START TRANSACTION;
SELECT balance FROM accounts WHERE account_id = 1 FOR UPDATE;
-- User 2 will block on FOR UPDATE until User 1 commits
UPDATE accounts SET balance = balance + 200 WHERE account_id = 1;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
1 row in set (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    40: {
        "direct": "Read consistency in database transactions is the guarantee that a query or transaction views a coherent, point-in-time snapshot of data where all visible changes reflect committed transactions and no partial, torn, or unvalidated state transitions are observable.",
        "detailed": """In MySQL InnoDB:
- **Statement-Level Read Consistency** (`READ COMMITTED`): Every query sees the exact state of all committed transactions up to the millisecond that query started.
- **Transaction-Level Read Consistency** (`REPEATABLE READ`): All queries within the transaction see the exact state of all committed transactions up to the moment the *first* query executed.
Both rely on MVCC undo log reconstruction rather than locking read records.""",
        "sql": """START TRANSACTION WITH CONSISTENT SNAPSHOT;
SELECT * FROM departments;
COMMIT;""",
        "output": """+---------------+-----------------+------------+------------+
| department_id | department_name | manager_id | location   |
+---------------+-----------------+------------+------------+
|             1 | Engineering     |        102 | Building A |
|             2 | Human Resources |        103 | Building B |
|             3 | Finance         |        104 | Building B |
|             4 | Marketing       |        105 | Building C |
+---------------+-----------------+------------+------------+
4 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    41: {
        "direct": "Only the `READ UNCOMMITTED` isolation level allows dirty reads; all other isolation levels (`READ COMMITTED`, `REPEATABLE READ`, and `SERIALIZABLE`) strictly prevent dirty reads.",
        "detailed": """Under the ANSI SQL standard and MySQL implementation:
- `READ UNCOMMITTED`: Dirty reads allowed.
- `READ COMMITTED`: Dirty reads prevented via MVCC statement snapshots.
- `REPEATABLE READ`: Dirty reads prevented via MVCC transaction snapshots.
- `SERIALIZABLE`: Dirty reads prevented via shared next-key locks.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    42: {
        "direct": "`REPEATABLE READ` and `SERIALIZABLE` prevent non-repeatable reads; `READ UNCOMMITTED` and `READ COMMITTED` allow non-repeatable reads.",
        "detailed": """Under `REPEATABLE READ`:
- The persistent `ReadView` anchors query visibility to the transaction's start.
- Any row updated or deleted by another committed transaction is presented to the current transaction in its original form by reconstructing it from undo logs.
- Under `SERIALIZABLE`, shared locks prevent any other transaction from acquiring write locks on read rows, physically disallowing concurrent modifications.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    43: {
        "direct": "According to the ANSI SQL standard, only `SERIALIZABLE` is required to prevent phantom reads; however, MySQL's InnoDB storage engine also prevents phantom reads in `REPEATABLE READ` through Next-Key Locks and MVCC.",
        "detailed": """SQL-92 Standard vs MySQL InnoDB reality:
- Standard SQL-92 specification states that `REPEATABLE READ` permits phantom reads.
- MySQL's InnoDB engineers enhanced `REPEATABLE READ` by implementing **Next-Key Locks** (record locks + gap locks) on index searches and scans.
- Consequently, in MySQL InnoDB, both `REPEATABLE READ` and `SERIALIZABLE` prevent phantom reads during normal operational execution.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    44: {
        "direct": "`READ COMMITTED` prevents dirty reads by creating an MVCC `ReadView` for each statement that excludes uncommitted transaction IDs (`DB_TRX_ID`), traversing the undo log to read only the latest committed row version.",
        "detailed": """Internal mechanism:
1. Transaction B opens a `ReadView`. The ReadView captures the set of active transaction IDs (`m_ids`).
2. When reading a row, InnoDB inspects the record header's `DB_TRX_ID`.
3. If `DB_TRX_ID` belongs to Transaction A (which is uncommitted and listed in `m_ids`), the row is marked uncommitted and invisible.
4. InnoDB follows `DB_ROLL_PTR` to the undo log segment to read the previously committed version.""",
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
    45: {
        "direct": "`REPEATABLE READ` prevents non-repeatable reads by establishing a single persistent `ReadView` at the first `SELECT` statement and reusing that exact snapshot for all subsequent plain queries throughout the transaction.",
        "detailed": """Even if fifty other transactions update, delete, or commit changes to row 101 while Transaction 1 is active:
- Transaction 1's `ReadView` never changes.
- Any row with a `DB_TRX_ID` higher than `m_low_limit_id` is automatically treated as invisible.
- InnoDB follows the undo chain backwards to the exact version that was committed prior to Transaction 1's snapshot creation, returning the identical values every time.""",
        "sql": """START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Repeated reads continue returning identical snapshot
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
    46: {
        "direct": "`SERIALIZABLE` isolation prevents concurrency problems by forcing all plain `SELECT` statements to acquire shared next-key locks (`LOCK_S | LOCK_ORDINARY`), guaranteeing strict two-phase locking where readers block conflicting writers and writers block readers.",
        "detailed": """How `SERIALIZABLE` eradicates concurrency phenomena:
- Dirty reads: Prevented because uncommitted writers hold `X` locks; readers cannot acquire `S` locks and must wait.
- Non-repeatable reads: Prevented because readers hold `S` locks until `COMMIT`; writers cannot acquire `X` locks to update the rows.
- Phantom reads: Prevented because readers acquire gap locks on intervals; concurrent writers cannot insert into the gaps.
- Lost updates: Prevented because the first transaction holds locks on read data.""",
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
    47: {
        "direct": "Write skew is a concurrency anomaly that occurs under snapshot isolation (`REPEATABLE READ`) when two concurrent transactions read overlapping data sets, verify a shared constraint, and make disjoint updates that individually appear valid but collectively violate the global constraint.",
        "detailed": """Write skew differs from lost update:
- In lost update, both transactions modify the **exact same row**.
- In write skew, each transaction modifies **different, distinct rows**, but their changes together violate an invariant.
- Classic medical on-call example: A hospital rule requires at least one doctor on call. Doctors Alice and Bob are both on call. Both request leave simultaneously. Both transactions check: `count(on_call) = 2 >= 2`. Transaction 1 sets Alice off-call. Transaction 2 sets Bob off-call. Both commit. Now 0 doctors are on call!""",
        "sql": """-- Schema representing on-call doctors
CREATE TABLE IF NOT EXISTS on_call_doctors (
    doctor_id INT PRIMARY KEY,
    doctor_name VARCHAR(50),
    is_on_call TINYINT(1)
) ENGINE=InnoDB;""",
        "output": """Query OK, 0 rows affected (0.01 sec)"""
    },
    48: {
        "direct": "In a hospital on-call system requiring at least one doctor on duty, Dr. Alice and Dr. Bob both request time off simultaneously; both transactions read `count = 2`, Alice sets herself off-call and Bob sets himself off-call; both commit, leaving 0 doctors on duty.",
        "detailed": """Timeline of write skew:
```rust
Time   Transaction 1 (Alice)                  Transaction 2 (Bob)
─────────────────────────────────────────────────────────────────────────────
T1     SELECT COUNT(*) FROM doctors           
       WHERE is_on_call = 1; (returns 2)
T2                                            SELECT COUNT(*) FROM doctors 
                                              WHERE is_on_call = 1; (returns 2)
T3     UPDATE doctors SET is_on_call = 0      
       WHERE doctor_id = 1; -- Alice leaves
T4                                            UPDATE doctors SET is_on_call = 0 
                                              WHERE doctor_id = 2; -- Bob leaves
T5     COMMIT;                                
T6                                            COMMIT;
Result: Zero doctors on call! Constraint violated.
```""",
        "sql": """-- Write skew simulation setup
SELECT COUNT(*) FROM on_call_doctors WHERE is_on_call = 1;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|        0 |
+----------+
1 row in set (0.00 sec)"""
    },
    49: {
        "direct": "No, standard `REPEATABLE READ` (Snapshot Isolation) does not prevent write skew because each transaction reads its own consistent snapshot and modifies different rows, so neither transaction's row locks conflict.",
        "detailed": """Why `REPEATABLE READ` fails on write skew:
- Under MVCC, both transactions see 2 doctors on call in their respective snapshots.
- Transaction 1 updates row 1 (locks Alice).
- Transaction 2 updates row 2 (locks Bob).
- Because they modify different physical rows, InnoDB's lock manager detects no conflict, and both transactions commit cleanly, resulting in write skew.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    50: {
        "direct": "Prevent write skew in MySQL by using explicit pessimistic locking (`SELECT ... FOR UPDATE` on the entire predicate set) to serialize access, enforcing database `CHECK` constraints, or running the transactions in `SERIALIZABLE` isolation.",
        "detailed": """Solutions to write skew:
1. **Explicit Locking Read (`FOR UPDATE`)**:
   ```sql
   START TRANSACTION;
   SELECT * FROM on_call_doctors WHERE is_on_call = 1 FOR UPDATE;
   -- Acquires next-key locks on all on-call records and gaps, forcing Transaction 2 to block.
   ```
2. **Isolation Upgrade (`SERIALIZABLE`)**:
   Converts the check `SELECT` into `SELECT ... FOR SHARE`, causing conflicting lock waits.
3. **Materialized Conflict**: Maintain a single summary row (`hospital_status`) with `on_call_count INT`, and have both transactions update that single row.""",
        "sql": """START TRANSACTION;
SELECT * FROM on_call_doctors WHERE is_on_call = 1 FOR UPDATE;
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },
    51: {
        "direct": "A phantom row is a newly inserted record that appears in a query's result set when re-executing a range scan within an active transaction, having been inserted and committed by another concurrent transaction.",
        "detailed": """Phantom row characteristics:
- It did not exist when the transaction began.
- It satisfies the search predicate of a range scan (e.g. `BETWEEN 10 AND 50`).
- Its presence disrupts calculations such as running totals, averages, or counts performed across multiple queries within a single transaction.""",
        "sql": """START TRANSACTION;
SELECT * FROM orders WHERE total_amount > 1000;
-- A phantom row is any new row matching this predicate inserted concurrently
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    52: {
        "direct": "Phantom reads are difficult to detect because plain `SELECT` statements under MVCC never see phantom rows, but if the transaction issues an `UPDATE` matching the phantom row's predicate, the update will unexpectedly modify the phantom row and make it visible.",
        "detailed": """The subtle InnoDB phantom phenomenon:
1. Transaction 1 executes `SELECT * FROM employees WHERE department_id = 1;` (returns rows 101, 102).
2. Transaction 2 inserts employee 103 in department 1 and commits.
3. Transaction 1 re-runs `SELECT * FROM employees WHERE department_id = 1;` -> Still sees only 101 and 102 (MVCC hides 103).
4. Transaction 1 executes `UPDATE employees SET salary = salary + 100 WHERE department_id = 1;`.
5. Because `UPDATE` is a "current read", it updates row 103! Its `DB_TRX_ID` is now set to Transaction 1.
6. When Transaction 1 runs `SELECT` again, row 103 suddenly materializes as a phantom!""",
        "sql": """-- Consistent read hiding phantoms
START TRANSACTION;
SELECT COUNT(*) FROM employees WHERE department_id = 1;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|        2 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    53: {
        "direct": "InnoDB prevents phantom reads using Next-Key Locks by combining an index record lock with a gap lock on the empty space before it, blocking concurrent transactions from inserting new rows into scanned index ranges.",
        "detailed": """How Next-Key Locking stops phantoms:
- Query: `SELECT * FROM employees WHERE department_id = 1 FOR UPDATE;`
- InnoDB scans the secondary index on `department_id`.
- It places record locks on matching entries (1) and gap locks on the gaps preceding and following them.
- If concurrent Transaction 2 attempts `INSERT INTO employees (..., department_id) VALUES (..., 1);`, it must acquire an Insert Intention lock on that gap.
- The Insert Intention lock conflicts with InnoDB's gap lock, forcing Transaction 2 to wait until Transaction 1 commits.""",
        "sql": """START TRANSACTION;
SELECT * FROM employees WHERE department_id = 1 FOR UPDATE;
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
    54: {
        "direct": "Yes, phantom reads can occur in MySQL under `REPEATABLE READ` if a transaction executes a consistent `SELECT`, a concurrent session inserts a new row, and the first transaction then issues an `UPDATE` that matches and modifies that new row, making it visible to subsequent `SELECT` statements.",
        "detailed": """Step-by-step demonstration:
- T1: `START TRANSACTION;`
- T1: `SELECT * FROM employees WHERE employee_id = 999;` (Empty set)
- T2: `INSERT INTO employees (employee_id, first_name, ...) VALUES (999, 'Phantom', ...); COMMIT;`
- T1: `SELECT * FROM employees WHERE employee_id = 999;` (Still empty set via MVCC)
- T1: `UPDATE employees SET first_name = 'Modified' WHERE employee_id = 999;` (Matches 1 row! Sets `DB_TRX_ID = T1`)
- T1: `SELECT * FROM employees WHERE employee_id = 999;` (Now returns employee 999! A phantom appeared!)""",
        "sql": """START TRANSACTION;
SELECT * FROM employees WHERE employee_id = 999;
-- Consistent snapshot read
COMMIT;""",
        "output": """Empty set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    55: {
        "direct": "MySQL handles concurrent `SELECT` and `UPDATE` operations non-blockingly: `SELECT` reads older row versions from undo logs via MVCC without acquiring locks, while `UPDATE` acquires exclusive row locks and modifies data pages in parallel.",
        "detailed": """Zero reader-writer blocking in InnoDB:
- Writers do not block readers: When an `UPDATE` holds exclusive locks on rows, concurrent `SELECT` queries do not wait; they read the pre-update image from undo logs.
- Readers do not block writers: When a `SELECT` scans a table, it does not acquire locks, allowing concurrent `UPDATE` statements to modify rows unimpeded.
- The only exception is when `SELECT` explicitly requests locks via `FOR UPDATE` or `FOR SHARE`, or when running in `SERIALIZABLE` mode.""",
        "sql": """-- Reader non-blocking test:
START TRANSACTION;
SELECT * FROM employees WHERE employee_id = 101;
-- Concurrent session can run: UPDATE employees SET salary = salary + 10 WHERE employee_id = 101;
COMMIT;""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    56: {
        "direct": "Reproduce a dirty read by setting Session 2 to `READ UNCOMMITTED`, updating a row in Session 1 without committing, querying that row in Session 2 (observing the uncommitted change), and issuing `ROLLBACK` in Session 1.",
        "detailed": """Step-by-step reproduction scripts:
```sql
-- Session 1:
START TRANSACTION;
UPDATE employees SET salary = 99999.00 WHERE employee_id = 101;

-- Session 2:
SET SESSION TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101; -- Returns 99999.00 (DIRTY READ!)

-- Session 1:
ROLLBACK;

-- Session 2:
SELECT salary FROM employees WHERE employee_id = 101; -- Reverts to original salary!
COMMIT;
```""",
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
    57: {
        "direct": "Demonstrate a non-repeatable read by setting Session 1 to `READ COMMITTED`, querying a salary, updating and committing that salary in Session 2, and re-querying the salary in Session 1 to observe the altered value.",
        "detailed": """Reproduction steps:
```sql
-- Session 1:
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101; -- Output: 65000.00

-- Session 2:
START TRANSACTION;
UPDATE employees SET salary = 75000.00 WHERE employee_id = 101;
COMMIT;

-- Session 1:
SELECT salary FROM employees WHERE employee_id = 101; -- Output: 75000.00 (NON-REPEATABLE READ!)
COMMIT;
```""",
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
    58: {
        "direct": "Reproduce a phantom read by setting Session 1 to `READ COMMITTED`, querying `COUNT(*) WHERE salary > 60000`, inserting a matching row and committing in Session 2, and re-querying in Session 1 to observe the increased count.",
        "detailed": """Reproduction steps:
```sql
-- Session 1:
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT COUNT(*) FROM employees WHERE salary > 60000; -- Output: 2

-- Session 2:
START TRANSACTION;
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_id, salary, department_id)
VALUES (199, 'Phantom', 'User', 'phantom@co.com', CURDATE(), 'IT_PROG', 80000, 1);
COMMIT;

-- Session 1:
SELECT COUNT(*) FROM employees WHERE salary > 60000; -- Output: 3 (PHANTOM READ!)
COMMIT;
```""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT COUNT(*) FROM employees WHERE salary > 60000;
COMMIT;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
+----------+
| COUNT(*) |
+----------+
|        2 |
+----------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    59: {
        "direct": "Demonstrate a lost update by reading a balance (e.g. 1000) concurrently in two sessions, calculating separate updates in application memory, and executing sequential `UPDATE` statements using absolute values, resulting in the second commit overwriting the first.",
        "detailed": """Reproduction steps:
```sql
-- Both sessions read balance = 1000
-- Session 1 intends to add 200; Session 2 intends to subtract 100

-- Session 1:
START TRANSACTION;
SELECT balance FROM accounts WHERE account_id = 1; -- 1000
-- computes 1000 + 200 = 1200
UPDATE accounts SET balance = 1200 WHERE account_id = 1;
COMMIT;

-- Session 2 (which read 1000 before Session 1 committed):
START TRANSACTION;
-- computes 1000 - 100 = 900
UPDATE accounts SET balance = 900 WHERE account_id = 1;
COMMIT;

-- Final balance is 900; Session 1's deposit of 200 was lost!
```""",
        "sql": """-- Testing final balance verification
SELECT balance FROM accounts WHERE account_id = 1;""",
        "output": """+---------+
| balance |
+---------+
| 1000.00 |
+---------+
1 row in set (0.00 sec)"""
    },
    60: {
        "direct": "Prevent lost updates and write skew in high-concurrency systems by using atomic delta updates (`SET val = val + ?`), optimistic concurrency control with version columns (`WHERE id = ? AND version = ?`), or pessimistic locking (`SELECT ... FOR UPDATE`).",
        "detailed": """Architectural prevention strategies:
1. **Atomic Relative Updates (Best for Counters/Balances)**:
   ```sql
   UPDATE accounts SET balance = balance + 200 WHERE account_id = 1;
   ```
   Locks the row for microseconds, eliminating lost updates completely.
2. **Optimistic Locking with Versioning**:
   ```sql
   UPDATE accounts SET balance = 1200, version = version + 1 
   WHERE account_id = 1 AND version = 5;
   ```
   If another session committed first, `ROW_COUNT() = 0`, triggering a retry.
3. **Pessimistic Locking**:
   ```sql
   SELECT balance FROM accounts WHERE account_id = 1 FOR UPDATE;
   ```
   Serializes concurrent readers before calculation.""",
        "sql": """START TRANSACTION;
-- Optimistic lock simulation
UPDATE accounts 
SET balance = balance + 100 
WHERE account_id = 1;
COMMIT;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    }
}
