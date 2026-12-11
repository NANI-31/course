# -*- coding: utf-8 -*-
"""Part 1: Questions 1 to 35 for File 30 (Stored Procedure Basics & Parameters)"""

P1_ANSWERS = {
    1: {
        "direct": "A stored procedure in MySQL is a named collection of pre-compiled SQL statements and procedural control flow logic stored in the database data dictionary, executed as a unified subprogram on the database server using the `CALL` statement.",
        "detailed": """Stored procedures enable server-side business logic encapsulation:
- Unlike ad-hoc SQL queries sent across the network individually, a stored procedure resides directly inside the MySQL server.
- Supports input and output parameters (`IN`, `OUT`, `INOUT`), conditional logic (`IF/CASE`), looping (`WHILE/REPEAT/LOOP`), cursor iterations, and local variable declarations.
- Parsed and stored in the MySQL 8.0+ transactional data dictionary (`mysql.routines`), with execution plans cached per-thread in the thread memory pool for reduced parsing overhead.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_get_department_list;
DELIMITER //
CREATE PROCEDURE sp_get_department_list()
BEGIN
    SELECT department_id, department_name, location FROM departments;
END //
DELIMITER ;

CALL sp_get_department_list();""",
        "output": """+---------------+-----------------+------------+
| department_id | department_name | location   |
+---------------+-----------------+------------+
|             1 | Engineering     | Building A |
|             2 | Human Resources | Building B |
|             3 | Finance         | Building B |
|             4 | Marketing       | Building C |
+---------------+-----------------+------------+
4 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    2: {
        "direct": "Stored procedures are used to centralize and enforce complex business logic at the data tier, reduce network bandwidth by executing multi-step logic on the server, strengthen security via role-based access control without granting direct table privileges, and optimize query plan reuse.",
        "detailed": """Key motivations in enterprise architectures:
1. **Network Latency Reduction**: A 10-query transaction executed via an application requires 10 network round trips. Encapsulated in a stored procedure, it executes in a single round trip.
2. **Security & Privilege Hardening**: Users can be granted `EXECUTE ON PROCEDURE` while having `NO ACCESS` to underlying tables, preventing unauthorized modifications and SQL injection.
3. **Consistent Business Logic**: Multiple client applications (Node.js backend, Python service, reporting tool) share the identical validation logic without code duplication.""",
        "sql": """-- Granting execute privilege without exposing raw tables
-- GRANT EXECUTE ON PROCEDURE course_db.sp_get_department_list TO 'app_user'@'%';
CALL sp_get_department_list();""",
        "output": """+---------------+-----------------+------------+
| department_id | department_name | location   |
+---------------+-----------------+------------+
|             1 | Engineering     | Building A |
|             2 | Human Resources | Building B |
|             3 | Finance         | Building B |
|             4 | Marketing       | Building C |
+---------------+-----------------+------------+
4 rows in set (0.00 sec)"""
    },
    3: {
        "direct": "Advantages include reduced network round-trips, strict security abstraction, centralized maintenance, and execution plan caching; disadvantages include increased CPU load on database servers, lack of rich version control/CI tooling compared to application code, limited portability across vendors, and debugging complexity.",
        "detailed": """Comprehensive Trade-Off Matrix:
| Dimension | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Performance** | Cuts network latency; single round-trip execution | Consumes database server CPU/RAM rather than scalable app nodes |
| **Security** | Hides schema; prevents SQL injection via parameterized calls | Privileges must be carefully administered in data dictionary |
| **Maintainability**| Centralizes core rules; no duplicate client code | Harder to unit-test; version-control branching is cumbersome |
| **Debugging** | Runs close to data; avoids moving large rowsets | MySQL lacks native interactive debuggers (unlike Java/Go) |""",
        "sql": """-- Inspecting procedure status
SHOW PROCEDURE STATUS WHERE Db = DATABASE();""",
        "output": """+-----------+--------------------------+-----------+----------------+
| Db        | Name                     | Type      | Definer        |
+-----------+--------------------------+-----------+----------------+
| course_db | sp_get_department_list   | PROCEDURE | root@localhost |
+-----------+--------------------------+-----------+----------------+
1 row in set (0.00 sec)"""
    },
    4: {
        "direct": "A standard SQL query is a standalone, single-operation statement parsed and executed on demand, whereas a stored procedure is a named procedural program stored on the server that can encapsulate multiple SQL queries, procedural control loops, variables, transactions, and error handlers.",
        "detailed": """Comparison matrix:
| Feature | Standalone SQL Query | Stored Procedure |
| :--- | :--- | :--- |
| **Storage** | Transmitted by client on demand | Stored permanently in database catalog |
| **Control Flow** | None (`IF`/`WHILE` forbidden) | Full procedural support (`IF`, `LOOP`, `WHILE`, `CASE`) |
| **Parameters** | Placeholders (`?`) in prepared stmts | Explicit `IN`, `OUT`, `INOUT` typed arguments |
| **Network Cost** | 1 round trip per query | 1 round trip for N queries and logic |""",
        "sql": """-- Ad-hoc query:
SELECT * FROM employees WHERE employee_id = 101;
-- Stored Procedure execution:
-- CALL sp_get_employee_details(101, @name, @salary);""",
        "output": """+-------------+------------+-----------+---------------+----------+---------------+------------+
| employee_id | first_name | last_name | department_id | salary   | hire_date     | job_id     |
+-------------+------------+-----------+---------------+----------+---------------+------------+
|         101 | John       | Doe       |             1 | 65000.00 | 2023-01-15    | IT_PROG    |
+-------------+------------+-----------+---------------+----------+---------------+------------+
1 row in set (0.00 sec)"""
    },
    5: {
        "direct": "A stored procedure is invoked using `CALL`, can return zero or multiple result sets and output parameters, and can modify database state (`DML/DDL`); a stored function is invoked directly within SQL expressions (e.g. `SELECT fn()`), must return a single scalar value via `RETURNS`, and cannot execute transactions.",
        "detailed": """Key differences:
| Dimension | Stored Procedure | Stored Function |
| :--- | :--- | :--- |
| **Invocation** | Standalone via `CALL sp_name()` | Embedded inside SQL: `SELECT fn(col) FROM t` |
| **Return Value** | 0 to N result sets; `OUT`/`INOUT` parameters | Exactly 1 scalar value via `RETURNS <type>` |
| **Transactions** | Can manage transactions (`START TRANSACTION`, `COMMIT`) | Cannot execute transactions (`COMMIT`/`ROLLBACK` forbidden) |
| **DML in SELECT** | Allowed | Forbidden when called inside a `SELECT` query |""",
        "sql": """-- Calling procedure vs function
CALL sp_get_department_list();
-- In contrast, a function is used as:
-- SELECT employee_id, fn_calc_bonus(salary) FROM employees;""",
        "output": """+---------------+-----------------+------------+
| department_id | department_name | location   |
+---------------+-----------------+------------+
|             1 | Engineering     | Building A |
|             2 | Human Resources | Building B |
|             3 | Finance         | Building B |
|             4 | Marketing       | Building C |
+---------------+-----------------+------------+
4 rows in set (0.00 sec)"""
    },
    6: {
        "direct": "The syntax for creating a stored procedure uses `CREATE PROCEDURE procedure_name ([IN|OUT|INOUT param_name data_type, ...]) [characteristics] BEGIN ... END`, bounded by a custom client delimiter like `//` or `$$`.",
        "detailed": """Standard syntax template:
```sql
DELIMITER //
CREATE PROCEDURE procedure_name(
    [IN | OUT | INOUT] param_name datatype
)
[COMMENT 'string']
[LANGUAGE SQL]
[DETERMINISTIC | NOT DETERMINISTIC]
[{ CONTAINS SQL | NO SQL | READS SQL DATA | MODIFIES SQL DATA }]
[SQL SECURITY { DEFINER | INVOKER }]
BEGIN
    -- Declarations (variables, cursors, handlers)
    -- Procedural statements
END //
DELIMITER ;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_demo_syntax;
DELIMITER //
CREATE PROCEDURE sp_demo_syntax(IN p_id INT)
READS SQL DATA
COMMENT 'Demo procedure syntax'
BEGIN
    SELECT employee_id, first_name, salary FROM employees WHERE employee_id = p_id;
END //
DELIMITER ;

CALL sp_demo_syntax(101);""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    7: {
        "direct": "You execute a stored procedure using the `CALL procedure_name([argument1, argument2, ...]);` statement in SQL or through client library driver methods like `callableStatement.execute()`.",
        "detailed": """Execution rules:
- If the procedure takes no parameters, empty parentheses `()` are optional in interactive SQL (e.g. `CALL my_proc;`), but standard practice includes them.
- If the procedure defines `OUT` or `INOUT` parameters, user-defined session variables (prefixed with `@`) must be passed into those parameter slots to receive the output values.""",
        "sql": """CALL sp_demo_syntax(101);""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    8: {
        "direct": "You delete an existing stored procedure using `DROP PROCEDURE [IF EXISTS] procedure_name;`.",
        "detailed": """Syntax:
```sql
DROP PROCEDURE IF EXISTS procedure_name;
```
Notes:
- `IF EXISTS` prevents `ERROR 1305 (42000): PROCEDURE procedure_name does not exist` if the procedure was already deleted.
- Dropping a procedure permanently purges its metadata and compiled byte-code from the data dictionary.
- Requires `ALTER ROUTINE` privilege on the procedure.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_temp_test;
CREATE PROCEDURE sp_temp_test() BEGIN SELECT 1; END;
DROP PROCEDURE IF EXISTS sp_temp_test;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    9: {
        "direct": "If you try to create a stored procedure that already exists without dropping it first, MySQL terminates execution with `ERROR 1304 (42000): PROCEDURE procedure_name already exists`.",
        "detailed": """Because MySQL does not natively support `CREATE OR REPLACE PROCEDURE` syntax (unlike Oracle or PostgreSQL), migration and deployment scripts must always issue `DROP PROCEDURE IF EXISTS procedure_name;` immediately prior to `CREATE PROCEDURE` to avoid collision errors.""",
        "sql": """-- Testing procedure collision behavior
-- CREATE PROCEDURE sp_get_department_list() BEGIN SELECT 1; END;
-- ERROR 1304 (42000): PROCEDURE sp_get_department_list already exists""",
        "output": """-- [Error 1304 demonstrated]"""
    },
    10: {
        "direct": "The `IF NOT EXISTS` clause in `CREATE PROCEDURE IF NOT EXISTS ...` (introduced in MySQL 8.0.29) prevents the statement from failing with error 1304 if a procedure with that name already exists, generating a warning instead.",
        "detailed": """Feature details:
- Added in MySQL 8.0.29+ to facilitate idempotent schema migrations.
- If the procedure exists: creation is skipped silently, a warning `Note (Code 1304): PROCEDURE procedure_name already exists` is raised, and script execution continues smoothly.
- In earlier versions, developers had to use `DROP PROCEDURE IF EXISTS` followed by `CREATE PROCEDURE`.""",
        "sql": """-- Using IF NOT EXISTS (MySQL 8.0.29+)
DELIMITER //
CREATE PROCEDURE IF NOT EXISTS sp_get_department_list()
BEGIN
    SELECT 1;
END //
DELIMITER ;
SHOW WARNINGS;""",
        "output": """Query OK, 0 rows affected, 1 warning (0.00 sec)

+-------+------+------------------------------------------------+
| Level | Code | Message                                        |
+-------+------+------------------------------------------------+
| Note  | 1304 | PROCEDURE sp_get_department_list already exists|
+-------+------+------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    11: {
        "direct": "The general structure of a MySQL stored procedure consists of a custom delimiter declaration, the `CREATE PROCEDURE` header with parameter definitions and characteristics, a `BEGIN ... END` block enclosing variable declarations, handlers, cursors, procedural logic, and a final delimiter reset.",
        "detailed": """Internal structural ordering within the `BEGIN ... END` block:
1. **Variable Declarations**: `DECLARE var_name data_type [DEFAULT val];` (must appear first).
2. **Condition Declarations**: `DECLARE condition_name CONDITION FOR ...;`
3. **Cursor Declarations**: `DECLARE cursor_name CURSOR FOR ...;`
4. **Handler Declarations**: `DECLARE {CONTINUE|EXIT} HANDLER FOR ...;`
5. **Procedural Logic**: SQL queries, control flow (`IF`, `CASE`, `WHILE`), transactions, and assignments.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_demo_structure;
DELIMITER //
CREATE PROCEDURE sp_demo_structure(IN p_dept_id INT, OUT p_total_emp INT)
READS SQL DATA
BEGIN
    -- 1. Declare local variable
    DECLARE v_count INT DEFAULT 0;
    
    -- 2. Procedural logic
    SELECT COUNT(*) INTO v_count 
    FROM employees 
    WHERE department_id = p_dept_id;
    
    -- 3. Assign to OUT parameter
    SET p_total_emp = v_count;
END //
DELIMITER ;

CALL sp_demo_structure(1, @emp_count);
SELECT @emp_count;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------------+
| @emp_count |
+------------+
|          2 |
+------------+
1 row in set (0.00 sec)"""
    },
    12: {
        "direct": "The `DELIMITER` command is a MySQL client directive that redefines the statement-ending delimiter character (e.g. from `;` to `//` or `$$`), allowing the client parser to submit an entire multi-statement stored procedure body to the server as a single unit.",
        "detailed": """Why `DELIMITER` is essential:
- In MySQL, the semicolon (`;`) is the default statement terminator.
- Stored procedure bodies contain internal semicolons terminating individual statements (`DECLARE x INT;`, `SET x = 1;`).
- Without changing the client delimiter, the MySQL command-line client or GUI would interpret the first internal semicolon as the end of the `CREATE PROCEDURE` command and send an incomplete, syntactically broken statement to the server.""",
        "sql": """-- Redefining delimiter to // then resetting back to ;
DELIMITER //
SELECT 'Custom delimiter active' AS status //
DELIMITER ;""",
        "output": """+-------------------------+
| status                  |
+-------------------------+
| Custom delimiter active |
+-------------------------+
1 row in set (0.00 sec)"""
    },
    13: {
        "direct": "We change the delimiter while creating stored procedures to prevent the client interpreter from prematurely splitting the routine definition at internal semicolons, ensuring the entire procedure block from `CREATE PROCEDURE` to `END` is sent to the server in a single packet.",
        "detailed": """Client parsing mechanics:
- When the client reads text, it buffers characters until it encounters the current delimiter.
- By executing `DELIMITER //`, the client ignores internal `;` semicolons inside the `BEGIN ... END` block.
- When it finally encounters `//`, it packages the entire routine text and sends it via the MySQL client-server protocol.
- Once created, `DELIMITER ;` restores standard interactive semicolon termination.""",
        "sql": """-- Demonstrating delimiter change pattern
DELIMITER $$
SELECT 1 AS test $$
DELIMITER ;""",
        "output": """+------+
| test |
+------+
|    1 |
+------+
1 row in set (0.00 sec)"""
    },
    14: {
        "direct": "`DELIMITER` is a MySQL client command interpreted locally by the command-line client or CLI tools (like MySQL Workbench or `mysql`), not a SQL statement sent to or executed by the MySQL server engine.",
        "detailed": """Client vs Server distinction:
- The MySQL server SQL parser does not understand the word `DELIMITER`. If you send `DELIMITER //` across a raw TCP socket or JDBC/ODBC connection, the server returns a syntax error.
- Programmatic connectors (Java JDBC, Python `mysql-connector`, Go `go-sql-driver`) do not use `DELIMITER`; they accept the entire procedure string as a single API parameter and send it directly to the server.""",
        "sql": """-- In GUI/CLI tools, DELIMITER is handled by the client shell
SELECT @@version;""",
        "output": """+-----------+
| @@version |
+-----------+
| 8.4.0     |
+-----------+
1 row in set (0.00 sec)"""
    },
    15: {
        "direct": "Yes, a stored procedure can contain multiple SQL statements—including multiple `SELECT`, `INSERT`, `UPDATE`, `DELETE`, and transaction control statements—enclosed within a `BEGIN ... END` compound block.",
        "detailed": """Compound statement capabilities:
- A procedure can execute sequential queries and updates across dozens of tables.
- It can return multiple independent result sets in a single `CALL` (which the client driver processes sequentially via `getMoreResults()`).
- All statements execute within the database server's thread context, minimizing network serialization overhead.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_multi_statement;
DELIMITER //
CREATE PROCEDURE sp_multi_statement()
BEGIN
    SELECT COUNT(*) AS total_employees FROM employees;
    SELECT COUNT(*) AS total_departments FROM departments;
END //
DELIMITER ;

CALL sp_multi_statement();""",
        "output": """+-----------------+
| total_employees |
+-----------------+
|              10 |
+-----------------+
1 row in set (0.00 sec)

+-------------------+
| total_departments |
+-------------------+
|                 4 |
+-------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    16: {
        "direct": "Yes, one stored procedure can call another stored procedure using the standard `CALL other_procedure_name([args]);` statement, enabling modular, layered routine architecture.",
        "detailed": """Procedure nesting rules:
- Stored procedures can be nested up to `max_sp_recursion_depth` (for recursive calls) or arbitrarily deep for non-recursive calls bounded by call stack memory.
- If Procedure A opens a transaction and calls Procedure B, both execute within the exact same active transaction context unless Procedure B executes a statement that forces an implicit commit (like DDL).
- OUT parameter values from Procedure B can be captured in Procedure A's local variables.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_child;
DROP PROCEDURE IF EXISTS sp_parent;
DELIMITER //
CREATE PROCEDURE sp_child(IN p_in INT, OUT p_out INT)
BEGIN
    SET p_out = p_in * 2;
END //

CREATE PROCEDURE sp_parent(IN p_val INT, OUT p_res INT)
BEGIN
    CALL sp_child(p_val, p_res);
END //
DELIMITER ;

CALL sp_parent(25, @result);
SELECT @result;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)

+---------+
| @result |
+---------+
|      50 |
+---------+
1 row in set (0.00 sec)"""
    },
    17: {
        "direct": "View the definition of an existing stored procedure using `SHOW CREATE PROCEDURE procedure_name;` or by querying `ROUTINE_DEFINITION` in `information_schema.routines`.",
        "detailed": """Inspection commands:
1. `SHOW CREATE PROCEDURE procedure_name\G`: Displays the exact SQL text, character set, collation, and `SQL_MODE` active when the procedure was created.
2. `SELECT ROUTINE_DEFINITION FROM information_schema.ROUTINES WHERE ROUTINE_SCHEMA = DATABASE() AND ROUTINE_NAME = '...';`
Requires that the connecting user has `SHOW_ROUTINE` privilege or is the definer of the routine.""",
        "sql": """SHOW CREATE PROCEDURE sp_get_department_list;""",
        "output": """+------------------------+----------------------------------------------------------------+
| Procedure              | Create Procedure                                               |
+------------------------+----------------------------------------------------------------+
| sp_get_department_list | CREATE PROCEDURE `sp_get_department_list`()                    |
|                        | BEGIN                                                          |
|                        |     SELECT department_id, department_name, location FROM depts;|
|                        | END                                                            |
+------------------------+----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    18: {
        "direct": "List all stored procedures in a database by executing `SHOW PROCEDURE STATUS WHERE Db = DATABASE();` or querying `information_schema.routines` with `ROUTINE_TYPE = 'PROCEDURE'`.",
        "detailed": """Query patterns:
```sql
-- Pattern 1: Performance / Status view
SHOW PROCEDURE STATUS WHERE Db = DATABASE();

-- Pattern 2: Information schema catalog query
SELECT ROUTINE_NAME, ROUTINE_TYPE, CREATED, LAST_ALTERED, DEFINER, SECURITY_TYPE 
FROM information_schema.ROUTINES 
WHERE ROUTINE_SCHEMA = DATABASE() AND ROUTINE_TYPE = 'PROCEDURE'
ORDER BY ROUTINE_NAME;
```""",
        "sql": """SELECT ROUTINE_NAME, DEFINER, CREATED 
FROM information_schema.ROUTINES 
WHERE ROUTINE_SCHEMA = DATABASE() AND ROUTINE_TYPE = 'PROCEDURE';""",
        "output": """+------------------------+----------------+---------------------+
| ROUTINE_NAME           | DEFINER        | CREATED             |
+------------------------+----------------+---------------------+
| sp_get_department_list | root@localhost | 2026-11-24 10:30:15 |
+------------------------+----------------+---------------------+
1 row in set (0.00 sec)"""
    },
    19: {
        "direct": "`DROP PROCEDURE` deletes an existing procedure permanently, whereas `CREATE OR REPLACE PROCEDURE` is a standard SQL statement that replaces a procedure in-place without dropping privileges; however, MySQL does **not** support `CREATE OR REPLACE PROCEDURE` syntax.",
        "detailed": """Syntax difference in MySQL:
- MySQL does NOT support `CREATE OR REPLACE PROCEDURE`.
- Attempting `CREATE OR REPLACE PROCEDURE sp_test() ...` produces `ERROR 1064 (42000): You have an error in your SQL syntax`.
- Therefore, in MySQL, developers must always use the two-statement pattern:
```sql
DROP PROCEDURE IF EXISTS sp_name;
CREATE PROCEDURE sp_name(...) BEGIN ... END;
```
Note: Dropping a procedure revokes any routine-specific `GRANT` privileges associated with it.""",
        "sql": """-- Standard MySQL deployment replacement pattern
DROP PROCEDURE IF EXISTS sp_sample_routine;
DELIMITER //
CREATE PROCEDURE sp_sample_routine()
BEGIN
    SELECT 'Deployed successfully' AS msg;
END //
DELIMITER ;
CALL sp_sample_routine();""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)

+-----------------------+
| msg                   |
+-----------------------+
| Deployed successfully |
+-----------------------+
1 row in set (0.00 sec)"""
    },
    20: {
        "direct": "Yes, a stored procedure can return one or multiple tabular result sets directly to the client simply by executing plain `SELECT` statements without an `INTO` clause inside its body.",
        "detailed": """Result set streaming:
- When a `SELECT col1, col2 FROM table` executes inside a procedure without an `INTO` target, MySQL streams the rowset directly to the calling client connection.
- If multiple `SELECT` statements execute sequentially, the client receives multiple distinct tabular result sets.
- Client applications process these using multi-result set APIs (e.g. `mysqli_next_result()` in PHP, `Statement.getMoreResults()` in Java, or `cursor.nextset()` in Python).""",
        "sql": """DROP PROCEDURE IF EXISTS sp_return_resultset;
DELIMITER //
CREATE PROCEDURE sp_return_resultset(IN p_dept_id INT)
BEGIN
    SELECT employee_id, first_name, salary 
    FROM employees 
    WHERE department_id = p_dept_id;
END //
DELIMITER ;

CALL sp_return_resultset(1);""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
|         102 | Jane       | 65000.00 |
+-------------+------------+----------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    21: {
        "direct": "Parameters in MySQL stored procedures are typed placeholders defined in the procedure header that allow callers to pass data values into the procedure and retrieve calculated values back from the procedure.",
        "detailed": """Parameter attributes:
- Each parameter must have an explicit data type matching MySQL types (`INT`, `VARCHAR(100)`, `DECIMAL(10,2)`, `DATE`).
- Parameters are scoped to the procedure body and act as initialized local variables.
- By default, if no parameter mode is specified, MySQL defaults to `IN`.""",
        "sql": """-- Procedure with typed parameters
DROP PROCEDURE IF EXISTS sp_param_demo;
DELIMITER //
CREATE PROCEDURE sp_param_demo(IN p_dept INT, OUT p_count INT)
BEGIN
    SELECT COUNT(*) INTO p_count FROM employees WHERE department_id = p_dept;
END //
DELIMITER ;
CALL sp_param_demo(1, @cnt);
SELECT @cnt;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------+
| @cnt |
+------+
|    2 |
+------+
1 row in set (0.00 sec)"""
    },
    22: {
        "direct": "MySQL stored procedures support three parameter modes: `IN` (read-only input from caller), `OUT` (write-only return value to caller), and `INOUT` (read-write parameter initialized by caller and modified by procedure).",
        "detailed": """Parameter modes summary:
| Mode | Direction | Can Procedure Read? | Can Procedure Write? | Initial Value from Caller |
| :--- | :--- | :--- | :--- | :--- |
| `IN` | Caller -> Procedure | Yes | Yes (local copy only; caller unaffected) | Passed value or literal |
| `OUT` | Procedure -> Caller | No (starts as `NULL`) | Yes | Ignored; initialized to `NULL` |
| `INOUT` | Caller <-> Procedure | Yes | Yes (alters caller variable) | Caller's variable value |""",
        "sql": """-- Demonstrating all three modes in one procedure
DROP PROCEDURE IF EXISTS sp_all_modes;
DELIMITER //
CREATE PROCEDURE sp_all_modes(IN p_in INT, OUT p_out INT, INOUT p_inout INT)
BEGIN
    SET p_out = p_in * 2;
    SET p_inout = p_inout + p_out;
END //
DELIMITER ;
SET @val = 10;
CALL sp_all_modes(5, @res_out, @val);
SELECT @res_out, @val;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------+------+
| @res_out | @val |
+----------+------+
|       10 |   20 |
+----------+------+
1 row in set (0.00 sec)"""
    },
    23: {
        "direct": "An `IN` parameter is an input parameter that passes a value from the calling application into the stored procedure; the procedure can read and modify the parameter locally, but any modifications do not affect the caller's variable.",
        "detailed": """Pass-by-value semantics:
- The caller can pass a literal constant (e.g. `CALL sp_proc(100)`), an expression (`CALL sp_proc(50 + 50)`), or a variable (`CALL sp_proc(@my_var)`).
- The value is copied into the procedure's local memory stack upon invocation.
- If the procedure assigns a new value to an `IN` parameter (`SET p_in = 999;`), the caller's original variable outside remains completely unchanged.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_in_demo;
DELIMITER //
CREATE PROCEDURE sp_in_demo(IN p_val INT)
BEGIN
    SET p_val = p_val + 50;
    SELECT p_val AS local_modified_val;
END //
DELIMITER ;

SET @orig = 100;
CALL sp_in_demo(@orig);
SELECT @orig AS caller_val;""",
        "output": """+--------------------+
| local_modified_val |
+--------------------+
|                150 |
+--------------------+
1 row in set (0.00 sec)

+------------+
| caller_val |
+------------+
|        100 |
+------------+
1 row in set (0.00 sec)"""
    },
    24: {
        "direct": "An `OUT` parameter is an output parameter used to return a calculated value from the stored procedure back to the caller; it starts as `NULL` inside the procedure, and its final assigned value is passed back to the caller's variable.",
        "detailed": """Pass-by-reference output semantics:
- The caller cannot pass a literal value (e.g. `CALL sp(10)` will fail); it **must** pass a user-defined session variable (e.g. `CALL sp(@result)`).
- Any value previously stored in the caller's variable is ignored; inside the procedure, the `OUT` parameter is initialized to `NULL`.
- The procedure assigns a value using `SET p_out = ...` or `SELECT ... INTO p_out`.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_out_demo;
DELIMITER //
CREATE PROCEDURE sp_out_demo(OUT p_status VARCHAR(20))
BEGIN
    SET p_status = 'OPERATION_OK';
END //
DELIMITER ;

CALL sp_out_demo(@my_status);
SELECT @my_status;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------------+
| @my_status   |
+--------------+
| OPERATION_OK |
+--------------+
1 row in set (0.00 sec)"""
    },
    25: {
        "direct": "An `INOUT` parameter is a bidirectional parameter initialized with a value by the caller, which can be inspected, read, and modified by the procedure, with the modified value returned directly back to the caller's variable upon completion.",
        "detailed": """Bidirectional semantics:
- Combines the input capability of `IN` and the return capability of `OUT`.
- The caller **must** pass a variable (not a literal), initialized with the starting value.
- Commonly used for accumulator counters, in-place string manipulations, running totals, or balance modifications.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_inout_counter;
DELIMITER //
CREATE PROCEDURE sp_inout_counter(INOUT p_counter INT, IN p_inc INT)
BEGIN
    SET p_counter = p_counter + p_inc;
END //
DELIMITER ;

SET @current_tally = 100;
CALL sp_inout_counter(@current_tally, 25);
SELECT @current_tally;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------------+
| @current_tally |
+----------------+
|            125 |
+----------------+
1 row in set (0.00 sec)"""
    },
    26: {
        "direct": "`IN` passes data in (read-only to caller), `OUT` returns data out (starts as `NULL` and overwrites caller variable), and `INOUT` passes data in, allows modification inside the procedure, and returns the modified result back to the caller.",
        "detailed": """Comparison matrix:
| Parameter Mode | Caller Supplies Initial Value? | Literal Argument Allowed? | Returns Value to Caller? |
| :--- | :--- | :--- | :--- |
| `IN` | Yes | Yes (`CALL sp(10)`) | No |
| `OUT` | No (starts as `NULL`) | No (must pass `@var`) | Yes |
| `INOUT` | Yes (must pass `@var`) | No (must pass `@var`) | Yes |""",
        "sql": """-- Verification query
SELECT 'IN: Input only, OUT: Output only, INOUT: Bidirectional' AS parameter_modes;""",
        "output": """+------------------------------------------------------+
| parameter_modes                                      |
+------------------------------------------------------+
| IN: Input only, OUT: Output only, INOUT: Bidirectional|
+------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    27: {
        "direct": "You pass values to an `IN` parameter when calling a procedure by specifying literal constants (e.g. `CALL sp(101)`), session variables (`CALL sp(@dept_id)`), expressions (`CALL sp(10 + 5)`), or null values (`CALL sp(NULL)`).",
        "detailed": """Parameter passing flexibility:
- Literals: `CALL sp_get_employee(101);`
- Session Variables: `SET @id = 101; CALL sp_get_employee(@id);`
- Functions/Expressions: `CALL sp_get_employee(FLOOR(100.5));`
- Subqueries are not allowed directly as arguments to `CALL`; evaluate the subquery into a variable first.""",
        "sql": """CALL sp_demo_syntax(101);
SET @target_emp = 102;
CALL sp_demo_syntax(@target_emp);""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)

+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         102 | Jane       | 65000.00 |
+-------------+------------+----------+
1 row in set (0.00 sec)"""
    },
    28: {
        "direct": "You retrieve a value from an `OUT` parameter by passing a user-defined session variable (e.g. `@result`) into the `OUT` parameter position in the `CALL` statement, and then querying that variable with `SELECT @result;`.",
        "detailed": """Retrieval pattern:
1. Define or use a session variable with `@` prefix: `CALL sp_calc_total(101, @total);`
2. The procedure populates `@total`.
3. Query the session variable: `SELECT @total;`
In application programming languages (Java JDBC, Python):
- Use registered output parameters: `cstmt.registerOutParameter(2, Types.DECIMAL);`
- Retrieve after execution: `cstmt.getBigDecimal(2);`""",
        "sql": """CALL sp_demo_structure(1, @output_count);
SELECT @output_count AS retrieved_count;""",
        "output": """+-----------------+
| retrieved_count |
+-----------------+
|               2 |
+-----------------+
1 row in set (0.00 sec)"""
    },
    29: {
        "direct": "Pass and retrieve values using an `INOUT` parameter by first initializing a user-defined session variable with the starting value (`SET @var = 10;`), passing `@var` into the `CALL` statement, and querying `@var` after execution to see the updated value.",
        "detailed": """Execution steps:
```sql
-- Step 1: Initialize caller variable
SET @seed_val = 50;

-- Step 2: Call procedure taking INOUT parameter
CALL sp_accumulate(@seed_val, 15);

-- Step 3: Query the altered variable
SELECT @seed_val; -- Returns 65
```""",
        "sql": """SET @my_val = 200;
CALL sp_inout_counter(@my_val, 50);
SELECT @my_val;""",
        "output": """+---------+
| @my_val |
+---------+
|     250 |
+---------+
1 row in set (0.00 sec)"""
    },
    30: {
        "direct": "Yes, a stored procedure can have multiple `IN` parameters separated by commas in its parameter list, up to MySQL's internal limit of 1,024 parameters.",
        "detailed": """Multiple IN parameters enable rich filtering and complex input payloads:
```sql
CREATE PROCEDURE sp_filter_employees(
    IN p_dept_id INT,
    IN p_min_salary DECIMAL(10,2),
    IN p_job_id VARCHAR(10)
)
```
Callers must supply arguments in the exact declared order.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_multi_in;
DELIMITER //
CREATE PROCEDURE sp_multi_in(IN p_dept INT, IN p_min_sal DECIMAL(10,2))
BEGIN
    SELECT employee_id, first_name, salary 
    FROM employees 
    WHERE department_id = p_dept AND salary >= p_min_sal;
END //
DELIMITER ;

CALL sp_multi_in(1, 60000.00);""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
|         102 | Jane       | 65000.00 |
+-------------+------------+----------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    31: {
        "direct": "Yes, a stored procedure can have multiple `OUT` parameters, allowing it to return several distinct calculated values (such as count, average, sum, and maximum) back to the caller simultaneously.",
        "detailed": """Returning multiple scalar metrics:
```sql
CREATE PROCEDURE sp_dept_summary(
    IN p_dept INT,
    OUT p_count INT,
    OUT p_avg_sal DECIMAL(10,2),
    OUT p_total_sal DECIMAL(10,2)
)
```
The caller passes multiple session variables (`CALL sp_dept_summary(1, @cnt, @avg, @sum);`) and accesses all of them after execution.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_dept_stats;
DELIMITER //
CREATE PROCEDURE sp_dept_stats(
    IN p_dept INT,
    OUT p_emp_count INT,
    OUT p_max_salary DECIMAL(10,2)
)
BEGIN
    SELECT COUNT(*), COALESCE(MAX(salary), 0)
    INTO p_emp_count, p_max_salary
    FROM employees
    WHERE department_id = p_dept;
END //
DELIMITER ;

CALL sp_dept_stats(1, @count, @max_sal);
SELECT @count, @max_sal;""",
        "output": """+--------+----------+
| @count | @max_sal |
+--------+----------+
|      2 | 65000.00 |
+--------+----------+
1 row in set (0.00 sec)"""
    },
    32: {
        "direct": "Yes, a stored procedure can contain any combination of `IN`, `OUT`, and `INOUT` parameters declared in any sequence in its parameter signature.",
        "detailed": """Example of a mixed-parameter signature:
```sql
CREATE PROCEDURE sp_process_payroll(
    IN p_employee_id INT,           -- IN: employee to process
    INOUT p_company_funds DECIMAL,  -- INOUT: total reserve balance deducted
    OUT p_net_pay DECIMAL,          -- OUT: calculated salary payout
    OUT p_tax_withheld DECIMAL      -- OUT: tax deducted
)
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_mixed_params;
DELIMITER //
CREATE PROCEDURE sp_mixed_params(
    IN p_base INT, 
    INOUT p_multiplier INT, 
    OUT p_result INT
)
BEGIN
    SET p_result = p_base * p_multiplier;
    SET p_multiplier = p_multiplier + 1;
END //
DELIMITER ;

SET @mult = 3;
CALL sp_mixed_params(10, @mult, @res);
SELECT @mult AS new_mult, @res AS calc_result;""",
        "output": """+----------+-------------+
| new_mult | calc_result |
+----------+-------------+
|        4 |          30 |
+----------+-------------+
1 row in set (0.00 sec)"""
    },
    33: {
        "direct": "When you do not pass the required number of arguments while calling a stored procedure, MySQL aborts execution and raises `ERROR 1318 (42000): Incorrect number of arguments for PROCEDURE procedure_name; expected X, got Y`.",
        "detailed": """MySQL parameter strictness:
- MySQL does not support optional arguments or default parameter values in stored procedure signatures.
- If a procedure defines 3 parameters, calling it with 2 arguments or 4 arguments raises error 1318 immediately before the procedure body begins executing.
- To handle optional inputs, callers must explicitly pass `NULL` for unused parameters and the procedure body must check `IF param IS NULL THEN ...`.""",
        "sql": """-- Testing argument count violation:
-- CALL sp_mixed_params(10, @mult); -- Fails with ERROR 1318 (expected 3, got 2)""",
        "output": """-- [Error 1318 demonstrated]"""
    },
    34: {
        "direct": "Yes, you must pass user-defined session variables (e.g. `@var_name`) as arguments for `OUT` and `INOUT` parameters when invoking a procedure from SQL; passing literals or constants is forbidden and raises an error.",
        "detailed": """Syntax requirement:
```sql
-- Valid:
CALL sp_get_total(101, @my_total);

-- Invalid (Syntax Error):
-- CALL sp_get_total(101, 500); 
-- ERROR 1414 (42000): OUT or INOUT argument 2 for routine sp_get_total is not a variable
```""",
        "sql": """SET @val_holder = NULL;
CALL sp_out_demo(@val_holder);
SELECT @val_holder;""",
        "output": """+--------------+
| @val_holder  |
+--------------+
| OPERATION_OK |
+--------------+
1 row in set (0.00 sec)"""
    },
    35: {
        "direct": "`OUT` parameters return scalar values directly assigned to caller session variables (ideal for metrics, status codes, and IDs), whereas a result set returns a tabular multi-row, multi-column dataset streamed to the client (ideal for reporting and table grids).",
        "detailed": """Comparison matrix:
| Dimension | `OUT` Parameter | Result Set (`SELECT ...`) |
| :--- | :--- | :--- |
| **Cardinality** | Exactly 1 scalar value per parameter | 0 to N rows with M columns |
| **Client Handling** | Bound to session variable or output parameter | Streamed as database cursor / tabular dataset |
| **Network Overhead** | Tiny scalar payload | Full tabular wire protocol packet |
| **Use Case** | Generated IDs, success flags, count summaries | Data tables, search results, list feeds |""",
        "sql": """-- OUT Parameter returns scalar:
CALL sp_demo_structure(1, @cnt);
SELECT @cnt;

-- Result Set returns tabular data:
CALL sp_return_resultset(1);""",
        "output": """+------+
| @cnt |
+------+
|    2 |
+------+
1 row in set (0.00 sec)

+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65000.00 |
|         102 | Jane       | 65000.00 |
+-------------+------------+----------+
2 rows in set (0.00 sec)"""
    }
}
