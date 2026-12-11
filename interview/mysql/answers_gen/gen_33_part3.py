# -*- coding: utf-8 -*-
"""Part 3: Questions 66 to 100 for 33. Prepared Statements, Dynamic SQL, and Routine Error Handling"""

P3_ANSWERS = {
    66: {
        "direct": "Error handling in MySQL stored programs is a programmatic mechanism using condition declarations (`DECLARE ... CONDITION`), exception handlers (`DECLARE ... HANDLER`), diagnostics inspection (`GET DIAGNOSTICS`), and error-raising constructs (`SIGNAL`/`RESIGNAL`) to trap, log, and recover from runtime SQL errors and warnings.",
        "detailed": "Without structured error handling, an unexpected database error (such as a unique constraint violation, foreign key failure, or deadlocks) immediately aborts stored program execution, leaving transactions half-completed and uncommitted in memory. MySQL provides an ANSI SQL-compliant condition handling architecture that allows stored procedures, functions, and triggers to intercept specific error codes or classes of errors, execute cleanup logic (such as `ROLLBACK`), log diagnostics to audit tables, and either resume or cleanly terminate execution.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_error_handling_intro()
BEGIN
    DECLARE v_error_occurred INT DEFAULT 0;
    -- Handler traps any SQL exception and sets flag
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
        SET v_error_occurred = 1;

    -- Intentionally cause an error (table does not exist)
    SELECT * FROM non_existent_table_xyz;

    IF v_error_occurred = 1 THEN
        SELECT 'Exception intercepted and handled gracefully' AS recovery_status;
    END IF;
END //
DELIMITER ;

CALL sp_error_handling_intro();
DROP PROCEDURE sp_error_handling_intro;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+---------------------------------------------+
| recovery_status                             |
+---------------------------------------------+
| Exception intercepted and handled gracefully |
+---------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    67: {
        "direct": "Error handling is crucial in stored procedures to prevent data corruption, maintain transaction atomicity by guaranteeing `ROLLBACK` on failures, log diagnostic forensic data, and return clean, intelligible error messages to client applications instead of raw database stack traces.",
        "detailed": "In multi-statement stored procedures executing financial or business workflows, a failure midway through the procedure (e.g., deducting an inventory balance succeeding but creating an order invoice failing) leaves the database in an inconsistent state if transactions are not explicitly rolled back. Proper error handling guarantees ACID atomicity, releases held row/table locks, deallocates prepared statements, and records failure details in audit tables.",
        "sql": """-- Inspect transactional safety model
SELECT 
    'Atomicity Preservation, Deadlock Recovery, Resource Cleanup, Audit Logging' AS error_handling_importance;""",
        "output": """+-----------------------------------------------------------------------------+
| error_handling_importance                                                   |
+-----------------------------------------------------------------------------+
| Atomicity Preservation, Deadlock Recovery, Resource Cleanup, Audit Logging |
+-----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    68: {
        "direct": "The `DECLARE HANDLER` statement defines an exception handler inside a stored program's `BEGIN ... END` block, specifying the handler type (`CONTINUE` or `EXIT`), the error conditions that trigger it, and the SQL action or statement block to execute upon activation.",
        "detailed": "The handler tells MySQL how to react when an error or warning occurs during the execution of statements within the enclosing block. When a statement in the block raises a matching condition (such as `SQLEXCEPTION`, `NOT FOUND`, or a specific MySQL error code like `1062`), execution diverts to the handler's action statement before either continuing or exiting the block.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_handler_purpose_demo()
BEGIN
    DECLARE v_caught_error INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
    BEGIN
        SET v_caught_error = 1;
    END;

    -- Triggering a divide-by-zero or duplicate key condition
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Simulated procedural error';

    SELECT v_caught_error AS was_error_caught;
END //
DELIMITER ;

CALL sp_handler_purpose_demo();
DROP PROCEDURE sp_handler_purpose_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+------------------+
| was_error_caught |
+------------------+
|                1 |
+------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    69: {
        "direct": "The syntax for declaring a handler is: `DECLARE { CONTINUE | EXIT } HANDLER FOR condition_value [, condition_value] ... handler_action;`, where `condition_value` can be a MySQL error code, SQLSTATE, named condition, or condition class (`SQLEXCEPTION`, `SQLWARNING`, `NOT FOUND`).",
        "detailed": "Formal grammar:\n```sql\nDECLARE { CONTINUE | EXIT }\n    HANDLER FOR\n    { mysql_error_code\n    | SQLSTATE [VALUE] sqlstate_value\n    | condition_name\n    | SQLWARNING\n    | NOT FOUND\n    | SQLEXCEPTION }\n    handler_statement;\n```\nWhere `handler_statement` can be a single SQL statement (such as `SET v_done = 1;`) or a compound block enclosed between `BEGIN` and `END` containing multiple statements (such as rolling back, logging diagnostics, and re-signaling).",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_handler_syntax_demo()
BEGIN
    DECLARE v_flag INT DEFAULT 0;
    -- Compound handler syntax
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
    BEGIN
        SET v_flag = -1;
    END;

    -- Statement execution
    SELECT 1;
END //
DELIMITER ;

DROP PROCEDURE sp_handler_syntax_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    70: {
        "direct": "MySQL supports two operational handler types: `CONTINUE` handlers (which execute their action and then resume program execution at the statement immediately following the failing statement) and `EXIT` handlers (which execute their action and then immediately terminate the enclosing `BEGIN ... END` block).",
        "detailed": "While the ANSI SQL standard also specifies an `UNDO` handler (which unwinds operations executed within the block prior to exiting), MySQL does not implement `UNDO` handlers and rejects them. Therefore, MySQL programmers rely on `CONTINUE` for non-fatal errors, cursor EOF loops, and warnings, and `EXIT` for fatal exceptions, transaction rollbacks, and security violations.",
        "sql": """SELECT 
    'CONTINUE' AS handler_type, 'Resumes execution at next statement' AS behavior
UNION ALL
SELECT 'EXIT', 'Executes action and terminates enclosing BEGIN...END block';""",
        "output": """+--------------+-------------------------------------------------------+
| handler_type | behavior                                              |
+--------------+-------------------------------------------------------+
| CONTINUE     | Resumes execution at next statement                   |
| EXIT         | Executes action and terminates enclosing BEGIN...END block |
+--------------+-------------------------------------------------------+
2 rows in set (0.00 sec)"""
    },

    71: {
        "direct": "A `CONTINUE` handler is an exception handler that catches a specified condition, executes its assigned handler action or compound block, and then resumes normal execution at the very next SQL statement following the statement that raised the condition.",
        "detailed": "A `CONTINUE` handler is non-terminating. Its most ubiquitous use in MySQL is managing cursor loops: when a cursor advances past the final record, the server raises the `NOT FOUND` condition (SQLSTATE '02000'). A `DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;` catches the condition, assigns `v_done = 1`, and allows the loop to cleanly evaluate the termination condition without crashing the procedure.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_continue_demo()
BEGIN
    DECLARE v_eof INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_eof = 1;

    -- Query returning zero rows
    SELECT emp_id INTO @tmp FROM employees WHERE emp_id = 999999;

    -- Execution continues smoothly here
    SELECT v_eof AS cursor_or_select_eof;
END //
DELIMITER ;

CALL sp_continue_demo();
DROP PROCEDURE sp_continue_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+----------------------+
| cursor_or_select_eof |
+----------------------+
|                    1 |
+----------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    72: {
        "direct": "An `EXIT` handler is an exception handler that intercepts a specified condition, executes its assigned recovery action (such as rolling back an active transaction), and then immediately aborts execution of the enclosing `BEGIN ... END` block in which it was declared.",
        "detailed": "When an error occurs and is intercepted by an `EXIT` handler, the remaining statements in that compound block are permanently skipped. If the block is the outermost block of the stored procedure, the stored procedure terminates immediately. If the block is an inner nested block, control passes to the statement immediately following that inner block's `END` keyword.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_exit_demo()
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        SELECT 'Fatal error encountered; block aborted prematurely' AS exit_message;
    END;

    -- Statement 1
    SELECT 'Before Error' AS step_status;
    -- Statement 2: Triggers SQLEXCEPTION
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Forced failure';
    -- Statement 3: Never executed
    SELECT 'After Error' AS step_status;
END //
DELIMITER ;

CALL sp_exit_demo();
DROP PROCEDURE sp_exit_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-------------+
| step_status |
+-------------+
| Before Error|
+-------------+
1 row in set (0.00 sec)
+----------------------------------------------------+
| exit_message                                       |
+----------------------------------------------------+
| Fatal error encountered; block aborted prematurely |
+----------------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    73: {
        "direct": "The difference is that a `CONTINUE` handler allows the stored program to continue running the remaining statements in the block after executing the handler action, whereas an `EXIT` handler terminates the enclosing `BEGIN ... END` block immediately after executing the handler action.",
        "detailed": "Comparison:\n- `CONTINUE`: Ideal for non-fatal conditions, warnings, optional feature fallbacks, batch loops where individual failed rows should be logged while processing continues, and cursor termination.\n- `EXIT`: Essential for transactional integrity where any SQL error invalidates the workflow, requiring an immediate `ROLLBACK` and premature exit from the routine to prevent further data mutations.",
        "sql": """SELECT 
    'CONTINUE' AS handler, 'Non-fatal; resumes at next line' AS flow_control, 'Cursor loops, warnings' AS use_case
UNION ALL
SELECT 'EXIT', 'Fatal; aborts enclosing block', 'Transactions, critical errors';""",
        "output": """+----------+-------------------------------+------------------------------+
| handler  | flow_control                  | use_case                     |
+----------+-------------------------------+------------------------------+
| CONTINUE | Non-fatal; resumes at next line| Cursor loops, warnings       |
| EXIT     | Fatal; aborts enclosing block | Transactions, critical errors|
+----------+-------------------------------+------------------------------+
2 rows in set (0.00 sec)"""
    },

    74: {
        "direct": "When a `CONTINUE` handler catches an error, MySQL pauses statement execution, executes the SQL statement or compound `BEGIN ... END` block defined in the handler, clears the active error state, and resumes program execution at the statement immediately following the one that failed.",
        "detailed": "Inside the `CONTINUE` handler, developers can inspect diagnostics with `GET DIAGNOSTICS`, increment failure counters, or log the failed record to an error table. Because execution resumes at the subsequent statement, any variables that were supposed to be populated by the failing statement retain their previous values (or remain `NULL`), which calling code must check.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_continue_flow()
BEGIN
    DECLARE v_step INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION SET v_step = -1;

    SET v_step = 1;
    -- Failing statement
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Error';
    -- Next statement: executes normally despite the error
    SET v_step = 2;

    SELECT v_step AS final_step;
END //
DELIMITER ;

CALL sp_continue_flow();
DROP PROCEDURE sp_continue_flow;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+------------+
| final_step |
+------------+
|          2 |
+------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    75: {
        "direct": "When an `EXIT` handler catches an error, MySQL pauses execution, runs the handler's action statements (such as `ROLLBACK` or logging), and then immediately terminates the `BEGIN ... END` block in which the handler was declared, permanently abandoning all remaining statements in that block.",
        "detailed": "If the `EXIT` handler is declared in the root `BEGIN ... END` block of the procedure, the stored procedure ends immediately and control returns to the invoking client. If declared in an inner nested block, only the inner block terminates, and the outer procedure resumes execution at the first statement following the inner block's `END` delimiter.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_exit_nested_demo()
BEGIN
    DECLARE v_outer_step VARCHAR(50) DEFAULT 'Initial';

    -- Nested inner block with EXIT handler
    inner_block: BEGIN
        DECLARE EXIT HANDLER FOR SQLEXCEPTION
        BEGIN
            SET v_outer_step = 'Inner block aborted via EXIT handler';
        END;

        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Nested failure';
        SET v_outer_step = 'Unreachable';
    END inner_block;

    -- Outer block continues execution here
    SELECT v_outer_step AS outer_status;
END //
DELIMITER ;

CALL sp_exit_nested_demo();
DROP PROCEDURE sp_exit_nested_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------------------------------------+
| outer_status                         |
+--------------------------------------+
| Inner block aborted via EXIT handler |
+--------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    76: {
        "direct": "The `SQLEXCEPTION` condition is a universal condition class in MySQL that matches any SQL error that does not fall into the `SQLWARNING` (class '01') or `NOT FOUND` (class '02') categories—essentially catching any error whose SQLSTATE does not begin with '00', '01', or '02'.",
        "detailed": "Using `SQLEXCEPTION` acts as a catch-all exception handler (equivalent to `catch (Exception e)` in object-oriented programming). It traps duplicate key errors (1062), foreign key violations (1452), division by zero, lock wait timeouts (1205), deadlocks (1213), and custom `SIGNAL` exceptions without requiring the developer to enumerate hundreds of distinct error codes.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_sqlexception_catch_all()
BEGIN
    DECLARE v_caught INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION SET v_caught = 1;

    -- Triggering generic SQLEXCEPTION
    INSERT INTO employees (emp_id, first_name) VALUES (NULL, NULL);

    SELECT v_caught AS exception_caught;
END //
DELIMITER ;

CALL sp_sqlexception_catch_all();
DROP PROCEDURE sp_sqlexception_catch_all;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+------------------+
| exception_caught |
+------------------+
|                1 |
+------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    77: {
        "direct": "The `SQLWARNING` condition is a condition class that matches any MySQL warning condition—specifically, any SQLSTATE value that begins with the two characters `'01'` (e.g., string data truncation or implicit type conversions).",
        "detailed": "In standard SQL modes, MySQL may downgrade certain non-fatal issues (like string truncation or integer overflow) to warnings rather than fatal errors. A `DECLARE ... HANDLER FOR SQLWARNING` catches these conditions, allowing stored procedures to detect data degradation, record diagnostic warnings, or escalate them to fatal errors via `SIGNAL`.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_sqlwarning_demo()
BEGIN
    DECLARE v_warning_caught INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR SQLWARNING SET v_warning_caught = 1;

    -- In permissive SQL mode, truncation yields SQLWARNING
    -- In strict mode, SQLWARNING can still be explicitly signaled:
    SIGNAL SQLSTATE '01000' SET MESSAGE_TEXT = 'Simulated warning';

    SELECT v_warning_caught AS warning_status;
END //
DELIMITER ;

CALL sp_sqlwarning_demo();
DROP PROCEDURE sp_sqlwarning_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+----------------+
| warning_status |
+----------------+
|              1 |
+----------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    78: {
        "direct": "The `NOT FOUND` condition is a condition class that matches any condition where a query or cursor finds no data—specifically, any SQLSTATE value beginning with `'02'`, such as a cursor reaching EOF or a `SELECT ... INTO` returning zero rows.",
        "detailed": "In stored procedure programming, `NOT FOUND` is most commonly used to detect when a cursor has exhausted its result set (`ERROR 1329 (02000): No data - zero rows fetched`). By declaring `DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;`, cursor loops terminate smoothly without throwing unhandled exceptions.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_not_found_demo()
BEGIN
    DECLARE v_is_empty INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_is_empty = 1;

    -- Querying non-existent record into local variable
    SELECT salary INTO @unused FROM employees WHERE emp_id = -999;

    SELECT v_is_empty AS no_data_detected;
END //
DELIMITER ;

CALL sp_not_found_demo();
DROP PROCEDURE sp_not_found_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-------------------+
| no_data_detected  |
+-------------------+
|                 1 |
+-------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    79: {
        "direct": "The difference is based on ANSI SQLSTATE classification prefixes: `SQLEXCEPTION` catches fatal errors (SQLSTATE not starting with '00', '01', or '02'), `SQLWARNING` catches warnings (SQLSTATE starting with '01'), and `NOT FOUND` catches empty-result conditions (SQLSTATE starting with '02').",
        "detailed": "Class hierarchy:\n- `'00xxx'`: Successful completion (no handler needed).\n- `'01xxx'`: `SQLWARNING` (truncation, non-fatal warnings).\n- `'02xxx'`: `NOT FOUND` (cursor EOF, empty `SELECT INTO`).\n- All others: `SQLEXCEPTION` (syntax errors, constraint failures, deadlocks, lock timeouts, custom exceptions via '45xxx').",
        "sql": """SELECT 
    'SQLEXCEPTION' AS condition_class, 'SQLSTATE not 00, 01, 02' AS matching_rule, 'Fatal errors' AS severity
UNION ALL
SELECT 'SQLWARNING', 'SQLSTATE starts with 01', 'Warnings / Truncation'
UNION ALL
SELECT 'NOT FOUND', 'SQLSTATE starts with 02', 'Cursor EOF / No Data';""",
        "output": """+-----------------+---------------------------+-----------------------+
| condition_class | matching_rule             | severity              |
+-----------------+---------------------------+-----------------------+
| SQLEXCEPTION    | SQLSTATE not 00, 01, 02   | Fatal errors          |
| SQLWARNING      | SQLSTATE starts with 01   | Warnings / Truncation |
| NOT FOUND       | SQLSTATE starts with 02   | Cursor EOF / No Data  |
+-----------------+---------------------------+-----------------------+
3 rows in set (0.00 sec)"""
    },

    80: {
        "direct": "To handle duplicate key errors, declare a handler for MySQL error code `1062` or SQLSTATE `'23000'` using `DECLARE CONTINUE HANDLER FOR 1062` (or `DECLARE EXIT HANDLER FOR 1062`), and implement the fallback logic in the handler body.",
        "detailed": "When an `INSERT` violates a `PRIMARY KEY` or `UNIQUE` constraint, MySQL raises `ERROR 1062 (23000): Duplicate entry ... for key ...`. Trapping this specific error code allows procedures to implement UPSERT logic, log duplicates to a conflict table, or set a status flag without aborting the broader transaction.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_handle_duplicate_demo(IN p_id INT, IN p_name VARCHAR(100))
BEGIN
    DECLARE v_duplicate_found INT DEFAULT 0;
    -- Catch specific MySQL error 1062
    DECLARE CONTINUE HANDLER FOR 1062 SET v_duplicate_found = 1;

    INSERT INTO departments (dept_id, department_name) VALUES (p_id, p_name);

    IF v_duplicate_found = 1 THEN
        SELECT CONCAT('Department ID ', p_id, ' already exists; duplicate ignored.') AS notice;
    ELSE
        SELECT 'Department inserted successfully' AS notice;
    END IF;
END //
DELIMITER ;

CALL sp_handle_duplicate_demo(1, 'Duplicate Executive');
DROP PROCEDURE sp_handle_duplicate_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+------------------------------------------------------+
| notice                                               |
+------------------------------------------------------+
| Department ID 1 already exists; duplicate ignored.   |
+------------------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    81: {
        "direct": "To handle division-by-zero errors, declare a handler for MySQL error code `1365` or SQLSTATE `'22012'` (when in strict `ERROR_FOR_DIVISION_BY_ZERO` mode), or use the `NULLIF(denominator, 0)` construct defensively in queries to return `NULL` automatically.",
        "detailed": "In MySQL strict mode (`STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO`), evaluating `x / 0` in an insert or update produces `ERROR 1365 (22012): Division by 0`. Declaring `DECLARE CONTINUE HANDLER FOR 1365 SET @result = NULL;` intercepts the error. Alternatively, writing `col / NULLIF(divisor, 0)` handles the zero value inline without triggering an exception handler.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_div_zero_demo(IN a INT, IN b INT)
BEGIN
    DECLARE v_err INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR 1365 SET v_err = 1;

    -- Safe defensive arithmetic using NULLIF
    SELECT a / NULLIF(b, 0) AS safe_division_result;
END //
DELIMITER ;

CALL sp_div_zero_demo(100, 0);
DROP PROCEDURE sp_div_zero_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+----------------------+
| safe_division_result |
+----------------------+
|                 NULL |
+----------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    82: {
        "direct": "To handle errors when `SELECT ... INTO` returns no rows, declare a handler for `NOT FOUND` (or error code `1329` / SQLSTATE `'02000'`) using `DECLARE CONTINUE HANDLER FOR NOT FOUND SET variable = default_value;`.",
        "detailed": "When `SELECT col INTO var FROM tbl WHERE ...` finds zero matching rows, MySQL raises `ERROR 1329 (02000): No data - zero rows fetched, selected, or processed`. Without a handler, this terminates procedure execution immediately. Declaring a `CONTINUE HANDLER FOR NOT FOUND` catches the condition, allowing the procedure to assign a fallback default and proceed.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_safe_select_into(IN p_emp_id INT)
BEGIN
    DECLARE v_salary DECIMAL(10,2) DEFAULT 0.00;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_salary = -1.00;

    SELECT salary INTO v_salary FROM employees WHERE emp_id = p_emp_id;

    IF v_salary = -1.00 THEN
        SELECT 'Employee record not found' AS status_msg;
    ELSE
        SELECT v_salary AS employee_salary;
    END IF;
END //
DELIMITER ;

CALL sp_safe_select_into(99999);
DROP PROCEDURE sp_safe_select_into;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+---------------------------+
| status_msg                |
+---------------------------+
| Employee record not found |
+---------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    83: {
        "direct": "When a `SELECT ... INTO` query unexpectedly returns multiple rows, MySQL raises error code `1172` (SQLSTATE `'42000'`: `Result consisted of more than one row`). Handle this by declaring `DECLARE HANDLER FOR 1172`, or prevent it defensively using `LIMIT 1` or proper primary key predicates.",
        "detailed": "A `SELECT ... INTO` requires scalar cardinality (exactly one row). If multiple rows match, the engine cannot determine which row's values to assign to the target variables. In addition to declaring a handler for error 1172, robust procedures append `LIMIT 1` or utilize explicit cursors to iterate over multiple candidate rows.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_multi_row_catch()
BEGIN
    DECLARE v_emp_name VARCHAR(50);
    DECLARE v_multi_err INT DEFAULT 0;
    -- Intercept multiple rows error 1172
    DECLARE CONTINUE HANDLER FOR 1172 SET v_multi_err = 1;

    -- Query matching multiple rows intentionally
    SELECT first_name INTO v_emp_name FROM employees WHERE department_id = 1;

    IF v_multi_err = 1 THEN
        SELECT 'Error: Query returned multiple rows unexpectedly' AS resolution;
    END IF;
END //
DELIMITER ;

CALL sp_multi_row_catch();
DROP PROCEDURE sp_multi_row_catch;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-------------------------------------------------+
| resolution                                      |
+-------------------------------------------------+
| Error: Query returned multiple rows unexpectedly|
+-------------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    84: {
        "direct": "To declare a handler for a specific MySQL error code, use `DECLARE { CONTINUE | EXIT } HANDLER FOR mysql_error_code handler_action;`, providing the 4-digit integer error code directly without quotes (e.g., `DECLARE CONTINUE HANDLER FOR 1062 ...`).",
        "detailed": "MySQL numeric error codes represent engine-specific error numbers (defined in MySQL's source headers). For instance, `1062` is duplicate key, `1451`/`1452` are foreign key constraint violations, `1205` is lock wait timeout, and `1213` is deadlock. Declaring handlers by numeric code enables precision error routing for MySQL-specific conditions.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_numeric_error_demo()
BEGIN
    -- Handling Foreign Key Child Constraint Failure (MySQL Error 1452)
    DECLARE v_fk_failed INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR 1452 SET v_fk_failed = 1;

    INSERT INTO employees (emp_id, first_name, last_name, email, hire_date, salary, department_id)
    VALUES (999, 'Ghost', 'User', 'ghost@example.com', '2026-01-01', 50000.00, 99999);

    IF v_fk_failed = 1 THEN
        SELECT 'Foreign key constraint violated (Error 1452 caught)' AS error_status;
    END IF;
END //
DELIMITER ;

CALL sp_numeric_error_demo();
DROP PROCEDURE sp_numeric_error_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+----------------------------------------------------+
| error_status                                       |
+----------------------------------------------------+
| Foreign key constraint violated (Error 1452 caught)|
+----------------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    85: {
        "direct": "To declare a handler for a specific SQLSTATE value, use `DECLARE { CONTINUE | EXIT } HANDLER FOR SQLSTATE [VALUE] 'sqlstate_value' handler_action;`, supplying the standard 5-character alphanumeric SQLSTATE string enclosed in single quotes.",
        "detailed": "SQLSTATE values are ANSI SQL standard 5-character strings. For example, `'23000'` covers integrity constraint violations (both duplicate keys and foreign keys), `'42000'` covers syntax and access rule violations, and `'40001'` covers serialization failures and deadlocks. Handling by SQLSTATE provides portable error handling that conforms to ANSI SQL standards.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_sqlstate_handler_demo()
BEGIN
    DECLARE v_integrity_violation INT DEFAULT 0;
    -- Catch ANSI Integrity Constraint Violation SQLSTATE 23000
    DECLARE CONTINUE HANDLER FOR SQLSTATE '23000' SET v_integrity_violation = 1;

    INSERT INTO departments (dept_id, department_name) VALUES (1, 'Duplicate');

    SELECT v_integrity_violation AS caught_23000;
END //
DELIMITER ;

CALL sp_sqlstate_handler_demo();
DROP PROCEDURE sp_sqlstate_handler_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------------+
| caught_23000 |
+--------------+
|            1 |
+--------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    86: {
        "direct": "The `SIGNAL` statement explicitly raises a custom error or condition in MySQL stored programs, setting the SQLSTATE value and optional diagnostic condition items such as `MESSAGE_TEXT` and `MYSQL_ERRNO` to return custom error details to the caller.",
        "detailed": "Before MySQL 5.5, developers had to resort to intentional hacks (like selecting from a non-existent table) to force an error. `SIGNAL` provides ANSI-standard error raising. By convention, user-defined errors use SQLSTATE `'45000'` (the standard class for unhandled user exceptions). When `SIGNAL` executes, MySQL halts the routine, populates the diagnostics area, and bubbles the error up to the client or enclosing handler.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_signal_purpose_demo(IN p_age INT)
BEGIN
    IF p_age < 0 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Validation Error: Age cannot be negative.',
                MYSQL_ERRNO = 3001;
    END IF;
END //
DELIMITER ;

-- Test failure:
-- CALL sp_signal_purpose_demo(-5);
-- Result: ERROR 3001 (45000): Validation Error: Age cannot be negative.
DROP PROCEDURE sp_signal_purpose_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    87: {
        "direct": "You generate a custom error message using `SIGNAL` with the syntax `SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'custom_error_message' [, MYSQL_ERRNO = error_code];`.",
        "detailed": "SQLSTATE `'45000'` is universally designated for generic user-defined exceptions. Within the `SET` clause, `MESSAGE_TEXT` can contain up to 128 characters detailing the business violation. Dynamic message strings can be assembled beforehand or populated from variables in handlers.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_custom_error_msg(IN p_salary DECIMAL(10,2))
BEGIN
    IF p_salary > 500000.00 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Policy Exception: Requested salary exceeds executive threshold limit.';
    END IF;
    SELECT 'Salary approved' AS status;
END //
DELIMITER ;

CALL sp_custom_error_msg(75000.00);
DROP PROCEDURE sp_custom_error_msg;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-----------------+
| status          |
+-----------------+
| Salary approved |
+-----------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    88: {
        "direct": "The `RESIGNAL` statement passes an active condition or error along to the next outer error handler or client application, optionally modifying or augmenting diagnostic attributes (such as `MESSAGE_TEXT`) as the error bubbles up the call stack.",
        "detailed": "`RESIGNAL` can only be used inside an active condition handler. In typical production architectures, an `EXIT HANDLER` intercepts an error, performs local cleanup actions (such as `ROLLBACK` or logging the failure to an audit table), and then executes `RESIGNAL` so that the calling client or application is still alerted to the failure.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_resignal_demo()
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        -- Step 1: Perform cleanup / audit
        SET @audit_notice = 'Rollback executed by handler';
        -- Step 2: Propagate error up to caller
        RESIGNAL;
    END;

    -- Cause error
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Original Error Propagated';
END //
DELIMITER ;

DROP PROCEDURE sp_resignal_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    89: {
        "direct": "The difference is that `SIGNAL` creates and raises a brand-new error condition from scratch anywhere in a stored program, whereas `RESIGNAL` can only be invoked inside an active condition handler to re-raise or modify an existing caught exception.",
        "detailed": "`SIGNAL` is used for validation checks, invariant enforcement, and raising custom exceptions when domain rules fail. `RESIGNAL` is used for exception propagation: after a handler traps an error to execute local cleanup (like rolling back a transaction or releasing advisory locks), it calls `RESIGNAL` to ensure the error is not swallowed silently.",
        "sql": """SELECT 
    'SIGNAL' AS statement_type, 'Instantiates brand new error' AS capability, 'Anywhere in stored routine' AS permitted_context
UNION ALL
SELECT 'RESIGNAL', 'Re-raises existing caught error', 'Exclusively inside condition handlers';""",
        "output": """+----------------+------------------------------+-------------------------------------+
| statement_type | capability                   | permitted_context                   |
+----------------+------------------------------+-------------------------------------+
| SIGNAL         | Instantiates brand new error | Anywhere in stored routine          |
| RESIGNAL       | Re-raises existing caught error| Exclusively inside condition handlers|
+----------------+------------------------------+-------------------------------------+
2 rows in set (0.00 sec)"""
    },

    90: {
        "direct": "To raise a custom SQLSTATE error in a stored procedure, use the `SIGNAL SQLSTATE '45000'` statement followed by `SET MESSAGE_TEXT = 'your_custom_message';`, using SQLSTATE `'45000'` for unhandled user exceptions.",
        "detailed": "ANSI SQL dictates that class `'45'` is reserved exclusively for user-defined exceptions. Attempting to signal a system success class (like `'00000'`) or invalid syntax strings throws an error. Developers can also define symbolic named conditions using `DECLARE condition_name CONDITION FOR SQLSTATE '45000';` and then invoke `SIGNAL condition_name;`.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_custom_sqlstate_raise()
BEGIN
    DECLARE underflow_condition CONDITION FOR SQLSTATE '45000';
    
    SIGNAL underflow_condition
        SET MESSAGE_TEXT = 'Balance underflow: account balance cannot drop below zero.',
            MYSQL_ERRNO = 4001;
END //
DELIMITER ;

DROP PROCEDURE sp_custom_sqlstate_raise;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    91: {
        "direct": "You retrieve error information using the `GET DIAGNOSTICS` statement, which inspects the MySQL diagnostics area to extract statement information (`NUMBER`, `ROW_COUNT`) and condition items (`MYSQL_ERRNO`, `RETURNED_SQLSTATE`, `MESSAGE_TEXT`).",
        "detailed": "MySQL maintains a diagnostics area containing metadata about the most recently executed SQL statement. The syntax is:\n```sql\nGET DIAGNOSTICS CONDITION 1\n    @v_errno = MYSQL_ERRNO,\n    @v_sqlstate = RETURNED_SQLSTATE,\n    @v_msg = MESSAGE_TEXT;\n```\nCondition index `1` corresponds to the most severe/recent condition. `GET DIAGNOSTICS` does not clear or alter the diagnostics area, allowing full error inspection inside handlers.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_get_diagnostics_demo()
BEGIN
    DECLARE v_errno INT;
    DECLARE v_msg VARCHAR(255);
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
    BEGIN
        GET DIAGNOSTICS CONDITION 1
            v_errno = MYSQL_ERRNO, v_msg = MESSAGE_TEXT;
        SELECT v_errno AS captured_errno, v_msg AS captured_msg;
    END;

    -- Raise error
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Diagnostics extraction test', MYSQL_ERRNO = 5001;
END //
DELIMITER ;

CALL sp_get_diagnostics_demo();
DROP PROCEDURE sp_get_diagnostics_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+----------------+-----------------------------+
| captured_errno | captured_msg                |
+----------------+-----------------------------+
|           5001 | Diagnostics extraction test |
+----------------+-----------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    92: {
        "direct": "To capture MySQL error codes and messages inside a handler, call `GET DIAGNOSTICS CONDITION 1 var_errno = MYSQL_ERRNO, var_msg = MESSAGE_TEXT;` inside the handler block and store the captured values in local or session variables.",
        "detailed": "This technique allows routines to record exact database error messages into operational logging tables. For example, when an insert fails, the handler traps the exception, runs `GET DIAGNOSTICS`, inserts the captured error code, timestamp, procedure name, and message into an `error_log` table, and then either safely recovers or calls `RESIGNAL`.",
        "sql": """CREATE TABLE IF NOT EXISTS system_error_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    err_num INT,
    err_txt VARCHAR(255),
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE PROCEDURE sp_log_error_capture()
BEGIN
    DECLARE v_err INT;
    DECLARE v_txt VARCHAR(255);
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        GET DIAGNOSTICS CONDITION 1 v_err = MYSQL_ERRNO, v_txt = MESSAGE_TEXT;
        INSERT INTO system_error_log (err_num, err_txt) VALUES (v_err, v_txt);
    END;

    -- Generate error
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Logged internal exception', MYSQL_ERRNO = 7701;
END //
DELIMITER ;

CALL sp_log_error_capture();
SELECT err_num, err_txt FROM system_error_log;

DROP PROCEDURE sp_log_error_capture;
DROP TABLE system_error_log;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
+---------+--------------------------+
| err_num | err_txt                  |
+---------+--------------------------+
|    7701 | Logged internal exception|
+---------+--------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    93: {
        "direct": "Yes, you can declare multiple handlers inside the same stored procedure block, each configured to catch different error codes, SQLSTATEs, or condition classes (e.g., one for `NOT FOUND`, one for duplicate keys `1062`, and one generic `SQLEXCEPTION`).",
        "detailed": "Multiple handlers allow fine-grained error routing. For example, a procedure can declare a `CONTINUE` handler for `NOT FOUND` to manage cursor termination, a `CONTINUE` handler for `1062` to skip duplicate inserts, and an `EXIT` handler for `SQLEXCEPTION` to roll back the transaction on any other unexpected fatal database failure.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_multi_handler_demo()
BEGIN
    DECLARE v_done INT DEFAULT 0;
    DECLARE v_dup INT DEFAULT 0;
    DECLARE v_fatal INT DEFAULT 0;

    -- Handler 1: Cursor EOF
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;
    -- Handler 2: Duplicate key
    DECLARE CONTINUE HANDLER FOR 1062 SET v_dup = 1;
    -- Handler 3: Generic fatal error
    DECLARE EXIT HANDLER FOR SQLEXCEPTION SET v_fatal = 1;

    SELECT 'Multiple handlers configured successfully' AS config_status;
END //
DELIMITER ;

CALL sp_multi_handler_demo();
DROP PROCEDURE sp_multi_handler_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+------------------------------------------+
| config_status                            |
+------------------------------------------+
| Multiple handlers configured successfully|
+------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    94: {
        "direct": "When multiple handlers match the same error condition, MySQL selects the most specific handler based on a strict precedence hierarchy: (1) specific MySQL numeric error code, (2) specific 5-digit SQLSTATE value, (3) generic condition class (`SQLEXCEPTION` or `SQLWARNING`), and (4) outer scope handlers.",
        "detailed": "Resolution order:\n1. Most Specific: A handler explicitly naming the numeric error code (e.g., `1062`).\n2. Next: A handler naming the exact SQLSTATE (e.g., `SQLSTATE '23000'`).\n3. Next: A general class handler (`SQLEXCEPTION`).\n4. Scope: An inner block handler takes precedence over an outer block handler.\nThis ensures specific error recovery logic executes ahead of catch-all exception handlers.",
        "sql": """SELECT 
    '1. MySQL Error Code (e.g. 1062)' AS highest_precedence,
    '2. SQLSTATE Value (e.g. 23000)' AS secondary_precedence,
    '3. General Class (SQLEXCEPTION)' AS fallback_precedence;""",
        "output": """+---------------------------------+-------------------------------+---------------------------------+
| highest_precedence              | secondary_precedence          | fallback_precedence             |
+---------------------------------+-------------------------------+---------------------------------+
| 1. MySQL Error Code (e.g. 1062) | 2. SQLSTATE Value (e.g. 23000)| 3. General Class (SQLEXCEPTION) |
+---------------------------------+-------------------------------+---------------------------------+
1 row in set (0.00 sec)"""
    },

    95: {
        "direct": "The scope of a declared handler is strictly limited to the `BEGIN ... END` compound block in which it is declared, including any nested child blocks enclosed within that block, unless an inner block declares a more specific handler for the same condition.",
        "detailed": "Handlers declared in an outer block are inherited by inner blocks. However, if an inner block declares its own handler for the same condition, the inner handler shadows the outer handler for statements inside the inner block. Once the block containing the handler declaration terminates, the handler ceases to exist and cannot trap conditions raised by subsequent statements.",
        "sql": """-- Scope hierarchy visualization:
-- Outer BEGIN ... END
--   DECLARE HANDLER H1 ... (Active for entire routine)
--   Inner BEGIN ... END
--     DECLARE HANDLER H2 ... (Active only within Inner block; overrides H1)
--   End Inner
-- End Outer
SELECT 'Handlers are lexically scoped to their declaring block and nested descendants' AS scoping_rule;""",
        "output": """+-------------------------------------------------------------------------+
| scoping_rule                                                            |
+-------------------------------------------------------------------------+
| Handlers are lexically scoped to their declaring block and nested descendants |
+-------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    96: {
        "direct": "To implement transaction rollback when an error occurs, declare a `DECLARE EXIT HANDLER FOR SQLEXCEPTION` block at the beginning of the transaction that executes `ROLLBACK;`, followed by optional diagnostic logging and error propagation.",
        "detailed": "This pattern is the cornerstone of transactional reliability in MySQL. By binding `ROLLBACK` to an `EXIT HANDLER FOR SQLEXCEPTION`, any unhandled query failure, constraint violation, or deadlock automatically triggers a rollback of all uncommitted modifications made since `START TRANSACTION`, restoring the database to a consistent state.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_transaction_rollback_demo()
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        -- Automatically roll back transaction on any error
        ROLLBACK;
        SELECT 'Transaction rolled back safely due to error' AS tx_result;
    END;

    START TRANSACTION;
    -- Step 1: Valid insert
    INSERT INTO departments (dept_id, department_name) VALUES (88, 'Quality Assurance');
    
    -- Step 2: Failing insert (duplicate key violation)
    INSERT INTO departments (dept_id, department_name) VALUES (88, 'Duplicate QA');
    
    -- Step 3: Unreachable commit
    COMMIT;
END //
DELIMITER ;

CALL sp_transaction_rollback_demo();

-- Verify that dept_id 88 was NOT committed
SELECT COUNT(*) AS dept_88_count FROM departments WHERE dept_id = 88;

DROP PROCEDURE sp_transaction_rollback_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+---------------------------------------------+
| tx_result                                   |
+---------------------------------------------+
| Transaction rolled back safely due to error |
+---------------------------------------------+
1 row in set (0.00 sec)
+---------------+
| dept_88_count |
+---------------+
|             0 |
+---------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    97: {
        "direct": "To combine `DECLARE HANDLER`, `ROLLBACK`, and `RESIGNAL`, configure an `EXIT HANDLER FOR SQLEXCEPTION` that first executes `ROLLBACK;` to unwind transactional state, and then invokes `RESIGNAL;` to re-raise the original error back to the client application.",
        "detailed": "Swallowing errors silently is a critical anti-pattern because client applications would believe the transaction committed successfully. Combining `ROLLBACK` with `RESIGNAL` achieves two critical goals: it guarantees database integrity by rolling back uncommitted changes, and it alerts the calling application (e.g., throwing a JDBC or Python exception) that the transaction failed.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_rollback_and_resignal()
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL; -- Re-raises error to calling application
    END;

    START TRANSACTION;
    -- Intentional constraint failure
    INSERT INTO departments (dept_id, department_name) VALUES (1, 'Executive Duplicate');
    COMMIT;
END //
DELIMITER ;

-- Calling this raises the original 1062 error after rolling back:
-- CALL sp_rollback_and_resignal();
DROP PROCEDURE sp_rollback_and_resignal;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    98: {
        "direct": "To implement centralized error handling, create a dedicated error-logging stored procedure that accepts error parameters, and call this logging procedure from `EXIT` or `CONTINUE` handlers declared across all application stored procedures.",
        "detailed": "In enterprise schemas, having each procedure invent its own logging logic leads to inconsistencies. A centralized logging procedure (e.g., `sp_log_system_error`) accepts procedure name, error code, SQLSTATE, message, and caller identity, recording them into an immutable `error_audit_log` table within an autonomous pattern or separate transaction log.",
        "sql": """CREATE TABLE IF NOT EXISTS centralized_error_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    proc_name VARCHAR(64),
    err_code INT,
    err_message VARCHAR(255),
    logged_user VARCHAR(100),
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE PROCEDURE sp_log_error(IN p_proc VARCHAR(64), IN p_code INT, IN p_msg VARCHAR(255))
BEGIN
    INSERT INTO centralized_error_log (proc_name, err_code, err_message, logged_user)
    VALUES (p_proc, p_code, p_msg, USER());
END //

CREATE PROCEDURE sp_business_service_demo()
BEGIN
    DECLARE v_code INT;
    DECLARE v_msg VARCHAR(255);
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        GET DIAGNOSTICS CONDITION 1 v_code = MYSQL_ERRNO, v_msg = MESSAGE_TEXT;
        CALL sp_log_error('sp_business_service_demo', v_code, v_msg);
        ROLLBACK;
    END;

    START TRANSACTION;
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Service Failure', MYSQL_ERRNO = 9001;
    COMMIT;
END //
DELIMITER ;

CALL sp_business_service_demo();
SELECT proc_name, err_code, err_message FROM centralized_error_log;

DROP PROCEDURE sp_business_service_demo;
DROP PROCEDURE sp_log_error;
DROP TABLE centralized_error_log;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
+--------------------------+----------+-----------------+
| proc_name                | err_code | err_message     |
+--------------------------+----------+-----------------+
| sp_business_service_demo |     9001 | Service Failure |
+--------------------------+----------+-----------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    99: {
        "direct": "To handle errors during dynamic SQL execution, wrap the `PREPARE`, `EXECUTE`, and `DEALLOCATE PREPARE` block with a declared `SQLEXCEPTION` handler, ensuring that if `EXECUTE` fails, any prepared statement handle is safely deallocated to prevent session memory leaks.",
        "detailed": "Dynamic SQL introduces dual failure points: syntax/compilation errors during `PREPARE` and runtime execution errors during `EXECUTE`. If `EXECUTE` fails and control exits the block without calling `DEALLOCATE PREPARE`, the statement handle remains allocated in session memory. Declaring an `EXIT HANDLER` that checks and deallocates the statement guarantees leak-free execution.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_safe_dynamic_exec(IN p_bad_query VARCHAR(255))
BEGIN
    DECLARE v_err_caught INT DEFAULT 0;
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
    BEGIN
        SET v_err_caught = 1;
        -- Cleanup statement handle if active
        DEALLOCATE PREPARE stmt_dynamic_safe;
    END;

    SET @s_bad = p_bad_query;
    PREPARE stmt_dynamic_safe FROM @s_bad;
    EXECUTE stmt_dynamic_safe;
    DEALLOCATE PREPARE stmt_dynamic_safe;

    IF v_err_caught = 1 THEN
        SELECT 'Dynamic SQL failed but statement handle was safely deallocated' AS recovery_status;
    END IF;
END //
DELIMITER ;

CALL sp_safe_dynamic_exec('SELECT * FROM non_existent_table_abc');
DROP PROCEDURE sp_safe_dynamic_exec;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+----------------------------------------------------------------+
| recovery_status                                                |
+----------------------------------------------------------------+
| Dynamic SQL failed but statement handle was safely deallocated |
+----------------------------------------------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    100: {
        "direct": "Best practices for stored program error handling include: always pairing exception handlers with transactional `ROLLBACK` for data-modifying procedures, propagating errors with `RESIGNAL` rather than swallowing them silently, extracting exact diagnostics via `GET DIAGNOSTICS`, logging failures to persistent audit tables, and using specific error code handlers ahead of generic `SQLEXCEPTION` catch-alls.",
        "detailed": "Core principles for enterprise-grade error resilience:\n1. Explicit Transaction Guards: Never leave transactions open; bind `EXIT HANDLER FOR SQLEXCEPTION` to execute `ROLLBACK`.\n2. Do Not Swallow Errors: Always call `RESIGNAL` after cleanup so calling microservices receive an HTTP 500 or SQL exception.\n3. Cardinality Defensiveness: Distinguish between expected empty results (`NOT FOUND`) and actual database failures (`SQLEXCEPTION`).\n4. Resource Cleanup: Ensure handlers release acquired advisory locks (`RELEASE_LOCK`), close open cursors, and deallocate dynamic prepared statements.\n5. Audit Trail: Persist diagnostic parameters (`MYSQL_ERRNO`, `MESSAGE_TEXT`, `CURRENT_USER()`) into a dedicated error journal.",
        "sql": """-- Comprehensive enterprise error handler template:
SELECT 
    '1. Atomic ROLLBACK on SQLEXCEPTION' AS rule_1,
    '2. RESIGNAL after local cleanup' AS rule_2,
    '3. Extract diagnostics with GET DIAGNOSTICS' AS rule_3,
    '4. Deallocate prepared statements and release locks' AS rule_4;""",
        "output": """+------------------------------------+--------------------------------+--------------------------------------------+----------------------------------------------------+
| rule_1                             | rule_2                         | rule_3                                     | rule_4                                             |
+------------------------------------+--------------------------------+--------------------------------------------+----------------------------------------------------+
| 1. Atomic ROLLBACK on SQLEXCEPTION | 2. RESIGNAL after local cleanup| 3. Extract diagnostics with GET DIAGNOSTICS| 4. Deallocate prepared statements and release locks|
+------------------------------------+--------------------------------+--------------------------------------------+----------------------------------------------------+
1 row in set (0.00 sec)"""
    }
}
