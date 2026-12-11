# -*- coding: utf-8 -*-
"""Part 3: Questions 61 to 100 for File 29 (MVCC Mechanics, ReadViews, Undo Chains, Purge & Banking Architecture)"""

P3_ANSWERS = {
    61: {
        "direct": "Multi-Version Concurrency Control (MVCC) is a database concurrency mechanism that maintains multiple historical versions of data rows using undo logs, allowing queries to read point-in-time consistent snapshots without acquiring shared locks or blocking concurrent writes.",
        "detailed": """In traditional lock-based concurrency control (e.g. strict 2PL), readers acquire shared locks and writers acquire exclusive locks, meaning readers block writers and writers block readers. 
MVCC decouples read operations from write locks:
- When a row is modified, the previous version is written to an undo log segment.
- Reading transactions read from an in-memory snapshot (`ReadView`) that filters rows based on transaction visibility.
- Concurrency increases exponentially because readers and writers operate in parallel at memory bus speeds.""",
        "sql": """-- Querying active MVCC transactions
SELECT trx_id, trx_state, trx_started FROM information_schema.innodb_trx;""",
        "output": """Empty set (0.00 sec)"""
    },
    62: {
        "direct": "MVCC is used in relational databases to eliminate read-write contention, maximizing concurrent query throughput by ensuring that long read queries do not block write transactions and writes do not block readers.",
        "detailed": """Without MVCC, a report scanning 1,000,000 rows would hold shared locks on every record, halting all customer checkouts and updates across those tables for minutes. With MVCC, the analytical report reads a stable snapshot from undo logs while OLTP transactions modify the live pages in the buffer pool concurrently without pause.""",
        "sql": """START TRANSACTION WITH CONSISTENT SNAPSHOT;
SELECT COUNT(*) FROM orders;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    63: {
        "direct": "MVCC improves concurrency by converting read operations from lock-acquiring, blocking operations into lock-free in-memory snapshot evaluations, eliminating lock waits between readers and writers.",
        "detailed": """Scalability gains:
- In lock-based engines, throughput collapses under mixed read/write loads due to lock manager queue contention.
- In MVCC engines like InnoDB, read concurrency scales linearly with CPU cores and buffer pool memory bandwidth.
- Readers execute at native memory read speeds without touching the lock table.""",
        "sql": """SHOW GLOBAL STATUS LIKE 'Innodb_rows_read';""",
        "output": """+------------------+-------+
| Variable_name    | Value |
+------------------+-------+
| Innodb_rows_read | 95420 |
+------------------+-------+
1 row in set (0.00 sec)"""
    },
    64: {
        "direct": "MVCC allows readers and writers to work simultaneously by directing writers to update the physical clustered index page while appending the old row image to the undo log, and directing readers to follow undo log pointers to reconstruct the pre-update version.",
        "detailed": """Concurrency mechanics:
- Writer modifies clustered index record on page in buffer pool.
- Writer sets `DB_TRX_ID = current_trx` and `DB_ROLL_PTR = undo_page_address`.
- Reader inspects `DB_TRX_ID` and determines the record is uncommitted or too new for its `ReadView`.
- Reader follows `DB_ROLL_PTR` to the undo log and reads the clean committed image.
- Both execute simultaneously with zero lock waits.""",
        "sql": """START TRANSACTION;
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
    65: {
        "direct": "A row version in MVCC is an immutable representation of a table record at a specific point in time, stored either as the live clustered index record or as an undo log record containing prior column values and transaction metadata.",
        "detailed": """Row versions form a linked list:
`Live Index Record (DB_TRX_ID: 200)` ──► `Undo Version 1 (DB_TRX_ID: 150)` ──► `Undo Version 2 (DB_TRX_ID: 100)`
Each undo record stores only the delta (modified columns) for updates, or the full row image for deletes, minimizing storage overhead.""",
        "sql": """SELECT employee_id, first_name, salary FROM employees WHERE employee_id = 101;""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)"""
    },
    66: {
        "direct": "A ReadView in InnoDB is an in-memory data structure created when a transaction executes a consistent read, capturing the state of active transactions at that moment to determine which historical row versions are visible to the query.",
        "detailed": """Internal structure of `ReadView`:
- `m_low_limit_id`: The highest transaction ID allocated + 1. Any record with `DB_TRX_ID >= m_low_limit_id` was modified after the ReadView was taken and is invisible.
- `m_up_limit_id`: The lowest active transaction ID. Any record with `DB_TRX_ID < m_up_limit_id` was committed before the ReadView and is visible.
- `m_ids`: Array of transaction IDs that were active (uncommitted) when the ReadView was created. Any `DB_TRX_ID` in this array is invisible.
- `m_creator_trx_id`: The ID of the transaction that created this ReadView (modifications made by the creator are always visible to itself).""",
        "sql": """START TRANSACTION WITH CONSISTENT SNAPSHOT;
SELECT COUNT(*) FROM employees;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    67: {
        "direct": "A consistent read in MySQL is a query execution mode where InnoDB presents a point-in-time snapshot of the database using MVCC, completely without acquiring shared row locks and without blocking concurrent write operations.",
        "detailed": """Consistent read properties:
- Default execution mode for plain `SELECT` queries under `READ COMMITTED` and `REPEATABLE READ`.
- Ignores locks held by other transactions on the requested rows.
- If a queried row is locked by an active `UPDATE`, consistent read does not wait; it reconstructs the committed image from undo logs.""",
        "sql": """START TRANSACTION;
SELECT * FROM departments WHERE department_id = 1;
COMMIT;""",
        "output": """+---------------+-----------------+------------+------------+
| department_id | department_name | manager_id | location   |
+---------------+-----------------+------------+------------+
|             1 | Engineering     |        102 | Building A |
+---------------+-----------------+------------+------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    68: {
        "direct": "A snapshot read is synonymous with a consistent read; it is a query that reads data from an MVCC snapshot established at statement start or transaction start, reading historical committed states without locking records.",
        "detailed": """Contrast with Current Read:
- **Snapshot Read**: Plain `SELECT`. Reads historical data visible to the `ReadView`. Zero locks.
- **Current Read**: `SELECT ... FOR UPDATE`, `SELECT ... FOR SHARE`, `UPDATE`, `DELETE`, `INSERT`. Reads the latest physical version in the buffer pool and acquires row/gap locks.""",
        "sql": """-- Snapshot read:
SELECT salary FROM employees WHERE employee_id = 101;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)"""
    },
    69: {
        "direct": "MVCC is the underlying engine mechanism that powers transaction isolation in MySQL; isolation levels dictate how frequently MVCC `ReadViews` are created and refreshed.",
        "detailed": """Mapping MVCC to Isolation Levels:
- `READ UNCOMMITTED`: MVCC is bypassed; queries read latest dirty pages directly.
- `READ COMMITTED`: Fresh `ReadView` created for every single statement.
- `REPEATABLE READ`: Single persistent `ReadView` created at transaction start and preserved across all queries.
- `SERIALIZABLE`: MVCC is bypassed for reads; queries acquire shared next-key locks.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    70: {
        "direct": "InnoDB is the primary MySQL storage engine that supports MVCC; legacy engines like MyISAM and MEMORY do not support MVCC and rely on table-level locking.",
        "detailed": """In MySQL 8.4 LTS, all relational user tables should reside in InnoDB. Other engines:
- MyISAM: No MVCC, table locking only.
- MEMORY: No MVCC, table locking only.
- NDB Cluster: Implements distributed concurrency control.
- RocksDB (MyRocks): Alternative LSM-tree engine supporting MVCC via sequence numbers.""",
        "sql": """SELECT ENGINE, TRANSACTIONS, SAVEPOINTS 
FROM information_schema.ENGINES 
WHERE ENGINE = 'InnoDB';""",
        "output": """+--------+--------------+------------+
| ENGINE | TRANSACTIONS | SAVEPOINTS |
+--------+--------------+------------+
| InnoDB | YES          | YES        |
+--------+--------------+------------+
1 row in set (0.00 sec)"""
    },
    71: {
        "direct": "InnoDB implements MVCC internally by embedding two hidden system fields (`DB_TRX_ID` and `DB_ROLL_PTR`) in every clustered index record, maintaining undo log segments in undo tablespaces, and evaluating in-memory `ReadViews` during query execution.",
        "detailed": """Clustered index physical layout:
`[User Columns] | [DB_TRX_ID (6 bytes)] | [DB_ROLL_PTR (7 bytes)]`
- `DB_TRX_ID`: Indicates the transaction ID of the last statement that inserted or updated the row.
- `DB_ROLL_PTR`: Address pointer to the undo log record containing the prior column values.
- Secondary indexes do not contain `DB_ROLL_PTR` or `DB_TRX_ID`; when a secondary index is scanned, InnoDB evaluates the secondary record's page `PAGE_MAX_TRX_ID`. If it is older than the `ReadView`, it reads directly; otherwise, it navigates to the clustered index record.""",
        "sql": """SHOW VARIABLES LIKE 'innodb_undo_tablespaces';""",
        "output": """+-------------------------+-------+
| Variable_name           | Value |
+-------------------------+-------+
| innodb_undo_tablespaces | 2     |
+-------------------------+-------+
1 row in set (0.00 sec)"""
    },
    72: {
        "direct": "Undo logs in MVCC serve as the historical version store; they preserve older versions of modified rows, allowing reading transactions to reconstruct previous states that match their active `ReadView`.",
        "detailed": """Dual role of Undo Logs:
1. **Transaction Rollback**: If an active transaction aborts, undo logs contain the inverse operations needed to restore pre-transaction state.
2. **MVCC Snapshot Construction**: While transactions modify live clustered index pages, undo logs maintain the chain of previous row states, enabling non-locking consistent reads for concurrent sessions.""",
        "sql": """SELECT name, count FROM information_schema.innodb_metrics WHERE name = 'trx_rseg_history_len';""",
        "output": """+----------------------+-------+
| name                 | count |
+----------------------+-------+
| trx_rseg_history_len |    20 |
+----------------------+-------+
1 row in set (0.00 sec)"""
    },
    73: {
        "direct": "InnoDB uses undo logs to maintain row versions by writing an undo record containing the pre-image before modifying any clustered index record, and updating the row's `DB_ROLL_PTR` to point to this new undo record, forming a linked version chain.",
        "detailed": """Linked list construction:
1. Row inserted by Trx 100: Clustered record has `DB_TRX_ID = 100`, `DB_ROLL_PTR = NULL`.
2. Row updated by Trx 150: Undo record created with Trx 100 values. Clustered record updated with new values, `DB_TRX_ID = 150`, `DB_ROLL_PTR = &undo_trx_100`.
3. Row updated by Trx 200: New undo record created with Trx 150 values pointing to `undo_trx_100`. Clustered record has `DB_TRX_ID = 200`, `DB_ROLL_PTR = &undo_trx_150`.""",
        "sql": """SELECT employee_id, first_name, salary FROM employees WHERE employee_id = 101;""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)"""
    },
    74: {
        "direct": "Redo logs record physical byte changes to pages for crash recovery and Durability (rolling forward committed changes), whereas undo logs record logical row before-images for Atomicity and MVCC (rolling back transactions and serving historical reads).",
        "detailed": """Comparison matrix:
| Dimension | Redo Log | Undo Log |
| :--- | :--- | :--- |
| **ACID Pillar** | Durability (D) | Atomicity (A) & Isolation (I) |
| **Content** | Physical byte-level page diffs | Logical row data (before-images) |
| **Storage Location** | `#innodb_redo` circular buffer files | Undo tablespaces (`undo_001`, `undo_002`) |
| **Crash Recovery Role**| Roll forward (replay committed changes) | Roll back (abort uncommitted active transactions)|
| **MVCC Role** | None | Constructs historical snapshots for `ReadViews` |""",
        "sql": """SHOW VARIABLES LIKE 'innodb_redo_log_capacity';""",
        "output": """+----------------------------+-----------+
| Variable_name              | Value     |
+----------------------------+-----------+
| innodb_redo_log_capacity   | 104857600 |
+----------------------------+-----------+
1 row in set (0.00 sec)"""
    },
    75: {
        "direct": "InnoDB determines which row version to read by comparing the record's `DB_TRX_ID` against the querying transaction's `ReadView`: if `DB_TRX_ID` is visible, it reads the row directly; if invisible, it traverses `DB_ROLL_PTR` backwards through undo logs until it finds a visible version.",
        "detailed": """Visibility Decision Algorithm:
1. If `DB_TRX_ID == m_creator_trx_id`: Visible (own changes).
2. If `DB_TRX_ID < m_up_limit_id`: Visible (committed before ReadView creation).
3. If `DB_TRX_ID >= m_low_limit_id`: Invisible (started after ReadView creation).
4. If `m_up_limit_id <= DB_TRX_ID < m_low_limit_id`:
   - If `DB_TRX_ID` is in `m_ids`: Invisible (active/uncommitted at ReadView creation).
   - If `DB_TRX_ID` is NOT in `m_ids`: Visible (committed before ReadView creation).
5. If invisible, follow `DB_ROLL_PTR` to older version and repeat test.""",
        "sql": """START TRANSACTION;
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
    76: {
        "direct": "A transaction ID (`trx_id`) in InnoDB is a monotonically increasing 64-bit unsigned integer assigned to every transaction that performs data modifications (`INSERT`, `UPDATE`, `DELETE`), stamped into row headers to track version history.",
        "detailed": """Transaction ID allocation rules:
- Read-only transactions that execute only plain `SELECT` statements are not allocated a read-write `trx_id`; they use a dummy transaction pointer to avoid mutex contention.
- The global transaction counter (`trx_sys->max_trx_id`) increments by 1 for each modifying transaction.
- When a transaction modifies a row, its `trx_id` is written into the 6-byte `DB_TRX_ID` column of the clustered index record.""",
        "sql": """START TRANSACTION;
UPDATE employees SET salary = salary WHERE employee_id = 101;
SELECT trx_id, trx_state FROM information_schema.innodb_trx WHERE trx_mysql_thread_id = CONNECTION_ID();
COMMIT;""",
        "output": """+-----------------+-----------+
| trx_id          | trx_state |
+-----------------+-----------+
| 284920485920550 | RUNNING   |
+-----------------+-----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.01 sec)"""
    },
    77: {
        "direct": "`DB_TRX_ID` (6 bytes) stores the transaction ID that last modified the row, and `DB_ROLL_PTR` (7 bytes) stores a pointer to the undo log record containing the prior version of the row, enabling MVCC reconstruction and rollback.",
        "detailed": """Hidden columns anatomy:
- `DB_TRX_ID`: Identifies the creating/updating transaction. Evaluated against `ReadViews` for visibility.
- `DB_ROLL_PTR`: A 7-byte pointer comprising:
  - Is-insert flag (1 bit)
  - Rollback segment ID (7 bits)
  - Page number (32 bits)
  - Byte offset within undo page (16 bits)
Together, these two hidden columns enable zero-overhead point-in-time reconstruction.""",
        "sql": """SELECT employee_id, first_name FROM employees WHERE employee_id = 101;""",
        "output": """+-------------+------------+
| employee_id | first_name |
+-------------+------------+
|         101 | John       |
+-------------+------------+
1 row in set (0.00 sec)"""
    },
    78: {
        "direct": "A ReadView determines transaction visibility using four boundary parameters: `m_up_limit_id` (all IDs below are visible), `m_low_limit_id` (all IDs above or equal are invisible), `m_ids` (active uncommitted IDs in between that are invisible), and `m_creator_trx_id` (always visible).",
        "detailed": """Boundary diagram:
```rust
   Visible (Committed)      │       Active / Mixed State         │ Invisible (Future)
                            │                                    │
────────────────────────────┼────────────────────────────────────┼─────────────────────►
           trx_id < m_up_limit_id        m_ids (Active: Invisible)       trx_id >= m_low_limit_id
                                   Non-m_ids (Committed: Visible)
```
This enables constant-time or logarithmic array search to resolve visibility.""",
        "sql": """START TRANSACTION WITH CONSISTENT SNAPSHOT;
SELECT COUNT(*) FROM departments;
COMMIT;""",
        "output": """+----------+
| COUNT(*) |
+----------+
|        4 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    79: {
        "direct": "A consistent read reads an older committed row version from an MVCC snapshot without acquiring locks, whereas a current read (`SELECT ... FOR UPDATE`, `UPDATE`, `DELETE`) reads the latest physical row version and acquires row/gap locks.",
        "detailed": """Key differences:
| Dimension | Consistent Read | Current Read |
| :--- | :--- | :--- |
| **SQL Syntax** | Plain `SELECT` | `SELECT ... FOR UPDATE / FOR SHARE`, `UPDATE`, `DELETE` |
| **Target Version** | Snapshot version matching `ReadView` | Latest physical version committed or uncommitted by self |
| **Locks Acquired** | None | Record, Gap, or Next-Key locks |
| **Concurrency Impact**| Never blocks writers; never blocked | May wait on existing locks or block others |""",
        "sql": """START TRANSACTION;
-- Consistent read:
SELECT salary FROM employees WHERE employee_id = 101;
-- Current read:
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
    80: {
        "direct": "Under `REPEATABLE READ`, MVCC creates a single `ReadView` during the first read query and reuses it for the entire transaction lifecycle, ensuring that all subsequent plain `SELECT` statements read from the identical point-in-time snapshot.",
        "detailed": """Even if fifty concurrent transactions commit modifications or deletions to rows read by this transaction:
- The `ReadView` remains frozen at the moment of the first read.
- Any row updated by another transaction has a `DB_TRX_ID` higher than the `ReadView` limits.
- InnoDB traverses the `DB_ROLL_PTR` undo chain back to the version that was active when the transaction opened its `ReadView`.""",
        "sql": """START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Repeated reads yield identical salary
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
    81: {
        "direct": "Under `READ COMMITTED`, MVCC generates a fresh `ReadView` for each individual `SELECT` statement, ensuring that each query sees all changes committed up to the millisecond that query began.",
        "detailed": """Statement-level MVCC:
- If Transaction A runs `SELECT` at 10:00:01, it sees data committed before 10:00:01.
- If Transaction B commits at 10:00:02, and Transaction A runs another `SELECT` at 10:00:03, Transaction A creates a new `ReadView` and immediately observes Transaction B's committed changes.
- Undo log segments can be purged much faster because `ReadViews` do not remain open long.""",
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
    82: {
        "direct": "A statement-level snapshot (`READ COMMITTED`) is created and destroyed with each SQL query, reflecting newly committed data between queries, whereas a transaction-level snapshot (`REPEATABLE READ`) persists across the entire transaction, guaranteeing identical read results.",
        "detailed": """Comparison matrix:
| Dimension | Statement-Level Snapshot (`RC`) | Transaction-Level Snapshot (`RR`) |
| :--- | :--- | :--- |
| **Creation Event** | Each individual `SELECT` | First `SELECT` in transaction |
| **Destruction Event** | End of statement execution | `COMMIT` or `ROLLBACK` of transaction |
| **Non-Repeatable Reads** | Permitted | Prevented |
| **Impact on Undo Purge** | Minimal (undo freed quickly) | Significant if transaction is long-running |""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    83: {
        "direct": "Under `REPEATABLE READ`, a `ReadView` is created lazily when the transaction executes its very first plain `SELECT` statement, or immediately at transaction start if `START TRANSACTION WITH CONSISTENT SNAPSHOT;` is used.",
        "detailed": """Lazy vs Immediate Snapshot creation:
- `START TRANSACTION;`: Does not create a `ReadView` immediately. If you run a `SELECT` 5 minutes later, the snapshot is taken at that 5-minute mark.
- `START TRANSACTION WITH CONSISTENT SNAPSHOT;`: Instantiates the `ReadView` immediately upon statement execution, locking in the snapshot horizon at time T0.""",
        "sql": """-- Immediate consistent snapshot creation
START TRANSACTION WITH CONSISTENT SNAPSHOT;
SELECT COUNT(*) FROM orders;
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
    84: {
        "direct": "Under `READ COMMITTED`, a `ReadView` is created at the exact moment each individual `SELECT` statement begins execution and is discarded immediately after that statement finishes delivering rows.",
        "detailed": """Because every statement gets an isolated `ReadView`:
- `START TRANSACTION WITH CONSISTENT SNAPSHOT` has no effect in `READ COMMITTED` (MySQL silently ignores the modifier).
- Each statement sees a slightly newer horizon if concurrent transactions committed in between.""",
        "sql": """SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT COUNT(*) FROM orders; -- ReadView 1
SELECT COUNT(*) FROM orders; -- ReadView 2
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
+----------+
| COUNT(*) |
+----------+
|       10 |
+----------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    85: {
        "direct": "Ordinary `SELECT` statements do not block `UPDATE` statements because `SELECT` performs a non-locking MVCC consistent read, while `UPDATE` operates directly on clustered index records and acquires exclusive locks without waiting for snapshot readers.",
        "detailed": """Decoupling of read and write locks:
- In strict lock-based engines, `SELECT` acquires shared locks that block `UPDATE` statements.
- In InnoDB, `SELECT` does not register any entry in the lock manager.
- Therefore, a writer executing an `UPDATE` does not observe any conflicting locks held by readers and proceeds instantly.""",
        "sql": """START TRANSACTION;
SELECT salary FROM employees WHERE employee_id = 101;
-- Concurrent UPDATE statements execute without blocking!
COMMIT;""",
        "output": """+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    86: {
        "direct": "Snapshot Isolation is a formal theoretical concurrency control model where a transaction observes a committed point-in-time snapshot of the database and aborts if its writes conflict with concurrent commits; MVCC is the specific implementation technique used by InnoDB to provide snapshot isolation semantics.",
        "detailed": """Theoretical relationship:
- **Snapshot Isolation (SI)**: Academic concurrency model formalized by Berenson et al. (1995). Guarantees that transactions see consistent snapshots and prevents dirty, non-repeatable, and phantom reads, but is susceptible to write skew.
- **MVCC**: The physical data structures (undo logs, roll pointers, ReadViews) that engines use to realize Snapshot Isolation in practice.""",
        "sql": """SELECT @@transaction_isolation;""",
        "output": """+-------------------------+
| @@transaction_isolation |
+-------------------------+
| REPEATABLE-READ         |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    87: {
        "direct": "Snapshot isolation allows concurrent transactions to read point-in-time snapshots without locking, but allows write skew anomalies, whereas serializable isolation strictly enforces an execution schedule equivalent to sequential execution, preventing write skew through locking or serial validation.",
        "detailed": """Comparison summary:
- **Snapshot Isolation (`REPEATABLE READ`)**: High throughput, readers never block writers, but disjoint writes based on overlapping reads (write skew) can violate global business constraints.
- **Serializable Isolation (`SERIALIZABLE`)**: Completely eliminates write skew by converting reads into shared locks (`SELECT ... FOR SHARE`), preventing concurrent transactions from altering read predicates.""",
        "sql": """-- Serializable mode check
SET SESSION TRANSACTION ISOLATION LEVEL SERIALIZABLE;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    88: {
        "direct": "When another transaction modifies the same row, InnoDB handles consistent reads by following the modified record's `DB_ROLL_PTR` into the undo tablespace, reconstructing and returning the row image that matches the reader's `ReadView`.",
        "detailed": """Reconstruction process:
1. Reader accesses clustered index record in buffer pool.
2. Reader inspects `DB_TRX_ID` and detects that it belongs to an uncommitted or newer transaction.
3. Reader reads the undo log record addressed by `DB_ROLL_PTR`.
4. It applies the before-image delta in memory to reconstruct the prior version.
5. If that prior version is also invisible, it continues following older roll pointers until a visible version is reached.""",
        "sql": """START TRANSACTION;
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
    89: {
        "direct": "When a transaction reads a row updated but uncommitted by another transaction, InnoDB determines that `DB_TRX_ID` is uncommitted via its `ReadView`, follows `DB_ROLL_PTR` to the undo log, and returns the pre-update committed version, preventing a dirty read.",
        "detailed": """The uncommitted update in the clustered index record is completely ignored by consistent readers. The reader experiences zero lock delay and views the row exactly as it existed before the modifying transaction started.""",
        "sql": """START TRANSACTION;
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
    90: {
        "direct": "InnoDB reconstructs an older row version by copying the current clustered index record into a private thread buffer, reading the undo log record referenced by `DB_ROLL_PTR`, and applying the undo log's before-image column deltas in reverse chronological order.",
        "detailed": """Step-by-step reconstruction:
1. Copy current clustered index record from buffer pool page into thread memory.
2. Dereference `DB_ROLL_PTR` to load the corresponding undo log page.
3. Parse the undo record: restore old values for columns that were modified by that transaction.
4. Update thread record's `DB_TRX_ID` and `DB_ROLL_PTR` to the older transaction values stored in the undo record.
5. Test visibility against `ReadView`. If visible, return row; if not, repeat step 2.""",
        "sql": """SELECT * FROM employees WHERE employee_id = 101;""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
1 row in set (0.00 sec)"""
    },
    91: {
        "direct": "An undo log chain is a singly-linked list of historical undo records for a single row connected via `DB_ROLL_PTR` references; InnoDB traverses this chain backwards to reconstruct point-in-time row states for older transactions.",
        "detailed": """Chain structure:
```rust
Clustered Record ──► [Undo Record v3 (Trx 300)]
                           │
                           ▼ DB_ROLL_PTR
                     [Undo Record v2 (Trx 200)]
                           │
                           ▼ DB_ROLL_PTR
                     [Undo Record v1 (Trx 100)] ──► NULL
```
If a row has been updated 1,000 times while a long-running transaction remains open, readers must traverse 1,000 undo records to view the original state, causing severe CPU and I/O degradation.""",
        "sql": """SELECT name, count FROM information_schema.innodb_metrics WHERE name = 'trx_undo_history_len';""",
        "output": """+-----------------------+-------+
| name                  | count |
+-----------------------+-------+
| trx_undo_history_len  |    18 |
+-----------------------+-------+
1 row in set (0.00 sec)"""
    },
    92: {
        "direct": "The history list in InnoDB is a list of undo log segments from committed transactions awaiting background reclamation by purge threads once all older `ReadViews` that might require them have closed.",
        "detailed": """History list mechanics:
- When a transaction commits, its undo log segment is appended to the undo tablespace history list.
- The `History list length` reported in `SHOW ENGINE INNODB STATUS` indicates how many committed transactions have undo pages waiting to be purged.
- If a long-running transaction remains active, the history list cannot be trimmed, causing tablespace bloat and memory pressure.""",
        "sql": """SELECT count AS history_list_len 
FROM information_schema.innodb_metrics 
WHERE name = 'trx_rseg_history_len';""",
        "output": """+------------------+
| history_list_len |
+------------------+
|               22 |
+------------------+
1 row in set (0.00 sec)"""
    },
    93: {
        "direct": "Purge in InnoDB is an asynchronous background process that physically deletes obsolete undo log records and removes delete-marked clustered index records once they are no longer visible to any active transaction's `ReadView`.",
        "detailed": """Why purge is critical:
1. **Reclaiming Disk Space**: Freeing undo pages in undo tablespaces prevents disk exhaustion.
2. **Physical Garbage Collection**: When a row is deleted (`DELETE`), InnoDB only marks it as "delete-marked". The purge thread physically removes the delete-marked record and reorganizes index leaf pages.
3. **Performance Maintenance**: Keeping undo chains short ensures that MVCC version lookups remain O(1) rather than O(N).""",
        "sql": """SHOW VARIABLES LIKE 'innodb_purge_threads';""",
        "output": """+----------------------+-------+
| Variable_name        | Value |
+----------------------+-------+
| innodb_purge_threads | 4     |
+----------------------+-------+
1 row in set (0.00 sec)"""
    },
    94: {
        "direct": "Long-running transactions prevent InnoDB purge threads from reclaiming undo logs for any transaction committed after the long-running transaction started, causing massive undo tablespace bloat, buffer pool pollution, and query slowdowns.",
        "detailed": """Purge lag cascade:
- The purge thread can only advance its purge horizon up to the oldest active `ReadView` (`m_up_limit_id`).
- If an analytics session opens a transaction and runs for 4 hours, all undo logs generated across the entire database for those 4 hours must be retained on disk.
- History list length can skyrocket into millions of records, degrading buffer pool cache hit ratios and slowing down all readers.""",
        "sql": """SELECT 
    trx_id, trx_started, 
    TIMESTAMPDIFF(SECOND, trx_started, NOW()) AS duration_sec 
FROM information_schema.innodb_trx 
ORDER BY duration_sec DESC LIMIT 1;""",
        "output": """Empty set (0.00 sec)"""
    },
    95: {
        "direct": "A long-running ReadView is an MVCC snapshot held open by an uncommitted transaction for an extended duration, which freezes the InnoDB purge horizon, prevents undo log pruning, and forces other queries to traverse excessively long undo chains.",
        "detailed": """Performance impact:
- Query latency increases because reading updated rows requires traversing hundreds or thousands of undo log records.
- Undo tablespace files (`undo_001`, `undo_002`) expand to dozens of gigabytes.
- OS disk cache and InnoDB buffer pool become cluttered with obsolete undo pages.""",
        "sql": """SELECT name, count FROM information_schema.innodb_metrics WHERE name = 'trx_rseg_history_len';""",
        "output": """+----------------------+-------+
| name                 | count |
+----------------------+-------+
| trx_rseg_history_len |    22 |
+----------------------+-------+
1 row in set (0.00 sec)"""
    },
    96: {
        "direct": "MVCC increases storage requirements in high-update databases because every `UPDATE` and `DELETE` creates new undo log records that must be retained in undo tablespaces alongside the active data pages until purged.",
        "detailed": """Storage mechanics:
- In a non-MVCC engine, updates overwrite data in place.
- In MVCC, high update rates (e.g. 10,000 updates/sec) generate 10,000 undo records per second.
- If purge threads cannot keep pace with write rates (or are blocked by long-running transactions), undo tablespace storage grows rapidly.""",
        "sql": """SELECT TABLESPACE_NAME, FILE_SIZE FROM information_schema.INNODB_TABLESPACES WHERE TABLESPACE_NAME LIKE '%undo%';""",
        "output": """+-----------------+-----------+
| TABLESPACE_NAME | FILE_SIZE |
+-----------------+-----------+
| innodb_undo_001 |  16777216 |
| innodb_undo_002 |  16777216 |
+-----------------+-----------+
2 rows in set (0.00 sec)"""
    },
    97: {
        "direct": "When a transaction performs a locking read (`FOR UPDATE`) after a consistent read, InnoDB switches from reading the historical MVCC snapshot to performing a current read, reading the latest committed physical version and acquiring exclusive row locks.",
        "detailed": """Snapshot divergence:
- Plain `SELECT`: Reads the historical snapshot established at transaction start (e.g., salary = 50,000).
- `SELECT ... FOR UPDATE`: Bypasses the `ReadView` and reads the current physical record in the buffer pool (e.g., salary = 60,000 if updated and committed concurrently by another session) and locks it.
- Subsequent plain `SELECT` statements in `REPEATABLE READ` will still return 50,000, creating an apparent discrepancy inside the same transaction!""",
        "sql": """START TRANSACTION;
-- 1. Consistent snapshot read:
SELECT salary FROM employees WHERE employee_id = 101;
-- 2. Locking current read:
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
    98: {
        "direct": "Troubleshoot performance issues caused by long transactions and MVCC by checking `History list length` in `SHOW ENGINE INNODB STATUS`, finding long transactions in `information_schema.innodb_trx`, terminating leaking connections with `KILL`, and setting `max_execution_time`.",
        "detailed": """Triage runbook:
1. **Check History List Length**: If `trx_rseg_history_len > 100,000`, purge is blocked.
2. **Find Blocker Transaction**:
   ```sql
   SELECT trx_id, trx_mysql_thread_id, TIMESTAMPDIFF(SECOND, trx_started, NOW()) AS age
   FROM information_schema.innodb_trx ORDER BY age DESC LIMIT 5;
   ```
3. **Kill Culprit**: Terminate the thread with `KILL CONNECTION <id>`.
4. **Tune Purge**: Increase `innodb_purge_threads = 4` or `8` to accelerate undo cleanup once the blocker is removed.""",
        "sql": """SHOW VARIABLES LIKE 'innodb_purge_threads';""",
        "output": """+----------------------+-------+
| Variable_name        | Value |
+----------------------+-------+
| innodb_purge_threads | 4     |
+----------------------+-------+
1 row in set (0.00 sec)"""
    },
    99: {
        "direct": "In a practical banking example, when User A queries their balance while User B transfers money, MVCC creates a `ReadView` for User A; User B's transfer modifies the live page and writes the old balance to an undo log; User A's query follows `DB_ROLL_PTR` to read the pre-transfer balance, providing non-blocking isolation.",
        "detailed": """Complete concrete walkthrough:
1. Clustered record: `account_id = 1, balance = 1000, DB_TRX_ID = 50, DB_ROLL_PTR = NULL`.
2. Session A begins `REPEATABLE READ` transaction and runs `SELECT balance FROM accounts WHERE account_id = 1`. ReadView created: `m_up_limit_id = 100, m_low_limit_id = 100`. Returns 1000.
3. Session B begins `Trx 105`, updates balance to 800, and commits. Clustered record updated: `balance = 800, DB_TRX_ID = 105, DB_ROLL_PTR = &undo_v1`.
4. Session A queries balance again. Record has `DB_TRX_ID = 105 >= 100` (invisible to ReadView). InnoDB follows `DB_ROLL_PTR` to `undo_v1` and returns 1000. User A experiences zero lock waits and perfect repeatable reads.""",
        "sql": """START TRANSACTION;
SELECT balance FROM accounts WHERE account_id = 1;
COMMIT;""",
        "output": """+---------+
| balance |
+---------+
| 1000.00 |
+---------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    100: {
        "direct": "A high-concurrency banking application using MySQL InnoDB uses `READ COMMITTED` isolation with row-based replication to eliminate gap lock deadlocks and purge undo logs rapidly, uses atomic updates (`UPDATE accounts SET balance = balance - ? WHERE account_id = ? AND balance >= ?`) for lost update prevention, deterministic primary key locking for wire transfers, and offloads statement queries to MVCC consistent read replicas.",
        "detailed": """Complete High-Concurrency Banking Architecture:
1. **Engine and Isolation Configuration**:
   - `transaction_isolation = READ-COMMITTED`
   - `binlog_format = ROW`
   - `innodb_deadlock_detect = ON`
   - `innodb_lock_wait_timeout = 5`
2. **Schema and Table Design**:
   - `accounts`: `account_id INT PRIMARY KEY`, `balance DECIMAL(15,2) NOT NULL CHECK (balance >= 0)`, `version INT NOT NULL DEFAULT 0`.
   - `transaction_history`: Append-only partitioned audit table.
3. **Atomic Balance Updates (Zero Lost Updates)**:
   - For single-account debit/credit: Execute atomic conditional updates:
     `UPDATE accounts SET balance = balance - 100 WHERE account_id = 1 AND balance >= 100;`
   - Check `ROW_COUNT() = 1`.
4. **Deterministic Multi-Account Transfers**:
   - Sort account IDs: `MIN(from_acc, to_acc)` locked first, `MAX(from_acc, to_acc)` locked second via `SELECT ... FOR UPDATE` to guarantee zero deadlocks.
5. **MVCC Reporting & Analytics**:
   - All balance inquiries, PDF statement exports, and daily audit reports use non-locking consistent reads (`START TRANSACTION READ ONLY`) routed to read replicas, ensuring 0% lock interference with real-time payment processing.""",
        "sql": """-- Production Banking High-Concurrency Transfer Stored Procedure
DROP PROCEDURE IF EXISTS sp_bank_transfer_mvcc;
DELIMITER //
CREATE PROCEDURE sp_bank_transfer_mvcc(
    IN p_src INT,
    IN p_dst INT,
    IN p_amount DECIMAL(15,2),
    OUT p_res VARCHAR(50)
)
BEGIN
    DECLARE v_first INT;
    DECLARE v_second INT;
    DECLARE v_src_bal DECIMAL(15,2);

    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET p_res = 'ERR_TX_FAILED';
    END;

    IF p_amount <= 0 THEN
        SET p_res = 'ERR_INVALID_AMOUNT';
    ELSE
        -- Deadlock prevention via deterministic sorting
        IF p_src < p_dst THEN
            SET v_first = p_src;
            SET v_second = p_dst;
        ELSE
            SET v_first = p_dst;
            SET v_second = p_src;
        END IF;

        SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
        START TRANSACTION;

        SELECT balance INTO v_src_bal FROM accounts WHERE account_id = v_first FOR UPDATE;
        SELECT balance FROM accounts WHERE account_id = v_second FOR UPDATE;

        SELECT balance INTO v_src_bal FROM accounts WHERE account_id = p_src;

        IF v_src_bal >= p_amount THEN
            UPDATE accounts SET balance = balance - p_amount WHERE account_id = p_src;
            UPDATE accounts SET balance = balance + p_amount WHERE account_id = p_dst;
            INSERT INTO transaction_ledger (from_account, to_account, amount, tx_type, created_at)
            VALUES (p_src, p_dst, p_amount, 'MVCC_TRANSFER', NOW());
            COMMIT;
            SET p_res = 'SUCCESS';
        ELSE
            ROLLBACK;
            SET p_res = 'ERR_INSUFFICIENT_FUNDS';
        END IF;
    END IF;
END //
DELIMITER ;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    }
}
