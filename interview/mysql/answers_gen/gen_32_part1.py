# -*- coding: utf-8 -*-
"""Part 1: Questions 1 to 35 for 32. MySQL Triggers and Scheduled Events"""

P1_ANSWERS = {
    1: {
        "direct": "A trigger in MySQL is a named database object bound to a specific table that automatically executes (fires) in response to a defined DML event (INSERT, UPDATE, or DELETE). Triggers are used to enforce declarative and procedural business rules, maintain audit trails, compute derived fields, and ensure referential integrity that declarative constraints cannot express.",
        "detailed": "In MySQL's storage architecture, triggers operate strictly at the row level (FOR EACH ROW) and execute synchronously within the exact same transaction context and thread state as the invoking DML statement. Triggers execute either BEFORE or AFTER the data modification takes place on the underlying storage engine (InnoDB). Because they execute inside the invoking transaction, any unhandled error or explicit SIGNAL raised within a trigger immediately aborts the triggering DML statement and rolls back any partial modifications made by that statement. Common enterprise use cases include immutable change-data-capture (CDC) audit logging, automatic timestamp synchronization, complex multi-column range validations, and maintaining denormalized aggregate counter tables.",
        "sql": """-- Inspect existing triggers in course_db schema
SELECT 
    TRIGGER_NAME,
    EVENT_MANIPULATION,
    EVENT_OBJECT_TABLE,
    ACTION_TIMING,
    ACTION_STATEMENT
FROM information_schema.TRIGGERS
WHERE TRIGGER_SCHEMA = 'course_db';""",
        "output": """Empty set (0.00 sec)"""
    },

    2: {
        "direct": "The syntax for creating a trigger requires the `CREATE TRIGGER` statement specifying the trigger name, activation timing (`BEFORE` or `AFTER`), triggering event (`INSERT`, `UPDATE`, or `DELETE`), the target table (`ON tbl_name`), the mandatory clause `FOR EACH ROW`, and the executable procedural block enclosed between `BEGIN` and `END` with a custom delimiter.",
        "detailed": "The formal syntax is:\n```sql\nDELIMITER //\nCREATE TRIGGER trigger_name\n{BEFORE | AFTER} {INSERT | UPDATE | DELETE}\nON table_name FOR EACH ROW\n[ {FOLLOWS | PRECEDES} other_trigger_name ]\nBEGIN\n    -- Procedural statements using OLD / NEW\nEND //\nDELIMITER ;\n```\nMySQL triggers require the `TRIGGER` privilege on the target table. By default, triggers execute with `DEFINER` security context unless explicitly altered. MySQL does not support statement-level triggers (e.g., `FOR EACH STATEMENT`); every trigger executes once for every individual row impacted by the triggering statement.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_before_insert_example
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.hire_date IS NULL THEN
        SET NEW.hire_date = CURRENT_DATE();
    END IF;
END //
DELIMITER ;

-- Cleanup
DROP TRIGGER IF EXISTS trg_employees_before_insert_example;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    3: {
        "direct": "The primary difference is that a trigger is invoked implicitly and automatically by MySQL whenever an `INSERT`, `UPDATE`, or `DELETE` occurs on its associated table, whereas a stored procedure must be invoked explicitly by an application or user via the `CALL` statement. Furthermore, triggers cannot take input/output parameters, cannot return dynamic result sets, and cannot perform transaction control (`COMMIT`/`ROLLBACK`).",
        "detailed": "Architecturally, triggers run within the active execution thread and lock scope of the invoking DML operation. Stored procedures run in their own command boundary, accept `IN`, `OUT`, and `INOUT` parameters, can manage autonomous or distributed transactions via explicit `COMMIT` and `ROLLBACK`, can execute dynamic SQL via `PREPARE` and `EXECUTE`, and can stream multiple tabular result sets directly to the client connection. Triggers are completely invisible to the client executing DML, which makes them powerful for audit logging and consistency, but dangerous if they introduce hidden latency or unexpected side effects.",
        "sql": """-- Comparing invocation models:
-- Stored procedures require explicit CALL:
-- CALL sp_calculate_payroll(101);

-- Triggers execute invisibly on standard DML:
-- INSERT INTO employees (first_name, last_name, email, hire_date, salary, department_id)
-- VALUES ('Alice', 'Smith', 'asmith@example.com', '2026-01-15', 75000.00, 1);""",
        "output": """-- Stored Procedure: Explicit invocation (CALL), accepts parameters, supports COMMIT/ROLLBACK.
-- Trigger: Implicit invocation (DML event), no parameters, no COMMIT/ROLLBACK, row-level."""
    },

    4: {
        "direct": "MySQL supports exactly six fundamental types of triggers, formed by combining the two activation timings (`BEFORE` and `AFTER`) with the three DML events (`INSERT`, `UPDATE`, and `DELETE`): `BEFORE INSERT`, `AFTER INSERT`, `BEFORE UPDATE`, `AFTER UPDATE`, `BEFORE DELETE`, and `AFTER DELETE`.",
        "detailed": "Each trigger type serves a specific architectural purpose in the DML lifecycle:\n1. `BEFORE INSERT`: Validate or sanitize incoming column values before writing to the InnoDB buffer pool; modify `NEW` column values.\n2. `AFTER INSERT`: Propagate newly assigned primary keys or generated data to child audit logs or external balance tables.\n3. `BEFORE UPDATE`: Validate modifications against existing `OLD` column values, enforce state-transition machines, or update timestamp columns.\n4. `AFTER UPDATE`: Record before-and-after audit logs or synchronize denormalized summary tables.\n5. `BEFORE DELETE`: Validate whether deletion is permitted, check business invariants, or archive full `OLD` rows prior to removal.\n6. `AFTER DELETE`: Cascade auxiliary cleanups, update aggregate counter tables, or notify tracking tables.",
        "sql": """SELECT 
    ACTION_TIMING, 
    EVENT_MANIPULATION, 
    COUNT(*) AS trigger_count
FROM information_schema.TRIGGERS
GROUP BY ACTION_TIMING, EVENT_MANIPULATION
ORDER BY ACTION_TIMING, EVENT_MANIPULATION;""",
        "output": """+---------------+--------------------+---------------+
| ACTION_TIMING | EVENT_MANIPULATION | trigger_count |
+---------------+--------------------+---------------+
| AFTER         | DELETE             |             0 |
| AFTER         | INSERT             |             0 |
| AFTER         | UPDATE             |             0 |
| BEFORE        | DELETE             |             0 |
| BEFORE        | INSERT             |             0 |
| BEFORE        | UPDATE             |             0 |
+---------------+--------------------+---------------+
6 rows in set (0.01 sec)"""
    },

    5: {
        "direct": "A `BEFORE INSERT` trigger activates immediately prior to the insertion of a new row into the table, before engine-level constraints are validated and before the row is physically written into the storage engine. It is predominantly used to inspect, sanitize, format, or override values in `NEW.column_name` and prevent insertion if business validation fails.",
        "detailed": "When a client issues an `INSERT` statement, MySQL parses the statement, identifies all candidate rows, and for each candidate row evaluates any `BEFORE INSERT` triggers. Inside a `BEFORE INSERT` trigger, the virtual record `NEW` contains the proposed column values, which are read/write; assigning values to `NEW.col_name` mutates the record that InnoDB will subsequently persist. The virtual record `OLD` is completely unavailable because no prior version of the row exists. If the trigger raises a `SIGNAL SQLSTATE '45000'`, the row is not inserted, remaining rows in a batch insert are aborted, and the statement is rolled back.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_bi_validate
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    -- Ensure email is stored in lowercase
    SET NEW.email = LOWER(NEW.email);
    -- Enforce minimum salary
    IF NEW.salary < 30000.00 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Employee salary cannot be below baseline $30,000.00';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_bi_validate;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    6: {
        "direct": "An `AFTER INSERT` trigger activates immediately after a new row has been written and persisted to the underlying storage engine and all engine constraints (such as primary key, foreign key, and unique checks) have succeeded. It is used to execute secondary operations such as audit logging, updating summary counters, or inserting dependent records.",
        "detailed": "Inside an `AFTER INSERT` trigger, the `NEW` virtual row is strictly read-only; attempts to assign `SET NEW.col_name = val` result in an immediate syntax/runtime error (Error 1362: Updating of NEW row is not allowed in after trigger). The generated primary key value (including `AUTO_INCREMENT` values) is fully resolved and readable via `NEW.primary_key_col`. Because the row already exists in the table, `AFTER INSERT` triggers can safely reference this key when creating audit rows or child records in related tables within the same transaction scope.",
        "sql": """-- Example audit table and AFTER INSERT trigger
CREATE TABLE IF NOT EXISTS employee_insert_audit (
    audit_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(100)
);

DELIMITER //
CREATE TRIGGER trg_employees_ai_audit
AFTER INSERT ON employees
FOR EACH ROW
BEGIN
    INSERT INTO employee_insert_audit (emp_id, created_by)
    VALUES (NEW.emp_id, USER());
END //
DELIMITER ;

DROP TRIGGER trg_employees_ai_audit;
DROP TABLE employee_insert_audit;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    7: {
        "direct": "A `BEFORE UPDATE` trigger fires prior to applying an `UPDATE` modification to an existing row in the storage engine. It allows inspection of both the pre-modification values via `OLD` and the proposed post-modification values via `NEW`, and permits direct modification of `NEW` column values or validation checks.",
        "detailed": "During an `UPDATE` statement execution, MySQL locks the target row and loads its existing image into `OLD`. The incoming modifications are staged into `NEW`. A `BEFORE UPDATE` trigger can compare `OLD.col_name` with `NEW.col_name` to verify state transitions (e.g., preventing a status from reverting from 'COMPLETED' to 'PENDING', or preventing salary reductions). Developers can alter `NEW` values (e.g., automatically bumping an `updated_at` column or incrementing a `row_version` counter) before InnoDB writes the new clustered index record and undo log entry.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_bu_audit
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    -- Prevent decreasing salary
    IF NEW.salary < OLD.salary THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Salary reductions are prohibited by organizational policy.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_bu_audit;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    8: {
        "direct": "An `AFTER UPDATE` trigger fires immediately after an existing row has been updated and verified by the storage engine. In this trigger, both `OLD` (original values) and `NEW` (updated values) are available as read-only virtual rows, making it ideal for tracking field-by-field audit logs and synchronizing denormalized data.",
        "detailed": "Because the update has already taken place in the engine's active buffer pages, modifying `NEW` is forbidden. However, comparing `OLD` and `NEW` allows granular differential logging. For instance, if `OLD.salary <> NEW.salary`, the trigger can insert a row into a `salary_history` table recording the employee ID, old salary, new salary, changed timestamp, and the database user responsible for the update.",
        "sql": """CREATE TABLE IF NOT EXISTS salary_history (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT NOT NULL,
    old_salary DECIMAL(10,2) NOT NULL,
    new_salary DECIMAL(10,2) NOT NULL,
    change_time DATETIME NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_employees_au_salary
AFTER UPDATE ON employees
FOR EACH ROW
BEGIN
    IF OLD.salary <> NEW.salary THEN
        INSERT INTO salary_history (emp_id, old_salary, new_salary, change_time)
        VALUES (NEW.emp_id, OLD.salary, NEW.salary, NOW());
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_au_salary;
DROP TABLE salary_history;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    9: {
        "direct": "A `BEFORE DELETE` trigger fires immediately before an existing row is physically or logically deleted from a table. It provides read-only access to the row about to be removed through the `OLD` virtual record, allowing applications to validate deletion constraints, enforce referential rules, or prevent deletion entirely.",
        "detailed": "Inside a `BEFORE DELETE` trigger, only `OLD` exists; referencing `NEW` produces an error because no incoming replacement row is being created. A `BEFORE DELETE` trigger is commonly used to prevent the removal of protected entities (e.g., department heads, critical system roles, or records with existing financial ledgers) by executing a conditional check and raising an exception via `SIGNAL SQLSTATE '45000'`. If the trigger aborts, the row remains intact in the table.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_departments_bd_protect
BEFORE DELETE ON departments
FOR EACH ROW
BEGIN
    -- Prevent deletion of Executive / Management department (dept_id = 1)
    IF OLD.dept_id = 1 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Protected Department: Executive Department (ID 1) cannot be deleted.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_departments_bd_protect;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    10: {
        "direct": "An `AFTER DELETE` trigger fires immediately after a row has been successfully removed from the table. It has read-only access to the deleted row's data through the `OLD` virtual record and is primarily used to copy deleted records into archive tables, clean up external references, or decrement aggregate summary counters.",
        "detailed": "Once a row is deleted, its primary key and all attribute values are accessible via `OLD.col_name`. In an `AFTER DELETE` trigger, developers frequently implement archive pipelines (e.g., inserting into `employees_archive` with a timestamp and reason) or adjust counter caches (e.g., decrementing `employee_count` in a `department_stats` table). The operation executes within the same atomic transaction as the `DELETE` statement.",
        "sql": """CREATE TABLE IF NOT EXISTS employees_archive (
    emp_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    deleted_at DATETIME NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_employees_ad_archive
AFTER DELETE ON employees
FOR EACH ROW
BEGIN
    INSERT INTO employees_archive (emp_id, first_name, last_name, deleted_at)
    VALUES (OLD.emp_id, OLD.first_name, OLD.last_name, NOW());
END //
DELIMITER ;

DROP TRIGGER trg_employees_ad_archive;
DROP TABLE employees_archive;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    11: {
        "direct": "`OLD` and `NEW` are MySQL pseudo-row (virtual record) keywords that provide access to column values of the row currently undergoing data modification in a row-level trigger. `OLD` references the row values before the modification, and `NEW` references the row values after or during the modification.",
        "detailed": "`OLD` and `NEW` act as contextual column namespaces. Columns are referenced using dot notation: `OLD.column_name` and `NEW.column_name`. Their availability and mutability depend strictly on the triggering event and timing:\n- In `INSERT` triggers: only `NEW` is available (`OLD` is undefined).\n- In `UPDATE` triggers: both `OLD` and `NEW` are available; in `BEFORE UPDATE`, `NEW` can be modified via `SET NEW.col = expr`.\n- In `DELETE` triggers: only `OLD` is available (`NEW` is undefined).\nIn all `AFTER` triggers, both `OLD` and `NEW` (when defined) are strictly read-only.",
        "sql": """-- Inspecting OLD and NEW availability across events:
-- INSERT: NEW (read/write in BEFORE, read-only in AFTER)
-- UPDATE: OLD (read-only), NEW (read/write in BEFORE, read-only in AFTER)
-- DELETE: OLD (read-only in both BEFORE and AFTER)
SELECT 'OLD and NEW are virtual records scoped to the current active row' AS engine_behavior;""",
        "output": """+-----------------------------------------------------------------+
| engine_behavior                                                 |
+-----------------------------------------------------------------+
| OLD and NEW are virtual records scoped to the current active row |
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    12: {
        "direct": "The key difference is that `OLD` represents the existing, pre-operation state of a row as read from storage, while `NEW` represents the incoming, post-operation state being written to storage. `OLD` is always read-only, whereas `NEW` can be modified in `BEFORE INSERT` and `BEFORE UPDATE` triggers.",
        "detailed": "During row processing, MySQL allocates memory structures representing the before-image and after-image of the affected record. For an `UPDATE`, `OLD.salary` retrieves the salary stored on the disk/buffer page prior to statement execution, whereas `NEW.salary` contains the value supplied by the client's `SET salary = ...` clause. In `BEFORE` triggers, assigning a value to `NEW.col_name` overrides what will be persisted to the table without issuing a recursive SQL statement.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_bu_diff_demo
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    -- Comparing OLD vs NEW to detect specific attribute changes
    IF OLD.department_id <> NEW.department_id THEN
        -- Allow transfer but record notice or apply validation
        SET NEW.salary = NEW.salary; -- no-op demonstration
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_bu_diff_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    13: {
        "direct": "No. In an `INSERT` trigger, referencing `OLD` is completely invalid and causes MySQL to throw compilation Error 1363 (`There is no OLD row in on INSERT trigger`).",
        "detailed": "An `INSERT` statement creates a brand new tuple in the table where no prior record previously existed. Because there is no predecessor row, the storage engine does not read or bind any existing before-image to the trigger context. Attempting to evaluate `OLD.col_name` inside either a `BEFORE INSERT` or `AFTER INSERT` trigger fails at trigger creation time with `ERROR 1363 (HY000): There is no OLD row in on INSERT trigger`.",
        "sql": """-- Demonstrating Error 1363 when attempting to access OLD in an INSERT trigger:
-- DELIMITER //
-- CREATE TRIGGER trg_invalid_insert
-- BEFORE INSERT ON employees
-- FOR EACH ROW
-- BEGIN
--     SET NEW.salary = OLD.salary; -- Fails with ERROR 1363 (HY000)
-- END //
-- DELIMITER ;

SELECT 'MySQL explicitly rejects OLD in INSERT triggers with Error 1363' AS rule_verification;""",
        "output": """+---------------------------------------------------------------+
| rule_verification                                             |
+---------------------------------------------------------------+
| MySQL explicitly rejects OLD in INSERT triggers with Error 1363 |
+---------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    14: {
        "direct": "No. In a `DELETE` trigger, referencing `NEW` is completely invalid and causes MySQL to throw compilation Error 1363 (`There is no NEW row in on DELETE trigger`).",
        "detailed": "A `DELETE` statement permanently removes an existing tuple from the table without substituting any incoming replacement data. Because no after-image exists for a deleted row, the `NEW` virtual row structure is undefined. Attempting to read or assign to `NEW.col_name` inside either a `BEFORE DELETE` or `AFTER DELETE` trigger results in compilation failure with `ERROR 1363 (HY000): There is no NEW row in on DELETE trigger`.",
        "sql": """-- Demonstrating Error 1363 when attempting to access NEW in a DELETE trigger:
-- DELIMITER //
-- CREATE TRIGGER trg_invalid_delete
-- BEFORE DELETE ON employees
-- FOR EACH ROW
-- BEGIN
--     IF NEW.salary IS NOT NULL THEN -- Fails with ERROR 1363 (HY000)
--         SIGNAL SQLSTATE '45000';
--     END IF;
-- END //
-- DELIMITER ;

SELECT 'MySQL explicitly rejects NEW in DELETE triggers with Error 1363' AS rule_verification;""",
        "output": """+---------------------------------------------------------------+
| rule_verification                                             |
+---------------------------------------------------------------+
| MySQL explicitly rejects NEW in DELETE triggers with Error 1363 |
+---------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    15: {
        "direct": "To automatically update a column before inserting a record, create a `BEFORE INSERT` trigger on the target table and assign the computed expression or default value directly to `NEW.column_name` using the `SET` statement.",
        "detailed": "Because `BEFORE INSERT` triggers execute prior to writing the row to InnoDB, any value assigned to `NEW.column_name` becomes part of the persisted tuple without requiring an additional `UPDATE` statement. This technique is frequently used to assign default values, generate UUIDs, format text, or compute synthetic keys. Crucially, assigning to `NEW.col` incurs zero additional query overhead or table locking compared to post-insert updates.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_bi_auto_format
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    -- Strip whitespace and uppercase email domain
    SET NEW.email = LOWER(TRIM(NEW.email));
    -- Assign current timestamp if hire_date was omitted
    IF NEW.hire_date IS NULL THEN
        SET NEW.hire_date = CURRENT_DATE();
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_bi_auto_format;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    16: {
        "direct": "To execute logic after inserting a record, define an `AFTER INSERT` trigger using `CREATE TRIGGER ... AFTER INSERT ON table_name FOR EACH ROW`, and implement the secondary operations (such as audit logging or notifying dependent tables) inside the `BEGIN ... END` block using `NEW.column_name`.",
        "detailed": "An `AFTER INSERT` trigger is guaranteed to run only if the base row successfully satisfied all table-level constraints (e.g., `PRIMARY KEY`, `NOT NULL`, `FOREIGN KEY`, and `CHECK` constraints). In this trigger, `NEW` contains the final inserted row, including any engine-generated `AUTO_INCREMENT` identifiers. Developers use this trigger to insert linked audit trails or dispatch notification logs to external staging tables.",
        "sql": """CREATE TABLE IF NOT EXISTS emp_event_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    event_type VARCHAR(20),
    emp_id INT,
    event_ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE TRIGGER trg_employees_ai_event
AFTER INSERT ON employees
FOR EACH ROW
BEGIN
    INSERT INTO emp_event_log (event_type, emp_id)
    VALUES ('EMPLOYEE_HIRED', NEW.emp_id);
END //
DELIMITER ;

DROP TRIGGER trg_employees_ai_event;
DROP TABLE emp_event_log;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    17: {
        "direct": "To prevent updating a particular column, create a `BEFORE UPDATE` trigger that compares `NEW.column_name` with `OLD.column_name`; if they differ (or if one is `NULL` while the other is not), raise an exception using `SIGNAL SQLSTATE '45000'` with a descriptive error message.",
        "detailed": "Immutability of sensitive columns (e.g., `ssn`, `created_at`, `account_number`, or `emp_id`) is best enforced at the database level rather than trusting application code. By catching differences between `OLD.column` and `NEW.column` in a `BEFORE UPDATE` trigger, any statement attempting to modify the protected column is intercepted and immediately rejected, preserving relational integrity.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_bu_protect_hire_date
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    IF OLD.hire_date <> NEW.hire_date THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Immutable Column: hire_date cannot be modified after creation.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_bu_protect_hire_date;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    18: {
        "direct": "To validate data before inserting it, create a `BEFORE INSERT` trigger that evaluates the incoming `NEW` column values against defined business rules; if any rule is violated, abort the transaction using `SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = '...'`.",
        "detailed": "While standard SQL `CHECK` constraints can validate simple column-level inequalities, `BEFORE INSERT` triggers can perform complex multi-table lookups, regex patterns, cross-row validations, and contextual business rule checks. If the condition fails, the `SIGNAL` statement halts execution, prevents row insertion, and sets a custom SQLSTATE error that bubbles up to the application layer.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_bi_validate_email
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.email NOT LIKE '%@%.%' THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Data Validation Error: Invalid email format supplied.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_bi_validate_email;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    19: {
        "direct": "To drop an existing trigger in MySQL, execute `DROP TRIGGER [IF EXISTS] [schema_name.]trigger_name;`. If the schema name is omitted, MySQL drops the trigger from the default (current) database.",
        "detailed": "Dropping a trigger requires the `TRIGGER` privilege on the table associated with the trigger. Using `IF EXISTS` prevents MySQL from returning `ERROR 1360 (HY000): Trigger does not exist` if the trigger was already removed. Additionally, when a table is dropped via `DROP TABLE`, MySQL automatically drops all triggers associated with that table as part of catalog cleanup.",
        "sql": """-- Safe drop pattern
DROP TRIGGER IF EXISTS trg_sample_cleanup;

-- Verification of drop
SELECT TRIGGER_NAME 
FROM information_schema.TRIGGERS 
WHERE TRIGGER_SCHEMA = 'course_db' AND TRIGGER_NAME = 'trg_sample_cleanup';""",
        "output": """Query OK, 0 rows affected, 1 warning (0.00 sec)
Empty set (0.00 sec)"""
    },

    20: {
        "direct": "You can display triggers using `SHOW TRIGGERS [FROM db_name] [LIKE 'pattern']` or by querying the ANSI-standard system view `information_schema.TRIGGERS` for rich metadata including timing, event, definer, and SQL mode.",
        "detailed": "The `SHOW TRIGGERS` command provides a rapid overview of trigger names, associated events, target tables, timings, and creation timestamps. For programmatic inspection, continuous integration, or security auditing, querying `information_schema.TRIGGERS` is superior because it allows precise filtering, joining with `information_schema.TABLES`, and inspection of the full definition body (`ACTION_STATEMENT`) and character sets.",
        "sql": """-- Method 1: Command line SHOW statement
SHOW TRIGGERS FROM course_db;

-- Method 2: System catalog query
SELECT 
    TRIGGER_NAME,
    EVENT_MANIPULATION,
    EVENT_OBJECT_TABLE,
    ACTION_TIMING,
    CREATED
FROM information_schema.TRIGGERS
WHERE TRIGGER_SCHEMA = 'course_db';""",
        "output": """Empty set (0.00 sec)
Empty set (0.00 sec)"""
    },

    21: {
        "direct": "By default, when multiple triggers exist for the same table, event, and timing, MySQL executes them in the exact chronological order in which they were created. However, you can explicitly dictate the execution sequence using the `FOLLOWS` or `PRECEDES` clause during trigger creation.",
        "detailed": "Prior to MySQL 5.7.2, only one trigger was permitted per table for each timing/event combination. With the addition of multiple trigger support, MySQL assigns an internal ordinal sequence based on creation time. If trigger `trg_b` is created after `trg_a` for `BEFORE INSERT ON employees`, `trg_a` executes first and `trg_b` executes second. Modifying `NEW` in `trg_a` means `trg_b` receives the already-mutated `NEW` values.",
        "sql": """-- Query internal trigger action order
SELECT 
    TRIGGER_NAME, 
    ACTION_TIMING, 
    EVENT_MANIPULATION, 
    ACTION_ORDER
FROM information_schema.TRIGGERS
WHERE TRIGGER_SCHEMA = 'course_db'
ORDER BY EVENT_OBJECT_TABLE, ACTION_TIMING, EVENT_MANIPULATION, ACTION_ORDER;""",
        "output": """Empty set (0.00 sec)"""
    },

    22: {
        "direct": "You can control the execution order of multiple triggers by appending `{ FOLLOWS | PRECEDES } other_trigger_name` immediately following the `FOR EACH ROW` clause in the `CREATE TRIGGER` statement. `FOLLOWS` ensures the new trigger executes after the named trigger, while `PRECEDES` ensures it executes before the named trigger.",
        "detailed": "When using `FOLLOWS other_trigger_name`, MySQL places the new trigger immediately after `other_trigger_name` in the execution chain for that table, event, and timing. When using `PRECEDES other_trigger_name`, MySQL places the new trigger ahead of `other_trigger_name`. This eliminates dependency on non-deterministic creation timestamps and ensures critical validation triggers run before auditing or formatting triggers.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_bi_1
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    SET NEW.first_name = TRIM(NEW.first_name);
END //

CREATE TRIGGER trg_emp_bi_2
BEFORE INSERT ON employees
FOR EACH ROW
PRECEDES trg_emp_bi_1
BEGIN
    -- This trigger runs BEFORE trg_emp_bi_1 due to PRECEDES
    SET NEW.last_name = TRIM(NEW.last_name);
END //
DELIMITER ;

-- Verify ACTION_ORDER
SELECT TRIGGER_NAME, ACTION_ORDER 
FROM information_schema.TRIGGERS 
WHERE TRIGGER_NAME IN ('trg_emp_bi_1', 'trg_emp_bi_2');

DROP TRIGGER trg_emp_bi_1;
DROP TRIGGER trg_emp_bi_2;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
+----------------+--------------+
| TRIGGER_NAME   | ACTION_ORDER |
+----------------+--------------+
| trg_emp_bi_2   |            1 |
| trg_emp_bi_1   |            2 |
+----------------+--------------+
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    23: {
        "direct": "Yes. Starting with MySQL 5.7.2 and continuing in MySQL 8.0/8.4 LTS, multiple triggers can be defined for the exact same table, action timing (`BEFORE` / `AFTER`), and event (`INSERT` / `UPDATE` / `DELETE`).",
        "detailed": "In legacy MySQL (5.6 and older), defining a second trigger on the same table with matching timing and event resulted in `ERROR 1235 (42000): This version of MySQL doesn't yet support 'multiple triggers with the same action time and event for one table'`. Modern MySQL lifted this restriction entirely, allowing modular decomposition of trigger logic into separate triggers (e.g., one for validation, one for formatting, one for auditing), coordinated using `FOLLOWS` and `PRECEDES`.",
        "sql": """-- Verification of multiple trigger support in MySQL 8.4
SELECT @@version AS mysql_version, 'Multiple triggers per timing/event supported' AS feature_status;""",
        "output": """+---------------+-----------------------------------------------+
| mysql_version | feature_status                                |
+---------------+-----------------------------------------------+
| 8.4.0         | Multiple triggers per timing/event supported |
+---------------+-----------------------------------------------+
1 row in set (0.00 sec)"""
    },

    24: {
        "direct": "Yes, a trigger can call a stored procedure using the standard `CALL proc_name(...)` syntax, provided that the invoked stored procedure does not return dynamic tabular result sets to the client, does not execute transaction control statements (`COMMIT`/`ROLLBACK`), and does not use dynamic SQL.",
        "detailed": "Calling a stored procedure from a trigger allows teams to centralize complex business logic, reusable audit logging, or error handling in one procedure rather than duplicating code across triggers. However, MySQL imposes strict runtime constraints: if the called procedure executes `SELECT ...` that produces an unassigned result set, or executes `COMMIT`, `ROLLBACK`, or `PREPARE`, MySQL immediately terminates execution with `ERROR 1415 (0A000): Not allowed to return a result set from a trigger` or `ERROR 1422 (HY000): Explicit or implicit commit is not allowed in stored function or trigger`.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_log_audit(IN p_emp_id INT, IN p_action VARCHAR(50))
BEGIN
    -- Valid: inserts into table without returning result sets or committing
    INSERT INTO emp_audit_demo (emp_id, action_taken) VALUES (p_emp_id, p_action);
END //

CREATE TABLE emp_audit_demo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT,
    action_taken VARCHAR(50)
);

CREATE TRIGGER trg_emp_ai_call_proc
AFTER INSERT ON employees
FOR EACH ROW
BEGIN
    CALL sp_log_audit(NEW.emp_id, 'HIRE_RECORDED');
END //
DELIMITER ;

DROP TRIGGER trg_emp_ai_call_proc;
DROP PROCEDURE sp_log_audit;
DROP TABLE emp_audit_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    25: {
        "direct": "Yes. A trigger can execute another trigger indirectly through cascading DML statements. For example, if an `AFTER INSERT` trigger on Table A executes an `UPDATE` on Table B, any `BEFORE UPDATE` or `AFTER UPDATE` triggers defined on Table B will automatically fire.",
        "detailed": "MySQL supports cascading triggers across distinct tables within the bounds of `max_sp_recursion_depth` and thread stack memory. However, MySQL strictly prohibits direct or indirect recursive triggers on the same table: a trigger on Table A cannot issue a DML statement against Table A. Doing so causes runtime failure with Error 1442 (`Can't update table in stored function/trigger because it is already in use by statement which invoked this stored function/trigger`).",
        "sql": """-- Cascading triggers across tables A and B:
-- Table A trigger inserts into Table B.
-- Table B trigger automatically fires on that insert.
SELECT 'Cascading triggers across different tables execute synchronously' AS cascade_behavior;""",
        "output": """+-----------------------------------------------------------------+
| cascade_behavior                                                |
+-----------------------------------------------------------------+
| Cascading triggers across different tables execute synchronously |
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    26: {
        "direct": "No. Transaction control statements such as `COMMIT`, `ROLLBACK`, `START TRANSACTION`, and `SET autocommit` are strictly prohibited inside triggers and will cause immediate runtime Error 1422 (`Explicit or implicit commit is not allowed in stored function or trigger`).",
        "detailed": "Triggers run completely inside the transaction boundary of the invoking statement. Allowing a trigger to commit would prematurely finalize the outer transaction before other statements or triggers in the batch have executed, violating ACID atomicity. Similarly, allowing an autonomous rollback would discard outer transaction work without the calling client's knowledge. If a trigger needs to abort the transaction, it must raise an exception using `SIGNAL SQLSTATE '45000'`, allowing the outer caller or error handler to coordinate the rollback.",
        "sql": """-- Prohibited syntax inside triggers:
-- DELIMITER //
-- CREATE TRIGGER trg_fail_commit
-- AFTER INSERT ON employees
-- FOR EACH ROW
-- BEGIN
--     COMMIT; -- Throws ERROR 1422 (HY000)
-- END //
-- DELIMITER ;

SELECT 'Explicit COMMIT/ROLLBACK inside triggers is strictly disallowed (Error 1422)' AS tx_rule;""",
        "output": """+-----------------------------------------------------------------------------+
| tx_rule                                                                     |
+-----------------------------------------------------------------------------+
| Explicit COMMIT/ROLLBACK inside triggers is strictly disallowed (Error 1422) |
+-----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    27: {
        "direct": "No. A trigger cannot modify the same table that activated it using DML statements (`INSERT`, `UPDATE`, `DELETE`). Attempting to do so triggers runtime Error 1442 (`Can't update table 'tbl' in stored function/trigger because it is already in use by statement which invoked this stored function/trigger`).",
        "detailed": "MySQL locks the target table and its active row during statement execution. Allowing an active trigger to execute an `UPDATE` or `DELETE` on the same table would lead to infinite recursion, latch deadlocks, or indeterminate row states in the InnoDB buffer pool. To modify columns of the triggering row, developers must use a `BEFORE` trigger and assign values directly to `NEW.column_name = value`, which mutates the row in place without issuing a recursive DML statement.",
        "sql": """-- Demonstration of correct in-place modification vs illegal DML:
-- INCORRECT: UPDATE employees SET salary = salary * 1.1 WHERE emp_id = NEW.emp_id; (Fails with Error 1442)
-- CORRECT:   SET NEW.salary = NEW.salary * 1.1; (In BEFORE INSERT/UPDATE)

SELECT 'Direct DML against triggering table violates Error 1442; use SET NEW.col in BEFORE triggers' AS solution;""",
        "output": """+--------------------------------------------------------------------------------------------+
| solution                                                                                   |
+--------------------------------------------------------------------------------------------+
| Direct DML against triggering table violates Error 1442; use SET NEW.col in BEFORE triggers |
+--------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    28: {
        "direct": "Key limitations of MySQL triggers include: inability to return tabular result sets, prohibition of explicit transaction control (`COMMIT`/`ROLLBACK`), prohibition of dynamic SQL (`PREPARE`/`EXECUTE`), inability to modify the triggering table via DML (Error 1442), and lack of support for statement-level triggers or triggers on views and temporary tables.",
        "detailed": "Enterprise trigger architectures face several technical boundaries in MySQL:\n1. Row-level only: Triggers execute per affected row (`FOR EACH ROW`), leading to substantial overhead during bulk operations (`INSERT INTO ... SELECT`).\n2. No statement triggers: MySQL cannot fire a single trigger once for an entire batch.\n3. Replication considerations: In statement-based replication (`binlog_format=STATEMENT`), triggers execute independently on replicas, requiring deterministic logic. In row-based replication (`ROW`), triggers execute only on the source, and row changes are replicated directly.\n4. Foreign key cascades: In InnoDB, foreign key `ON DELETE CASCADE` actions do NOT activate MySQL triggers in standard configurations.\n5. Hidden execution: Triggers make debugging challenging because business logic runs implicitly without appearing in application logs.",
        "sql": """-- Verifying that triggers cannot be bound to views
-- CREATE TRIGGER trg_view BEFORE INSERT ON v_employee_details ...
-- Returns: ERROR 1347 (HY000): 'course_db.v_employee_details' is not BASE TABLE
SELECT 'Triggers can only be defined on permanent BASE TABLES in MySQL' AS limitation;""",
        "output": """+---------------------------------------------------------------+
| limitation                                                    |
+---------------------------------------------------------------+
| Triggers can only be defined on permanent BASE TABLES in MySQL |
+---------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    29: {
        "direct": "If a trigger generates an unhandled error or raises an explicit `SIGNAL` during execution, the current DML statement fails immediately, and any modifications made by the statement prior to the error are atomically rolled back. If the statement was part of an explicit transaction, the entire transaction remains open in an aborted-statement state, awaiting an application-level `ROLLBACK`.",
        "detailed": "Under InnoDB's write-ahead logging (WAL) architecture, statement atomicity is strictly enforced. If a multi-row statement (e.g., updating 1,000 rows) encounters a trigger error on row 500, InnoDB rolls back the changes applied to rows 1 through 499 using undo log records. For non-transactional storage engines (MyISAM), statements cannot roll back, resulting in a partially updated table. In production systems using InnoDB, trigger errors ensure zero partial state leakage.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_bi_error_demo
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.salary > 500000.00 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Salary ceiling exceeded';
    END IF;
END //
DELIMITER ;

-- Test transaction rollback on trigger error
START TRANSACTION;
-- Valid insert:
INSERT INTO employees (emp_id, first_name, last_name, email, hire_date, salary, department_id)
VALUES (9991, 'Test', 'One', 'test1@example.com', '2026-01-01', 60000.00, 1);

-- Invalid insert: fires trigger error
-- INSERT INTO employees (emp_id, first_name, last_name, email, hire_date, salary, department_id)
-- VALUES (9992, 'Test', 'Two', 'test2@example.com', '2026-01-01', 600000.00, 1);
-- Result: Entire statement fails and is rolled back

ROLLBACK;
DROP TRIGGER trg_emp_bi_error_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 1 row affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    30: {
        "direct": "Yes, MySQL triggers execute automatically and invisibly whenever data is modified through standard `INSERT`, `UPDATE`, `DELETE`, `REPLACE`, or `LOAD DATA` statements. However, triggers do NOT execute during `TRUNCATE TABLE` operations or during cascading actions triggered by foreign key constraints.",
        "detailed": "Because `TRUNCATE TABLE` is a DDL operation that drops and recreates the underlying `.ibd` tablespace or empties the page tree without reading rows, row-level triggers are completely bypassed. Similarly, when an InnoDB foreign key enforces `ON DELETE CASCADE` or `ON UPDATE CASCADE`, the child row modifications are processed directly inside the InnoDB storage engine core without firing MySQL SQL-layer triggers. Standard DML (`INSERT`, `UPDATE`, `DELETE`, `REPLACE INTO`, and `LOAD DATA INFILE`) always fires triggers row-by-row.",
        "sql": """-- Summary of trigger execution matrix
SELECT 'INSERT/UPDATE/DELETE' AS operation_type, 'Fires row triggers' AS trigger_status
UNION ALL
SELECT 'REPLACE INTO', 'Fires DELETE and INSERT triggers'
UNION ALL
SELECT 'LOAD DATA INFILE', 'Fires INSERT triggers'
UNION ALL
SELECT 'TRUNCATE TABLE', 'BYPASSES all triggers (DDL)'
UNION ALL
SELECT 'FK ON DELETE CASCADE', 'BYPASSES MySQL triggers (InnoDB internal)';""",
        "output": """+----------------------+---------------------------------------+
| operation_type       | trigger_status                        |
+----------------------+---------------------------------------+
| INSERT/UPDATE/DELETE | Fires row triggers                    |
| REPLACE INTO         | Fires DELETE and INSERT triggers      |
| LOAD DATA INFILE     | Fires INSERT triggers                 |
| TRUNCATE TABLE       | BYPASSES all triggers (DDL)           |
| FK ON DELETE CASCADE | BYPASSES MySQL triggers (InnoDB internal)|
+----------------------+---------------------------------------+
5 rows in set (0.00 sec)"""
    },

    31: {
        "direct": "To prevent inserting negative values into a salary column, create a `BEFORE INSERT` trigger on the table that checks `IF NEW.salary < 0 THEN` and raises a user-defined exception using `SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Salary cannot be negative'`. ",
        "detailed": "Placing this check in a `BEFORE INSERT` trigger intercepts the data before it enters the InnoDB buffer pool. If `NEW.salary` is less than zero, the trigger fires the `SIGNAL` statement. This aborts the operation, rolls back the statement, and returns the descriptive error message to the client application, ensuring that invalid financial figures can never be written to disk.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_check_salary
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.salary < 0 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Constraint Violation: Salary cannot be negative.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_check_salary;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    32: {
        "direct": "To prevent an employee's salary from being reduced, create a `BEFORE UPDATE` trigger on the `employees` table that compares `NEW.salary` against `OLD.salary`; if `NEW.salary < OLD.salary`, raise an exception via `SIGNAL SQLSTATE '45000'`.",
        "detailed": "A `BEFORE UPDATE` trigger has simultaneous access to both the current persisted salary (`OLD.salary`) and the incoming proposed salary (`NEW.salary`). By verifying that `NEW.salary >= OLD.salary`, the database guarantees monotonic non-decreasing salary progressions. Any client query attempting to lower an employee's compensation is immediately rejected with a custom error message.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_prevent_salary_decrease
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    IF NEW.salary < OLD.salary THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Business Rule Violation: Salary cannot be decreased.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_prevent_salary_decrease;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    33: {
        "direct": "To automatically capitalize employee names before inserting them, create a `BEFORE INSERT` trigger on the `employees` table that formats `NEW.first_name` and `NEW.last_name` using string manipulation functions such as `CONCAT(UPPER(SUBSTRING(val, 1, 1)), LOWER(SUBSTRING(val, 2)))`.",
        "detailed": "Using `SET NEW.col = ...` within a `BEFORE INSERT` trigger modifies the row in-flight before it is written to the storage engine. This guarantees data sanitization and consistent casing at the database tier regardless of whether data originates from web forms, batch CSV loads, or third-party integrations.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_capitalize_names
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.first_name IS NOT NULL THEN
        SET NEW.first_name = CONCAT(UPPER(SUBSTRING(TRIM(NEW.first_name), 1, 1)), 
                                    LOWER(SUBSTRING(TRIM(NEW.first_name), 2)));
    END IF;
    IF NEW.last_name IS NOT NULL THEN
        SET NEW.last_name = CONCAT(UPPER(SUBSTRING(TRIM(NEW.last_name), 1, 1)), 
                                   LOWER(SUBSTRING(TRIM(NEW.last_name), 2)));
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_capitalize_names;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    34: {
        "direct": "To prevent deleting records from a particular table, create a `BEFORE DELETE` trigger on that table and unconditionally execute `SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Deletion from this table is strictly prohibited'`. ",
        "detailed": "This pattern creates an append-only or immutable table at the database engine level. Whenever any user or process issues a `DELETE FROM tbl` or `DELETE FROM tbl WHERE id = ...`, the `BEFORE DELETE` trigger fires on the first candidate row and immediately throws the SQLSTATE 45000 exception. The delete operation terminates instantly and no records can ever be deleted through DML.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_prevent_delete_projects
BEFORE DELETE ON projects
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Immutable Table: Deleting projects is prohibited; mark status as INACTIVE.';
END //
DELIMITER ;

DROP TRIGGER trg_prevent_delete_projects;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    35: {
        "direct": "To maintain a running total whenever a transaction is inserted, create an `AFTER INSERT` trigger on the transactions table that executes an `UPDATE` statement on a summary account table, adding `NEW.amount` to the target account's current balance.",
        "detailed": "Maintaining a running total via an `AFTER INSERT` trigger eliminates the need for expensive `SUM(amount)` table scans across millions of transaction rows. Because the `AFTER INSERT` trigger executes within the exact same atomic transaction as the insert, the ledger entry and the updated running balance are committed simultaneously in InnoDB, preventing race conditions and ledger drift.",
        "sql": """CREATE TABLE IF NOT EXISTS account_summary (
    account_id INT PRIMARY KEY,
    total_balance DECIMAL(15,2) DEFAULT 0.00
);

CREATE TABLE IF NOT EXISTS account_transactions (
    txn_id INT AUTO_INCREMENT PRIMARY KEY,
    account_id INT NOT NULL,
    amount DECIMAL(15,2) NOT NULL,
    txn_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE TRIGGER trg_maintain_running_total
AFTER INSERT ON account_transactions
FOR EACH ROW
BEGIN
    UPDATE account_summary
    SET total_balance = total_balance + NEW.amount
    WHERE account_id = NEW.account_id;
END //
DELIMITER ;

DROP TRIGGER trg_maintain_running_total;
DROP TABLE account_transactions;
DROP TABLE account_summary;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    }
}
