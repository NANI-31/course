# **Topic 38: Database Migrations and Schema Versioning — Interview Answers & Explanations**

---

### **Q1: What is InnoDB Online DDL in MySQL 8.4, and what are the differences between `ALGORITHM = INSTANT`, `INPLACE`, and `COPY`?**
**Direct Answer:**  
InnoDB Online DDL is a framework that allows modifying database schemas with minimal locking and maximum concurrency. The three algorithms are:
1. **`INSTANT`**: Modifies strictly the data dictionary metadata in the system tablespace; completes in zero milliseconds without touching table data pages or locking concurrent DML.
2. **`INPLACE`**: Rebuilds or indexes the table in-place without creating a full duplicate copy of the table. Concurrent DML writes are permitted throughout the operation via the Online DDL Log.
3. **`COPY`**: Legacy algorithm that creates a physical copy of the entire table, blocks all concurrent writes with an exclusive table lock, and swaps files upon completion.

**Detailed Technical Explanation:**  
| Algorithm | Execution Speed | Table Lock Required? | Rebuilds Data Pages? | Typical Operations |
| :--- | :--- | :--- | :--- | :--- |
| **`INSTANT`** | ~0.01 sec | No (Zero lock) | No | Add column, set column default, rename column |
| **`INPLACE`** | Minutes to Hours | No (`LOCK=NONE`) | Yes/No (Depends on DDL)| Add index, optimize table, modify column data type |
| **`COPY`** | Hours (Slowest) | Yes (Exclusive lock) | Yes | Changing primary key, unsupported type conversions |

---

### **Q2: Which DDL operations support `ALGORITHM = INSTANT` in MySQL 8.4, and why do they complete in zero milliseconds?**
**Direct Answer:**  
Operations supporting `INSTANT` include: adding a column (at any position since 8.0.29), dropping a column, setting/dropping column default values, renaming columns, renaming tables, and altering index visibility (`VISIBLE`/`INVISIBLE`). They complete instantaneously because InnoDB **does not rewrite physical 16 KiB data pages on disk**. It records the schema change as a new metadata version in the data dictionary; physical rows are interpreted dynamically on read or rewritten lazily during subsequent updates.

**Detailed Technical Explanation:**  
When adding a column with `INSTANT`, MySQL writes a metadata entry describing the column and its default value. When reading older 16 KiB pages that lack the column bytes, InnoDB transparently synthesizes the default value in memory without performing disk I/O.

---

### **Q3: How does `ALGORITHM = INPLACE` allow concurrent DML (`INSERT`, `UPDATE`, `DELETE`) writes while an index is being built or a table rebuilt?**
**Direct Answer:**  
When `ALGORITHM = INPLACE, LOCK = NONE` begins, MySQL takes a snapshot of the table structure and begins building the new B+ tree or table pages in the background. Concurrent DML operations continue writing to the active table. Any `INSERT`, `UPDATE`, or `DELETE` that occurs during the operation is recorded in an in-memory buffer called the **Online DDL Log**. Once the background build finishes, MySQL applies the accumulated changes from the log and commits atomically.

**Detailed Technical Explanation:**  
During the final merge of the Online DDL Log, MySQL acquires an exclusive metadata lock for a fraction of a second to finalize the tablespace pointers, providing seamless zero-downtime execution to client applications.

---

### **Q4: What is the role of the Online DDL Log (`innodb_online_alter_log_max_size`), and what causes `ERROR 1799` during large table migrations?**
**Direct Answer:**  
The Online DDL Log buffers concurrent DML mutations that occur while an `INPLACE` migration is in progress. The global variable **`innodb_online_alter_log_max_size`** (default 128 MB) caps the maximum memory allocated to this buffer. If concurrent transactions write more data than this limit before the migration finishes, the operation crashes with **`ERROR 1799 (HY000): Creating index '...': size exceeded in-memory buffer`**, aborting the entire migration and rolling back hours of work.

**Detailed Technical Explanation:**  
Before running large index builds or table rebuilds on write-heavy tables, DBAs should temporarily increase this buffer:
```sql
SET GLOBAL innodb_online_alter_log_max_size = 2 * 1024 * 1024 * 1024; -- 2 GB
```

---

### **Q5: What happens if an `ALTER TABLE` statement does not explicitly specify an `ALGORITHM` or `LOCK` clause?**
**Direct Answer:**  
MySQL automatically chooses the best available algorithm using the precedence: **`INSTANT` -> `INPLACE` -> `COPY`**, and defaults to `LOCK = DEFAULT` (permitting the maximum concurrency allowed by that algorithm). The danger is that if an operation cannot be completed via `INSTANT` or `INPLACE`, MySQL will **silently fall back to `COPY` with an exclusive table lock**, locking out all application writes without warning.

**Detailed Technical Explanation:**  
Production best practice is to always specify explicit concurrency assertions:
```sql
ALTER TABLE employees ADD COLUMN status VARCHAR(20), ALGORITHM = INPLACE, LOCK = NONE;
```
If MySQL cannot execute the operation with `LOCK = NONE`, it fails immediately with an error rather than hanging production by taking a table lock.

---

### **Q6: What is a Metadata Lock (MDL), and why does an `ONLINE` or `INSTANT` DDL operation still require an exclusive metadata lock?**
**Direct Answer:**  
A Metadata Lock is a server-level synchronization lock managed outside the storage engine to ensure that table structures do not mutate while queries are reading or writing them. Even an `INSTANT` or `INPLACE` DDL requires an **Exclusive Metadata Lock (`MDL_EXCLUSIVE`)** at two brief moments:
1. At the very beginning (to register the change and inspect schema versions).
2. At the very end (to commit the dictionary metadata changes).

**Detailed Technical Explanation:**  
While the exclusive lock duration is microsecond-fast, it cannot be acquired until all existing queries holding shared read metadata locks (`MDL_SHARED_READ`) finish and release their locks.

---

### **Q7: Explain the "Metadata Lock Connection Pileup" catastrophe. How can an `ALTER TABLE` cause application-wide connection pool exhaustion in seconds?**
**Direct Answer:**  
When an `ALTER TABLE` requests an exclusive metadata lock on Table T, it must wait for any active transaction or long-running query on Table T to finish. Because MySQL prioritizes DDL requests to prevent starvation, **all subsequent queries on Table T queue behind the waiting `ALTER TABLE`**. Within seconds, hundreds of incoming application requests pile up in `Waiting for table metadata lock`, exhausting MySQL's `max_connections` pool and taking down the entire web application cluster.

**Detailed Technical Explanation:**  
```rust
[ Running Query: SELECT * FROM T (Takes 30s) ] ──► Holds Shared Read MDL
                                                        │
[ Blocked: ALTER TABLE T ADD COLUMN x ... ] ────────────► Waiting for Exclusive MDL
                                                        │
[ Blocked: SELECT * FROM T (Incoming user request) ] ───► Queues BEHIND ALTER TABLE!
[ Blocked: SELECT * FROM T (Incoming user request) ] ───► Queues BEHIND ALTER TABLE!
[ All 1,000 Connection Pool Threads Exhausted! System Outage! ]
```

---

### **Q8: How does configuring `lock_wait_timeout` protect production databases during migration execution?**
**Direct Answer:**  
The session variable **`lock_wait_timeout`** (default 31,536,000 seconds / 1 year!) controls how long a statement will wait to acquire a metadata lock. By setting `SET SESSION lock_wait_timeout = 5;` immediately before running an `ALTER TABLE`, MySQL will abort the DDL after 5 seconds if an exclusive lock cannot be acquired, releasing the queue and preventing application connection pool pileups.

**Detailed Technical Explanation:**  
```sql
SET SESSION lock_wait_timeout = 5;
ALTER TABLE course_db.employees ADD COLUMN department_code VARCHAR(10), ALGORITHM=INSTANT;
-- If blocked by another transaction, fails fast:
-- ERROR 1205 (HY000): Lock wait timeout exceeded; try restarting transaction
```

---

### **Q9: How do you identify which connection thread is blocking an `ALTER TABLE` using `performance_schema.metadata_locks`?**
**Direct Answer:**  
Query `performance_schema.metadata_locks` to find the thread holding a granted shared lock (`LOCK_STATUS = 'GRANTED'`) on the target object where another thread is waiting (`LOCK_STATUS = 'PENDING'`):
```sql
SELECT 
    m.OBJECT_NAME,
    m.LOCK_TYPE,
    m.LOCK_STATUS,
    t.PROCESSLIST_ID,
    t.PROCESSLIST_USER,
    t.PROCESSLIST_INFO
FROM performance_schema.metadata_locks m
JOIN performance_schema.threads t ON m.OWNER_THREAD_ID = t.THREAD_ID
WHERE m.OBJECT_SCHEMA = 'course_db' AND m.OBJECT_NAME = 'employees';
```

**Detailed Technical Explanation:**  
Identifying the blocking `PROCESSLIST_ID` allows the DBA to inspect the offending query and issue `KILL <processlist_id>;` to unblock the migration pipeline.

---

### **Q10: What open-source tools (such as `gh-ost` and `pt-online-schema-change`) exist to bypass MySQL metadata locks entirely on legacy tables?**
**Direct Answer:**  
For complex migrations on massive multi-terabyte tables that cannot use `INSTANT` or where native `INPLACE` creates replication lag:
- **`gh-ost` (GitHub Online Schema Transmogrifier)**: Creates a ghost table, streams binlog events directly from MySQL replication stream, copies data in small throttleable batches, and cuts over using atomic table rename. Triggerless and safe.
- **`pt-online-schema-change` (Percona Toolkit)**: Creates a new table, attaches `AFTER INSERT/UPDATE/DELETE` triggers to the original table to mirror live mutations, copies data in chunks, and swaps tables.

**Detailed Technical Explanation:**  
`gh-ost` is generally preferred over `pt-osc` because it does not use triggers, avoiding the trigger execution lock penalties and deadlock hazards common in high-write environments.

---

### **Q11: What is the Expand and Contract (Parallel Run) migration pattern, and why is it mandatory for zero-downtime continuous deployment?**
**Direct Answer:**  
The Expand and Contract pattern decouples database schema changes from application code deployments across two separate release phases:
1. **Expand**: Add new schema structures (new columns, new tables) alongside existing ones without modifying or removing old structures. Both old and new application versions can run simultaneously.
2. **Transition**: Dual-writing and data backfilling.
3. **Contract**: Drop deprecated schema structures once all application instances have transitioned to the new schema.
It is mandatory because rolling application deployments take time; old and new code must coexist against the same database schema without breaking.

**Detailed Technical Explanation:**  
If an engineer deploys code that removes a column simultaneously with an `ALTER TABLE DROP COLUMN`, any application pod still running the old code will crash when querying the removed column. Expand/Contract ensures backward compatibility throughout the deployment window.

---

### **Q12: How do you safely rename a production database column without taking down the application during rolling deployment?**
**Direct Answer:**  
Never execute `ALTER TABLE ... RENAME COLUMN` directly in production. Use Expand and Contract:
1. **Phase 1 (Expand)**: Add the new column name: `ALTER TABLE t ADD COLUMN new_name VARCHAR(50);`.
2. **Phase 2 (Dual Write & Backfill)**: Update application to write to *both* `old_name` and `new_name`. Run a background batch script to copy historical data from `old_name` to `new_name`.
3. **Phase 3 (Switch Reads)**: Update application to read strictly from `new_name`.
4. **Phase 4 (Contract)**: Drop `old_name`: `ALTER TABLE t DROP COLUMN old_name;`.

**Detailed Technical Explanation:**  
This 4-phase rollout guarantees zero downtime and provides an easy rollback mechanism at any stage before the final column drop.

---

### **Q13: How do you safely split an existing column (e.g. `full_name` into `first_name` and `last_name`) using dual-writing?**
**Direct Answer:**  
1. Add `first_name` and `last_name` columns with `NULL` allowed (`ALGORITHM=INSTANT`).
2. Deploy application code that reads `first_name`/`last_name` (falling back to `full_name` if null) and writes to all three columns on new inserts/updates.
3. Run a batched background script backfilling `first_name = SUBSTRING_INDEX(...)` and `last_name = ...` on historical rows.
4. Verify 100% data parity.
5. Deploy application code that reads and writes strictly to `first_name` and `last_name`.
6. Drop `full_name`.

**Detailed Technical Explanation:**  
By allowing dual-writing during the transition, neither the old nor the new application instances experience missing data or schema errors.

---

### **Q14: What is the role of database triggers vs. application-layer dual-writing during the transition phase of an expand/contract migration?**
**Direct Answer:**  
- **Application-Layer Dual-Writing**: The application code explicitly writes to both old and new columns. Preferred in modern architectures because business logic resides in code, errors are observable in application logs, and database engine overhead is avoided.
- **Database Trigger Dual-Writing**: A `BEFORE INSERT/UPDATE` trigger synchronizes old and new columns at the database level. Useful when legacy third-party systems or external microservices write to the database and cannot be modified easily.

**Detailed Technical Explanation:**  
The downside of database triggers is that they introduce write latency, bypass query caches, and can cause deadlocks during heavy concurrent writes. Application-layer dual-writing is generally safer.

---

### **Q15: When should the "Contract" phase (dropping old deprecated columns) be executed relative to the application release cycle?**
**Direct Answer:**  
The Contract phase should be executed **at least one full release cycle (or 1 to 2 weeks) AFTER** the new application code has been 100% rolled out and verified in production. This delay ensures that any emergency rollbacks of the application code can occur safely without encountering a missing database column, and confirms that zero background jobs or reporting queries still reference the old column.

**Detailed Technical Explanation:**  
Once the column is dropped, rolling back the application code is impossible without restoring from backup. Waiting guarantees the new code is stable before burning the bridge.

---

### **Q16: What is Schema Versioning, and why is manual execution of ad-hoc SQL scripts forbidden in production engineering?**
**Direct Answer:**  
Schema Versioning is the practice of tracking and applying database schema mutations as version-controlled, chronological code artifacts (migration scripts) managed by automated migration engines. Manual ad-hoc script execution is forbidden because it lacks auditability, is prone to human error (running against the wrong database or skipping steps), creates schema drift between environments, cannot be tested in CI/CD, and prevents automated rollbacks.

**Detailed Technical Explanation:**  
With automated schema versioning, every database environment (local dev, test, staging, production) can be deterministically reproduced from scratch simply by running the migration tool from Version 1 to Version N.

---

### **Q17: Why are applied migration scripts considered **immutable** in version control, and what happens if a developer edits an already-applied script?**
**Direct Answer:**  
Applied migration scripts are immutable because migration tools calculate and record a **cryptographic checksum** (e.g. CRC32 or SHA-256) of the script's contents upon execution. If a developer edits an already-applied script, the migration engine detects that the local file's checksum no longer matches the database's recorded checksum in the tracking table, raising a **Checksum Validation Error** and halting the deployment pipeline.

**Detailed Technical Explanation:**  
Any modification or bug fix to a schema must be implemented as a brand-new, sequentially numbered forward migration (e.g. `V2.1__fix_column_type.sql`), never by modifying `V2.0`.

---

### **Q18: What is the difference between a Versioned Migration (`V<Version>__*.sql`) and a Repeatable Migration (`R__*.sql`)?**
**Direct Answer:**  
- **Versioned Migration (`V<Version>__*.sql`)**: Executes **exactly once** in strict numerical order. Used for stateful, irreversible schema changes like `CREATE TABLE`, `ALTER TABLE`, and data migrations.
- **Repeatable Migration (`R__*.sql`)**: Has no version number and re-executes **every time its script file checksum changes**. Used for idempotent database objects that can be recreated safely via `CREATE OR REPLACE`, such as Views, Stored Procedures, Functions, and Triggers.

**Detailed Technical Explanation:**  
Repeatable migrations eliminate the need to create 50 separate migration files whenever a complex view or stored procedure is modified during development. The view definition is updated in `R__v_report.sql`, and Flyway automatically re-applies it on deploy.

---

### **Q19: What is the difference between a "Forward Migration" (Roll-Forward) and a "Rollback Script", and why do high-performing engineering teams prefer rolling forward?**
**Direct Answer:**  
- **Forward Migration (Roll-Forward)**: Applying a new schema change (`V4`) to fix an issue introduced by `V3`.
- **Rollback Script (Undo)**: Executing a reverse script (`U3`) to tear down changes introduced by `V3`.
High-performing engineering teams prefer **rolling forward** because rollbacks often fail when live user data has been written to the new schema during deployment. Rolling forward preserves data integrity and keeps the deployment pipeline unidirectional.

**Detailed Technical Explanation:**  
A rollback that drops a newly added column will permanently delete all customer data entered since the deployment went live. Rolling forward by adding a patch or toggling a feature flag prevents data destruction.

---

### **Q20: Why can executing a destructive rollback script (`DROP COLUMN`) cause irreversible data loss on a failed production release?**
**Direct Answer:**  
If a new application version runs in production for even a few minutes, users will perform transactions that populate the new column with real business data. If an automated CI/CD pipeline triggers a rollback script containing `DROP COLUMN`, MySQL immediately deletes the column and all its stored bytes from disk, causing **irreversible permanent data loss** that cannot be undone without restoring from point-in-time backups.

**Detailed Technical Explanation:**  
Rollback scripts must never contain destructive DDL (`DROP TABLE`, `DROP COLUMN`) for features that have been exposed to live user traffic.

---

### **Q21: Why is running a massive data migration in a single statement (e.g. `UPDATE users SET status = 'ACTIVE' WHERE ...`) dangerous on multi-million row tables?**
**Direct Answer:**  
Executing a single massive `UPDATE` or `DELETE` across millions of rows causes severe database degradation:
1. **Exclusive Row Locking**: Acquires row locks across millions of records, blocking concurrent application transactions.
2. **Undo Log / Buffer Pool Saturation**: Generates gigabytes of undo log pages, exhausting buffer pool memory and forcing heavy disk I/O.
3. **Replication Lag**: Replicas must process the massive single transaction on a single thread, causing secondary replicas to fall hours behind the primary.

**Detailed Technical Explanation:**  
If the statement fails or times out after 45 minutes, MySQL must execute a 45-minute rollback, during which the database remains locked and unresponsive.

---

### **Q22: How do single massive data updates impact the InnoDB Buffer Pool, Redo Log, Undo Log, and replication lag?**
**Direct Answer:**  
- **Buffer Pool**: Flushes hot cached data pages to disk to accommodate millions of modified pages.
- **Redo Log**: Fills up redo log capacity, triggering synchronous aggressive flushing and checkpointing that stalls all database writes.
- **Undo Log**: Accumulates millions of transaction versions, preventing the purge thread from cleaning up old MVCC snapshots and bloating the system tablespace.
- **Replication Lag**: Secondary replicas apply replication events on a single worker thread per transaction, causing replication lag to spike linearly with transaction size.

**Detailed Technical Explanation:**  
Chunking the update into small transactions of 1,000 to 5,000 rows bounds undo log growth and allows replication workers to commit frequently, keeping replicas near real-time.

---

### **Q23: How do you structure a Batched Data Migration loop using primary key ranges (`WHERE id BETWEEN ? AND ?`) and explicit commits?**
**Direct Answer:**  
Iterate through the table using primary key boundaries rather than `OFFSET`:
```sql
DELIMITER //
CREATE PROCEDURE sp_batch_backfill()
BEGIN
    DECLARE v_min_id INT DEFAULT 1;
    DECLARE v_max_id INT;
    DECLARE v_batch_size INT DEFAULT 5000;
    
    SELECT MAX(employee_id) INTO v_max_id FROM employees;
    
    WHILE v_min_id <= v_max_id DO
        UPDATE employees 
        SET department_code = 'CORP' 
        WHERE employee_id >= v_min_id AND employee_id < v_min_id + v_batch_size;
        
        COMMIT; -- Release row locks and purge undo logs!
        SET v_min_id = v_min_id + v_batch_size;
        DO SLEEP(0.05); -- Yield CPU to concurrent transactions
    END WHILE;
END //
DELIMITER ;
```

**Detailed Technical Explanation:**  
Filtering on indexed primary key ranges ensures each batch executes via fast index range scans in milliseconds with minimal lock holding times.

---

### **Q24: What is the purpose of adding sleep intervals (`DO SLEEP(0.05)`) between data migration batches?**
**Direct Answer:**  
The sleep interval yields CPU resources and disk I/O bandwidth back to incoming production application traffic, allowing secondary replication threads to catch up on the binary log and permitting InnoDB background purge threads to reclaim undo log pages before the next batch begins.

**Detailed Technical Explanation:**  
Without sleep intervals, a tight `WHILE` loop will continuously monopolize InnoDB write queues, causing transient latency spikes for production web requests.

---

### **Q25: How do you safely backfill `NOT NULL` columns with default values on billion-row tables?**
**Direct Answer:**  
1. Add the column allowing `NULL` or with a default value using `ALGORITHM=INSTANT` (takes zero milliseconds).
2. If custom calculation is required, backfill historical data in chunked batches (5,000 rows per batch) in the background.
3. Once all historical rows have valid non-null values, add the `NOT NULL` constraint using `ALTER TABLE t MODIFY COLUMN col INT NOT NULL, ALGORITHM=INPLACE, LOCK=NONE;`.

**Detailed Technical Explanation:**  
Attempting to add a `NOT NULL` column without a default in a single step on an older MySQL version forces a full table copy (`ALGORITHM=COPY`), locking the table for hours.

---

### **Q26: Compare the core philosophies of **Flyway**, **Liquibase**, and **Alembic**. When would you select each tool?**
**Direct Answer:**  
- **Flyway**: **SQL-First**. Developers write raw SQL scripts. Ideal for teams that want complete control over native MySQL DDL features (`ALGORITHM=INSTANT`, specific index types), polyglot microservices, and high simplicity.
- **Liquibase**: **Abstraction-First**. Supports XML/YAML/JSON/SQL changeSets with rich preconditions, auto-generated rollbacks, and enterprise database agnosticism. Ideal for large enterprise environments with mixed database vendors (MySQL + Oracle + SQL Server).
- **Alembic**: **ORM-First (Python)**. Synchronizes Python SQLAlchemy declarative models with database schemas. Ideal for Python-centric stacks (FastAPI, Flask) using SQLAlchemy.

**Detailed Technical Explanation:**  
For high-performance MySQL environments where fine-grained control over InnoDB Online DDL algorithms is required, Flyway is widely preferred because it executes raw SQL without intermediate abstraction layers.

---

### **Q27: How does Liquibase use `DATABASECHANGELOGLOCK` to manage concurrency across clustered deployment workers?**
**Direct Answer:**  
`DATABASECHANGELOGLOCK` is a single-row synchronization table in the target schema. Before applying migrations, Liquibase executes:
`UPDATE DATABASECHANGELOGLOCK SET LOCKED=TRUE, LOCKEDBY='host_ip', LOCKGRANTED=NOW() WHERE ID=1 AND LOCKED=FALSE;`
If `LOCKED` was already `TRUE`, the update affects 0 rows, and Liquibase blocks waiting for the lock to release. Once migrations complete, it sets `LOCKED=FALSE`.

**Detailed Technical Explanation:**  
This prevents race conditions where multiple application containers starting up concurrently in a Kubernetes cluster attempt to apply the same schema migration at the same moment.

---

### **Q28: What failure occurs when a deployment worker crashes while holding `DATABASECHANGELOGLOCK`, and how is it resolved?**
**Direct Answer:**  
If a container running Liquibase crashes (e.g. OOMKilled or network timeout) before releasing the lock, `DATABASECHANGELOGLOCK` remains permanently set to `LOCKED=TRUE`. All future CI/CD deployments block indefinitely with `Waiting for changelog lock`. It is resolved by running Liquibase command `liquibase release-locks` or manually executing:
`UPDATE DATABASECHANGELOGLOCK SET LOCKED=FALSE, LOCKEDBY=NULL, LOCKGRANTED=NULL WHERE ID=1;`

**Detailed Technical Explanation:**  
Automated deployment scripts should include health checks that verify lock age, alerting DBAs or auto-clearing locks that have been held for longer than 30 minutes.

---

### **Q29: How does Alembic's `--autogenerate` detect schema diffs between SQLAlchemy Python models and MySQL databases, and what are its blind spots?**
**Direct Answer:**  
Alembic reflects the live database schema (reading `information_schema`), compares it against the Python `Base.metadata` definitions, and generates migration Python code for detected differences.
**Blind Spots**:
- Cannot detect column renames (interprets them as `drop_column` + `add_column`, destroying data).
- Cannot detect table renames.
- Ignores database-specific features like stored procedures, triggers, views, and complex check constraints.

**Detailed Technical Explanation:**  
Developers must **never** commit an autogenerated Alembic migration without manual review to prevent accidental data destruction caused by misdiagnosed column renames.

---

### **Q30: How should automated migration testing be integrated into continuous integration (CI) pipelines before merging pull requests?**
**Direct Answer:**  
1. **Spin up Ephemeral MySQL 8.4 Container**: In CI (GitHub Actions), start a fresh MySQL container.
2. **Apply All Migrations**: Run the migration tool from Version 1 up to the newly proposed PR migration.
3. **Run Downgrade/Rollback Tests**: If rollback scripts exist, test rolling back the new migration and re-applying it.
4. **Schema Linting**: Run static analysis linters (e.g. `squawk` or custom scripts) to verify that all `ALTER TABLE` statements specify `ALGORITHM=INSTANT` or `INPLACE, LOCK=NONE`, forbid unindexed foreign keys, and avoid destructive column drops.
5. **Data Compatibility Tests**: Run integration test suites against the migrated schema before approving the pull request.

**Detailed Technical Explanation:**  
Automating migration verification in CI ensures that syntax errors, constraint collisions, and unsafe locking algorithms are caught in pull request review before ever touching production databases.
