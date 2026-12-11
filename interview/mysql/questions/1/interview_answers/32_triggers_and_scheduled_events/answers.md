# **Topic 32: MySQL Triggers and Scheduled Events — Interview Answers & Explanations**

---

### **Q1: What is a database trigger, and what are the six distinct timing events supported by MySQL?**
**Direct Answer:**  
A database trigger is a named stored program that automatically executes in response to a specific DML mutation (`INSERT`, `UPDATE`, or `DELETE`) on a designated table. The six timing events supported by MySQL are **`BEFORE INSERT`**, **`AFTER INSERT`**, **`BEFORE UPDATE`**, **`AFTER UPDATE`**, **`BEFORE DELETE`**, and **`AFTER DELETE`**.

**Detailed Technical Explanation:**  
Triggers are tied to physical base tables and execute on a row-by-row basis (`FOR EACH ROW`). 
- **`BEFORE` Triggers**: Execute prior to physical row insertion, modification, or constraint checking. They can inspect and alter incoming `NEW` column values in-place or reject the operation by signaling an exception.
- **`AFTER` Triggers**: Execute after the row modification has been physically applied to the buffer pool and passed all engine constraints. They are ideal for secondary effects like audit logging, counter cache updates, and cross-table synchronization.

---

### **Q2: What is the fundamental operational difference between a `BEFORE` trigger and an `AFTER` trigger?**
**Direct Answer:**  
A `BEFORE` trigger executes *prior* to data validation and physical storage, allowing the trigger to modify the `NEW` column values before they are written to disk. An `AFTER` trigger executes *after* the physical write succeeds; it cannot modify `NEW` column values, but guarantees that the primary row mutation was successful before running side-effects.

**Detailed Technical Explanation:**  
In a `BEFORE INSERT` or `BEFORE UPDATE` trigger, executing `SET NEW.email = LOWER(TRIM(NEW.email));` mutates the record in-flight with zero secondary disk I/O. In contrast, an `AFTER` trigger cannot alter `NEW` values; if an `AFTER` trigger encounters an unhandled error or crashes, the entire parent DML statement (including the physical insert/update) is rolled back.

---

### **Q3: Can a trigger be attached to a View, Temporary Table, or System Table? Explain MySQL's restrictions.**
**Direct Answer:**  
**No.** In MySQL, triggers can be attached **strictly to permanent base tables**. They cannot be defined on Views (unlike Oracle or SQL Server `INSTEAD OF` triggers), Temporary Tables, or internal Data Dictionary / System Tables (`mysql.*`).

**Detailed Technical Explanation:**  
Attempting to create a trigger on a view or temporary table raises:
```rust
ERROR 1435 (HY000): Trigger's 'table_name' is view or temporary table
```
If an application needs to intercept modifications to a view, the business logic must be encapsulated in an explicit Stored Procedure.

---

### **Q4: What privileges are required to create and manage triggers in MySQL 8.4?**
**Direct Answer:**  
Creating or dropping a trigger requires the **`TRIGGER`** privilege on the target table. If the trigger references other tables (e.g. inserting into an audit log), the trigger's `DEFINER` user must also possess the appropriate DML privileges (`INSERT`, `UPDATE`, `SELECT`) on those external tables.

**Detailed Technical Explanation:**  
```sql
-- Granting trigger privileges to a developer account:
GRANT TRIGGER ON course_db.employees TO 'dev_user'@'%';

-- Dropping a trigger also requires the TRIGGER privilege:
DROP TRIGGER IF EXISTS course_db.trg_employees_before_insert;
```

---

### **Q5: How do you inspect all triggers defined on a table using `SHOW TRIGGERS` and `information_schema.triggers`?**
**Direct Answer:**  
Use `SHOW TRIGGERS FROM database_name LIKE 'table_name';` to display all active triggers on a specific table, or query the `information_schema.triggers` view to inspect SQL definitions, action timings, and creation timestamps.

**Detailed Technical Explanation:**  
```sql
-- 1. Inspect table triggers via SHOW command
SHOW TRIGGERS FROM course_db LIKE 'employees'\G

-- 2. Query detailed catalog view
SELECT 
    TRIGGER_NAME, 
    EVENT_MANIPULATION, 
    ACTION_TIMING, 
    ACTION_ORDER, 
    DEFINER, 
    ACTION_STATEMENT 
FROM information_schema.triggers 
WHERE TRIGGER_SCHEMA = 'course_db' AND EVENT_OBJECT_TABLE = 'employees';
```

---

### **Q6: Can a single table have multiple triggers defined on the exact same event (e.g., two `BEFORE INSERT` triggers)? How is execution order governed?**
**Direct Answer:**  
**Yes.** In MySQL 8.0 and 8.4, multiple triggers can be attached to the same event on the same table. Execution order is governed explicitly using the **`PRECEDES other_trigger`** or **`FOLLOWS other_trigger`** clauses in the `CREATE TRIGGER` statement; if omitted, triggers execute in the chronological order of their creation.

**Detailed Technical Explanation:**  
```sql
CREATE TRIGGER trg_validate_first
BEFORE INSERT ON employees FOR EACH ROW
BEGIN ... END;

CREATE TRIGGER trg_log_second
BEFORE INSERT ON employees FOR EACH ROW
FOLLOWS trg_validate_first -- Guarantees trg_log_second executes after trg_validate_first
BEGIN ... END;
```

---

### **Q7: Explain the availability and mutability of the `OLD` and `NEW` pseudo-record references across `INSERT`, `UPDATE`, and `DELETE` triggers.**
**Direct Answer:**  
- **`INSERT`**: `OLD` is unavailable; `NEW` contains incoming row values and is **mutable** in `BEFORE INSERT`.
- **`UPDATE`**: `OLD` contains pre-update column values; `NEW` contains modified values and is **mutable** in `BEFORE UPDATE`.
- **`DELETE`**: `OLD` contains the row being deleted; `NEW` is unavailable.

**Detailed Technical Explanation:**  
| Event | `OLD` Available? | `NEW` Available? | Can Modify `NEW`? |
| :--- | :--- | :--- | :--- |
| **`INSERT`** | **No** (Compile Error) | **Yes** | **Yes** (in `BEFORE INSERT`) |
| **`UPDATE`** | **Yes** (Read-Only) | **Yes** | **Yes** (in `BEFORE UPDATE`) |
| **`DELETE`** | **Yes** (Read-Only) | **No** (Compile Error) | **No** |

---

### **Q8: In which specific trigger event can column values be modified in-place using `SET NEW.column = value;`?**
**Direct Answer:**  
Column values can be modified in-place **strictly in `BEFORE INSERT` and `BEFORE UPDATE` triggers**. Once the trigger timing advances to `AFTER`, or during any `DELETE` operation, modifying `NEW` is illegal.

**Detailed Technical Explanation:**  
In `BEFORE` triggers, setting `NEW.column` writes directly into the row memory buffer before storage engine validation occurs, allowing sanitization and default calculation with zero database overhead.

---

### **Q9: Why does attempting to access `OLD` in an `INSERT` trigger or `NEW` in a `DELETE` trigger result in a compilation error?**
**Direct Answer:**  
During an `INSERT`, the row is newly created and had no prior existence in the database, making `OLD` logically undefined. During a `DELETE`, the row is being removed completely and no replacement row exists, making `NEW` logically undefined. Attempting to reference them raises `ERROR 1363 (HY000)`.

**Detailed Technical Explanation:**  
Output:
```rust
ERROR 1363 (HY000): There is no OLD row in on INSERT trigger
ERROR 1363 (HY000): There is no NEW row in on DELETE trigger
```

---

### **Q10: How should field-level modifications be compared in an `UPDATE` trigger when columns can contain `NULL` values?**
**Direct Answer:**  
Use the **NULL-safe equality operator (`<=>`)**:  
`IF NOT (OLD.col <=> NEW.col) THEN ... END IF;`. Standard inequality (`OLD.col != NEW.col`) evaluates to `NULL` (falsy) if either column is `NULL`, silently skipping the update logic.

**Detailed Technical Explanation:**  
If an employee's `commission_pct` changes from `NULL` to `0.05`:
- `OLD.commission_pct != NEW.commission_pct` evaluates to `NULL != 0.05` -> `NULL` (Condition fails!).
- `NOT (OLD.commission_pct <=> NEW.commission_pct)` evaluates to `NOT (FALSE)` -> `TRUE` (Correctly detects the change!).

---

### **Q11: What happens if an unhandled error or `SIGNAL SQLSTATE '45000'` occurs inside a `BEFORE INSERT` trigger?**
**Direct Answer:**  
The trigger execution halts immediately, the parent DML statement fails, and all modifications made by the statement (and any surrounding active transaction) are **aborted and rolled back**, preventing the insertion from taking place.

**Detailed Technical Explanation:**  
Triggers execute within the transactional boundary of the invoking statement. If `SIGNAL SQLSTATE '45000'` fires:
1. The error code and message are propagated back to the client application.
2. The partial row insertion is aborted.
3. If part of a multi-row insert (`INSERT INTO ... VALUES (...), (...)`), the entire statement aborts under atomic statement execution.

---

### **Q12: How do triggers implement Change Data Capture (CDC) and immutable audit logging for regulatory compliance?**
**Direct Answer:**  
Triggers intercept every `INSERT`, `UPDATE`, and `DELETE` at the database level and append a snapshot of the modified row (along with `CURRENT_USER()`, action type, and timestamps) into an append-only shadow audit table, guaranteeing that all mutations are captured even if executed directly by database administrators via the CLI.

**Detailed Technical Explanation:**  
Application-level auditing can be bypassed by developers connecting directly to the database via SSH or MySQL Workbench. Triggers run inside the database engine, providing a tamper-proof audit trail required by SOC2, HIPAA, and PCI-DSS compliance frameworks.

---

### **Q13: How can a `BEFORE` trigger be used to enforce complex multi-table validation constraints that standard `CHECK` constraints cannot express?**
**Direct Answer:**  
Standard `CHECK` constraints can only evaluate columns within the single row being modified and cannot query other tables. A `BEFORE` trigger can execute subqueries across other tables (e.g. checking parent account balances or department headcounts) and invoke `SIGNAL SQLSTATE '45000'` to reject invalid mutations.

**Detailed Technical Explanation:**  
Example: An employee cannot be added to a department if the department's cumulative salaries would exceed its budget:
```sql
CREATE TRIGGER CheckBudget BEFORE INSERT ON employees FOR EACH ROW
BEGIN
    DECLARE v_budget DECIMAL(12,2);
    DECLARE v_payroll DECIMAL(12,2);
    SELECT budget INTO v_budget FROM departments WHERE dept_id = NEW.dept_id;
    SELECT SUM(salary) INTO v_payroll FROM employees WHERE dept_id = NEW.dept_id;
    IF (v_payroll + NEW.salary) > v_budget THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Payroll exceeds department budget';
    END IF;
END;
```

---

### **Q14: How are derived values (such as parent table counter caches or total balances) maintained automatically via triggers?**
**Direct Answer:**  
`AFTER INSERT` triggers increment the parent table's counter column (`SET count = count + 1`), `AFTER DELETE` triggers decrement it (`SET count = count - 1`), and `AFTER UPDATE` triggers adjust the difference if foreign keys or quantities shift.

**Detailed Technical Explanation:**  
Maintaining a materialized `total_headcount` column in `departments` eliminates expensive `COUNT(*)` table scans during analytical reporting, transforming `O(N)` aggregations into instantaneous `O(1)` primary key reads.

---

### **Q15: Explain how triggers can enforce soft-delete patterns or automatically archive deleted rows into history tables.**
**Direct Answer:**  
An `AFTER DELETE` trigger copies the entire `OLD` row into a historical archive table (`employees_archive`) before the row is purged from the active table. Alternatively, a `BEFORE DELETE` trigger can update a `deleted_at = NOW()` flag and raise a signal or redirect the operation to simulate soft-deletion.

---

### **Q16: What happens if an `INSERT IGNORE` statement encounters a `SIGNAL SQLSTATE '45000'` inside a `BEFORE INSERT` trigger?**
**Direct Answer:**  
MySQL catches the `SIGNAL` exception, **converts the fatal error into a warning**, and **silently skips the row insertion**, proceeding with any subsequent rows in the batch.

**Detailed Technical Explanation:**  
`INSERT IGNORE` suppresses errors. If an application relies on trigger validation to prevent invalid data, executing `INSERT IGNORE` will silently skip invalid rows rather than halting the process. The skipped rows and warning messages can be reviewed via `SHOW WARNINGS;`.

---

### **Q17: Can triggers be used to replicate data to an external database or message broker? What are the architectural downsides?**
**Direct Answer:**  
While technically possible via federated tables or user-defined functions (UDFs), using triggers to replicate data externally is an architectural anti-pattern because it tightly couples database transaction commit latency to remote network availability, causing connection pool exhaustion and transaction aborts when the external system experiences latency or downtime.

---

### **Q18: What is the "Mutating Table" error (`ERROR 1442`), and why does MySQL forbid a trigger from updating the table it is attached to?**
**Direct Answer:**  
`ERROR 1442 (HY000)` occurs when a trigger executes an `INSERT`, `UPDATE`, or `DELETE` statement against the **same table on which the trigger is defined**. MySQL forbids this to prevent infinite recursive trigger loops that would lock the table and exhaust server resources.

**Detailed Technical Explanation:**  
If an `AFTER UPDATE` trigger on `employees` issues `UPDATE employees SET col = val WHERE id = NEW.id;`, that update would fire the `AFTER UPDATE` trigger again, creating an infinite recursive cascade.  
**Solution**: In `BEFORE` triggers, modify columns directly via `SET NEW.col = val;` without executing SQL DML.

---

### **Q19: Why are transaction management statements (`START TRANSACTION`, `COMMIT`, `ROLLBACK`) strictly prohibited inside trigger definitions?**
**Direct Answer:**  
Triggers execute within the transactional boundary of the parent DML statement. Permitting a trigger to issue `COMMIT` or `ROLLBACK` would prematurely commit or abort the client's outer transaction, violating atomicity and destroying the caller's transaction control context.

**Detailed Technical Explanation:**  
Executing `COMMIT` inside a trigger raises:
```rust
ERROR 1422 (HY000): Explicit or implicit commit is not allowed in stored function or trigger
```

---

### **Q20: Can a trigger return tabular result sets to the client application? What error is raised if a raw `SELECT` is executed?**
**Direct Answer:**  
**No.** Triggers cannot return tabular rowsets to the client connection. Executing a raw query like `SELECT * FROM departments;` inside a trigger raises **`ERROR 1415 (0A000): Not allowed to return a result set from a trigger`**. All queries inside triggers must use `SELECT ... INTO` or populate tables.

---

### **Q21: Can foreign key cascading actions (`ON DELETE CASCADE`, `ON UPDATE CASCADE`) fire triggers on child tables?**
**Direct Answer:**  
**In MySQL InnoDB, foreign key cascading actions DO NOT activate triggers.** If an employee record is deleted automatically by an `ON DELETE CASCADE` rule from `departments`, an `AFTER DELETE` trigger on `employees` will **not fire**.

**Detailed Technical Explanation:**  
InnoDB processes foreign key cascade operations internally within the storage engine layer, bypassing the MySQL server-level trigger execution hook. Systems requiring audit logging of cascaded deletions must perform the deletion explicitly in SQL rather than relying on automatic foreign key cascading.

---

### **Q22: What are "Trigger Cascades" and how can circular trigger chains cause server deadlocks?**
**Direct Answer:**  
A Trigger Cascade occurs when a trigger on Table A modifies Table B, which in turn fires a trigger on Table B that modifies Table C. If concurrent transactions touch Table A and Table B in opposite order, the cascading row locks create cyclic Wait-For Graph dependencies, causing immediate database deadlocks.

---

### **Q23: What is the MySQL Event Scheduler, and what is the difference between a scheduled event and an operating system cron job?**
**Direct Answer:**  
The MySQL Event Scheduler is an in-database task scheduling daemon that executes scheduled SQL routines directly inside the MySQL server process. Unlike OS cron jobs (which spawn external shell processes and establish network connections to run scripts), scheduled events run with zero network overhead, hold native database credentials, and are managed as versioned database objects.

---

### **Q24: What system variable controls the Event Scheduler, and what are the three possible states (`ON`, `OFF`, `DISABLED`)?**
**Direct Answer:**  
Controlled by **`event_scheduler`**:
- **`ON`**: Scheduler daemon thread is running and executes events.
- **`OFF`**: Scheduler daemon thread is stopped; events are not executed, but can be turned `ON` dynamically via `SET GLOBAL`.
- **`DISABLED`**: Scheduler is completely disabled at server startup (`--event-scheduler=DISABLED`) and **cannot be enabled dynamically** at runtime without a server restart.

---

### **Q25: How do you configure a One-Time event vs. a Recurring event using `CREATE EVENT`?**
**Direct Answer:**  
- **One-Time Event**: Uses the **`AT timestamp`** schedule (e.g., `ON SCHEDULE AT CURRENT_TIMESTAMP + INTERVAL 2 HOUR`).
- **Recurring Event**: Uses the **`EVERY interval`** schedule (e.g., `ON SCHEDULE EVERY 1 DAY STARTS '2026-03-01 00:00:00' ENDS '2027-03-01 00:00:00'`).

---

### **Q26: What is the role of `ON COMPLETION PRESERVE` in event scheduling?**
**Direct Answer:**  
By default, one-time events are automatically dropped and permanently removed from the database once they finish executing. Appending **`ON COMPLETION PRESERVE`** instructs MySQL to retain the event object in the catalog in a `DISABLED` state after execution, preserving its definition and history for auditing or re-activation.

---

### **Q27: How does MySQL handle scheduled events on read-only replicas in a replication topology (`DISABLE ON SLAVE`)?**
**Direct Answer:**  
Events that modify data must execute only on the primary (source) database, with changes replicating downstream via binary logs. On replicas, events are automatically placed in the **`SLAVESIDE_DISABLED`** state to prevent replicas from executing duplicate scheduled updates and corrupting replication consistency.

---

### **Q28: How do you inspect scheduled event execution history and upcoming run times using `information_schema.events`?**
**Direct Answer:**  
Query `information_schema.events`, which exposes the event's execution interval, status (`ENABLED`/`DISABLED`), `LAST_EXECUTED` timestamp, and `STARTS`/`ENDS` boundaries.

**Detailed Technical Explanation:**  
```sql
SELECT 
    EVENT_NAME, 
    STATUS, 
    LAST_EXECUTED, 
    EXECUTION_COUNT, 
    INTERVAL_VALUE, 
    INTERVAL_FIELD 
FROM information_schema.events 
WHERE EVENT_SCHEMA = 'course_db';
```

---

### **Q29: What is the "Overlapping Execution Hazard" in high-frequency recurring events, and how do advisory locks (`GET_LOCK`) mitigate it?**
**Direct Answer:**  
If an event runs every 1 minute but occasionally takes 90 seconds to process due to heavy data volume, MySQL will spawn a second concurrent event thread, causing both runs to process the same rows simultaneously. Advisory locks mitigate this by ensuring only one instance executes:

**Detailed Technical Explanation:**  
```sql
CREATE EVENT evt_safe_batch ON SCHEDULE EVERY 1 MINUTE DO
BEGIN
    -- Acquire exclusive advisory lock (timeout = 0 means fail immediately if locked)
    IF GET_LOCK('batch_event_mutex', 0) = 1 THEN
        -- Run heavy batch maintenance...
        
        -- Release lock upon completion
        DO RELEASE_LOCK('batch_event_mutex');
    END IF;
END;
```

---

### **Q30: How are errors in scheduled event execution logged and monitored, given that events have no interactive client terminal?**
**Direct Answer:**  
Event execution errors are logged directly to the **MySQL Server Error Log** (`hostname.err`) with the tag `[ERROR] Event Scheduler: [user][db.event]`. Enterprise monitoring stacks monitor the error log using log aggregators (e.g. Datadog, ELK, Splunk) or instrument events to insert failures into a dedicated internal audit table using `DECLARE EXIT HANDLER FOR SQLEXCEPTION`.
