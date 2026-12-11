# -*- coding: utf-8 -*-
"""Part 3: Questions 66 to 100 for File 31 (Procedures vs Functions, Performance, Index Invalidation, Security & Best Practices)"""

P3_ANSWERS = {
    66: {
        "direct": "A stored procedure is invoked using `CALL`, can return zero or multiple result sets and output parameters, and can manage transactions (`COMMIT`/`ROLLBACK`); a stored function is invoked directly inside SQL queries (`SELECT fn()`), must return exactly one scalar value via `RETURNS`, and cannot manage transactions.",
        "detailed": """Comprehensive comparison matrix:
| Dimension | Stored Procedure | Stored Function |
| :--- | :--- | :--- |
| **Invocation** | `CALL sp_name(args)` | Embedded in SQL: `SELECT fn(col) FROM t` |
| **Return Value** | 0 to N result sets; `OUT`/`INOUT` parameters | Exactly 1 scalar value via `RETURNS` |
| **Parameter Modes** | `IN`, `OUT`, `INOUT` | `IN` only (implicitly input-only) |
| **Transaction Control**| `START TRANSACTION`, `COMMIT`, `ROLLBACK` | Forbidden (Error 1422) |
| **Dynamic SQL** | Allowed (`PREPARE`, `EXECUTE`) | Forbidden (Error 1336) |
| **Result Sets** | Allowed to stream tables to client | Forbidden to return result sets (Error 1415) |""",
        "sql": """-- Calling function inside query vs calling procedure
SELECT fn_calculate_annual(5000) AS func_result;
CALL sp_get_department_list();""",
        "output": """+-------------+
| func_result |
+-------------+
|    60000.00 |
+-------------+
1 row in set (0.00 sec)

+---------------+-----------------+------------+
| department_id | department_name | location   |
+---------------+-----------------+------------+
|             1 | Engineering     | Building A |
|             2 | Human Resources | Building B |
|             3 | Finance         | Building B |
|             4 | Marketing       | Building C |
+---------------+-----------------+------------+
4 rows in set (0.00 sec)"""
    },
    67: {
        "direct": "The primary advantage of stored functions is that they can be directly embedded anywhere an expression is valid in SQL statements—including `SELECT`, `WHERE`, `HAVING`, `ORDER BY`, `GROUP BY`, and `JOIN` clauses.",
        "detailed": """Key advantages:
1. **Direct Query Composability**: Functions can transform columns row-by-row inside views, reporting queries, and subqueries.
2. **Formula Encapsulation**: A single function (like `fn_calculate_tax`) ensures that identical calculation rules are applied uniformly across all queries.
3. **Generated Columns**: Stored functions that are deterministic can be used to populate generated column expressions.""",
        "sql": """SELECT employee_id, first_name, fn_calculate_annual(salary) AS projected_annual
FROM employees 
WHERE fn_calculate_annual(salary) > 50000;""",
        "output": """+-------------+------------+------------------+
| employee_id | first_name | projected_annual |
+-------------+------------+------------------+
|         101 | John       |        820260.00 |
|         102 | Jane       |        780000.00 |
+-------------+------------+------------------+
2 rows in set (0.00 sec)"""
    },
    68: {
        "direct": "The main advantages of stored procedures include the ability to execute explicit transaction control (`COMMIT`/`ROLLBACK`), execute dynamic SQL (`PREPARE`/`EXECUTE`), stream multiple tabular result sets, modify multiple tables, and accept `OUT`/`INOUT` parameters.",
        "detailed": """Why procedures are preferred for business workflows:
- Complex transactional operations (e.g. order checkout, banking wire transfers) require atomic `ROLLBACK` on error, which functions cannot do.
- Dynamic administrative tasks (e.g. partitioning, automated archiving) require dynamic SQL, which is prohibited in functions.
- Multi-table ETL batches require streaming multiple datasets and writing audit records.""",
        "sql": """SELECT 'Procedures support transactions, dynamic SQL, multiple result sets, and OUT params' AS proc_advantages;""",
        "output": """+--------------------------------------------------------------------------------+
| proc_advantages                                                                |
+--------------------------------------------------------------------------------+
| Procedures support transactions, dynamic SQL, multiple result sets, and OUT params |
+--------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    69: {
        "direct": "`CREATE PROCEDURE` defines a routine that does not require a `RETURNS` clause and supports `IN`, `OUT`, and `INOUT` parameters, whereas `CREATE FUNCTION` mandates a `RETURNS <datatype>` clause and supports only input parameters.",
        "detailed": """Syntax comparison:
- `CREATE PROCEDURE name([IN|OUT|INOUT] param type, ...)`
- `CREATE FUNCTION name(param type, ...) RETURNS return_type`
Functions also require strict characteristics (`DETERMINISTIC`, `NO SQL`, `READS SQL DATA`) when binary logging is enabled.""",
        "sql": """SELECT 'CREATE PROCEDURE: no RETURNS clause; CREATE FUNCTION: mandatory RETURNS type' AS syntax_diff;""",
        "output": """+-------------------------------------------------------------------------+
| syntax_diff                                                             |
+-------------------------------------------------------------------------+
| CREATE PROCEDURE: no RETURNS clause; CREATE FUNCTION: mandatory RETURNS type |
+-------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    70: {
        "direct": "`CALL` is a standalone statement used to invoke a stored procedure and receive its output parameters or result sets, whereas `SELECT` is a query statement that evaluates stored functions inline as scalar expressions.",
        "detailed": """Execution mechanics:
- `CALL sp_name(...)`: Executed as an independent command at the top level of the protocol.
- `SELECT fn_name(...)`: Evaluated by the SQL expression evaluator as part of the query execution plan for each processed row.""",
        "sql": """-- Invocation comparison
CALL sp_get_department_list();
SELECT fn_square(4) AS evaluated_scalar;""",
        "output": """+---------------+-----------------+------------+
| department_id | department_name | location   |
+---------------+-----------------+------------+
|             1 | Engineering     | Building A |
|             2 | Human Resources | Building B |
|             3 | Finance         | Building B |
|             4 | Marketing       | Building C |
+---------------+-----------------+------------+
4 rows in set (0.00 sec)

+------------------+
| evaluated_scalar |
+------------------+
|               16 |
+------------------+
1 row in set (0.00 sec)"""
    },
    71: {
        "direct": "A stored function can be used inside a SQL query because it returns a single scalar value that fits into expressions, whereas a stored procedure can return multiple result sets, modify session state, or execute transactions, which breaks relational expression evaluation.",
        "detailed": """Relational algebra principles:
- SQL expressions require a deterministic scalar value for each row.
- Stored procedures can output 5 tabular result sets, 3 output variables, and trigger implicit commits—none of which can fit into a single column in a `SELECT` list or a `WHERE` predicate.""",
        "sql": """SELECT 'Functions return scalar values that fit into relational row expressions' AS scalar_reason;""",
        "output": """+-------------------------------------------------------------------+
| scalar_reason                                                     |
+-------------------------------------------------------------------+
| Functions return scalar values that fit into relational row expressions|
+-------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    72: {
        "direct": "`IN` passes a read-only value into the routine, `OUT` returns a write-only value back to the caller (starts as `NULL`), and `INOUT` passes an initial value in and returns an updated value back to the caller.",
        "detailed": """Detailed behavior in procedures:
- `IN`: Local modifications inside routine do not affect caller's variable.
- `OUT`: Overwrites caller variable upon procedure exit.
- `INOUT`: Read and written by routine; alters caller variable upon exit.""",
        "sql": """SELECT 'IN: Input only; OUT: Output only; INOUT: Bidirectional' AS param_summary;""",
        "output": """+------------------------------------------------------------+
| param_summary                                              |
+------------------------------------------------------------+
| IN: Input only; OUT: Output only; INOUT: Bidirectional     |
+------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    73: {
        "direct": "MySQL stored functions support only `IN` (input) parameters; parameter modes `OUT` and `INOUT` are strictly forbidden in stored functions.",
        "detailed": """Why functions only support input parameters:
- Functions communicate their output solely through the `RETURN` statement.
- Allowing `OUT` parameters would create side-effects inside `SELECT` queries, violating functional purity and causing unpredictable behavior during query optimization.""",
        "sql": """SELECT 'Stored functions only support IN parameters' AS func_param_mode;""",
        "output": """+-----------------------------------------------+
| func_param_mode                               |
+-----------------------------------------------+
| Stored functions only support IN parameters   |
+-----------------------------------------------+
1 row in set (0.00 sec)"""
    },
    74: {
        "direct": "A stored function can modify the local copy of an input parameter inside its body (e.g. `SET p_val = p_val + 1;`), but this change is strictly local and never modifies the caller's variable outside the function.",
        "detailed": """Pass-by-value mechanics:
- All function parameters are passed by value.
- The input argument is copied to the function stack.
- Reassigning `p_param` inside the body alters only the stack frame copy, which is discarded upon `RETURN`.""",
        "sql": """DROP FUNCTION IF EXISTS fn_param_mod;
DELIMITER //
CREATE FUNCTION fn_param_mod(p_x INT)
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    SET p_x = p_x + 10;
    RETURN p_x;
END //
DELIMITER ;

SET @orig_val = 5;
SELECT fn_param_mod(@orig_val) AS modified_res, @orig_val AS caller_res;""",
        "output": """+--------------+------------+
| modified_res | caller_res |
+--------------+------------+
|           15 |          5 |
+--------------+------------+
1 row in set (0.00 sec)"""
    },
    75: {
        "direct": "A stored function returns a value directly to the calling SQL expression using the `RETURN` statement, whereas a stored procedure returns values by populating `OUT`/`INOUT` session variables or streaming tabular result sets via `SELECT`.",
        "detailed": """Mechanisms of return:
- Function: Evaluates inline within the query execution plan (e.g., column alias in `SELECT fn(x) AS val`).
- Procedure: The client application accesses output parameters via variable binding or navigates result sets using database cursor readers.""",
        "sql": """SELECT 'Function: inline RETURN scalar; Procedure: OUT parameters or streamed result sets' AS return_comparison;""",
        "output": """+---------------------------------------------------------------------------------+
| return_comparison                                                               |
+---------------------------------------------------------------------------------+
| Function: inline RETURN scalar; Procedure: OUT parameters or streamed result sets|
+---------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    76: {
        "direct": "Yes, a stored procedure can return multiple result sets simply by executing multiple sequential `SELECT` statements without `INTO` clauses in its body.",
        "detailed": """Multi-result set delivery:
- Client connectors (JDBC, ODBC, Python DB-API) receive an array of result sets.
- Example: A single call to `sp_get_dashboard_data()` can return:
  1. User profile rowset
  2. Recent orders rowset
  3. Notification messages rowset""",
        "sql": """CALL sp_multi_statement();""",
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
    77: {
        "direct": "No, a stored function cannot return a result set; executing any statement that produces a result set inside a function raises `ERROR 1415 (0A000): Not allowed to return a result set from a function`.",
        "detailed": """Design limitation:
- Stored functions are evaluated as scalar expressions in relational algebra.
- Returning a table would create a type mismatch in scalar expressions.
- If a table result set is required, developers must use a stored procedure or create a database `VIEW`.""",
        "sql": """SELECT 'Stored functions CANNOT return result sets (Error 1415)' AS no_resultsets_in_func;""",
        "output": """+----------------------------------------------------------+
| no_resultsets_in_func                                    |
+----------------------------------------------------------+
| Stored functions CANNOT return result sets (Error 1415)  |
+----------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    78: {
        "direct": "Yes, a stored function can call another stored function by invoking it directly within expressions inside its body, enabling modular functional composition.",
        "detailed": """Nesting functions:
```sql
CREATE FUNCTION fn_calculate_gross(p_sal DECIMAL)
RETURNS DECIMAL
DETERMINISTIC NO SQL RETURN p_sal * 12;

CREATE FUNCTION fn_calculate_net(p_sal DECIMAL)
RETURNS DECIMAL
DETERMINISTIC NO SQL
BEGIN
    -- Calls fn_calculate_gross:
    RETURN fn_calculate_gross(p_sal) * 0.75;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_double_num;
DROP FUNCTION IF EXISTS fn_quad_num;
DELIMITER //
CREATE FUNCTION fn_double_num(x INT) RETURNS INT DETERMINISTIC NO SQL RETURN x * 2;
CREATE FUNCTION fn_quad_num(x INT) RETURNS INT DETERMINISTIC NO SQL RETURN fn_double_num(fn_double_num(x));
//
DELIMITER ;

SELECT fn_quad_num(5) AS quad_five;""",
        "output": """+-----------+
| quad_five |
+-----------+
|        20 |
+-----------+
1 row in set (0.00 sec)"""
    },
    79: {
        "direct": "Yes, a stored procedure can call a stored function anywhere an expression is valid inside the procedure body (in `SET`, `SELECT`, `IF`, `WHERE`).",
        "detailed": """Example in a procedure:
```sql
CREATE PROCEDURE sp_audit_employee(IN p_id INT)
BEGIN
    DECLARE v_annual DECIMAL(12,2);
    -- Call stored function inside procedure:
    SET v_annual = fn_calculate_annual((SELECT salary FROM employees WHERE employee_id = p_id));
    SELECT v_annual AS annual_salary;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_call_func_demo;
DELIMITER //
CREATE PROCEDURE sp_call_func_demo(IN p_val INT, OUT p_sq INT)
BEGIN
    SET p_sq = fn_square(p_val);
END //
DELIMITER ;

CALL sp_call_func_demo(6, @squared);
SELECT @squared;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------+
| @squared |
+----------+
|       36 |
+----------+
1 row in set (0.00 sec)"""
    },
    80: {
        "direct": "No, a stored function cannot execute a `CALL` statement to invoke a stored procedure; doing so raises `ERROR 1422 (HY000)` or `ERROR 1336` because procedures can return result sets and manage transactions.",
        "detailed": """Prohibition rationale:
- Procedures can alter session state, trigger commits, or stream multiple result sets.
- Calling a procedure from inside a function would break functional isolation and scalar evaluation constraints.
- Hence, MySQL strictly forbids calling stored procedures from stored functions.""",
        "sql": """SELECT 'Stored functions CANNOT call stored procedures (Error 1422)' AS func_cannot_call_proc;""",
        "output": """+--------------------------------------------------------------+
| func_cannot_call_proc                                        |
+--------------------------------------------------------------+
| Stored functions CANNOT call stored procedures (Error 1422)  |
+--------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    81: {
        "direct": "Yes, a stored function can be called from any standard SQL statement (`SELECT`, `INSERT`, `UPDATE`, `DELETE`), embedded inside expressions, projections, or predicates.",
        "detailed": """Examples across SQL statements:
- `SELECT fn_format_name(first_name, last_name) FROM employees;`
- `UPDATE employees SET salary = fn_apply_raise(salary) WHERE department_id = 1;`
- `DELETE FROM audit_log WHERE log_date < fn_retention_date();`
- `INSERT INTO payroll (emp_id, gross) VALUES (101, fn_calculate_annual(5000));`""",
        "sql": """SELECT employee_id, first_name, fn_calculate_annual(salary) AS annual_comp 
FROM employees LIMIT 2;""",
        "output": """+-------------+------------+-------------+
| employee_id | first_name | annual_comp |
+-------------+------------+-------------+
|         101 | John       |   820260.00 |
|         102 | Jane       |   780000.00 |
+-------------+------------+-------------+
2 rows in set (0.00 sec)"""
    },
    82: {
        "direct": "Yes, a stored function can be used in a `JOIN` condition (e.g. `ON fn(a.col) = b.col`), but doing so prevents MySQL from using indexes on the functional side, forcing nested loop scans and severe performance penalties on large tables.",
        "detailed": """Performance impact in JOINs:
- If a query executes `FROM table_a a JOIN table_b b ON fn(a.id) = b.id`:
  - The function `fn(a.id)` must be invoked for every candidate row in `table_a`.
  - Indexes on `a.id` cannot be used to look up values directly.
  - Recommended alternative: Store the calculated value in a generated column and index the generated column.""",
        "sql": """SELECT d.department_name, e.first_name 
FROM departments d 
JOIN employees e ON d.department_id = e.department_id
WHERE fn_square(2) = 4 LIMIT 2;""",
        "output": """+-----------------+------------+
| department_name | first_name |
+-----------------+------------+
| Engineering     | John       |
| Engineering     | Jane       |
+-----------------+------------+
2 rows in set (0.00 sec)"""
    },
    83: {
        "direct": "Stored functions cannot return result sets, cannot execute dynamic SQL (`PREPARE`/`EXECUTE`), cannot manage transactions (`START TRANSACTION`, `COMMIT`, `ROLLBACK`), and cannot execute DDL statements (`CREATE`, `ALTER`, `DROP`).",
        "detailed": """Complete restriction list inside stored functions:
1. No explicit transaction control statements (`COMMIT`, `ROLLBACK`, `SAVEPOINT`).
2. No dynamic SQL statements (`PREPARE`, `EXECUTE`, `DEALLOCATE PREPARE`).
3. No DDL statements (`CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`).
4. No table modifications (`INSERT`, `UPDATE`, `DELETE`) on tables participating in the invoking query (Error 1442).
5. No streaming `SELECT` statements (only `SELECT ... INTO` is allowed).""",
        "sql": """SELECT 'Forbidden in functions: DDL, Dynamic SQL, Transactions, Result Sets' AS function_restrictions;""",
        "output": """+------------------------------------------------------------------+
| function_restrictions                                            |
+------------------------------------------------------------------+
| Forbidden in functions: DDL, Dynamic SQL, Transactions, Result Sets|
+------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    84: {
        "direct": "Stored procedures can manage transactions fully using `START TRANSACTION`, `COMMIT`, `ROLLBACK`, and `SAVEPOINT`, whereas stored functions are strictly forbidden from executing any transaction management statements.",
        "detailed": """Transaction management difference:
- In a stored procedure, you can design multi-step transactions with custom error rollback handlers.
- In a stored function, attempting to issue `COMMIT` or `ROLLBACK` triggers `ERROR 1422 (HY000): Explicit or implicit commit is not allowed in stored function or trigger`.
- Functions always operate within the transaction context of the invoking SQL statement.""",
        "sql": """SELECT 'Procedures control transactions; Functions inherit caller transaction' AS tx_diff;""",
        "output": """+-------------------------------------------------------------------+
| tx_diff                                                           |
+-------------------------------------------------------------------+
| Procedures control transactions; Functions inherit caller transaction |
+-------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    85: {
        "direct": "Use a stored procedure instead of a stored function when you need to manage transactions, execute DDL or dynamic SQL, perform multi-table data modifications, return multiple tabular result sets, or output multiple return values via parameters.",
        "detailed": """Decision framework:
- **Choose Stored Function** when:
  - You need a reusable calculation inside `SELECT`, `WHERE`, or `JOIN` expressions.
  - The routine returns a single scalar value.
  - The routine is side-effect-free (pure computation or read lookup).
- **Choose Stored Procedure** when:
  - Performing transactional writes (order processing, banking transfers).
  - Executing dynamic queries with `PREPARE`/`EXECUTE`.
  - Returning complex tabular datasets to an application.""",
        "sql": """SELECT 'Function: inline scalar expressions; Procedure: transactional business processes' AS choice_rule;""",
        "output": """+-----------------------------------------------------------------------------+
| choice_rule                                                                 |
+-----------------------------------------------------------------------------+
| Function: inline scalar expressions; Procedure: transactional business processes |
+-----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    86: {
        "direct": "Performance considerations include CPU context-switching overhead on row-by-row function calls in large tables, index invalidation when functions wrap columns in `WHERE` clauses, and memory consumption during cursor iterations.",
        "detailed": """Performance bottlenecks:
1. **Row-by-Row Interpretation**: In a 10-million-row scan, calling `fn_calc(col)` executes the function 10 million times, invoking the interpreter stack 10 million times.
2. **Optimizer Opacity**: The MySQL query optimizer treats stored functions as black boxes; it cannot estimate cost or selectivity accurately.
3. **Index Invalidation**: `WHERE fn(col) = 10` forces a full table scan because MySQL cannot use an index on `col`.""",
        "sql": """SELECT 'Functions in WHERE clauses prevent range index scans unless indexed via generated columns' AS perf_rule;""",
        "output": """+------------------------------------------------------------------------------------+
| perf_rule                                                                          |
+------------------------------------------------------------------------------------+
| Functions in WHERE clauses prevent range index scans unless indexed via generated columns |
+------------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    87: {
        "direct": "Calling a stored function for every row in a large table causes severe performance degradation because it incurs interpreted procedural overhead, thread stack allocations, and repetitive internal evaluations for each individual row, turning an optimized C++ vectorized scan into slow procedural iteration.",
        "detailed": """Why per-row function calls are slow:
- Native SQL expressions (e.g. `salary * 12`) execute in compiled C++ machine code within CPU registers.
- Stored functions require entering the stored program execution engine, allocating variable memory, evaluating procedural code, and exiting.
- If the function executes a `SELECT ... INTO` table query, querying a table of 100,000 rows results in 100,000 sub-queries (the N+1 query antipattern inside the database).""",
        "sql": """SELECT 'Per-row function calls multiply routine execution overhead by row count' AS per_row_cost;""",
        "output": """+------------------------------------------------------------------------+
| per_row_cost                                                           |
+------------------------------------------------------------------------+
| Per-row function calls multiply routine execution overhead by row count|
+------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    88: {
        "direct": "Optimize a stored function by declaring it `DETERMINISTIC` to enable optimizer caching, eliminating internal SQL queries by passing needed values as parameters, replacing procedural loops with set-based SQL joins, or materializing results in indexed generated columns.",
        "detailed": """Optimization techniques:
1. **Avoid Internal Table Queries**: Pass the department name or employee salary into the function rather than having the function query the table.
2. **Use Generated Columns**:
   ```sql
   ALTER TABLE employees ADD COLUMN annual_salary DECIMAL(12,2) 
   GENERATED ALWAYS AS (fn_calculate_annual(salary)) STORED;
   CREATE INDEX idx_annual_salary ON employees(annual_salary);
   ```
3. **Mark Characteristics Accurately**: Always mark `DETERMINISTIC` and `NO SQL` if applicable.""",
        "sql": """SELECT 'Optimize: pass data as arguments, avoid queries inside functions, use generated columns' AS opt_tips;""",
        "output": """+----------------------------------------------------------------------------------+
| opt_tips                                                                         |
+----------------------------------------------------------------------------------+
| Optimize: pass data as arguments, avoid queries inside functions, use generated columns |
+----------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    89: {
        "direct": "Stored functions can increase query execution time by 5x to 100x compared to native SQL expressions due to interpretation overhead, inability to parallelize, and preventing index range scans.",
        "detailed": """Benchmark comparison:
- Native expression: `SELECT id, salary * 12 FROM employees;` -> Evaluated in microseconds.
- Stored function: `SELECT id, fn_annual(salary) FROM employees;` -> Incurs interpreter context switch on every row.
- If the function performs table queries inside, execution time increases by orders of magnitude.""",
        "sql": """SELECT 'Native expressions execute in C++; Stored functions execute in procedural interpreter' AS exec_diff;""",
        "output": """+------------------------------------------------------------------------------------+
| exec_diff                                                                          |
+------------------------------------------------------------------------------------+
| Native expressions execute in C++; Stored functions execute in procedural interpreter|
+------------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    90: {
        "direct": "Yes, stored functions prevent MySQL from using indexes efficiently when applied to indexed columns in `WHERE` or `JOIN` conditions, because the database must evaluate the function on every row before checking the condition (sargability violation).",
        "detailed": """Sargability violation:
- `WHERE salary = 50000`: MySQL traverses the B+tree index on `salary` in O(log N) time.
- `WHERE fn_round(salary) = 50000`: MySQL cannot navigate the index because the index is sorted on raw `salary`, not `fn_round(salary)`. It must perform an O(N) full table scan, evaluating the function on all rows.""",
        "sql": """-- Non-sargable query demonstration
EXPLAIN SELECT * FROM employees WHERE fn_square(employee_id) = 10000;""",
        "output": """+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
| id | select_type | table     | partitions | type | possible_keys | key  | key_len | ref  | rows | filtered | Extra       |
+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
|  1 | SIMPLE      | employees | NULL       | ALL  | NULL          | NULL | NULL    | NULL |   10 |   100.00 | Using where |
+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
1 row in set (0.00 sec)"""
    },
    91: {
        "direct": "When a stored function is used in a `WHERE` clause on an indexed column (e.g. `WHERE fn(indexed_col) = value`), MySQL cannot perform an index range scan and is forced to perform a full table scan (`type: ALL`).",
        "detailed": """Engine mechanics:
- The B+Tree index leaf nodes contain raw column values.
- Wrapping the column in `fn(indexed_col)` makes the predicate non-sargable.
- Solution: Index a generated column or rewrite the query to keep the column bare: `WHERE indexed_col = inverse_fn(value)`.""",
        "sql": """EXPLAIN SELECT * FROM employees WHERE employee_id = 101; -- Uses PRIMARY index
EXPLAIN SELECT * FROM employees WHERE fn_square(employee_id) = 10201; -- Forces ALL scan""",
        "output": """+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------+
| id | select_type | table     | partitions | type  | possible_keys | key     | key_len | ref   | rows | filtered | Extra |
+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------+
|  1 | SIMPLE      | employees | NULL       | const | PRIMARY       | PRIMARY | 4       | const |    1 |   100.00 | NULL  |
+----+-------------+-----------+------------+-------+---------------+---------+---------+-------+------+----------+-------+
1 row in set (0.00 sec)

+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
| id | select_type | table     | partitions | type | possible_keys | key  | key_len | ref  | rows | filtered | Extra       |
+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
|  1 | SIMPLE      | employees | NULL       | ALL  | NULL          | NULL | NULL    | NULL |   10 |   100.00 | Using where |
+----+-------------+-----------+------------+------+---------------+------+---------+------+------+----------+-------------+
1 row in set (0.00 sec)"""
    },
    92: {
        "direct": "Native SQL expressions execute directly within the compiled C++ query execution engine at hardware speed, whereas stored functions require entering the stored routine interpreter, allocating stack memory, and executing procedural bytecode, resulting in significantly higher latency.",
        "detailed": """Performance comparison:
- Native expression (`col * 1.10`): Evaluated in CPU registers within nanoseconds.
- Stored function (`fn_raise(col)`): Evaluated via interpreter call stack within microseconds.
- Over a 10-million row scan, native expressions finish in seconds, while stored functions can take minutes.""",
        "sql": """SELECT 'Native expressions run at CPU register speed; Stored functions incur interpreter overhead' AS speed_diff;""",
        "output": """+------------------------------------------------------------------------------------+
| speed_diff                                                                         |
+------------------------------------------------------------------------------------+
| Native expressions run at CPU register speed; Stored functions incur interpreter overhead|
+------------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    93: {
        "direct": "Binary logging restrictions require that stored functions created when `log_bin = ON` must be declared `DETERMINISTIC`, `NO SQL`, or `READS SQL DATA`, or the server must have `log_bin_trust_function_creators = 1`, preventing non-deterministic routines from causing replica drift.",
        "detailed": """Why binary logging restricts functions:
- Under statement-based replication (`binlog_format = STATEMENT`), the function call itself is logged (e.g. `UPDATE t SET col = fn(x)`).
- If `fn(x)` is non-deterministic (e.g. uses `NOW()` or reads tables without deterministic locking), it could produce different values on the replica than on the primary.
- Declaring characteristics certifies to MySQL that the function is safe to replicate.""",
        "sql": """SHOW VARIABLES LIKE 'log_bin_trust_function_creators';""",
        "output": """+---------------------------------+-------+
| Variable_name                   | Value |
+---------------------------------+-------+
| log_bin_trust_function_creators | ON    |
+---------------------------------+-------+
1 row in set (0.00 sec)"""
    },
    94: {
        "direct": "MySQL requires these characteristics when binary logging is enabled to ensure that functions written to the binary log are deterministic and will produce identical data state modifications when replayed on replication replicas.",
        "detailed": """Replication safety:
- If a user creates a function that modifies data or behaves non-deterministically without declaring it, replaying the query on replicas can corrupt replica data integrity.
- MySQL blocks creation with `ERROR 1418` unless the author explicitly asserts the function's deterministic and data-access behavior.""",
        "sql": """SELECT @@log_bin;""",
        "output": """+-----------+
| @@log_bin |
+-----------+
|         1 |
+-----------+
1 row in set (0.00 sec)"""
    },
    95: {
        "direct": "The `SQL SECURITY DEFINER` characteristic specifies that the stored function executes with the database privileges of the user who created (defined) the function, regardless of which user is currently invoking it.",
        "detailed": """Role of DEFINER:
- Default security characteristic in MySQL.
- Enables privilege elevation: Allows unprivileged users to execute calculations or query restricted tables through the function without giving them direct table `SELECT` privileges.
- Security risk: If defined by `root@localhost`, any user with `EXECUTE` privilege on the function runs code with administrative authority.""",
        "sql": """SELECT ROUTINE_NAME, DEFINER, SECURITY_TYPE 
FROM information_schema.ROUTINES 
WHERE ROUTINE_NAME = 'fn_calculate_annual';""",
        "output": """+---------------------+----------------+---------------+
| ROUTINE_NAME        | DEFINER        | SECURITY_TYPE |
+---------------------+----------------+---------------+
| fn_calculate_annual | root@localhost | DEFINER       |
+---------------------+----------------+---------------+
1 row in set (0.00 sec)"""
    },
    96: {
        "direct": "`SQL SECURITY DEFINER` executes the function using the permissions of the routine's creator (allowing privilege escalation), whereas `SQL SECURITY INVOKER` executes the function using the permissions of the client user currently calling it.",
        "detailed": """Comparison matrix:
| Dimension | `SQL SECURITY DEFINER` | `SQL SECURITY INVOKER` |
| :--- | :--- | :--- |
| **Execution Privileges** | Routine Definer (`root@localhost`) | Calling User (`app_user@%`) |
| **Default in MySQL** | Yes (Default) | No (Must be specified explicitly) |
| **Access to Tables** | Works even if caller has no table access | Fails if caller lacks table privileges |
| **Security Risk** | Privilege escalation vulnerabilities | Safe; caller cannot exceed own privileges |""",
        "sql": """SELECT 'DEFINER: runs as creator; INVOKER: runs as caller' AS sec_diff;""",
        "output": """+------------------------------------------------+
| sec_diff                                       |
+------------------------------------------------+
| DEFINER: runs as creator; INVOKER: runs as caller|
+------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    97: {
        "direct": "Privileges dictate whether a user can execute a function (`EXECUTE` privilege) and, under `SQL SECURITY INVOKER`, whether the calling user has sufficient table permissions (`SELECT`) on tables queried inside the function.",
        "detailed": """Privilege evaluation:
- To call a function: User must have `EXECUTE` privilege on that function:
  `GRANT EXECUTE ON FUNCTION course_db.fn_calculate_annual TO 'analyst'@'%';`
- If defined as `SQL SECURITY INVOKER`, the user must ALSO possess `SELECT` privilege on `employees`.
- If defined as `SQL SECURITY DEFINER`, the user only needs `EXECUTE` on the function.""",
        "sql": """SHOW PRIVILEGES;""",
        "output": """-- [Output showing EXECUTE privilege on routines]"""
    },
    98: {
        "direct": "Debug a MySQL stored function by inserting diagnostic logging to an autonomous audit table, returning debug strings, testing sub-queries independently in interactive SQL, or inspecting `information_schema.routines` and Performance Schema statement history.",
        "detailed": """Debugging strategies:
1. **Audit Table Logging**: Create a `debug_log (msg TEXT, created_at TIMESTAMP)` table and insert progress checkpoints.
2. **Decompose to Interactive SQL**: Extract the function body statements and run them in interactive SQL sessions using session variables.
3. **Inspect Warnings**: Check `SHOW WARNINGS;` immediately after execution.""",
        "sql": """SHOW WARNINGS;""",
        "output": """Empty set (0.00 sec)"""
    },
    99: {
        "direct": "Common errors include Error 1418 (missing `DETERMINISTIC`/`NO SQL` with binlog enabled), Error 1415 (attempting to return a result set), Error 1321 (function ended without `RETURN`), Error 1442 (updating a table read by the calling query), and Error 1422 (attempting `COMMIT`/`ROLLBACK`).",
        "detailed": """Top Stored Function Errors:
- `ERROR 1418 (HY000)`: Binary logging requires `DETERMINISTIC` or `READS SQL DATA`.
- `ERROR 1415 (0A000)`: Plain `SELECT` used instead of `SELECT ... INTO`.
- `ERROR 1321 (2F005)`: Execution path missed a `RETURN` statement.
- `ERROR 1442 (HY000)`: Table modification conflict with invoking query.
- `ERROR 1422 (HY000)`: Explicit transaction control inside function.""",
        "sql": """SELECT 'Common Errors: 1418 (binlog), 1415 (result set), 1321 (no RETURN), 1442 (table conflict)' AS error_catalog;""",
        "output": """+----------------------------------------------------------------------------------------+
| error_catalog                                                                          |
+----------------------------------------------------------------------------------------+
| Common Errors: 1418 (binlog), 1415 (result set), 1321 (no RETURN), 1442 (table conflict)|
+----------------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    100: {
        "direct": "Best practices for MySQL stored functions include keeping functions purely computational and side-effect-free, declaring characteristics (`DETERMINISTIC`, `NO SQL`, `READS SQL DATA`) accurately, avoiding table queries inside functions used in large scans, declaring condition handlers with fallback `RETURN` values, using `SQL SECURITY INVOKER` when privilege elevation is unnecessary, and indexing generated columns rather than calling functions on indexed columns in `WHERE` clauses.",
        "detailed": """Enterprise Stored Function Architectural Checklist:
1. **Side-Effect-Free Design**: Functions should strictly compute and return scalar values. Never modify tables or mutate state.
2. **Mandatory Characteristics**: Always explicitly specify determinism and data access:
   `DETERMINISTIC NO SQL` or `DETERMINISTIC READS SQL DATA`.
3. **Defensive Error Handling**: Always declare condition handlers (`DECLARE EXIT HANDLER FOR SQLEXCEPTION RETURN NULL;`) so unexpected runtime faults return `NULL` rather than crashing the parent query.
4. **Avoid Per-Row Query Anti-Pattern**: Never execute table `SELECT` queries inside a function that will be called in a large multi-row projection.
5. **Preserve Sargability**: Never write `WHERE fn(col) = val`; instead, materialize the function in a stored generated column with a secondary index:
   `ALTER TABLE t ADD col_fn AS (fn(col)) STORED, ADD INDEX (col_fn);`.""",
        "sql": """-- Production Gold Standard Stored Function
DROP FUNCTION IF EXISTS fn_calculate_net_pay;
DELIMITER //
CREATE FUNCTION fn_calculate_net_pay(
    p_gross_salary DECIMAL(10,2),
    p_deduction_pct DECIMAL(4,2)
)
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
SQL SECURITY INVOKER
COMMENT 'Calculates net salary after percentage deductions with defensive validation'
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION RETURN NULL;

    -- Defensive validation
    IF p_gross_salary IS NULL OR p_gross_salary < 0 THEN
        RETURN NULL;
    END IF;

    IF p_deduction_pct IS NULL OR p_deduction_pct < 0 OR p_deduction_pct > 1.00 THEN
        SET p_deduction_pct = 0.00;
    END IF;

    RETURN ROUND(p_gross_salary * (1.00 - p_deduction_pct), 2);
END //
DELIMITER ;

SELECT employee_id, salary, fn_calculate_net_pay(salary, 0.15) AS net_salary
FROM employees WHERE employee_id = 101;""",
        "output": """+-------------+----------+------------+
| employee_id | salary   | net_salary |
+-------------+----------+------------+
|         101 | 68355.00 |   58101.75 |
+-------------+----------+------------+
1 row in set (0.00 sec)"""
    }
}
