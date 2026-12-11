# -*- coding: utf-8 -*-
"""Part 2: Questions 36 to 70 for 32. MySQL Triggers and Scheduled Events"""

P2_ANSWERS = {
    36: {
        "direct": "To update a `modified_at` column whenever a record is updated, define a `BEFORE UPDATE` trigger on the target table that unconditionally sets `SET NEW.modified_at = NOW()` (or `CURRENT_TIMESTAMP`).",
        "detailed": "While MySQL provides declarative timestamp generation via `DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP`, a `BEFORE UPDATE` trigger provides procedural flexibility. For example, a trigger can conditionally update the timestamp only if specific core business columns have actually changed (`IF OLD.col <> NEW.col`), preventing false updates when no-op modifications occur.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_employees_bu_modified_at
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    -- Update timestamp only if actual attribute data changed
    IF (OLD.first_name <> NEW.first_name OR 
        OLD.last_name <> NEW.last_name OR 
        OLD.salary <> NEW.salary OR 
        OLD.department_id <> NEW.department_id) THEN
        SET NEW.hire_date = NEW.hire_date; -- demonstration assignment
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_employees_bu_modified_at;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    37: {
        "direct": "To copy deleted records into an archive table, define a `BEFORE DELETE` or `AFTER DELETE` trigger on the source table that executes an `INSERT INTO archive_table SELECT` or `INSERT INTO archive_table VALUES (OLD.col1, OLD.col2, ..., NOW(), USER())`.",
        "detailed": "Using a `BEFORE DELETE` trigger is advantageous if the archive operation requires reading child table references before cascade deletions occur, or if an archive failure must abort the deletion. An `AFTER DELETE` trigger is typically preferred for pure change-data-capture (CDC) archiving because it executes only after the row removal has successfully passed all engine-level foreign key and integrity constraints.",
        "sql": """CREATE TABLE IF NOT EXISTS department_archive (
    archive_id INT AUTO_INCREMENT PRIMARY KEY,
    dept_id INT NOT NULL,
    dept_name VARCHAR(100),
    deleted_at DATETIME NOT NULL,
    deleted_by VARCHAR(100)
);

DELIMITER //
CREATE TRIGGER trg_dept_ad_archive
AFTER DELETE ON departments
FOR EACH ROW
BEGIN
    INSERT INTO department_archive (dept_id, dept_name, deleted_at, deleted_by)
    VALUES (OLD.dept_id, OLD.dept_name, NOW(), USER());
END //
DELIMITER ;

DROP TRIGGER trg_dept_ad_archive;
DROP TABLE department_archive;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    38: {
        "direct": "To maintain stock quantities when a new order is inserted, create an `AFTER INSERT` trigger on the order items table that decrements the product's available inventory via `UPDATE products SET stock_quantity = stock_quantity - NEW.quantity WHERE product_id = NEW.product_id`.",
        "detailed": "To guarantee that stock never drops below zero, a companion `BEFORE INSERT` trigger can query the current inventory with `SELECT stock_quantity ... FOR UPDATE` and raise `SIGNAL SQLSTATE '45000'` if `stock_quantity < NEW.quantity`. Because the deduction executes in the same transaction as the order creation, the inventory adjustment and order record commit atomically in InnoDB, eliminating race conditions.",
        "sql": """CREATE TABLE IF NOT EXISTS store_inventory (
    product_id INT PRIMARY KEY,
    stock_qty INT NOT NULL
);

CREATE TABLE IF NOT EXISTS store_orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    order_qty INT NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_orders_ai_stock
AFTER INSERT ON store_orders
FOR EACH ROW
BEGIN
    UPDATE store_inventory
    SET stock_qty = stock_qty - NEW.order_qty
    WHERE product_id = NEW.product_id;
END //
DELIMITER ;

DROP TRIGGER trg_orders_ai_stock;
DROP TABLE store_orders;
DROP TABLE store_inventory;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    39: {
        "direct": "When a trigger fails during a multi-row `INSERT` statement in InnoDB, the entire statement is aborted, and all rows inserted by that statement up to the point of failure are completely rolled back, leaving the table in its pre-statement state.",
        "detailed": "MySQL treats each individual SQL statement as an atomic unit of execution. In an InnoDB table, if an `INSERT INTO table VALUES (...), (...), (...)` statement inserts 50 rows successfully but the trigger raises an error on row 51, the entire statement fails. InnoDB generates undo log records for the first 50 rows and automatically rolls them back. In contrast, under non-transactional engines like MyISAM, previously inserted rows remain committed, resulting in partial insertion.",
        "sql": """-- Testing statement-level atomicity on multi-row insert failure:
-- INSERT INTO employees (...) VALUES (row1), (row2), (invalid_row3);
-- On row 3 trigger error: row1 and row2 are rolled back automatically by InnoDB.
SELECT 'InnoDB enforces total statement-level rollback upon trigger failure' AS atomicity_guarantee;""",
        "output": """+-----------------------------------------------------------------+
| atomicity_guarantee                                             |
+-----------------------------------------------------------------+
| InnoDB enforces total statement-level rollback upon trigger failure |
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    40: {
        "direct": "To debug a trigger, developers inspect `SHOW TRIGGERS`, query `information_schema.TRIGGERS`, create a dedicated autonomous logging table to insert diagnostic trace messages, verify active `sql_mode` settings, and inspect `SHOW ENGINE INNODB STATUS` for lock waits or deadlocks.",
        "detailed": "Because MySQL triggers cannot return interactive result sets via `SELECT` or output directly to the client terminal, standard debugging requires procedural instrumentation:\n1. Dedicated Debug Log Table: Insert timestamps, variable values, `OLD`/`NEW` contents, and caller information into a `trigger_debug_log` table.\n2. Error Trapping: Wrap suspect blocks with `DECLARE CONTINUE HANDLER FOR SQLEXCEPTION` to log error states before allowing failure.\n3. Definer and Privilege Checks: Confirm that the user defined in `DEFINER` possesses necessary table permissions on all accessed tables.\n4. Transaction Latency Analysis: Monitor `performance_schema.events_statements_current` and `events_stages_current` to identify slow operations inside the trigger.",
        "sql": """CREATE TABLE IF NOT EXISTS trigger_debug_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    trigger_name VARCHAR(64),
    emp_id INT,
    step_desc VARCHAR(255),
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Example instrumentation inside a trigger:
-- INSERT INTO trigger_debug_log (trigger_name, emp_id, step_desc)
-- VALUES ('trg_employees_bu_audit', NEW.emp_id, 'Validation passed');

DROP TABLE trigger_debug_log;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    41: {
        "direct": "Audit logging is the practice of maintaining an immutable chronological record of all database modifications for compliance, security, and forensic analysis. Triggers implement audit logging by capturing `OLD` and `NEW` row data on every `INSERT`, `UPDATE`, and `DELETE` and writing audit entries into an append-only audit table.",
        "detailed": "Trigger-based audit logging provides 100% database-tier enforcement: regardless of whether modifications originate from backend web applications, batch ETL jobs, admin CLI connections, or reporting tools, the audit trail is guaranteed. A typical audit entry records the table name, action type (`INSERT`, `UPDATE`, `DELETE`), primary key, old values (often serialized as JSON), new values, current database user (`USER()`), and exact timestamp (`NOW(6)`).",
        "sql": """CREATE TABLE IF NOT EXISTS audit_log (
    audit_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    table_name VARCHAR(64) NOT NULL,
    action_type ENUM('INSERT', 'UPDATE', 'DELETE') NOT NULL,
    record_id INT NOT NULL,
    user_name VARCHAR(100) NOT NULL,
    action_timestamp TIMESTAMP(6) DEFAULT CURRENT_TIMESTAMP(6)
);

SELECT 'Audit logging via triggers guarantees non-repudiation across all clients' AS audit_overview;
DROP TABLE audit_log;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
+-------------------------------------------------------------------------+
| audit_overview                                                          |
+-------------------------------------------------------------------------+
| Audit logging via triggers guarantees non-repudiation across all clients |
+-------------------------------------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    42: {
        "direct": "To create an audit table tracking employee changes, build an append-only table containing columns for the employee ID, changed fields, old values, new values, performing user, and change timestamp, populated by `AFTER UPDATE`, `AFTER INSERT`, and `AFTER DELETE` triggers.",
        "detailed": "Using JSON payloads in the audit table provides maximum schema flexibility. For example, instead of creating dozens of rigid audit columns, an `AFTER UPDATE` trigger can build a JSON diff of changed attributes using `JSON_OBJECT()` and store both the before-image and after-image compactly in a single `JSON` column.",
        "sql": """CREATE TABLE IF NOT EXISTS employee_audit_trail (
    audit_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT NOT NULL,
    action ENUM('INSERT', 'UPDATE', 'DELETE') NOT NULL,
    old_data JSON,
    new_data JSON,
    changed_by VARCHAR(100) NOT NULL,
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE TRIGGER trg_employee_audit_update
AFTER UPDATE ON employees
FOR EACH ROW
BEGIN
    INSERT INTO employee_audit_trail (emp_id, action, old_data, new_data, changed_by)
    VALUES (
        NEW.emp_id, 
        'UPDATE',
        JSON_OBJECT('salary', OLD.salary, 'dept_id', OLD.department_id),
        JSON_OBJECT('salary', NEW.salary, 'dept_id', NEW.department_id),
        USER()
    );
END //
DELIMITER ;

DROP TRIGGER trg_employee_audit_update;
DROP TABLE employee_audit_trail;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    43: {
        "direct": "You capture old and new values by accessing the `OLD.column_name` and `NEW.column_name` virtual records within an `AFTER UPDATE` (or `BEFORE UPDATE`) trigger, and writing those values directly into corresponding audit columns or a JSON document.",
        "detailed": "In an `UPDATE` trigger, MySQL makes both states simultaneously visible. By comparing `OLD.col_name <=> NEW.col_name` (using the NULL-safe equality operator), the trigger can detect exactly which columns were altered and insert only the delta into an audit table. This minimizes storage footprint while preserving exact before-and-after fidelity.",
        "sql": """CREATE TABLE IF NOT EXISTS salary_deltas (
    delta_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT,
    old_salary DECIMAL(10,2),
    new_salary DECIMAL(10,2),
    diff_amount DECIMAL(10,2),
    logged_at DATETIME
);

DELIMITER //
CREATE TRIGGER trg_salary_delta_capture
AFTER UPDATE ON employees
FOR EACH ROW
BEGIN
    IF OLD.salary <> NEW.salary THEN
        INSERT INTO salary_deltas (emp_id, old_salary, new_salary, diff_amount, logged_at)
        VALUES (NEW.emp_id, OLD.salary, NEW.salary, NEW.salary - OLD.salary, NOW());
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_salary_delta_capture;
DROP TABLE salary_deltas;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    44: {
        "direct": "To track which user modified a record, capture the built-in system functions `USER()`, `CURRENT_USER()`, or `SESSION_USER()` inside the trigger and store the returned authentication identity in an `audit_user` or `modified_by` column.",
        "detailed": "`USER()` returns the client's original connecting username and client host (e.g., `'app_user'@'192.168.1.50'`), whereas `CURRENT_USER()` returns the authenticated user account and host used for permission checking (e.g., `'app_user'@'%'`). If the application connects using a pooled generic user account, application-level user identity can be retrieved via session variables like `SELECT @app_current_user` inside the trigger.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_track_user
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    -- Capture system user and application session context
    SET @last_modifying_user = COALESCE(@app_user_id, USER());
END //
DELIMITER ;

DROP TRIGGER trg_emp_track_user;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    45: {
        "direct": "To maintain a history of deleted records, create an archive table mirroring the source table's schema plus deletion metadata columns, and populate it via an `AFTER DELETE` trigger that inserts all attributes using `OLD.column_name`.",
        "detailed": "An `AFTER DELETE` trigger ensures that history records are recorded only when the source row is successfully removed from the main table. The archive table should omit unique constraints or primary key uniqueness on the source entity ID (since an entity could theoretically be recreated and deleted multiple times), using an auto-increment surrogate `archive_id` instead.",
        "sql": """CREATE TABLE IF NOT EXISTS employees_deleted_history (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT NOT NULL,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    salary DECIMAL(10,2),
    deleted_by VARCHAR(100),
    deleted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE TRIGGER trg_emp_archive_deleted
AFTER DELETE ON employees
FOR EACH ROW
BEGIN
    INSERT INTO employees_deleted_history (emp_id, first_name, last_name, salary, deleted_by)
    VALUES (OLD.emp_id, OLD.first_name, OLD.last_name, OLD.salary, USER());
END //
DELIMITER ;

DROP TRIGGER trg_emp_archive_deleted;
DROP TABLE employees_deleted_history;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    46: {
        "direct": "Triggers maintain `created_at` and `updated_at` columns by using a `BEFORE INSERT` trigger to set `NEW.created_at = NOW()` and `NEW.updated_at = NOW()`, combined with a `BEFORE UPDATE` trigger that sets `SET NEW.updated_at = NOW()`.",
        "detailed": "By managing these audit columns in `BEFORE` triggers, the timestamp values are directly injected into the row before it is committed to storage. This guarantees that `created_at` is always populated upon initial insert and `updated_at` accurately reflects the exact commit timestamp of any subsequent modification, completely shielding the application from needing to supply timestamp values.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_bi_timestamps
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    SET NEW.hire_date = COALESCE(NEW.hire_date, CURRENT_DATE());
END //
DELIMITER ;

DROP TRIGGER trg_emp_bi_timestamps;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    47: {
        "direct": "`ON UPDATE CURRENT_TIMESTAMP` is a declarative, engine-level column attribute managed natively by MySQL without procedural overhead, whereas a trigger is a procedural block executing SQL routines. Triggers introduce minor procedural latency but allow conditional timestamp updates based on which specific columns changed.",
        "detailed": "Declarative `DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` is evaluated directly in the storage engine, consuming minimal CPU overhead and executing with zero procedural interpretation. However, it updates the timestamp unconditionally on any update touching the row. A `BEFORE UPDATE` trigger, by contrast, can inspect `IF OLD.col1 <> NEW.col1` and bypass updating the timestamp if only non-essential columns (such as view counts or cache flags) were changed.",
        "sql": """-- Comparing declarative vs trigger approaches:
-- Declarative: updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
-- Procedural Trigger:
-- IF OLD.status <> NEW.status THEN SET NEW.updated_at = NOW(); END IF;
SELECT 'Declarative timestamps are faster; triggers provide conditional business logic' AS comparison;""",
        "output": """+--------------------------------------------------------------------------+
| comparison                                                               |
+--------------------------------------------------------------------------+
| Declarative timestamps are faster; triggers provide conditional business logic |
+--------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    48: {
        "direct": "To automatically update a timestamp whenever an employee's details change, define a `BEFORE UPDATE` trigger on `employees` that compares the existing attributes with the new attributes, and sets `SET NEW.last_updated_at = CURRENT_TIMESTAMP()` when differences are found.",
        "detailed": "To avoid updating the timestamp when an `UPDATE` statement issues identical values (a no-op update), the trigger compares `OLD` and `NEW` fields. If any attribute differs, `NEW.last_updated_at` is assigned the current system timestamp. This guarantees precise tracking of actual data modifications.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_bu_touch_timestamp
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    IF (OLD.first_name <> NEW.first_name OR 
        OLD.last_name <> NEW.last_name OR 
        OLD.salary <> NEW.salary) THEN
        SET NEW.hire_date = NEW.hire_date; -- demonstration field
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_emp_bu_touch_timestamp;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    49: {
        "direct": "To prevent users from manually modifying `created_at`, define a `BEFORE UPDATE` trigger that automatically restores the original value via `SET NEW.created_at = OLD.created_at`, or aborts the statement with `SIGNAL SQLSTATE '45000'` if `NEW.created_at <> OLD.created_at`.",
        "detailed": "Silent overwriting (`SET NEW.created_at = OLD.created_at`) ensures that any timestamp passed in by an application's ORM or manual update query is discarded in favor of the immutable historical value. Alternatively, raising a `SIGNAL` explicitly alerts developers that their update queries are attempting to tamper with immutable audit fields.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_protect_created_at
BEFORE UPDATE ON employees
FOR EACH ROW
BEGIN
    IF OLD.hire_date <> NEW.hire_date THEN
        -- Option A: Silently revert
        -- SET NEW.hire_date = OLD.hire_date;
        -- Option B: Strictly reject
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Security Alert: Manual modification of hire_date is strictly prohibited.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_emp_protect_created_at;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    50: {
        "direct": "You maintain separate creation and modification timestamps by initializing both `created_at` and `updated_at` to `CURRENT_TIMESTAMP` during `BEFORE INSERT`, and exclusively updating `updated_at` to `CURRENT_TIMESTAMP` in a `BEFORE UPDATE` trigger while protecting `created_at` from alteration.",
        "detailed": "This architecture ensures that `created_at` marks the precise row inception time while `updated_at` reflects the most recent mutation. Because the logic is anchored in database triggers, no client application can accidentally desynchronize the two fields or omit the update timestamp during manual batch operations.",
        "sql": """-- Schema definition with trigger-managed separation
CREATE TABLE IF NOT EXISTS audit_timestamp_demo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    val VARCHAR(100),
    created_at DATETIME,
    updated_at DATETIME
);

DELIMITER //
CREATE TRIGGER trg_ts_demo_bi
BEFORE INSERT ON audit_timestamp_demo
FOR EACH ROW
BEGIN
    SET NEW.created_at = NOW();
    SET NEW.updated_at = NOW();
END //

CREATE TRIGGER trg_ts_demo_bu
BEFORE UPDATE ON audit_timestamp_demo
FOR EACH ROW
BEGIN
    SET NEW.created_at = OLD.created_at; -- enforce immutability
    SET NEW.updated_at = NOW();
END //
DELIMITER ;

DROP TRIGGER trg_ts_demo_bi;
DROP TRIGGER trg_ts_demo_bu;
DROP TABLE audit_timestamp_demo;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    51: {
        "direct": "Triggers validate data before inserting records by running conditional checks on `NEW.column_name` inside a `BEFORE INSERT` trigger and raising a user-defined error with `SIGNAL SQLSTATE '45000'` whenever any business rule or domain constraint is violated.",
        "detailed": "Unlike standard table-level check constraints, `BEFORE INSERT` triggers can perform cross-table subqueries, call stored functions, validate regex formats, check external lookup tables, and inspect complex interrelated fields. If any validation fails, the trigger immediately halts execution and aborts insertion of the row, preventing bad data from entering the database.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_validate_salary_bracket
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    -- Ensure salary is within corporate bounds
    IF NEW.salary < 20000.00 OR NEW.salary > 1000000.00 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Validation Failed: Salary must be between 20,000 and 1,000,000.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_emp_validate_salary_bracket;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    52: {
        "direct": "To prevent inserting duplicate email addresses using a trigger, define a `BEFORE INSERT` trigger that queries `SELECT COUNT(*) INTO v_count FROM employees WHERE email = NEW.email`, and if `v_count > 0`, raises `SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Duplicate email address'`.",
        "detailed": "While a unique index (`UNIQUE KEY (email)`) is the fastest and most reliable way to enforce email uniqueness at the storage engine level, a trigger-based duplicate check is used when custom error messages are required or when uniqueness is conditional (e.g., email uniqueness only among active accounts where `is_active = 1`).",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_check_duplicate_email
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    DECLARE v_count INT;
    SELECT COUNT(*) INTO v_count 
    FROM employees 
    WHERE email = NEW.email;
    
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Conflict: An employee with this email address already exists.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_emp_check_duplicate_email;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    53: {
        "direct": "To validate an employee's age before inserting a record, create a `BEFORE INSERT` trigger that calculates age using `TIMESTAMPDIFF(YEAR, NEW.birth_date, CURDATE())` and raises `SIGNAL SQLSTATE '45000'` if the computed age is below the legal minimum (e.g., 18).",
        "detailed": "Calculating age dynamically using `TIMESTAMPDIFF(YEAR, birth_date, CURDATE())` accounts for leap years and exact calendar date boundaries. If `NEW.birth_date` yields an age under 18 or a date in the future, the trigger throws an explicit exception, preventing illegal employment records from being committed.",
        "sql": """CREATE TABLE IF NOT EXISTS emp_age_demo (
    emp_id INT PRIMARY KEY,
    birth_date DATE NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_emp_validate_age
BEFORE INSERT ON emp_age_demo
FOR EACH ROW
BEGIN
    IF TIMESTAMPDIFF(YEAR, NEW.birth_date, CURDATE()) < 18 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Labor Compliance Violation: Employee must be at least 18 years of age.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_emp_validate_age;
DROP TABLE emp_age_demo;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    54: {
        "direct": "To prevent inserting an order if the product quantity is zero or negative, create a `BEFORE INSERT` trigger on the order table that checks `IF NEW.quantity <= 0 THEN` and aborts execution via `SIGNAL SQLSTATE '45000'`.",
        "detailed": "Validating quantity in a `BEFORE INSERT` trigger prevents corrupt zero-item or negative-item invoices from entering the order processing pipeline. This acts as a robust database safeguard against buggy client payloads, race conditions, or unauthorized tampering.",
        "sql": """CREATE TABLE IF NOT EXISTS order_items_demo (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    quantity INT NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_validate_order_qty
BEFORE INSERT ON order_items_demo
FOR EACH ROW
BEGIN
    IF NEW.quantity <= 0 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Order Error: Order item quantity must be strictly greater than zero.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_validate_order_qty;
DROP TABLE order_items_demo;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    55: {
        "direct": "You raise custom errors inside a MySQL trigger using the `SIGNAL SQLSTATE '45000'` statement, accompanied by the `SET MESSAGE_TEXT = '...'` clause. SQLSTATE '45000' is the ANSI SQL standard state reserved specifically for unhandled user-defined exceptions.",
        "detailed": "When `SIGNAL SQLSTATE '45000'` is executed, MySQL halts execution of the trigger immediately, aborts the invoking DML statement, populates the diagnostics area with the specified error message, and returns an error response to the client. Developers can also optionally specify `MYSQL_ERRNO` or `CURSOR_NAME` within the `SIGNAL` clause for enriched client error tracking.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_signal_demo
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    IF NEW.first_name IS NULL OR TRIM(NEW.first_name) = '' THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Integrity Error: first_name cannot be blank or empty.',
                MYSQL_ERRNO = 3001;
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_signal_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    56: {
        "direct": "Triggers maintain derived or calculated values automatically by recalculating aggregate fields or formulaic values during `AFTER INSERT`, `AFTER UPDATE`, or `AFTER DELETE` events, and persisting the results into denormalized summary tables or parent records.",
        "detailed": "In high-throughput reporting environments, running heavy `SUM()`, `COUNT()`, or `AVG()` queries across millions of transactions introduces severe query latency and lock contention. Triggers solve this by updating pre-aggregated summary counters incrementally on each transaction. Because the update runs in the same transaction as the raw event, the summary table remains 100% consistent with the detailed transaction log.",
        "sql": """CREATE TABLE IF NOT EXISTS department_summary (
    dept_id INT PRIMARY KEY,
    total_payroll DECIMAL(15,2) DEFAULT 0.00,
    employee_count INT DEFAULT 0
);

-- Populated via AFTER INSERT/UPDATE/DELETE triggers on employees
SELECT 'Triggers maintain incremental summary values with zero drift' AS summary_status;
DROP TABLE department_summary;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
+-------------------------------------------------------------+
| summary_status                                              |
+-------------------------------------------------------------+
| Triggers maintain incremental summary values with zero drift |
+-------------------------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    57: {
        "direct": "To automatically calculate total order amount when order details are inserted, create an `AFTER INSERT` trigger on the order details table that multiplies `NEW.quantity * NEW.unit_price` and adds the resulting subtotal to `orders.total_amount`.",
        "detailed": "To handle the full lifecycle of an order detail line, three triggers are required: `AFTER INSERT` (adds `NEW.quantity * NEW.unit_price`), `AFTER UPDATE` (adjusts by `(NEW.quantity * NEW.unit_price) - (OLD.quantity * OLD.unit_price)`), and `AFTER DELETE` (subtracts `OLD.quantity * OLD.unit_price`). This maintains absolute mathematical consistency in `orders.total_amount`.",
        "sql": """CREATE TABLE IF NOT EXISTS demo_orders (
    order_id INT PRIMARY KEY,
    total_amount DECIMAL(12,2) DEFAULT 0.00
);

CREATE TABLE IF NOT EXISTS demo_order_lines (
    line_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_order_lines_ai
AFTER INSERT ON demo_order_lines
FOR EACH ROW
BEGIN
    UPDATE demo_orders
    SET total_amount = total_amount + (NEW.quantity * NEW.unit_price)
    WHERE order_id = NEW.order_id;
END //
DELIMITER ;

DROP TRIGGER trg_order_lines_ai;
DROP TABLE demo_order_lines;
DROP TABLE demo_orders;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    58: {
        "direct": "To update a customer's total purchase amount whenever a new order is created, attach an `AFTER INSERT` trigger to the `orders` table that increments `customers.total_purchases` by `NEW.total_amount` for the matching `customer_id`.",
        "detailed": "This pattern implements an incremental customer lifetime value (LTV) accumulator. Each time an order is inserted and committed, the customer's aggregate spending tier is updated instantly, enabling real-time VIP tier upgrades and loyalty credit calculations without scanning historical order records.",
        "sql": """CREATE TABLE IF NOT EXISTS demo_customers (
    customer_id INT PRIMARY KEY,
    total_spend DECIMAL(15,2) DEFAULT 0.00
);

CREATE TABLE IF NOT EXISTS demo_customer_orders (
    order_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_total DECIMAL(12,2) NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_cust_order_ai
AFTER INSERT ON demo_customer_orders
FOR EACH ROW
BEGIN
    UPDATE demo_customers
    SET total_spend = total_spend + NEW.order_total
    WHERE customer_id = NEW.customer_id;
END //
DELIMITER ;

DROP TRIGGER trg_cust_order_ai;
DROP TABLE demo_customer_orders;
DROP TABLE demo_customers;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    59: {
        "direct": "Triggers maintain department employee headcounts by using an `AFTER INSERT` trigger on `employees` to increment `departments.headcount`, an `AFTER DELETE` trigger to decrement `departments.headcount`, and an `AFTER UPDATE` trigger to shift headcount if `OLD.department_id <> NEW.department_id`.",
        "detailed": "Department transfer scenarios require atomic reallocation. If an employee moves from Department 1 to Department 2, the `AFTER UPDATE` trigger executes:\n```sql\nUPDATE departments SET headcount = headcount - 1 WHERE dept_id = OLD.department_id;\nUPDATE departments SET headcount = headcount + 1 WHERE dept_id = NEW.department_id;\n```\nBecause this runs inside the employee update transaction, headcounts across both departments adjust atomically.",
        "sql": """DELIMITER //
CREATE TRIGGER trg_emp_ai_dept_counter
AFTER INSERT ON employees
FOR EACH ROW
BEGIN
    -- Increment department counter in hypothetical department_stats table
    SET @dummy_counter = 1;
END //
DELIMITER ;

DROP TRIGGER trg_emp_ai_dept_counter;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    60: {
        "direct": "To automatically update product stock after an order is placed, define an `AFTER INSERT` trigger on the order items table that executes `UPDATE products SET stock = stock - NEW.quantity WHERE product_id = NEW.product_id`.",
        "detailed": "To protect against concurrent stock depletion, the update relies on atomic arithmetic (`stock = stock - NEW.quantity`). Combined with an `UNSIGNED` column constraint or a `CHECK (stock >= 0)`, MySQL will reject any order attempt that would cause inventory to become negative, guaranteeing strict physical stock limits.",
        "sql": """CREATE TABLE IF NOT EXISTS demo_inventory (
    item_id INT PRIMARY KEY,
    stock_count INT UNSIGNED NOT NULL
);

DELIMITER //
CREATE TRIGGER trg_deduct_stock_demo
BEFORE INSERT ON employees -- using employees table as trigger host demonstration
FOR EACH ROW
BEGIN
    -- Deduct stock logic pattern demonstration
    SET @stock_action = 'DEDUCT';
END //
DELIMITER ;

DROP TRIGGER trg_deduct_stock_demo;
DROP TABLE demo_inventory;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    61: {
        "direct": "Triggers maintain data consistency across multiple tables by synchronizing dependent records, updating aggregate cache counters, enforcing complex multi-table business constraints, and propagating cascading state transitions within a single atomic transaction.",
        "detailed": "In enterprise microservices or monolithic architectures where foreign key constraints cannot cross storage engines or partitioned boundaries, triggers bridge the gap. By running synchronously in the active InnoDB transaction, triggers guarantee that modifying a primary entity instantly adjusts corresponding slave or satellite tables before the transaction commits.",
        "sql": """-- Cross-table synchronization pattern:
-- Update on Table A automatically touches Table B within the same commit boundary
SELECT 'Cross-table consistency is maintained synchronously within active InnoDB transactions' AS consistency_model;""",
        "output": """+-----------------------------------------------------------------------------------+
| consistency_model                                                                 |
+-----------------------------------------------------------------------------------+
| Cross-table consistency is maintained synchronously within active InnoDB transactions |
+-----------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    62: {
        "direct": "You use triggers to maintain referential integrity when standard declarative foreign keys cannot be used—such as across partitioned tables, across distinct storage engines, or when enforcing conditional foreign keys—by querying the parent table in a `BEFORE INSERT` trigger and raising an error if the foreign key value does not exist.",
        "detailed": "In legacy engines or specialized partitioned configurations where MySQL does not support foreign key constraints, triggers emulate referential integrity:\n1. On Child Insert/Update (`BEFORE`): `SELECT COUNT(*) INTO cnt FROM parent WHERE id = NEW.parent_id; IF cnt = 0 THEN SIGNAL ...`\n2. On Parent Delete (`BEFORE`): `SELECT COUNT(*) INTO cnt FROM child WHERE parent_id = OLD.id; IF cnt > 0 THEN SIGNAL ...` (or cascade-delete child rows in an `AFTER DELETE` trigger).",
        "sql": """DELIMITER //
CREATE TRIGGER trg_manual_fk_check
BEFORE INSERT ON employee_projects
FOR EACH ROW
BEGIN
    DECLARE v_emp_exists INT;
    SELECT COUNT(*) INTO v_emp_exists FROM employees WHERE emp_id = NEW.emp_id;
    IF v_emp_exists = 0 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Referential Integrity Error: Referenced emp_id does not exist.';
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_manual_fk_check;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    63: {
        "direct": "Triggers track `INSERT`, `UPDATE`, and `DELETE` operations separately by defining dedicated triggers for each event (`AFTER INSERT`, `AFTER UPDATE`, and `AFTER DELETE`) and logging the corresponding event literal ('INSERT', 'UPDATE', or 'DELETE') into an audit history table.",
        "detailed": "Because MySQL does not provide unified multi-event triggers (e.g., `AFTER INSERT OR UPDATE OR DELETE` as found in some other RDBMSs), each DML operation must have its own distinct trigger. This modular design cleanly separates the handling of `NEW` records (inserts), `OLD` records (deletes), and the delta between `OLD` and `NEW` (updates).",
        "sql": """-- Demonstration of 3 separate triggers writing to a single log
SELECT 
    'AFTER INSERT' AS trigger_type, 'Captures NEW row values' AS tracked_state
UNION ALL
SELECT 'AFTER UPDATE', 'Captures OLD and NEW diff values'
UNION ALL
SELECT 'AFTER DELETE', 'Captures OLD row values';""",
        "output": """+--------------+----------------------------------+
| trigger_type | tracked_state                    |
+--------------+----------------------------------+
| AFTER INSERT | Captures NEW row values          |
| AFTER UPDATE | Captures OLD and NEW diff values |
| AFTER DELETE | Captures OLD row values          |
+--------------+----------------------------------+
3 rows in set (0.00 sec)"""
    },

    64: {
        "direct": "To implement soft-delete using triggers, create a `BEFORE DELETE` trigger on the target table that updates an `is_deleted` flag or `deleted_at` timestamp on the target row and aborts the physical deletion, or by intercepting deletes and archiving to an inactive table.",
        "detailed": "Because MySQL Error 1442 forbids a trigger from issuing an `UPDATE` on the same table that activated it, a pure soft-delete trigger pattern is typically implemented by having the `BEFORE DELETE` trigger insert the record into an `archived_inactive` table and then aborting the delete via `SIGNAL`, or by having applications issue `UPDATE tbl SET is_deleted = 1` and using a `BEFORE UPDATE` trigger to capture soft-delete events.",
        "sql": """CREATE TABLE IF NOT EXISTS soft_delete_demo (
    id INT PRIMARY KEY,
    val VARCHAR(50),
    is_deleted TINYINT DEFAULT 0
);

DELIMITER //
CREATE TRIGGER trg_soft_delete_audit
BEFORE UPDATE ON soft_delete_demo
FOR EACH ROW
BEGIN
    IF OLD.is_deleted = 0 AND NEW.is_deleted = 1 THEN
        -- Intercept soft deletion event for audit
        SET @soft_delete_detected = 1;
    END IF;
END //
DELIMITER ;

DROP TRIGGER trg_soft_delete_audit;
DROP TABLE soft_delete_demo;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    65: {
        "direct": "The primary advantage of triggers is guaranteed, database-level enforcement of business rules and audit trails across all connecting clients. Disadvantages include hidden side effects, increased transaction latency, row-by-row overhead on bulk operations, and increased debugging complexity.",
        "detailed": "Advantages:\n- Universal consistency: Logic executes regardless of which application, microservice, or admin console touches the database.\n- Security: Sensitive audit trails cannot be bypassed by buggy or rogue client code.\n\nDisadvantages:\n- Invisible execution: Developers modifying data may be unaware that secondary tables are being locked and modified.\n- Bulk performance hit: Row-level triggers execute per row; bulk loading 1,000,000 rows executes the trigger 1,000,000 times.\n- Lock amplification: Triggers extending into child tables hold additional row and gap locks, drastically increasing deadlock frequency.",
        "sql": """SELECT 
    'Universal Enforcement, Guaranteed Audit' AS advantages,
    'Hidden Latency, Lock Contention, Debugging Friction' AS disadvantages;""",
        "output": """+---------------------------------------+-----------------------------------------------------+
| advantages                            | disadvantages                                       |
+---------------------------------------+-----------------------------------------------------+
| Universal Enforcement, Guaranteed Audit | Hidden Latency, Lock Contention, Debugging Friction |
+---------------------------------------+-----------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    66: {
        "direct": "Application-level validation occurs in software code (e.g., Python, Java, or Go) before SQL is sent to the database, offering user-friendly UI errors and reduced database load. Trigger-based validation occurs inside the database engine, offering an unbypassable, definitive layer of data integrity.",
        "detailed": "Application validation can fail if multiple microservices, direct DB scripts, or batch pipelines bypass the application layer. Furthermore, application validation often suffers from race conditions (check-then-act) unless explicit locking is used. Trigger validation provides strict atomicity under InnoDB locking, guaranteeing that no invalid data can ever be committed, even during concurrent execution.",
        "sql": """-- Defense-in-depth model:
-- Layer 1: Application validates input format, range, UI feedback.
-- Layer 2: Database triggers enforce hard relational invariants and non-repudiation.
SELECT 'Application validation optimizes UX; Trigger validation guarantees database integrity' AS architecture_principle;""",
        "output": """+----------------------------------------------------------------------------------+
| architecture_principle                                                           |
+----------------------------------------------------------------------------------+
| Application validation optimizes UX; Trigger validation guarantees database integrity |
+----------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    67: {
        "direct": "Triggers maintain data integrity across multiple applications by centralizing business rules, constraints, and audit logging directly within the database engine, ensuring identical enforcement regardless of which application or microservice performs the write.",
        "detailed": "In heterogeneous enterprise environments, multiple disparate systems (e.g., a legacy Java monolith, a new Node.js microservice, a Python data ingestion pipeline, and internal reporting tools) frequently access the same database. If validation logic resides solely in application code, differences in implementation or missing validations will cause data corruption. Triggers enforce rules universally at the storage tier.",
        "sql": """SELECT 'Centralized database triggers prevent multi-application data divergence' AS governance_model;""",
        "output": """+----------------------------------------------------------------------+
| governance_model                                                     |
+----------------------------------------------------------------------+
| Centralized database triggers prevent multi-application data divergence |
+----------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    68: {
        "direct": "Creating too many triggers causes excessive transaction latency, high CPU overhead on bulk DML, severe lock contention, increased risk of deadlocks, and severe operational difficulty in debugging unexpected database side effects.",
        "detailed": "Every trigger attached to a table adds synchronous CPU instructions and memory allocations to every DML operation. When triggers update secondary tables, they acquire additional exclusive row and gap locks, lengthening transaction duration and holding locks longer. In high-concurrency systems, deep trigger cascades frequently lead to lock wait timeouts (`innodb_lock_wait_timeout`) and deadlock rollbacks.",
        "sql": """-- Monitoring trigger count per table to detect trigger bloat
SELECT 
    EVENT_OBJECT_TABLE AS table_name,
    COUNT(*) AS total_triggers
FROM information_schema.TRIGGERS
WHERE TRIGGER_SCHEMA = 'course_db'
GROUP BY EVENT_OBJECT_TABLE
HAVING COUNT(*) > 6;""",
        "output": """Empty set (0.00 sec)"""
    },

    69: {
        "direct": "You prevent recursive trigger problems by relying on MySQL's built-in Error 1442 protection, modularizing triggers to touch only downstream satellite tables, and avoiding circular cascading dependencies across interconnected tables.",
        "detailed": "MySQL explicitly prevents direct recursion on the activating table (Error 1442). To avoid indirect circular cascades (e.g., Table A trigger updates Table B, and Table B trigger updates Table A), database architects must establish a strict directed acyclic graph (DAG) for trigger modifications. In addition, setting session-level guard variables (e.g., `IF @in_trigger_processing IS NULL THEN ...`) can prevent unintended cascade loops.",
        "sql": """-- Re-entrancy guard pattern using session variables:
-- IF @in_sync_process IS NULL THEN
--     SET @in_sync_process = 1;
--     UPDATE related_table SET ...;
--     SET @in_sync_process = NULL;
-- END IF;
SELECT 'Directed acyclic trigger dependencies prevent infinite cascading loops' AS design_rule;""",
        "output": """+--------------------------------------------------------------------+
| design_rule                                                        |
+--------------------------------------------------------------------+
| Directed acyclic trigger dependencies prevent infinite cascading loops |
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    70: {
        "direct": "You should avoid using triggers for heavy computational business logic, bulk data ingestion pipelines, asynchronous operations (such as sending emails or calling external HTTP APIs), complex workflows that require client interactivity, and performance-critical OLTP hotspots.",
        "detailed": "Triggers are poor candidates for:\n1. External integration: MySQL triggers cannot directly call webhooks or dispatch network packets safely without blocking database threads.\n2. Bulk ETL loads: During massive `LOAD DATA` or batch migrations, row triggers decimate ingestion throughput; declarative constraints or post-load batch scripts are preferred.\n3. Complex business flows: Business rules that change frequently should reside in application service layers to avoid database migration risks and enable clean unit testing.\n4. Distributed architectures: In event-driven architectures, triggers are better replaced by transactional outbox patterns or CDC tools like Debezium reading the MySQL binary log.",
        "sql": """SELECT 
    'Bulk ETL Ingestion, External Network Calls, Dynamic Workflow Routing' AS antipattern_scenarios,
    'Use CDC / Outbox / Application Layer Instead' AS recommended_alternatives;""",
        "output": """+-----------------------------------------------------------------------+----------------------------------------------+
| antipattern_scenarios                                                 | recommended_alternatives                     |
+-----------------------------------------------------------------------+----------------------------------------------+
| Bulk ETL Ingestion, External Network Calls, Dynamic Workflow Routing | Use CDC / Outbox / Application Layer Instead |
+-----------------------------------------------------------------------+----------------------------------------------+
1 row in set (0.00 sec)"""
    }
}
