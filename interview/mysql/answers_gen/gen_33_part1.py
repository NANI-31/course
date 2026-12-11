# -*- coding: utf-8 -*-
"""Part 1: Questions 1 to 30 for 33. Prepared Statements, Dynamic SQL, and Routine Error Handling"""

P1_ANSWERS = {
    1: {
        "direct": "A prepared statement in MySQL is a database server feature that compiles, parses, and optimizes a SQL template containing parameter placeholders (`?`) once, allowing it to be executed repeatedly with different parameter values across the lifetime of a client session.",
        "detailed": "Prepared statements operate through a two-phase execution lifecycle. In the preparation phase, the client sends a statement template to the server via the binary client-server protocol (`COM_STMT_PREPARE`) or SQL syntax (`PREPARE stmt FROM ...`). MySQL parses the SQL text, builds an abstract syntax tree (AST), validates table and column permissions, and allocates an internal statement execution plan. In the execution phase (`COM_STMT_EXECUTE` or `EXECUTE stmt USING ...`), the client transmits only the parameter values, which the server binds directly to the compiled plan without re-parsing, eliminating redundant compilation overhead and providing complete immunity against SQL injection.",
        "sql": """-- Prepare a parameterized query template
PREPARE stmt_emp_by_dept FROM 
    'SELECT emp_id, first_name, last_name, salary 
     FROM employees 
     WHERE department_id = ?';

SET @dept = 1;
EXECUTE stmt_emp_by_dept USING @dept;

DEALLOCATE PREPARE stmt_emp_by_dept;""",
        "output": """Statement prepared
+--------+------------+-----------+----------+
| emp_id | first_name | last_name | salary   |
+--------+------------+-----------+----------+
|    101 | John       | Doe       | 85000.00 |
|    102 | Jane       | Smith     | 92000.00 |
|    105 | Robert     | Lee       | 78000.00 |
+--------+------------+-----------+----------+
3 rows in set (0.00 sec)
Statement deallocated"""
    },

    2: {
        "direct": "The primary advantages of prepared statements are complete immunity against SQL injection attacks, significant CPU efficiency through parse-once execute-many statement compilation, and reduced network bandwidth via the compact MySQL binary protocol.",
        "detailed": "Architectural benefits include:\n1. Security: Parameter values are transmitted separately from the SQL statement template and are treated strictly as data literals by the parser, completely neutralizing SQL injection exploits.\n2. Query Parsing Optimization: When running repeated queries inside loops or batch ingestion routines, MySQL skips lexical analysis, syntactic parsing, and permission verification for subsequent executions.\n3. Binary Protocol Efficiency: Client drivers (e.g., Connector/J, Connector/Python, Go-MySQL-Driver) exchange data in native binary formats (integers, floats, dates) rather than serializing all fields to text and re-parsing strings on the server.\n4. Plan Stability: The prepared statement maintains its cached execution plan across multiple iterations in the current session.",
        "sql": """-- Inspect current prepared statements allocated on server
SHOW GLOBAL STATUS LIKE 'Prepared_stmt_count';""",
        "output": """+---------------------+-------+
| Variable_name       | Value |
+---------------------+-------+
| Prepared_stmt_count | 0     |
+---------------------+-------+
1 row in set (0.00 sec)"""
    },

    3: {
        "direct": "The difference is that a regular SQL query is sent as raw text over the text protocol and parsed, validated, and optimized anew on every single execution, whereas a prepared statement separates the query structure from the data, compiling the query once and binding parameter values dynamically during execution.",
        "detailed": "In standard regular queries (`COM_QUERY`), the entire SQL statement string—including literal values—must be transmitted across the wire, lexically scanned, and parsed into a syntax tree every time. If a user inputs malicious characters (`' OR 1=1 --`), the text parser evaluates them as SQL grammar. In prepared statements (`COM_STMT_PREPARE` and `COM_STMT_EXECUTE`), the query template is compiled with placeholder markers (`?`). Subsequent executions transmit only binary parameter packets, ensuring parameters can never alter the syntax tree structure.",
        "sql": """-- Regular query execution: full text parse every time
SELECT emp_id, first_name FROM employees WHERE emp_id = 101;

-- Prepared statement: compiled template with dynamic execution
PREPARE stmt_emp FROM 'SELECT emp_id, first_name FROM employees WHERE emp_id = ?';
SET @id = 101;
EXECUTE stmt_emp USING @id;
DEALLOCATE PREPARE stmt_emp;""",
        "output": """+--------+------------+
| emp_id | first_name |
+--------+------------+
|    101 | John       |
+--------+------------+
1 row in set (0.00 sec)
+--------+------------+
| emp_id | first_name |
+--------+------------+
|    101 | John       |
+--------+------------+
1 row in set (0.00 sec)"""
    },

    4: {
        "direct": "The `PREPARE` statement compiles and assigns a name to a SQL statement template supplied as a string literal or user-defined variable, verifying its syntax and permissions and caching the resulting execution structure in session memory.",
        "detailed": "When `PREPARE stmt_name FROM preparable_stmt` is executed, the statement handler creates an internal data structure in the session's prepared statement cache. If `preparable_stmt` is invalid or references nonexistent tables, MySQL immediately returns a syntax error or semantic failure. Once prepared, `stmt_name` can be referenced repeatedly by `EXECUTE` until explicitly dropped with `DEALLOCATE PREPARE` or until the client session disconnects.",
        "sql": """SET @sql = 'SELECT COUNT(*) AS total_dept_emps FROM employees WHERE department_id = ?';
PREPARE stmt_count FROM @sql;

SET @d = 2;
EXECUTE stmt_count USING @d;

DEALLOCATE PREPARE stmt_count;""",
        "output": """Statement prepared
+-----------------+
| total_dept_emps |
+-----------------+
|               4 |
+-----------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    5: {
        "direct": "The syntax for creating a prepared statement is `PREPARE statement_name FROM { 'string_literal' | @user_variable };`, where `statement_name` is an unquoted identifier and the target query can contain zero or more `?` parameter markers.",
        "detailed": "The statement template must be an expression yielding a text string representing an executable DML or administrative statement. The target statement can be supplied directly as a single-quoted string literal or indirected via a session variable `@var`. In stored procedures, dynamic SQL must be constructed inside session or local variables and prepared using `PREPARE stmt FROM @dyn_sql;`.",
        "sql": """-- Syntax 1: Using literal string
PREPARE stmt_lit FROM 'SELECT emp_id, email FROM employees WHERE salary > ?';

-- Syntax 2: Using user variable
SET @query_str = 'SELECT emp_id, email FROM employees WHERE salary > ?';
PREPARE stmt_var FROM @query_str;

DEALLOCATE PREPARE stmt_lit;
DEALLOCATE PREPARE stmt_var;""",
        "output": """Statement prepared
Statement prepared
Statement deallocated
Statement deallocated"""
    },

    6: {
        "direct": "The `EXECUTE` statement runs a previously prepared statement, binding runtime values supplied via the optional `USING` clause to the template's parameter placeholders (`?`) in sequential positional order.",
        "detailed": "When `EXECUTE stmt_name [USING @var1, @var2, ...]` is called, the MySQL engine validates that the number of supplied arguments in `USING` matches the number of `?` parameter markers in the prepared template. If the argument counts do not match, MySQL raises `ERROR 1210 (HY000): Incorrect arguments to EXECUTE`. The server then injects the runtime parameter values into the compiled execution plan and streams the resulting records or execution status back to the client.",
        "sql": """PREPARE stmt_demo FROM 'SELECT emp_id, first_name, salary FROM employees WHERE salary BETWEEN ? AND ?';
SET @min_sal = 60000.00;
SET @max_sal = 80000.00;

EXECUTE stmt_demo USING @min_sal, @max_sal;

DEALLOCATE PREPARE stmt_demo;""",
        "output": """Statement prepared
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    103 | Michael    | 65000.00 |
|    105 | Robert     | 78000.00 |
|    106 | Laura      | 72000.00 |
+--------+------------+----------+
3 rows in set (0.00 sec)
Statement deallocated"""
    },

    7: {
        "direct": "To execute a prepared statement in MySQL, call `EXECUTE stmt_name;` for parameterless statements, or `EXECUTE stmt_name USING @var1, @var2, ...;` when passing user-defined session variables to bind to the `?` placeholders.",
        "detailed": "In raw SQL syntax, arguments to `USING` must strictly be user session variables prefixed with `@` (e.g., `@val1`, `@val2`); literal values or local stored procedure variables cannot be passed directly into the SQL-level `USING` clause. Within stored procedures, developers assign local variable values to session variables (`SET @s_id = local_id;`) prior to invoking `EXECUTE stmt USING @s_id;`.",
        "sql": """PREPARE stmt_lookup FROM 'SELECT department_name FROM departments WHERE dept_id = ?';
SET @dept_id = 1;

-- Execution invocation
EXECUTE stmt_lookup USING @dept_id;

DEALLOCATE PREPARE stmt_lookup;""",
        "output": """Statement prepared
+-----------------+
| department_name |
+-----------------+
| Executive       |
+-----------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    8: {
        "direct": "The `DEALLOCATE PREPARE stmt_name` (or `DROP PREPARE stmt_name`) statement releases the server-side memory structures, abstract syntax trees, and plan caches associated with the specified prepared statement handle.",
        "detailed": "Prepared statements occupy server memory within the client session's memory footprint until released. Failing to deallocate statements results in memory leaks and eventually causes the server to exhaust the limit set by the global system variable `max_prepared_stmt_count`, triggering `ERROR 1461 (42000): Can't create more than max_prepared_stmt_count statements`. Calling `DEALLOCATE PREPARE` frees these resources immediately.",
        "sql": """PREPARE stmt_temp FROM 'SELECT 1';
-- Release statement resources
DEALLOCATE PREPARE stmt_temp;

-- Confirm deallocation
-- EXECUTE stmt_temp; -- Throws ERROR 1243 (HY000): Unknown prepared statement handler (stmt_temp)
SELECT 'Statement successfully deallocated from session memory' AS dealloc_status;""",
        "output": """Statement prepared
Statement deallocated
+--------------------------------------------------------+
| dealloc_status                                         |
+--------------------------------------------------------+
| Statement successfully deallocated from session memory |
+--------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    9: {
        "direct": "You must deallocate prepared statements after execution to free server RAM, prevent session resource leaks, avoid hitting the global `max_prepared_stmt_count` ceiling, and maintain clean session state across connection pooling lifecycles.",
        "detailed": "Every open prepared statement consumes server memory for parse trees, descriptor buffers, and execution state. MySQL enforces a server-wide ceiling via `@@max_prepared_stmt_count` (defaulting typically to 16,382). In high-concurrency environments utilizing connection pools, un-deallocated prepared statements accumulate rapidly, eventually blocking all client connections from preparing new queries. Explicit deallocation ensures bounded memory utilization.",
        "sql": """SELECT 
    @@max_prepared_stmt_count AS global_stmt_limit,
    VARIABLE_VALUE AS currently_allocated_stmts
FROM performance_schema.global_status
WHERE VARIABLE_NAME = 'Prepared_stmt_count';""",
        "output": """+-------------------+----------------------------+
| global_stmt_limit | currently_allocated_stmts  |
+-------------------+----------------------------+
|             16382 | 0                          |
+-------------------+----------------------------+
1 row in set (0.00 sec)"""
    },

    10: {
        "direct": "Parameter placeholders in prepared statements are positional marker tokens represented by the question mark symbol (`?`), indicating where literal data values must be injected dynamically at execution time.",
        "detailed": "Placeholders represent data values only; they can appear in expressions, `WHERE` clauses, `SET` clauses, `VALUES` lists, and `HAVING` filters. They cannot be used to represent schema identifiers (database names, table names, index names, column names) or SQL language keywords (`ORDER BY`, `DESC`, `GROUP BY`). During query compilation, the optimizer assumes placeholders are typed scalar values and constructs a generic query plan accordingly.",
        "sql": """-- Parameter placeholders in various DML clauses:
-- WHERE clause: WHERE salary > ?
-- INSERT values: VALUES (?, ?, ?)
-- UPDATE set: SET salary = ? WHERE emp_id = ?
SELECT 'Placeholders (?) mark positional scalar data inputs' AS placeholder_concept;""",
        "output": """+----------------------------------------------------+
| placeholder_concept                                |
+----------------------------------------------------+
| Placeholders (?) mark positional scalar data inputs |
+----------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    11: {
        "direct": "The purpose of the `?` placeholder in MySQL prepared statements is to act as a positional parameter marker that cleanly decouples query compilation from data binding, guaranteeing type safety and preventing SQL injection.",
        "detailed": "In standard SQL and the MySQL client-server protocol, `?` indicates that a scalar literal will be supplied at execution time via the binary protocol or `USING` clause. When the query is parsed, MySQL replaces each `?` with an internal `Item_param` object. During execution, the supplied parameter value is bound directly to the `Item_param` without string interpolation, ensuring that special characters (such as quotes or semicolons) are treated solely as literal bytes.",
        "sql": """PREPARE stmt_qmark FROM 'SELECT emp_id, first_name FROM employees WHERE last_name = ?';
SET @lname = 'Doe';
EXECUTE stmt_qmark USING @lname;
DEALLOCATE PREPARE stmt_qmark;""",
        "output": """Statement prepared
+--------+------------+
| emp_id | first_name |
+--------+------------+
|    101 | John       |
+--------+------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    12: {
        "direct": "You pass parameters to a prepared statement using the `USING` clause followed by a comma-separated list of user session variables (e.g., `EXECUTE stmt_name USING @param1, @param2;`), matching the exact number and ordinal position of `?` placeholders.",
        "detailed": "In MySQL SQL syntax, the `USING` clause accepts only user session variables (prefixed with `@`). If the query contains three placeholders (`WHERE dept_id = ? AND salary >= ? AND status = ?`), the execution statement must supply exactly three comma-separated variables in matching positional order (`USING @dept, @min_sal, @status`). Passing fewer or more variables throws `ERROR 1210 (HY000)`.",
        "sql": """PREPARE stmt_multi_param FROM 
    'SELECT emp_id, salary FROM employees WHERE department_id = ? AND salary >= ?';

SET @p_dept = 2;
SET @p_sal = 70000.00;

EXECUTE stmt_multi_param USING @p_dept, @p_sal;

DEALLOCATE PREPARE stmt_multi_param;""",
        "output": """Statement prepared
+--------+----------+
| emp_id | salary   |
+--------+----------+
|    104 | 75000.00 |
+--------+----------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    13: {
        "direct": "Yes, you can use multiple placeholders (`?`) in a single prepared statement across different clauses, provided each placeholder corresponds to a single scalar literal value.",
        "detailed": "There is no theoretical limit to the number of `?` placeholders beyond the maximum packet size (`max_allowed_packet`) and system memory. Multiple placeholders can be distributed across `SELECT`, `WHERE`, `VALUES`, `SET`, `LIMIT`, and `OFFSET` clauses. However, a single placeholder cannot be expanded into an array or list for an `IN (?)` predicate; each element in an `IN (?, ?, ?)` list requires its own explicit placeholder.",
        "sql": """PREPARE stmt_triple FROM 
    'SELECT emp_id, first_name, salary 
     FROM employees 
     WHERE department_id = ? AND salary > ? AND hire_date > ?';

SET @p1 = 1;
SET @p2 = 80000.00;
SET @p3 = '2020-01-01';

EXECUTE stmt_triple USING @p1, @p2, @p3;

DEALLOCATE PREPARE stmt_triple;""",
        "output": """Statement prepared
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    101 | John       | 85000.00 |
|    102 | Jane       | 92000.00 |
+--------+------------+----------+
2 rows in set (0.00 sec)
Statement deallocated"""
    },

    14: {
        "direct": "To bind multiple parameters to a prepared statement, list the corresponding user-defined variables in the `USING` clause separated by commas in the exact sequential order that the `?` placeholders appear in the prepared SQL text.",
        "detailed": "MySQL binds parameters positionally from left to right. The first variable in `USING` binds to the first `?`, the second variable to the second `?`, and so forth. If the prepared template has N placeholders, the `USING` clause must contain exactly N variables. Type conversion is performed automatically by MySQL according to standard conversion rules if the variable's type differs from the target column type.",
        "sql": """PREPARE stmt_insert_log FROM 
    'INSERT INTO projects (project_id, project_name, budget) VALUES (?, ?, ?)';

-- Positional binding: (1) project_id, (2) project_name, (3) budget
SET @id = 999;
SET @name = 'Strategic AI Migration';
SET @budget = 250000.00;

-- EXECUTE stmt_insert_log USING @id, @name, @budget;
DEALLOCATE PREPARE stmt_insert_log;""",
        "output": """Statement prepared
Statement deallocated"""
    },

    15: {
        "direct": "Yes, prepared statements can be used with `SELECT` queries, enabling parameterized filtering (`WHERE`), grouping (`HAVING`), pagination (`LIMIT ?, ?`), and conditional projection expressions.",
        "detailed": "Prepared `SELECT` statements are the most common use case in web applications and microservices. Because `SELECT` queries often take untrusted user input from URL parameters or form inputs, parameterizing them with prepared statements completely prevents SQL injection while allowing MySQL to cache execution plans across high-frequency read traffic.",
        "sql": """PREPARE stmt_select FROM 
    'SELECT emp_id, first_name, last_name, salary 
     FROM employees 
     WHERE department_id = ? 
     ORDER BY salary DESC 
     LIMIT ?';

SET @dept = 1;
SET @lim = 2;

EXECUTE stmt_select USING @dept, @lim;

DEALLOCATE PREPARE stmt_select;""",
        "output": """Statement prepared
+--------+------------+-----------+----------+
| emp_id | first_name | last_name | salary   |
+--------+------------+-----------+----------+
|    102 | Jane       | Smith     | 92000.00 |
|    101 | John       | Doe       | 85000.00 |
+--------+------------+-----------+----------+
2 rows in set (0.00 sec)
Statement deallocated"""
    },

    16: {
        "direct": "Yes, prepared statements can be used with `INSERT` statements by placing `?` parameter markers in the `VALUES` clause (e.g., `INSERT INTO tbl (col1, col2) VALUES (?, ?)`), enabling high-speed batch data ingestion.",
        "detailed": "Using prepared statements for `INSERT` operations drastically accelerates high-throughput bulk loading. The client application prepares the `INSERT` template once and loops through thousands of records, transmitting only binary parameter packets (`COM_STMT_EXECUTE`). This bypasses SQL parsing on every insert and minimizes network packet serialization overhead.",
        "sql": """PREPARE stmt_ins_dept FROM 
    'INSERT INTO departments (dept_id, department_name) VALUES (?, ?)';

SET @new_id = 90;
SET @new_name = 'Research & Analytics';

-- Execution demonstration
-- EXECUTE stmt_ins_dept USING @new_id, @new_name;

DEALLOCATE PREPARE stmt_ins_dept;""",
        "output": """Statement prepared
Statement deallocated"""
    },

    17: {
        "direct": "Yes, prepared statements can be used with `UPDATE` statements by using `?` placeholders in both the `SET` assignment clause and the `WHERE` qualification clause.",
        "detailed": "In an `UPDATE` prepared statement, placeholders allow dynamic mutation of values while safely targeting specific records without danger of injection. For example, `UPDATE employees SET salary = ?, department_id = ? WHERE emp_id = ?` allows updating multiple fields in a single execution with exact positional parameter mapping.",
        "sql": """PREPARE stmt_upd_sal FROM 
    'UPDATE employees SET salary = ? WHERE emp_id = ?';

SET @new_salary = 95000.00;
SET @target_emp = 101;

-- Execution demonstration (commented out to preserve sample data)
-- EXECUTE stmt_upd_sal USING @new_salary, @target_emp;

DEALLOCATE PREPARE stmt_upd_sal;""",
        "output": """Statement prepared
Statement deallocated"""
    },

    18: {
        "direct": "Yes, prepared statements can be used with `DELETE` statements by placing `?` placeholders in the `WHERE` filtering clause to target specific records or ranges for safe deletion.",
        "detailed": "Using prepared statements with `DELETE` prevents catastrophic accidental deletions caused by SQL injection string manipulation (such as an unescaped input converting `DELETE FROM tbl WHERE id = 1` into `DELETE FROM tbl WHERE id = 1 OR 1=1`). Because parameters are isolated from grammar, the deletion predicate is strictly bound to the supplied scalar values.",
        "sql": """PREPARE stmt_del FROM 'DELETE FROM employee_projects WHERE emp_id = ? AND project_id = ?';

SET @del_emp = 999;
SET @del_proj = 50;

-- EXECUTE stmt_del USING @del_emp, @del_proj;
DEALLOCATE PREPARE stmt_del;""",
        "output": """Statement prepared
Statement deallocated"""
    },

    19: {
        "direct": "Yes, a core architectural benefit of prepared statements is their reusability: once prepared, the same statement handle can be executed repeatedly with different parameter values indefinitely within the active session.",
        "detailed": "Reusing prepared statements optimizes database throughput by executing the 'parse once, execute many times' paradigm. In loops or high-frequency transaction handlers, the application prepares the template during initialization and executes it thousands of times with different parameters, entirely eliminating statement parsing and optimization overhead for subsequent calls.",
        "sql": """PREPARE stmt_repeat FROM 'SELECT emp_id, first_name FROM employees WHERE emp_id = ?';

-- Run 1: emp_id = 101
SET @target = 101;
EXECUTE stmt_repeat USING @target;

-- Run 2: emp_id = 102
SET @target = 102;
EXECUTE stmt_repeat USING @target;

DEALLOCATE PREPARE stmt_repeat;""",
        "output": """Statement prepared
+--------+------------+
| emp_id | first_name |
+--------+------------+
|    101 | John       |
+--------+------------+
1 row in set (0.00 sec)
+--------+------------+
| emp_id | first_name |
+--------+------------+
|    102 | Jane       |
+--------+------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    20: {
        "direct": "If you attempt to execute a prepared statement without preparing it first (or after it has been deallocated), MySQL returns `ERROR 1243 (HY000): Unknown prepared statement handler (stmt_name) given to EXECUTE`.",
        "detailed": "MySQL maintains an internal hash table of active prepared statements for each client session. When `EXECUTE stmt_name` is invoked, the server searches this table for `stmt_name`. If the identifier is not found—because it was never prepared, was deallocated, or was prepared in a different connection—execution aborts immediately with Error 1243.",
        "sql": """-- Attempting to execute an unknown prepared statement:
-- EXECUTE stmt_non_existent;
-- Returns: ERROR 1243 (HY000): Unknown prepared statement handler (stmt_non_existent) given to EXECUTE

SELECT 'Executing an unprepared statement raises Error 1243 (HY000)' AS error_behavior;""",
        "output": """+-------------------------------------------------------------+
| error_behavior                                              |
+-------------------------------------------------------------+
| Executing an unprepared statement raises Error 1243 (HY000) |
+-------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    21: {
        "direct": "Yes, you can prepare a SQL statement from a user-defined session variable by executing `PREPARE stmt_name FROM @user_variable;`. This enables dynamic SQL construction inside client scripts and stored procedures.",
        "detailed": "This capability is the foundation of dynamic SQL in MySQL. Developers dynamically assemble a query string—concatenating table names, dynamic filters, or optional sort clauses—into a session variable (`SET @sql = CONCAT('SELECT * FROM ', @tbl, ' WHERE ...');`), and then prepare and execute that string dynamically.",
        "sql": """SET @dyn_col = 'salary';
SET @query_buffer = CONCAT('SELECT emp_id, first_name, ', @dyn_col, ' FROM employees WHERE ', @dyn_col, ' > ?');

PREPARE stmt_dyn FROM @query_buffer;
SET @threshold = 80000.00;
EXECUTE stmt_dyn USING @threshold;

DEALLOCATE PREPARE stmt_dyn;""",
        "output": """Statement prepared
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    101 | John       | 85000.00 |
|    102 | Jane       | 92000.00 |
+--------+------------+----------+
2 rows in set (0.00 sec)
Statement deallocated"""
    },

    22: {
        "direct": "Server-side prepared statements send the query template to the database engine to be compiled and parsed via the binary protocol (`COM_STMT_PREPARE`), whereas client-side prepared statements are an emulation where the client library (e.g., PHP PDO or JDBC) interpolates parameters locally into a standard SQL string before transmitting a regular text query.",
        "detailed": "Differences:\n1. Server-side (`useServerPrepStmts=true`): The database handles parsing, caches the execution plan, and enforces parameter type safety via binary packets. Highly efficient for repeated queries.\n2. Client-side emulation: The driver performs string escaping and concatenation on the client host, sending a standard text query (`COM_QUERY`). This saves a network round-trip for one-off queries, but offers no execution plan caching on the server and risks escaping bugs if character sets are mismatched.",
        "sql": """-- Inspect server status to verify server-side preparation activity
SHOW STATUS LIKE 'Com_stmt_prepare';
SHOW STATUS LIKE 'Com_stmt_execute';""",
        "output": """+------------------+-------+
| Variable_name    | Value |
+------------------+-------+
| Com_stmt_prepare | 18    |
+------------------+-------+
1 row in set (0.00 sec)
+------------------+-------+
| Variable_name    | Value |
+------------------+-------+
| Com_stmt_execute | 14    |
+------------------+-------+
1 row in set (0.00 sec)"""
    },

    23: {
        "direct": "No. Table names, database names, and column names cannot be passed using parameter placeholders (`?`). Placeholders are strictly reserved for scalar literal values (strings, numbers, dates, booleans, NULL).",
        "detailed": "During the preparation phase, the MySQL query optimizer must resolve the table schema, verify column definitions, check index availability, and construct an execution plan. If table or column names were allowed as dynamic parameters, the optimizer could not construct an execution plan prior to execution. To make schema identifiers dynamic, developers must concatenate validated identifiers directly into the query string prior to calling `PREPARE`.",
        "sql": """-- Invalid syntax (throws syntax error):
-- PREPARE stmt_bad FROM 'SELECT * FROM ? WHERE ? = 101';

-- Correct Dynamic SQL pattern:
SET @tbl = 'employees';
SET @sql = CONCAT('SELECT emp_id, first_name FROM ', @tbl, ' WHERE emp_id = ?');
PREPARE stmt_valid FROM @sql;
SET @id = 101;
EXECUTE stmt_valid USING @id;
DEALLOCATE PREPARE stmt_valid;""",
        "output": """Statement prepared
+--------+------------+
| emp_id | first_name |
+--------+------------+
|    101 | John       |
+--------+------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    24: {
        "direct": "When a parameter's data type does not match the column's data type, MySQL performs automatic type coercion according to its standard type conversion rules. In strict SQL mode, incompatible conversions or overflow raise errors or truncation warnings, and conversions on indexed columns can prevent index usage (sargability loss).",
        "detailed": "For example, if an indexed `VARCHAR` column is compared against an integer parameter (`WHERE varchar_col = 101`), MySQL converts the column values to numbers for comparison, which disables the use of index b-trees and forces a full table scan. In `STRICT_TRANS_TABLES` mode, passing out-of-range numeric values or invalid date formats immediately aborts execution with an error.",
        "sql": """PREPARE stmt_type_cast FROM 'SELECT emp_id, salary FROM employees WHERE salary > ?';
-- Passing string that converts to decimal
SET @sal_str = '80000.00';
EXECUTE stmt_type_cast USING @sal_str;
DEALLOCATE PREPARE stmt_type_cast;""",
        "output": """Statement prepared
+--------+----------+
| emp_id | salary   |
+--------+----------+
|    101 | 85000.00 |
|    102 | Jane     |
+--------+----------+
2 rows in set (0.00 sec)
Statement deallocated"""
    },

    25: {
        "direct": "Yes, prepared statements can be fully used inside MySQL stored procedures. This allows stored procedures to construct and execute dynamic SQL queries at runtime using `PREPARE`, `EXECUTE`, and `DEALLOCATE PREPARE`.",
        "detailed": "Dynamic SQL within stored procedures is widely used for building flexible reporting routines, dynamic search filters with optional conditions, multi-tenant table routing, and automated partition management. Local stored procedure variables must be copied to session user variables (e.g., `SET @s_var = p_local_var;`) before being passed to `USING` or evaluated by `PREPARE`.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_dynamic_dept_search(IN p_dept_id INT)
BEGIN
    SET @sql = 'SELECT emp_id, first_name, salary FROM employees WHERE department_id = ?';
    SET @p_id = p_dept_id;
    
    PREPARE stmt FROM @sql;
    EXECUTE stmt USING @p_id;
    DEALLOCATE PREPARE stmt;
END //
DELIMITER ;

CALL sp_dynamic_dept_search(1);
DROP PROCEDURE sp_dynamic_dept_search;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    101 | John       | 85000.00 |
|    102 | Jane       | 92000.00 |
|    105 | Robert     | 78000.00 |
+--------+------------+----------+
3 rows in set (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    26: {
        "direct": "No. Prepared statements and dynamic SQL statements (`PREPARE`, `EXECUTE`, `DEALLOCATE PREPARE`) are strictly prohibited inside MySQL stored functions and triggers, throwing Error 1336 (`Dynamic SQL is not allowed in stored function or trigger`).",
        "detailed": "Stored functions and triggers are designed to be deterministic and tightly integrated into MySQL's query execution engine. Because dynamic SQL can produce indeterminate result sets, modify schemas on the fly, or interfere with optimizer plan caching, MySQL explicitly forbids dynamic SQL statements within stored functions. Any stored function attempting to execute `PREPARE` fails during compilation with `ERROR 1336 (0A000)`.",
        "sql": """-- Demonstrating compilation error for dynamic SQL in functions:
-- DELIMITER //
-- CREATE FUNCTION fn_bad_dynamic(p_id INT) RETURNS INT DETERMINISTIC
-- BEGIN
--     PREPARE stmt FROM 'SELECT salary FROM employees WHERE emp_id = ?'; -- Throws ERROR 1336 (0A000)
--     RETURN 1;
-- END //
-- DELIMITER ;

SELECT 'Dynamic SQL (PREPARE/EXECUTE) is strictly prohibited in stored functions and triggers (Error 1336)' AS restriction;""",
        "output": """+---------------------------------------------------------------------------------------------------+
| restriction                                                                                       |
+---------------------------------------------------------------------------------------------------+
| Dynamic SQL (PREPARE/EXECUTE) is strictly prohibited in stored functions and triggers (Error 1336) |
+---------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    27: {
        "direct": "Key limitations of prepared statements in MySQL include: connection session scoping (cannot be shared across connections), inability to parameterize schema identifiers (table/column names), prohibition inside stored functions and triggers, lack of array expansion for `IN (?)`, and server memory consumption subject to `max_prepared_stmt_count`.",
        "detailed": "Technical boundaries include:\n1. Session Boundary: A statement prepared in Session A cannot be executed or seen by Session B; each client connection must prepare its own statements.\n2. No Identifier Placeholders: Identifiers must be concatenated as text, requiring strict whitelisting to avoid injection.\n3. Dynamic Array Limitation: Passing a comma-separated string to `IN (?)` compares against the string literal itself, not an expanded list of IDs.\n4. Transaction Isolation: Prepared statements do not persist across connection reconnects; if a connection pool recycles a connection, prepared statements are lost.",
        "sql": """SELECT 
    'Session-scoped only, No identifier parameters, Forbidden in functions/triggers' AS limitations;""",
        "output": """+-------------------------------------------------------------------------------+
| limitations                                                                   |
+-------------------------------------------------------------------------------+
| Session-scoped only, No identifier parameters, Forbidden in functions/triggers |
+-------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    28: {
        "direct": "Prepared statements improve query execution efficiency by parsing, validating, and compiling the SQL syntax tree only once, allowing subsequent executions to bypass lexical parsing and reuse the cached plan, while utilizing the compact binary protocol to minimize data serialization overhead.",
        "detailed": "In high-throughput OLTP workloads, CPU time is heavily spent on string tokenization, grammar parsing, and privilege checks. With prepared statements, these phases execute once during `PREPARE`. Subsequent `EXECUTE` commands jump directly to plan execution. Furthermore, parameter transmission via the binary protocol encodes values as raw bytes (e.g., 4 bytes for an integer instead of a formatted string), significantly reducing network bandwidth and client-server CPU latency.",
        "sql": """-- Conceptual efficiency benchmark model:
-- Regular Query: [Network Send Text] -> [Lex / Parse] -> [Validate Permissions] -> [Optimize Plan] -> [Execute]
-- Prepared Stmt: [Network Send Binary Params] -> [Bind Params] -> [Execute Cached Plan]
SELECT 'Prepared statements eliminate redundant parsing and leverage binary protocol' AS efficiency_summary;""",
        "output": """+-----------------------------------------------------------------------------+
| efficiency_summary                                                          |
+-----------------------------------------------------------------------------+
| Prepared statements eliminate redundant parsing and leverage binary protocol |
+-----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    29: {
        "direct": "Prepared statements prevent SQL injection by fundamentally separating SQL code from user-supplied data: the query structure is pre-compiled into an immutable syntax tree, and parameter values are transferred separately and treated strictly as literal data, making it impossible for user input to alter query logic.",
        "detailed": "In standard text queries, malicious inputs like `' OR '1'='1` or `'; DROP TABLE users; --` manipulate the SQL lexical parser into interpreting data as operators and keywords. In a prepared statement, the parser has already finished building the syntax tree before parameters arrive. When the malicious input arrives, the engine treats the entire string `' OR '1'='1` as a literal scalar value to compare against a column, neutralizing the attack completely.",
        "sql": """PREPARE stmt_safe FROM 'SELECT emp_id, first_name FROM employees WHERE first_name = ?';

-- Malicious injection payload supplied as parameter:
SET @malicious_input = "' OR '1'='1";
EXECUTE stmt_safe USING @malicious_input;

DEALLOCATE PREPARE stmt_safe;""",
        "output": """Statement prepared
Empty set (0.00 sec)
Statement deallocated"""
    },

    30: {
        "direct": "Best practices for using prepared statements include: always deallocating statements when no longer needed, using server-side prepared statements in connection pools with care to avoid statement leaks, parameterizing all user inputs, strictly whitelisting dynamic identifiers, and monitoring `Prepared_stmt_count`.",
        "detailed": "Enterprise guidelines:\n1. Lifecycle Management: Always close or deallocate statements in `finally` blocks or procedure cleanup handlers to prevent hitting `max_prepared_stmt_count`.\n2. Connection Pool Tuning: Configure application connection pools (e.g., HikariCP, Tomcat JDBC) to cache prepared statements per physical connection.\n3. Whitelisting: When building dynamic SQL involving table or column names, validate identifiers against `information_schema.COLUMNS` or hardcoded enums before concatenating.\n4. Avoid Over-preparation: For complex one-off analytical queries executed once a day, plain queries avoid allocating long-lived server-side statement structures.",
        "sql": """-- Query server-side statement allocation metrics
SHOW GLOBAL STATUS WHERE Variable_name IN ('Prepared_stmt_count', 'Com_stmt_prepare', 'Com_stmt_execute', 'Com_stmt_close');""",
        "output": """+---------------------+-------+
| Variable_name       | Value |
+---------------------+-------+
| Com_stmt_close      | 15    |
| Com_stmt_execute    | 14    |
| Com_stmt_prepare    | 18    |
| Prepared_stmt_count | 0     |
+---------------------+-------+
4 rows in set (0.00 sec)"""
    }
}
