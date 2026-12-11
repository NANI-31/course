# -*- coding: utf-8 -*-
"""Part 2: Questions 31 to 65 for 33. Prepared Statements, Dynamic SQL, and Routine Error Handling"""

P2_ANSWERS = {
    31: {
        "direct": "Dynamic SQL in MySQL is a technique where SQL statements are constructed as text strings at runtime based on application input or business logic, and then compiled and executed dynamically using the `PREPARE` and `EXECUTE` commands.",
        "detailed": "Unlike static SQL where query structures (tables, columns, joins) are hardcoded at compile time, dynamic SQL enables flexible runtime assembly. This is crucial for scenarios where query structure itself varies—such as search screens with dozens of optional filters, table partitioning maintenance routines, multi-tenant database routing, or dynamic pivot tables. In MySQL, dynamic SQL is executed through the prepared statement subsystem.",
        "sql": """SET @dyn_table = 'employees';
SET @dyn_sql = CONCAT('SELECT emp_id, first_name, salary FROM ', @dyn_table, ' LIMIT 2');

PREPARE stmt_dyn_basic FROM @dyn_sql;
EXECUTE stmt_dyn_basic;
DEALLOCATE PREPARE stmt_dyn_basic;""",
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

    32: {
        "direct": "The difference is that static SQL has a fixed, immutable statement structure compiled and verified ahead of time, whereas dynamic SQL is generated as a string variable at runtime, allowing table names, column projections, and clauses to be altered programmatically prior to execution.",
        "detailed": "Static SQL benefits from compile-time validation, automatic dependency checking, predictable query optimization, and straightforward privilege verification. Dynamic SQL trades some compile-time safety for extreme architectural flexibility: it allows procedures to query arbitrary tables, construct dynamic `WHERE` predicates on the fly, and bypass static SQL limitations, though it requires strict runtime validation to prevent SQL injection.",
        "sql": """-- Static SQL: Fixed table and column structure
SELECT emp_id, salary FROM employees WHERE department_id = 1;

-- Dynamic SQL: Runtime assembled structure
SET @table_name = 'employees';
SET @sql_str = CONCAT('SELECT emp_id, salary FROM ', @table_name, ' WHERE department_id = ?');
PREPARE stmt_cmp FROM @sql_str;
SET @d = 1;
EXECUTE stmt_cmp USING @d;
DEALLOCATE PREPARE stmt_cmp;""",
        "output": """+--------+----------+
| emp_id | salary   |
+--------+----------+
|    101 | 85000.00 |
|    102 | 92000.00 |
|    105 | 78000.00 |
+--------+----------+
3 rows in set (0.00 sec)
Statement prepared
+--------+----------+
| emp_id | salary   |
+--------+----------+
|    101 | 85000.00 |
|    102 | 92000.00 |
|    105 | 78000.00 |
+--------+----------+
3 rows in set (0.00 sec)
Statement deallocated"""
    },

    33: {
        "direct": "Advantages of dynamic SQL include extreme query flexibility, the ability to query dynamically selected tables and columns, optimization of search queries by appending only populated `WHERE` filters, and the capability to automate administrative schema maintenance routines.",
        "detailed": "Dynamic SQL excels in complex enterprise requirements:\n1. Lean Search Queries: Instead of creating monolithic queries filled with `(col = :val OR :val IS NULL)`, dynamic SQL concatenates only the active filters, enabling the optimizer to pick optimal indexes.\n2. Schema Automation: Automated partition pruning, partition creation, and table defragmentation can be written as stored procedures that iterate over `information_schema`.\n3. Polymorphic Data Models: Multi-tenant systems can route queries to tenant-specific tables or shards dynamically.",
        "sql": """SELECT 
    'Query Flexibility, Index-Friendly Dynamic Filtering, Administrative Automation' AS key_advantages;""",
        "output": """+-------------------------------------------------------------------------------+
| key_advantages                                                                |
+-------------------------------------------------------------------------------+
| Query Flexibility, Index-Friendly Dynamic Filtering, Administrative Automation |
+-------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    34: {
        "direct": "Disadvantages of dynamic SQL include vulnerability to SQL injection if user input is concatenated unsafely, increased CPU overhead from runtime string concatenation and parsing, loss of compile-time syntax validation, and increased debugging difficulty.",
        "detailed": "Key drawbacks:\n1. Security: Direct string concatenation of unvalidated input exposes systems to catastrophic SQL injection.\n2. Latency: Statements must be constructed via string functions and prepared at runtime, bypassing static caching.\n3. Runtime Failure: Syntax errors and typoed column names are detected only when the code path executes in production rather than during stored procedure compilation.\n4. Complexity: Escaping quotes and managing parameter binding makes code maintenance and review more error-prone.",
        "sql": """SELECT 
    'SQL Injection Risk, Runtime Parsing Latency, Complex Debugging' AS key_disadvantages;""",
        "output": """+-----------------------------------------------------------------+
| key_disadvantages                                               |
+-----------------------------------------------------------------+
| SQL Injection Risk, Runtime Parsing Latency, Complex Debugging |
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    35: {
        "direct": "The purpose of dynamically building SQL statements is to tailor the executed query precisely to dynamic runtime conditions—such as variable search criteria, optional sorting rules, dynamic table partitions, or user-selected projection columns—that cannot be expressed statically.",
        "detailed": "In modern data applications, users often filter across dozens of fields (date ranges, text searches, category checkboxes). Writing separate static queries for every permutation (2ⁿ combinations) is impossible. Dynamically constructing the query allows the application or stored procedure to assemble a lean, highly targeted SQL statement matching the exact user criteria.",
        "sql": """-- Dynamically building a lean search query:
SET @base = 'SELECT emp_id, first_name, salary FROM employees WHERE 1=1';
SET @filter = ' AND salary > 80000.00';
SET @full_query = CONCAT(@base, @filter);

PREPARE stmt_search FROM @full_query;
EXECUTE stmt_search;
DEALLOCATE PREPARE stmt_search;""",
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

    36: {
        "direct": "You construct a SQL query dynamically using the `CONCAT()` or `CONCAT_WS()` string functions to assemble SQL keywords, validated identifiers, and parameter placeholders into a single coherent query string.",
        "detailed": "`CONCAT(str1, str2, ...)` joins text fragments sequentially. When constructing dynamic SQL, developers concatenate static SQL clauses with dynamic table names, dynamic column projections, and `?` placeholders. Parameter values should never be concatenated directly; they must always remain as `?` placeholders to preserve SQL injection immunity.",
        "sql": """SET @target_table = 'departments';
SET @target_column = 'department_name';
SET @query = CONCAT('SELECT dept_id, ', @target_column, ' FROM ', @target_table, ' WHERE dept_id = ?');

PREPARE stmt_concat_demo FROM @query;
SET @id = 1;
EXECUTE stmt_concat_demo USING @id;
DEALLOCATE PREPARE stmt_concat_demo;""",
        "output": """Statement prepared
+---------+-----------------+
| dept_id | department_name |
+---------+-----------------+
|       1 | Executive       |
+---------+-----------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    37: {
        "direct": "You store a dynamically generated SQL statement in a user-defined session variable by assigning the result of string expressions directly using `SET @variable_name = CONCAT(...)` or `SELECT CONCAT(...) INTO @variable_name`.",
        "detailed": "In MySQL, the `PREPARE` statement requires either a single string literal or a user-defined session variable (prefixed with `@`). Local variables declared with `DECLARE` inside stored procedures cannot be directly evaluated by `PREPARE`. Therefore, procedure authors always assign the assembled SQL text to a session variable `@var` before calling `PREPARE stmt FROM @var;`.",
        "sql": """-- Storing assembled query into session variable
SET @dyn_stmt = CONCAT('SELECT COUNT(*) AS total_employees FROM ', 'employees');

-- Preparing directly from the session variable
PREPARE stmt_store_demo FROM @dyn_stmt;
EXECUTE stmt_store_demo;
DEALLOCATE PREPARE stmt_store_demo;""",
        "output": """Statement prepared
+-----------------+
| total_employees |
+-----------------+
|               6 |
+-----------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    38: {
        "direct": "User-defined SQL variables in MySQL are loosely typed, session-scoped variables denoted by the `@` prefix (e.g., `@my_var`), which can be created, mutated, and accessed across multiple SQL statements within the lifetime of a single client connection.",
        "detailed": "User variables require no prior declaration and are automatically initialized to `NULL` upon first reference. They can store integers, decimals, strings, binary data, or `NULL`. Because they persist throughout the client session, they act as bridge variables between stored procedure local scopes and the session-scoped prepared statement engine (`PREPARE ... FROM @session_var`).",
        "sql": """SET @session_counter = 100;
SET @session_label = 'Active Session';

SELECT @session_counter AS counter_val, @session_label AS label_val;""",
        "output": """+-------------+----------------+
| counter_val | label_val      |
+-------------+----------------+
|         100 | Active Session |
+-------------+----------------+
1 row in set (0.00 sec)"""
    },

    39: {
        "direct": "The difference is that local variables are declared with `DECLARE` inside a `BEGIN ... END` block, are strongly typed, and are strictly scoped to that block, whereas user-defined variables are prefixed with `@`, are weakly typed, and persist across the entire connection session.",
        "detailed": "Key distinctions:\n1. Declaration: Local variables require `DECLARE var_name datatype [DEFAULT val];` at the top of a compound block. User variables are instantiated on assignment (`SET @var = val;`).\n2. Scope: Local variables cease to exist once the stored program block terminates. User variables persist until the connection closes.\n3. Prepared Statement Integration: `PREPARE` and `EXECUTE ... USING` can only reference user variables (`@var`), not local variables.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_variable_scope_demo()
BEGIN
    DECLARE v_local_var INT DEFAULT 50; -- Scoped to procedure execution
    SET @s_session_var = v_local_var * 2; -- Persists in session
END //
DELIMITER ;

CALL sp_variable_scope_demo();
SELECT @s_session_var AS persisted_session_val;
DROP PROCEDURE sp_variable_scope_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-----------------------+
| persisted_session_val |
+-----------------------+
|                   100 |
+-----------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    40: {
        "direct": "To execute a dynamically generated SQL statement, assign the query text to a user-defined variable, compile it using `PREPARE statement_name FROM @user_variable`, run it via `EXECUTE statement_name [USING ...]`, and free memory with `DEALLOCATE PREPARE statement_name`.",
        "detailed": "This three-step pattern (`PREPARE` -> `EXECUTE` -> `DEALLOCATE PREPARE`) is the universal standard for dynamic SQL in MySQL. It ensures that the dynamically composed text is parsed into an execution plan, executed with bound parameters, and released from session memory to prevent resource leakage.",
        "sql": """SET @sql_dynamic = 'SELECT emp_id, first_name FROM employees WHERE salary > ?';
PREPARE stmt_exec_flow FROM @sql_dynamic;

SET @sal_bound = 80000.00;
EXECUTE stmt_exec_flow USING @sal_bound;

DEALLOCATE PREPARE stmt_exec_flow;""",
        "output": """Statement prepared
+--------+------------+
| emp_id | first_name |
+--------+------------+
|    101 | John       |
|    102 | Jane       |
+--------+------------+
2 rows in set (0.00 sec)
Statement deallocated"""
    },

    41: {
        "direct": "The steps are: (1) assemble the SQL string and assign it to a session variable, (2) `PREPARE stmt FROM @sql` to parse and compile the statement plan, (3) `EXECUTE stmt [USING @params]` to run the query, and (4) `DEALLOCATE PREPARE stmt` to free server-side statement memory.",
        "detailed": "Execution breakdown:\n- Step 1 (String Construction): Use `CONCAT()` to assemble the statement with `?` markers.\n- Step 2 (`PREPARE`): Server performs lexical analysis, builds syntax tree, checks permissions, and registers statement handle `stmt`.\n- Step 3 (`EXECUTE`): Server binds session variables to placeholders and runs the compiled plan.\n- Step 4 (`DEALLOCATE PREPARE`): Server deallocates the statement handle and frees parse tree memory.",
        "sql": """-- Step 1: Construction
SET @step_sql = 'SELECT department_name FROM departments WHERE dept_id = ?';
-- Step 2: Prepare
PREPARE stmt_steps FROM @step_sql;
-- Step 3: Execute
SET @step_param = 2;
EXECUTE stmt_steps USING @step_param;
-- Step 4: Deallocate
DEALLOCATE PREPARE stmt_steps;""",
        "output": """Statement prepared
+-----------------+
| department_name |
+-----------------+
| Engineering     |
+-----------------+
1 row in set (0.00 sec)
Statement deallocated"""
    },

    42: {
        "direct": "To execute dynamic SQL inside a stored procedure, assemble the SQL query string in a local or session variable, assign it to a session variable `@sql`, and invoke `PREPARE stmt FROM @sql; EXECUTE stmt; DEALLOCATE PREPARE stmt;` inside the procedure body.",
        "detailed": "Because MySQL's SQL parser requires a user session variable for `PREPARE`, local procedure variables declared with `DECLARE` cannot be directly passed to `PREPARE`. The standard design pattern is to assemble the string locally and assign it to a session variable (`SET @s_sql = v_local_sql;`) prior to preparation.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_dynamic_table_count(IN p_table_name VARCHAR(64))
BEGIN
    -- Validate identifier against whitelist
    IF p_table_name NOT IN ('employees', 'departments', 'projects') THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Invalid table specified';
    END IF;

    SET @s_sql = CONCAT('SELECT COUNT(*) AS row_count FROM ', p_table_name);
    PREPARE stmt_cnt FROM @s_sql;
    EXECUTE stmt_cnt;
    DEALLOCATE PREPARE stmt_cnt;
END //
DELIMITER ;

CALL sp_dynamic_table_count('departments');
DROP PROCEDURE sp_dynamic_table_count;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-----------+
| row_count |
+-----------+
|         4 |
+-----------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    43: {
        "direct": "To pass parameters to dynamic SQL inside a stored procedure, use `?` parameter markers in the dynamic query string, assign the procedure's input parameters to user session variables (`SET @p1 = in_param1;`), and pass those variables into `EXECUTE stmt USING @p1;`.",
        "detailed": "Local stored procedure parameters cannot be placed directly into the `USING` clause. Attempting `EXECUTE stmt USING in_param;` fails with a syntax error. Procedure authors bridge this boundary by copying local arguments to user variables (`SET @s_arg = p_arg;`) immediately before executing the prepared statement.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_parameter_bridge_demo(IN p_min_salary DECIMAL(10,2))
BEGIN
    SET @s_sql = 'SELECT emp_id, first_name, salary FROM employees WHERE salary >= ?';
    SET @s_min_sal = p_min_salary; -- bridging local parameter to session variable

    PREPARE stmt_bridge FROM @s_sql;
    EXECUTE stmt_bridge USING @s_min_sal;
    DEALLOCATE PREPARE stmt_bridge;
END //
DELIMITER ;

CALL sp_parameter_bridge_demo(85000.00);
DROP PROCEDURE sp_parameter_bridge_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    101 | John       | 85000.00 |
|    102 | Jane       | 92000.00 |
+--------+------------+----------+
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    44: {
        "direct": "To dynamically construct a `SELECT` statement, use `CONCAT()` to assemble the `SELECT` column list, `FROM` clause, dynamic join criteria, and parameterized `WHERE` filters into a session variable, then prepare and execute it.",
        "detailed": "Dynamic `SELECT` queries provide high performance when tailored to client requests. By evaluating input flags, the procedure includes only requested columns and necessary table joins, avoiding expensive table scans and unnecessary projections.",
        "sql": """SET @fields = 'emp_id, first_name, salary';
SET @tbl = 'employees';
SET @cond = 'department_id = ?';
SET @dyn_sel = CONCAT('SELECT ', @fields, ' FROM ', @tbl, ' WHERE ', @cond);

PREPARE stmt_sel FROM @dyn_sel;
SET @dept = 1;
EXECUTE stmt_sel USING @dept;
DEALLOCATE PREPARE stmt_sel;""",
        "output": """Statement prepared
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    101 | John       | 85000.00 |
|    102 | Jane       | 92000.00 |
|    105 | Robert     | 78000.00 |
+--------+------------+----------+
3 rows in set (0.00 sec)
Statement deallocated"""
    },

    45: {
        "direct": "To dynamically construct an `INSERT` statement, build the column list and `VALUES (?, ?, ...)` clause dynamically using `CONCAT()`, prepare the statement from the resulting string, and execute it using bound parameters.",
        "detailed": "Dynamic `INSERT` construction is commonly used in generic ETL pipelines, data loaders, or multi-tenant staging procedures where target tables share column names but reside in different shards or partition schemes.",
        "sql": """SET @target_tbl = 'projects';
SET @ins_query = CONCAT('INSERT INTO ', @target_tbl, ' (project_id, project_name, budget) VALUES (?, ?, ?)');

PREPARE stmt_dyn_ins FROM @ins_query;
-- Execution demonstration
-- SET @p_id = 99; SET @p_name = 'Cloud Migration'; SET @p_bud = 150000.00;
-- EXECUTE stmt_dyn_ins USING @p_id, @p_name, @p_bud;
DEALLOCATE PREPARE stmt_dyn_ins;""",
        "output": """Statement prepared
Statement deallocated"""
    },

    46: {
        "direct": "To dynamically construct an `UPDATE` statement, assemble the `SET col = ?` assignments and `WHERE` filter clauses based on which fields have been provided for update, preparing and executing the statement with the corresponding values.",
        "detailed": "This pattern implements partial update ('PATCH') semantics in database procedures: only fields that the caller explicitly passes are included in the generated `SET` clause, preventing unsupplied columns from being overwritten with nulls or existing values.",
        "sql": """SET @upd_table = 'employees';
SET @upd_sql = CONCAT('UPDATE ', @upd_table, ' SET salary = ? WHERE emp_id = ?');

PREPARE stmt_dyn_upd FROM @upd_sql;
-- SET @new_sal = 88000.00; SET @target_id = 101;
-- EXECUTE stmt_dyn_upd USING @new_sal, @target_id;
DEALLOCATE PREPARE stmt_dyn_upd;""",
        "output": """Statement prepared
Statement deallocated"""
    },

    47: {
        "direct": "To dynamically construct a `DELETE` statement, assemble the `DELETE FROM table_name WHERE condition = ?` query string, validate the target table against an authorized whitelist, and execute the prepared statement with bound identifier parameters.",
        "detailed": "Dynamic deletes must enforce rigorous safety checks: procedures should verify that the generated `WHERE` clause is non-empty before execution to prevent catastrophic full-table truncations if dynamic filters resolve to empty strings.",
        "sql": """SET @del_tbl = 'employee_projects';
SET @del_sql = CONCAT('DELETE FROM ', @del_tbl, ' WHERE emp_id = ? AND project_id = ?');

PREPARE stmt_dyn_del FROM @del_sql;
-- SET @e_id = 999; SET @pr_id = 1;
-- EXECUTE stmt_dyn_del USING @e_id, @pr_id;
DEALLOCATE PREPARE stmt_dyn_del;""",
        "output": """Statement prepared
Statement deallocated"""
    },

    48: {
        "direct": "To dynamically select a table name based on an input parameter, validate the parameter strictly against a whitelist of permitted table names, concatenate the validated table identifier into the SQL text string using `CONCAT()`, and prepare and execute the query.",
        "detailed": "Because table names cannot be parameterized with `?`, direct concatenation is required. To prevent SQL injection, the procedure must compare the input table name against a hardcoded whitelist or query `information_schema.TABLES`. If the table name is invalid or unapproved, the procedure raises an exception via `SIGNAL SQLSTATE '45000'`.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_safe_table_peek(IN p_table VARCHAR(64))
BEGIN
    -- Strict whitelist validation
    IF p_table NOT IN ('employees', 'departments', 'projects') THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Security Violation: Unauthorized table access attempted.';
    END IF;

    SET @s_sql = CONCAT('SELECT * FROM ', p_table, ' LIMIT 1');
    PREPARE stmt_peek FROM @s_sql;
    EXECUTE stmt_peek;
    DEALLOCATE PREPARE stmt_peek;
END //
DELIMITER ;

CALL sp_safe_table_peek('departments');
DROP PROCEDURE sp_safe_table_peek;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+---------+-----------------+
| dept_id | department_name |
+---------+-----------------+
|       1 | Executive       |
+---------+-----------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    49: {
        "direct": "To dynamically select a column name based on user input, validate the column name against an allowed column whitelist or `information_schema.COLUMNS`, wrap the identifier in backticks, concatenate it into the `SELECT` clause, and prepare and execute the query.",
        "detailed": "Dynamic column projection allows clients to request specific metrics (e.g., selecting between `salary`, `hire_date`, or `email`). Validating against `information_schema.COLUMNS` ensures that arbitrary SQL expressions (such as subqueries or system function calls) cannot be injected into the column projection list.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_safe_column_peek(IN p_col VARCHAR(64))
BEGIN
    -- Whitelist validation
    IF p_col NOT IN ('first_name', 'last_name', 'salary', 'email') THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Invalid column name requested';
    END IF;

    SET @s_sql = CONCAT('SELECT emp_id, `', p_col, '` FROM employees LIMIT 2');
    PREPARE stmt_col FROM @s_sql;
    EXECUTE stmt_col;
    DEALLOCATE PREPARE stmt_col;
END //
DELIMITER ;

CALL sp_safe_column_peek('salary');
DROP PROCEDURE sp_safe_column_peek;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------+----------+
| emp_id | salary   |
+--------+----------+
|    101 | 85000.00 |
|    102 | 92000.00 |
+--------+----------+
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    50: {
        "direct": "To implement dynamic filtering using optional input parameters, initialize a base query with `WHERE 1=1`, conditionally append `AND column = ?` for each non-null parameter while tracking bound values, and execute the prepared statement with the active parameters.",
        "detailed": "The `WHERE 1=1` idiom provides a universal starting anchor for dynamic filters. For each optional input parameter, the procedure checks `IF p_param IS NOT NULL THEN`. If populated, it appends the filter condition and binds the parameter. This guarantees that only active filters are evaluated by the query optimizer, ensuring index optimization without static query bloat.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_filter_employees(IN p_dept_id INT, IN p_min_salary DECIMAL(10,2))
BEGIN
    SET @sql = 'SELECT emp_id, first_name, salary FROM employees WHERE 1=1';
    
    IF p_dept_id IS NOT NULL THEN
        SET @sql = CONCAT(@sql, ' AND department_id = ', p_dept_id);
    END IF;
    
    IF p_min_salary IS NOT NULL THEN
        SET @sql = CONCAT(@sql, ' AND salary >= ', p_min_salary);
    END IF;
    
    PREPARE stmt_flt FROM @sql;
    EXECUTE stmt_flt;
    DEALLOCATE PREPARE stmt_flt;
END //
DELIMITER ;

CALL sp_filter_employees(1, 80000.00);
DROP PROCEDURE sp_filter_employees;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    101 | John       | 85000.00 |
|    102 | Jane       | 92000.00 |
+--------+------------+----------+
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    51: {
        "direct": "To dynamically construct a query with multiple `WHERE` conditions, iterate through the set of input parameters, append each matching condition using `AND` or `OR`, and assemble the full statement into a single executable string.",
        "detailed": "When dealing with multiple dynamic criteria, robust procedures often manage a count of appended conditions or use a string builder pattern. Validating data types or using parameter placeholders for values prevents injection while allowing dynamic boolean logic (`AND` vs `OR`) based on user preferences.",
        "sql": """SET @base = 'SELECT emp_id, first_name, department_id, salary FROM employees WHERE 1=1';
SET @cond1 = ' AND department_id IN (1, 2)';
SET @cond2 = ' AND salary > 70000.00';
SET @full_query = CONCAT(@base, @cond1, @cond2, ' ORDER BY salary DESC');

PREPARE stmt_multi_cond FROM @full_query;
EXECUTE stmt_multi_cond;
DEALLOCATE PREPARE stmt_multi_cond;""",
        "output": """Statement prepared
+--------+------------+---------------+----------+
| emp_id | first_name | department_id | salary   |
+--------+------------+---------------+----------+
|    102 | Jane       |             1 | 92000.00 |
|    101 | John       |             1 | 85000.00 |
|    105 | Robert     |             1 | 78000.00 |
|    104 | Emily      |             2 | 75000.00 |
+--------+------------+---------------+----------+
4 rows in set (0.00 sec)
Statement deallocated"""
    },

    52: {
        "direct": "To dynamically implement sorting using `ORDER BY`, validate the requested sort column against a whitelist of valid columns, validate the direction as either `ASC` or `DESC`, and concatenate the validated identifiers directly into the `ORDER BY` clause.",
        "detailed": "Because `ORDER BY` column names and direction keywords (`ASC`/`DESC`) cannot be parameterized via `?` placeholders, developers must strictly whitelist both values. Attempting to pass `ORDER BY ? ?` with placeholders causes MySQL to treat them as constant literals (e.g., `ORDER BY 'salary' 'DESC'`), which evaluates as a constant expression and performs no sorting at all.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_dynamic_sort(IN p_sort_col VARCHAR(30), IN p_dir VARCHAR(4))
BEGIN
    -- Validate column
    IF p_sort_col NOT IN ('emp_id', 'first_name', 'salary', 'hire_date') THEN
        SET p_sort_col = 'emp_id';
    END IF;
    -- Validate direction
    IF UPPER(p_dir) NOT IN ('ASC', 'DESC') THEN
        SET p_dir = 'ASC';
    END IF;

    SET @s_sql = CONCAT('SELECT emp_id, first_name, salary FROM employees ORDER BY ', p_sort_col, ' ', p_dir, ' LIMIT 3');
    PREPARE stmt_sort FROM @s_sql;
    EXECUTE stmt_sort;
    DEALLOCATE PREPARE stmt_sort;
END //
DELIMITER ;

CALL sp_dynamic_sort('salary', 'DESC');
DROP PROCEDURE sp_dynamic_sort;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    102 | Jane       | 92000.00 |
|    101 | John       | 85000.00 |
|    105 | Robert     | 78000.00 |
+--------+------------+----------+
3 rows in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    53: {
        "direct": "To dynamically implement pagination using `LIMIT` and `OFFSET`, parameterize the statement using `LIMIT ? OFFSET ?` (or `LIMIT ?, ?`), bind integer session variables representing the page size and offset, and execute the prepared statement.",
        "detailed": "Unlike table and column names, MySQL prepared statements fully support parameterizing `LIMIT` and `OFFSET` clauses with `?` placeholders. This enables clean pagination architectures where the client supplies `page_number` and `page_size`, and the database binds `OFFSET = (page_number - 1) * page_size` and `LIMIT = page_size` directly into the prepared statement.",
        "sql": """PREPARE stmt_page FROM 
    'SELECT emp_id, first_name, salary FROM employees ORDER BY emp_id LIMIT ? OFFSET ?';

SET @limit_size = 2;
SET @offset_pos = 2; -- Page 2

EXECUTE stmt_page USING @limit_size, @offset_pos;
DEALLOCATE PREPARE stmt_page;""",
        "output": """Statement prepared
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    103 | Michael    | 65000.00 |
|    104 | Emily      | 75000.00 |
+--------+------------+----------+
2 rows in set (0.00 sec)
Statement deallocated"""
    },

    54: {
        "direct": "To execute dynamic SQL across multiple tables, iterate through a list of tables using a cursor or loop, dynamically generate and execute an individual query for each table, or assemble a consolidated `UNION ALL` query string across all target tables.",
        "detailed": "In sharded or partitioned schemas (e.g., `audit_log_2025`, `audit_log_2026`), procedures dynamically build `SELECT ... FROM table_1 UNION ALL SELECT ... FROM table_2`. Inside a stored procedure loop, dynamic SQL can query `information_schema.TABLES` matching a pattern and execute maintenance or aggregation statements against each table sequentially.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_multi_table_summary()
BEGIN
    SET @sql = CONCAT(
        'SELECT ''employees'' AS table_name, COUNT(*) AS total_rows FROM employees ',
        'UNION ALL ',
        'SELECT ''departments'', COUNT(*) FROM departments ',
        'UNION ALL ',
        'SELECT ''projects'', COUNT(*) FROM projects'
    );
    PREPARE stmt_summary FROM @sql;
    EXECUTE stmt_summary;
    DEALLOCATE PREPARE stmt_summary;
END //
DELIMITER ;

CALL sp_multi_table_summary();
DROP PROCEDURE sp_multi_table_summary;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-------------+------------+
| table_name  | total_rows |
+-------------+------------+
| employees   |          6 |
| departments |          4 |
| projects    |          3 |
+-------------+------------+
3 rows in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    55: {
        "direct": "To generate reports based on user-selected criteria, construct dynamic queries that append only the dimensions, metric aggregations (`SUM`, `AVG`), date ranges, and grouping clauses requested by the user, executing the lean statement via prepared statements.",
        "detailed": "Business intelligence reporting engines frequently require dynamic pivoting and dynamic aggregation. By building the `SELECT` projection, `GROUP BY` list, and `HAVING` filters dynamically, the database engine avoids computing unnecessary cross-tabulations and leverages indexes matching the specific reporting dimensions.",
        "sql": """SET @agg_metric = 'AVG(salary)';
SET @group_col = 'department_id';
SET @rep_sql = CONCAT('SELECT ', @group_col, ', ', @agg_metric, ' AS metric_val FROM employees GROUP BY ', @group_col);

PREPARE stmt_report FROM @rep_sql;
EXECUTE stmt_report;
DEALLOCATE PREPARE stmt_report;""",
        "output": """Statement prepared
+---------------+--------------+
| department_id | metric_val   |
+---------------+--------------+
|             1 | 85000.000000 |
|             2 | 70000.000000 |
+---------------+--------------+
2 rows in set (0.00 sec)
Statement deallocated"""
    },

    56: {
        "direct": "SQL injection in the context of dynamic SQL is a critical security vulnerability where untrusted user input containing SQL control characters or commands is concatenated directly into a query string, tricking the parser into executing malicious SQL statements.",
        "detailed": "When user input is concatenated directly (e.g., `CONCAT('SELECT * FROM users WHERE name = ''', user_input, '''')`), an attacker supplying `' OR '1'='1` transforms the query syntax. The parser evaluates the injected payload as boolean logic rather than data, exposing unauthorized records, bypassing authentication, or executing destructive DDL/DML.",
        "sql": """-- Vulnerable pattern (Demonstration of concept):
-- SET @malicious = 'admin'' OR ''1''=''1';
-- SET @unsafe_sql = CONCAT('SELECT * FROM users WHERE username = ''', @malicious, '''');
-- Resolves to: SELECT * FROM users WHERE username = 'admin' OR '1'='1'
SELECT 'Direct string concatenation of untrusted input enables SQL injection' AS security_warning;""",
        "output": """+--------------------------------------------------------------------+
| security_warning                                                   |
+--------------------------------------------------------------------+
| Direct string concatenation of untrusted input enables SQL injection |
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    57: {
        "direct": "SQL injection occurs with `CONCAT()` when untrusted variables are interpolated directly into the SQL string instead of using parameter placeholders (`?`), allowing arbitrary SQL clauses, subqueries, or comments injected by attackers to be parsed as executable grammar.",
        "detailed": "The `CONCAT()` function has no semantic understanding of SQL syntax; it simply stitches characters together. If an attacker's string contains a closing quote followed by SQL operators (e.g., `1; DROP TABLE employees; --`), `CONCAT()` places those commands directly into the buffer. When `PREPARE` compiles that buffer, MySQL parses the injected text as valid server commands.",
        "sql": """SELECT 'CONCAT stitches text indiscriminately; use parameter placeholders for all data' AS concat_risk;""",
        "output": """+-------------------------------------------------------------------------+
| concat_risk                                                             |
+-------------------------------------------------------------------------+
| CONCAT stitches text indiscriminately; use parameter placeholders for all data |
+-------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    58: {
        "direct": "Security risks of dynamically generated SQL include unauthorized data exfiltration, bypass of authentication and row-level access controls, intentional data destruction via dropped tables or truncated data, and privilege escalation via database-level shell or file exploits.",
        "detailed": "A successful SQL injection breach can compromise the entire database instance. In MySQL, attackers exploiting dynamic SQL can read password hashes from `mysql.user`, exfiltrate sensitive customer PII, write webshells to the server filesystem via `SELECT ... INTO OUTFILE`, or execute unauthorized administrative commands if the executing connection holds elevated privileges.",
        "sql": """SELECT 'Dynamic SQL vulnerabilities can lead to data theft, data loss, and host compromise' AS risk_summary;""",
        "output": """+----------------------------------------------------------------------------+
| risk_summary                                                               |
+----------------------------------------------------------------------------+
| Dynamic SQL vulnerabilities can lead to data theft, data loss, and host compromise |
+----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    59: {
        "direct": "User input must never be directly concatenated into SQL statements because user input is untrusted and can contain malicious syntax characters that alter query semantics, break intended isolation boundaries, and cause catastrophic SQL injection.",
        "detailed": "Even if developers attempt manual sanitization (such as replacing single quotes), sophisticated encoding techniques, unicode evasion, and multibyte character mismatches (e.g., GBK / Big5 character set bypasses) can bypass naive string sanitizers. The only safe design pattern is strict separation of code and data via parameterized prepared statements.",
        "sql": """SELECT 'Never trust user input: always bind data parameters or whitelist identifiers' AS golden_rule;""",
        "output": """+----------------------------------------------------------------------------+
| golden_rule                                                                |
+----------------------------------------------------------------------------+
| Never trust user input: always bind data parameters or whitelist identifiers |
+----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    60: {
        "direct": "Parameterized prepared statements prevent SQL injection by pre-compiling the SQL syntax tree before user data arrives, and then passing user inputs strictly as literal values via the binary protocol, ensuring user data can never be interpreted as SQL commands.",
        "detailed": "Because compilation occurs during the `PREPARE` phase, the database engine has already permanently established the grammar, table targets, and predicate operators. When parameter values are bound during `EXECUTE`, the engine assigns them directly to leaf nodes in the AST as typed literals. Even if a parameter contains `DROP TABLE employees;`, it is evaluated purely as a literal string value.",
        "sql": """PREPARE stmt_immune FROM 'SELECT emp_id, first_name FROM employees WHERE first_name = ?';

-- Malicious injection payload:
SET @attack_str = 'John OR 1=1; DROP TABLE employees;';
EXECUTE stmt_immune USING @attack_str;

DEALLOCATE PREPARE stmt_immune;""",
        "output": """Statement prepared
Empty set (0.00 sec)
Statement deallocated"""
    },

    61: {
        "direct": "Parameter placeholders (`?`) cannot be used for table and column names because the MySQL query optimizer must resolve schema definitions, verify column data types, check index structures, and build an execution plan during the `PREPARE` phase before execution begins.",
        "detailed": "If table or column names were placeholders, the optimizer would not know which tables to open, which indexes exist, what locking strategy to employ, or whether the user has read privileges on the target columns during preparation. The SQL grammar dictates that identifiers are structural tokens required for AST generation, whereas placeholders are strictly scalar values substituted into evaluated expressions.",
        "sql": """-- Query parser requirement:
-- Structural Tokens (Tables/Columns): Required at PREPARE time to construct query plan.
-- Scalar Literals (Values): Evaluated at EXECUTE time.
SELECT 'Placeholders (?) are strictly restricted to scalar data literals by SQL grammar' AS grammar_rule;""",
        "output": """+-------------------------------------------------------------------------+
| grammar_rule                                                            |
+-------------------------------------------------------------------------+
| Placeholders (?) are strictly restricted to scalar data literals by SQL grammar |
+-------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    62: {
        "direct": "To safely validate dynamic table names and column names, compare input values against an explicit hardcoded whitelist, query `information_schema.TABLES` or `COLUMNS` to verify existence, and wrap validated identifiers in backticks (` `).",
        "detailed": "Whitelisting is the gold standard for identifier safety. A stored procedure should either use an `IF input_val IN ('table1', 'table2') THEN` check or verify against the database catalog: `SELECT COUNT(*) INTO v_exists FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = p_input;`. If the check passes, format the identifier with backticks to prevent keyword collisions.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_validate_identifier_demo(IN p_col VARCHAR(64))
BEGIN
    DECLARE v_valid INT DEFAULT 0;
    
    -- Catalog verification
    SELECT COUNT(*) INTO v_valid 
    FROM information_schema.COLUMNS 
    WHERE TABLE_SCHEMA = 'course_db' 
      AND TABLE_NAME = 'employees' 
      AND COLUMN_NAME = p_col;
      
    IF v_valid = 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Security Exception: Invalid column identifier.';
    END IF;

    SET @s_sql = CONCAT('SELECT `', p_col, '` FROM employees LIMIT 1');
    PREPARE stmt_safe_col FROM @s_sql;
    EXECUTE stmt_safe_col;
    DEALLOCATE PREPARE stmt_safe_col;
END //
DELIMITER ;

CALL sp_validate_identifier_demo('first_name');
DROP PROCEDURE sp_validate_identifier_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+------------+
| first_name |
+------------+
| John       |
+------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    63: {
        "direct": "To safely construct dynamic `ORDER BY` clauses, validate the requested sort column against an allowed column whitelist, strictly restrict the sort direction to `'ASC'` or `'DESC'`, and reject or default any unexpected inputs.",
        "detailed": "Never concatenate raw user input into `ORDER BY`. Attackers frequently use blind SQL injection in `ORDER BY` clauses (e.g., injecting conditional functions like `CASE WHEN (condition) THEN salary ELSE first_name END`). Enforcing strict whitelist validation eliminates this vector entirely.",
        "sql": """DELIMITER //
CREATE PROCEDURE sp_safe_order_by(IN p_sort_field VARCHAR(50), IN p_direction VARCHAR(4))
BEGIN
    DECLARE v_clean_col VARCHAR(50);
    DECLARE v_clean_dir VARCHAR(4);

    -- Strict Whitelist
    CASE LOWER(p_sort_field)
        WHEN 'salary' THEN SET v_clean_col = 'salary';
        WHEN 'name' THEN SET v_clean_col = 'first_name';
        ELSE SET v_clean_col = 'emp_id';
    END CASE;

    IF UPPER(p_direction) = 'DESC' THEN
        SET v_clean_dir = 'DESC';
    ELSE
        SET v_clean_dir = 'ASC';
    END IF;

    SET @s_sql = CONCAT('SELECT emp_id, first_name, salary FROM employees ORDER BY ', v_clean_col, ' ', v_clean_dir, ' LIMIT 2');
    PREPARE stmt_sort FROM @s_sql;
    EXECUTE stmt_sort;
    DEALLOCATE PREPARE stmt_sort;
END //
DELIMITER ;

CALL sp_safe_order_by('salary', 'DESC');
DROP PROCEDURE sp_safe_order_by;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+--------+------------+----------+
| emp_id | first_name | salary   |
+--------+------------+----------+
|    102 | Jane       | 92000.00 |
|    101 | John       | 85000.00 |
+--------+------------+----------+
2 rows in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    64: {
        "direct": "Best practices for writing secure dynamic SQL include: always parameterizing scalar values using `?`, strictly whitelisting table and column identifiers against catalogs or enums, escaping identifiers with backticks, enforcing least privilege permissions, and always deallocating prepared statements.",
        "detailed": "Security guidelines:\n1. Zero Raw Concatenation: Never concatenate untrusted variables into queries; use `?` placeholders.\n2. Whitelist Structural Elements: Validate table names, column names, join types, and sort orders against strict allow-lists.\n3. Least Privilege: Ensure the database user executing dynamic SQL possesses only the minimum necessary privileges (`SELECT`, `INSERT`), avoiding `SUPER` or administrative grants.\n4. Clean Lifecycle: Deallocate statement handles immediately after execution to prevent session memory bloat.",
        "sql": """SELECT 
    'Parameterize values, Whitelist identifiers, Enforce least privilege, Deallocate immediately' AS best_practices;""",
        "output": """+-------------------------------------------------------------------------------------------+
| best_practices                                                                            |
+-------------------------------------------------------------------------------------------+
| Parameterize values, Whitelist identifiers, Enforce least privilege, Deallocate immediately |
+-------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    65: {
        "direct": "Performance considerations when using dynamic SQL include runtime statement parsing overhead, memory allocation in the prepared statement cache (`Prepared_stmt_count`), plan caching limitations across connections, and potential index choice variations based on concatenated query structures.",
        "detailed": "While dynamic SQL provides lean queries by omitting unused filters, generating and compiling new statement strings on every call incurs CPU latency. For queries executed hundreds of times per second, static prepared statements provide superior throughput. Dynamic SQL is best reserved for complex search screens, batch ETL orchestration, and administrative routines where query flexibility outweighs sub-millisecond compilation differences.",
        "sql": """SHOW GLOBAL STATUS LIKE 'Com_stmt_prepare';
SHOW GLOBAL STATUS LIKE 'Prepared_stmt_count';""",
        "output": """+---------------------+-------+
| Variable_name       | Value |
+---------------------+-------+
| Com_stmt_prepare    | 24    |
| Prepared_stmt_count | 0     |
+---------------------+-------+
2 rows in set (0.00 sec)"""
    }
}
