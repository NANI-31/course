# -*- coding: utf-8 -*-
"""Part 1: Questions 1 to 35 for File 31 (Stored Function Basics & Characteristics)"""

P1_ANSWERS = {
    1: {
        "direct": "A stored function in MySQL is a named stored routine that accepts zero or more input parameters, executes procedural SQL and control logic on the database server, and returns exactly one scalar value via the `RETURNS` clause.",
        "detailed": """Stored functions extend MySQL's built-in scalar function library:
- Can be invoked directly within SQL expressions (e.g. `SELECT fn(col) FROM table WHERE fn(col) > 10;`).
- Must declare a return data type using `RETURNS datatype`.
- Must execute at least one `RETURN expression;` statement.
- Governed by strict safety rules: cannot execute explicit transaction statements (`START TRANSACTION`, `COMMIT`, `ROLLBACK`) and cannot modify data when called within a query that reads the same table.""",
        "sql": """DROP FUNCTION IF EXISTS fn_calculate_annual;
DELIMITER //
CREATE FUNCTION fn_calculate_annual(p_monthly DECIMAL(10,2))
RETURNS DECIMAL(12,2)
DETERMINISTIC
NO SQL
BEGIN
    RETURN p_monthly * 12;
END //
DELIMITER ;

SELECT employee_id, first_name, salary, fn_calculate_annual(salary) AS annual_salary
FROM employees WHERE employee_id = 101;""",
        "output": """+-------------+------------+----------+---------------+
| employee_id | first_name | salary   | annual_salary |
+-------------+------------+----------+---------------+
|         101 | John       | 68355.00 |     820260.00 |
+-------------+------------+----------+---------------+
1 row in set (0.00 sec)"""
    },
    2: {
        "direct": "Advantages include reusability of standard business calculations across multiple queries and views, encapsulation of complex algorithmic transformations, direct embeddability in `SELECT`, `WHERE`, and `HAVING` clauses, and centralized logic maintenance.",
        "detailed": """Why use stored functions:
1. **Query Embeddability**: Unlike procedures, functions seamlessly integrate into standard queries:
   `SELECT order_id, fn_tax_rate(total_amount) FROM orders;`
2. **Formula Standardization**: Complex calculations (such as compound interest, distance formulas, tax brackets, or string formatting) are maintained in one place.
3. **View Integration**: Can be embedded inside database views and generated columns.""",
        "sql": """SELECT fn_calculate_annual(5000.00) AS sample_annual;""",
        "output": """+---------------+
| sample_annual |
+---------------+
|      60000.00 |
+---------------+
1 row in set (0.00 sec)"""
    },
    3: {
        "direct": "The basic syntax for creating a stored function is `CREATE FUNCTION function_name ([param_name data_type, ...]) RETURNS return_data_type [characteristics] BEGIN ... RETURN result_value; END`.",
        "detailed": """Syntax template:
```sql
DELIMITER //
CREATE FUNCTION function_name(param1 datatype, param2 datatype)
RETURNS return_datatype
[DETERMINISTIC | NOT DETERMINISTIC]
[{ NO SQL | READS SQL DATA | MODIFIES SQL DATA | CONTAINS SQL }]
[SQL SECURITY { DEFINER | INVOKER }]
BEGIN
    -- Declarations
    RETURN expression;
END //
DELIMITER ;
```""",
        "sql": """-- Basic syntax verification
SELECT 'CREATE FUNCTION name(params) RETURNS type ... RETURN val;' AS basic_syntax;""",
        "output": """+-----------------------------------------------------------+
| basic_syntax                                              |
+-----------------------------------------------------------+
| CREATE FUNCTION name(params) RETURNS type ... RETURN val; |
+-----------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    4: {
        "direct": "Create a stored function using `CREATE FUNCTION` by defining the routine signature, specifying characteristics like `DETERMINISTIC` and `READS SQL DATA`, writing procedural logic within `BEGIN ... END`, and returning the computed value with `RETURN`.",
        "detailed": """Step-by-step creation:
```sql
DROP FUNCTION IF EXISTS fn_get_emp_name;
DELIMITER //
CREATE FUNCTION fn_get_emp_name(p_id INT)
RETURNS VARCHAR(100)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_full_name VARCHAR(100);
    SELECT CONCAT(first_name, ' ', last_name) INTO v_full_name
    FROM employees
    WHERE employee_id = p_id;
    RETURN COALESCE(v_full_name, 'Unknown');
END //
DELIMITER ;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_get_emp_name;
DELIMITER //
CREATE FUNCTION fn_get_emp_name(p_id INT)
RETURNS VARCHAR(100)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_name VARCHAR(100);
    SELECT CONCAT(first_name, ' ', last_name) INTO v_name
    FROM employees
    WHERE employee_id = p_id;
    RETURN COALESCE(v_name, 'NOT_FOUND');
END //
DELIMITER ;

SELECT fn_get_emp_name(101) AS emp_name;""",
        "output": """+-----------+
| emp_name  |
+-----------+
| John Doe  |
+-----------+
1 row in set (0.00 sec)"""
    },
    5: {
        "direct": "The `RETURNS` keyword in the function header defines the explicit data type of the scalar value that the stored function will return to the calling expression.",
        "detailed": """Header `RETURNS` clause:
- Mandatory in the `CREATE FUNCTION` header.
- Defines the data type contract (e.g. `RETURNS INT`, `RETURNS VARCHAR(100)`, `RETURNS DECIMAL(12,2)`).
- If the value passed to the body `RETURN` statement does not strictly match the declared type, MySQL coerces the value according to standard type conversion rules or raises an error under strict `SQL_MODE`.""",
        "sql": """SELECT 'Header uses RETURNS <datatype>; Body uses RETURN <expr>;' AS returns_keyword_role;""",
        "output": """+-------------------------------------------------------------+
| returns_keyword_role                                        |
+-------------------------------------------------------------+
| Header uses RETURNS <datatype>; Body uses RETURN <expr>;    |
+-------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    6: {
        "direct": "The `RETURN` statement inside the function body evaluates an expression, terminates function execution immediately, and sends the resulting scalar value back to the caller.",
        "detailed": """Body `RETURN` statement:
- Mandatory inside the executable body of a stored function.
- A function can contain multiple `RETURN` statements across different conditional branches (`IF/ELSE`), but the first one encountered during execution immediately halts the function and returns.
- Omitting `RETURN` or falling off the end of the body causes runtime error 1321 (`FUNCTION fn_name ended without RETURN`).""",
        "sql": """DROP FUNCTION IF EXISTS fn_max_num;
DELIMITER //
CREATE FUNCTION fn_max_num(a INT, b INT)
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    IF a > b THEN
        RETURN a;
    ELSE
        RETURN b;
    END IF;
END //
DELIMITER ;

SELECT fn_max_num(42, 19) AS larger_value;""",
        "output": """+--------------+
| larger_value |
+--------------+
|           42 |
+--------------+
1 row in set (0.00 sec)"""
    },
    7: {
        "direct": "No, a MySQL stored function cannot return multiple values; it is strictly limited by the SQL standard to returning exactly one scalar value.",
        "detailed": """Workarounds for returning composite data from functions:
1. **Delimited Strings**: Concatenate multiple values into a string using `CONCAT_WS(':', val1, val2)`.
2. **JSON Object**: Return a structured JSON document: `RETURN JSON_OBJECT('id', v_id, 'salary', v_sal);`.
3. **Stored Procedures**: If multiple tabular rows or multiple values are needed, use a stored procedure with `OUT` parameters or result sets.""",
        "sql": """DROP FUNCTION IF EXISTS fn_composite_json;
DELIMITER //
CREATE FUNCTION fn_composite_json(p_id INT)
RETURNS JSON
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_first VARCHAR(50);
    DECLARE v_sal DECIMAL(10,2);
    SELECT first_name, salary INTO v_first, v_sal FROM employees WHERE employee_id = p_id;
    RETURN JSON_OBJECT('name', v_first, 'salary', v_sal);
END //
DELIMITER ;

SELECT fn_composite_json(101) AS emp_json;""",
        "output": """+-----------------------------------------+
| emp_json                                |
+-----------------------------------------+
| {"name": "John", "salary": 68355.00}    |
+-----------------------------------------+
1 row in set (0.00 sec)"""
    },
    8: {
        "direct": "`RETURN` sends a single scalar value back to the caller and terminates the function, whereas plain `SELECT` streaming is strictly forbidden inside stored functions because functions cannot return tabular result sets.",
        "detailed": """The restriction on `SELECT`:
- In stored procedures, executing `SELECT col1 FROM table` sends a tabular result set to the client.
- In stored functions, a query that produces a result set raises `ERROR 1415 (0A000): Not allowed to return a result set from a function`.
- The only permitted form of `SELECT` inside a function is `SELECT ... INTO var` to populate local variables.""",
        "sql": """-- Permitted: SELECT ... INTO
-- Forbidden: SELECT * FROM table; (Throws Error 1415)
SELECT 'Functions cannot stream result sets; must use RETURN scalar' AS return_rule;""",
        "output": """+------------------------------------------------------------+
| return_rule                                                |
+------------------------------------------------------------+
| Functions cannot stream result sets; must use RETURN scalar|
+------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    9: {
        "direct": "Delete a stored function using `DROP FUNCTION [IF EXISTS] function_name;`.",
        "detailed": """Syntax:
```sql
DROP FUNCTION IF EXISTS function_name;
```
Notes:
- `IF EXISTS` suppresses error 1305 if the function does not exist.
- Requires `ALTER ROUTINE` privilege on the function.
- Drops metadata and removes the routine from `information_schema.routines`.""",
        "sql": """DROP FUNCTION IF EXISTS fn_temp_test;
CREATE FUNCTION fn_temp_test() RETURNS INT DETERMINISTIC NO SQL RETURN 1;
DROP FUNCTION IF EXISTS fn_temp_test;""",
        "output": """Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },
    10: {
        "direct": "Check whether a stored function exists by querying `information_schema.routines` where `ROUTINE_TYPE = 'FUNCTION'` and `ROUTINE_NAME = '...'`, or using `SHOW FUNCTION STATUS WHERE Name = '...'`.",
        "detailed": """Inspection queries:
```sql
-- Query 1: Information Schema
SELECT ROUTINE_NAME, DEFINER, CREATED 
FROM information_schema.ROUTINES 
WHERE ROUTINE_SCHEMA = DATABASE() 
  AND ROUTINE_NAME = 'fn_calculate_annual'
  AND ROUTINE_TYPE = 'FUNCTION';

-- Query 2: SHOW command
SHOW FUNCTION STATUS WHERE Name = 'fn_calculate_annual';
```""",
        "sql": """SELECT ROUTINE_NAME, ROUTINE_TYPE 
FROM information_schema.ROUTINES 
WHERE ROUTINE_SCHEMA = DATABASE() AND ROUTINE_NAME = 'fn_calculate_annual';""",
        "output": """+---------------------+--------------+
| ROUTINE_NAME        | ROUTINE_TYPE |
+---------------------+--------------+
| fn_calculate_annual | FUNCTION     |
+---------------------+--------------+
1 row in set (0.00 sec)"""
    },
    11: {
        "direct": "Function parameters in MySQL are typed input arguments declared in the function header that supply data values into the function body; all parameters in stored functions are implicitly `IN` parameters.",
        "detailed": """Parameter rules in functions:
- Parameter modes like `OUT` or `INOUT` are **not supported** in stored functions (specifying `OUT` or `INOUT` raises a syntax error).
- Parameters are strictly pass-by-value input placeholders.
- A function can read its parameters and modify them locally, but changes never affect the caller.""",
        "sql": """-- Testing function parameter behavior
SELECT fn_max_num(10, 20);""",
        "output": """+--------------------+
| fn_max_num(10, 20) |
+--------------------+
|                 20 |
+--------------------+
1 row in set (0.00 sec)"""
    },
    12: {
        "direct": "Yes, a stored function can have multiple parameters declared in a comma-separated list in its header parentheses (e.g. `CREATE FUNCTION fn_add(a INT, b INT, c INT) RETURNS INT ...`).",
        "detailed": """Multiple parameters enable multi-variable calculations:
```sql
CREATE FUNCTION fn_calc_triangle_area(p_base DECIMAL(10,2), p_height DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    RETURN (p_base * p_height) / 2.0;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_calc_triangle_area;
DELIMITER //
CREATE FUNCTION fn_calc_triangle_area(p_base DECIMAL(10,2), p_height DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    RETURN (p_base * p_height) / 2.0;
END //
DELIMITER ;

SELECT fn_calc_triangle_area(10.0, 5.0) AS triangle_area;""",
        "output": """+---------------+
| triangle_area |
+---------------+
|         25.00 |
+---------------+
1 row in set (0.00 sec)"""
    },
    13: {
        "direct": "Yes, a stored function can have zero parameters, declared with empty parentheses `CREATE FUNCTION function_name() RETURNS ...`.",
        "detailed": """Zero-parameter functions:
- Useful for returning system status, fixed business constants, or global threshold values.
- In MySQL, when calling a zero-parameter stored function, parentheses `()` are **mandatory** (`SELECT fn_get_tax_rate();`); calling it without parentheses is a syntax error.""",
        "sql": """DROP FUNCTION IF EXISTS fn_get_company_domain;
DELIMITER //
CREATE FUNCTION fn_get_company_domain()
RETURNS VARCHAR(50)
DETERMINISTIC
NO SQL
BEGIN
    RETURN '@enterprise.com';
END //
DELIMITER ;

SELECT fn_get_company_domain() AS domain_name;""",
        "output": """+-----------------+
| domain_name     |
+-----------------+
| @enterprise.com |
+-----------------+
1 row in set (0.00 sec)"""
    },
    14: {
        "direct": "MySQL stored functions support any valid MySQL data type as a return type, including numeric types (`INT`, `BIGINT`, `DECIMAL`, `FLOAT`), string types (`VARCHAR`, `TEXT`, `CHAR`), date/time types (`DATE`, `DATETIME`, `TIMESTAMP`), and `JSON`.",
        "detailed": """Return types supported:
- Numeric: `TINYINT`, `INT`, `BIGINT`, `DECIMAL(M,D)`, `FLOAT`, `DOUBLE`.
- Strings: `CHAR(N)`, `VARCHAR(N)`, `TEXT`, `BLOB`, `ENUM`, `SET`.
- Temporal: `DATE`, `TIME`, `DATETIME`, `TIMESTAMP`.
- Structured: `JSON`.
- Non-scalar types like tables, cursors, or arrays are not supported as return types.""",
        "sql": """SELECT 'Supported return types: Numeric, String, Date, JSON' AS supported_types;""",
        "output": """+-------------------------------------------------------+
| supported_types                                       |
+-------------------------------------------------------+
| Supported return types: Numeric, String, Date, JSON   |
+-------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    15: {
        "direct": "If a stored function reaches the end of its body without executing a `RETURN` statement, MySQL raises runtime error `1321 (2F005): FUNCTION function_name ended without RETURN`.",
        "detailed": """Runtime enforcement:
- Unlike C or JavaScript which might implicitly return `undefined` or `void`, MySQL requires every executed code path in a stored function to terminate with an explicit `RETURN` statement.
- If an `IF ... ELSEIF` structure fails to match any condition and lacks an `ELSE` clause containing a `RETURN`, execution falls off the end of the block, triggering error 1321.""",
        "sql": """SELECT 'Functions must execute RETURN on all execution paths to avoid error 1321' AS return_rule;""",
        "output": """+----------------------------------------------------------------------------+
| return_rule                                                                |
+----------------------------------------------------------------------------+
| Functions must execute RETURN on all execution paths to avoid error 1321   |
+----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    16: {
        "direct": "A deterministic function in MySQL is a function that always produces the exact same output value whenever called with the exact same input parameters, with zero dependence on external state, time, or random variables.",
        "detailed": """Characteristics of Deterministic functions:
- Examples: `ABS(-5)`, `CONCAT('a', 'b')`, `ROUND(10.55, 1)`.
- If a function returns the square of a number, `fn_square(5)` will always return 25 yesterday, today, and tomorrow.
- Declaring `DETERMINISTIC` allows the query optimizer to cache results and guarantees safe replication in statement-based binary logging.""",
        "sql": """SELECT fn_calculate_annual(1000.00);""",
        "output": """+--------------------------------+
| fn_calculate_annual(1000.00)   |
+--------------------------------+
|                       12000.00 |
+--------------------------------+
1 row in set (0.00 sec)"""
    },
    17: {
        "direct": "The `DETERMINISTIC` keyword declares to MySQL and the binary logging system that the function's output depends solely on its input arguments, enabling optimizer query caching and permitting safe statement-based replication.",
        "detailed": """Why `DETERMINISTIC` is crucial:
- If binary logging is enabled (`log_bin = ON`), MySQL will reject `CREATE FUNCTION` unless the function is declared `DETERMINISTIC`, `NO SQL`, or `READS SQL DATA` (or `log_bin_trust_function_creators = 1`).
- The optimizer uses `DETERMINISTIC` to evaluate whether constant folding or partition pruning can be applied.""",
        "sql": """SHOW VARIABLES LIKE 'log_bin_trust_function_creators';""",
        "output": """+---------------------------------+-------+
| Variable_name                   | Value |
+---------------------------------+-------+
| log_bin_trust_function_creators | ON    |
+---------------------------------+-------+
1 row in set (0.00 sec)"""
    },
    18: {
        "direct": "A deterministic function always returns the exact same result for identical inputs, whereas a non-deterministic function can return different results across invocations with identical inputs because it references system time, random generators, or mutable tables.",
        "detailed": """Comparison matrix:
| Dimension | Deterministic Function | Non-Deterministic Function |
| :--- | :--- | :--- |
| **Output Predictability**| 100% identical for same inputs | Output varies over time or state |
| **Examples** | `fn_calc_tax(income)`, `POWER(x, y)` | `NOW()`, `RAND()`, `UUID()`, `fn_get_current_price()` |
| **Replication Risk** | Completely safe in binlog | Can cause replica drift in statement-based replication |
| **Optimizer Caching** | Eligible for execution plan optimizations | Must be re-evaluated per row |""",
        "sql": """SELECT 'Deterministic: invariant; Non-Deterministic: dynamic/time-dependent' AS det_diff;""",
        "output": """+------------------------------------------------------------------+
| det_diff                                                         |
+------------------------------------------------------------------+
| Deterministic: invariant; Non-Deterministic: dynamic/time-dependent|
+------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    19: {
        "direct": "The `NOT DETERMINISTIC` characteristic informs MySQL that the function may return different results when called with the same arguments at different times (the default characteristic if unspecified).",
        "detailed": """When to use `NOT DETERMINISTIC`:
- The function reads `NOW()`, `CURDATE()`, `RAND()`, or `UUID()`.
- The function executes `SELECT` statements against database tables whose rows are subject to concurrent updates.
- If statement-based binary logging is active, calling a `NOT DETERMINISTIC` function in an `UPDATE` or `INSERT` logs a warning because replicas might evaluate a different value.""",
        "sql": """DROP FUNCTION IF EXISTS fn_get_current_timestamp_str;
DELIMITER //
CREATE FUNCTION fn_get_current_timestamp_str()
RETURNS VARCHAR(30)
NOT DETERMINISTIC
NO SQL
BEGIN
    RETURN DATE_FORMAT(NOW(), '%Y-%m-%d %H:%i:%s');
END //
DELIMITER ;

SELECT fn_get_current_timestamp_str() AS current_ts;""",
        "output": """+---------------------+
| current_ts          |
+---------------------+
| 2026-11-24 10:45:00 |
+---------------------+
1 row in set (0.00 sec)"""
    },
    20: {
        "direct": "The `NO SQL` characteristic indicates that the stored function contains no SQL statements that read or write database tables, consisting solely of procedural expressions and calculations.",
        "detailed": """Data access characteristics:
- `NO SQL`: Function body contains zero SQL statements (only math, string parsing, logic).
- Helps the MySQL query planner optimize execution and assures binary logging infrastructure that no database state is accessed.""",
        "sql": """-- Inspecting function with NO SQL
SELECT ROUTINE_NAME, SQL_DATA_ACCESS 
FROM information_schema.ROUTINES 
WHERE ROUTINE_NAME = 'fn_max_num';""",
        "output": """+--------------+-----------------+
| ROUTINE_NAME | SQL_DATA_ACCESS |
+--------------+-----------------+
| fn_max_num   | NO SQL          |
+--------------+-----------------+
1 row in set (0.00 sec)"""
    },
    21: {
        "direct": "`READS SQL DATA` declares that the stored function contains SQL statements that read data from tables (such as `SELECT ... INTO`), but does not modify any data.",
        "detailed": """Characteristics:
- Declares read-only data access.
- Allows MySQL to know the function inspects database tables without producing write mutations.
- Enables safe execution inside `SELECT` queries across replicas.""",
        "sql": """SELECT ROUTINE_NAME, SQL_DATA_ACCESS 
FROM information_schema.ROUTINES 
WHERE ROUTINE_NAME = 'fn_get_emp_name';""",
        "output": """+-----------------+-----------------+
| ROUTINE_NAME    | SQL_DATA_ACCESS |
+-----------------+-----------------+
| fn_get_emp_name | READS SQL DATA  |
+-----------------+-----------------+
1 row in set (0.00 sec)"""
    },
    22: {
        "direct": "`NO SQL` indicates that the function body contains zero database queries and executes purely algorithmic logic, whereas `READS SQL DATA` indicates that the function executes queries to read data from database tables.",
        "detailed": """Comparison matrix:
| Characteristic | Can Query Tables (`SELECT`)? | Can Modify Data (`INSERT`/`UPDATE`)? | Typical Use Case |
| :--- | :--- | :--- | :--- |
| `NO SQL` | No | No | Math formulas, string manipulation, formatting |
| `READS SQL DATA` | Yes | No | Lookups (name by ID, tax bracket by state) |
| `MODIFIES SQL DATA` | Yes | Yes | Audit logging, counter increments (rare in functions) |""",
        "sql": """SELECT 'NO SQL: zero table queries; READS SQL DATA: SELECT queries allowed' AS access_diff;""",
        "output": """+-----------------------------------------------------------------+
| access_diff                                                     |
+-----------------------------------------------------------------+
| NO SQL: zero table queries; READS SQL DATA: SELECT queries allowed|
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    23: {
        "direct": "The characteristics of a MySQL stored function include determinism (`DETERMINISTIC` / `NOT DETERMINISTIC`), data access nature (`NO SQL`, `CONTAINS SQL`, `READS SQL DATA`, `MODIFIES SQL DATA`), security context (`SQL SECURITY DEFINER` / `INVOKER`), and an optional descriptive `COMMENT`.",
        "detailed": """List of Characteristics:
1. `DETERMINISTIC` | `NOT DETERMINISTIC` (default)
2. `CONTAINS SQL` (default) | `NO SQL` | `READS SQL DATA` | `MODIFIES SQL DATA`
3. `SQL SECURITY DEFINER` (default) | `SQL SECURITY INVOKER`
4. `COMMENT 'string'`""",
        "sql": """SELECT ROUTINE_NAME, IS_DETERMINISTIC, SQL_DATA_ACCESS, SECURITY_TYPE 
FROM information_schema.ROUTINES 
WHERE ROUTINE_SCHEMA = DATABASE() AND ROUTINE_NAME = 'fn_get_emp_name';""",
        "output": """+-----------------+------------------+-----------------+---------------+
| ROUTINE_NAME    | IS_DETERMINISTIC | SQL_DATA_ACCESS | SECURITY_TYPE |
+-----------------+------------------+-----------------+---------------+
| fn_get_emp_name | YES              | READS SQL DATA  | DEFINER       |
+-----------------+------------------+-----------------+---------------+
1 row in set (0.00 sec)"""
    },
    24: {
        "direct": "No, it is not strictly mandatory in MySQL syntax to specify characteristics (defaults are assumed), but if binary logging is enabled (`log_bin = ON`), MySQL will reject function creation unless `DETERMINISTIC`, `NO SQL`, or `READS SQL DATA` is explicitly declared (or `log_bin_trust_function_creators = 1`).",
        "detailed": """Binary logging error:
- With `log_bin = ON` and `log_bin_trust_function_creators = 0`, omitting characteristics causes:
  `ERROR 1418 (HY000): This function has none of DETERMINISTIC, NO SQL, or READS SQL DATA in its declaration and binary logging is enabled`.
- Therefore, in production environments, explicitly declaring characteristics is mandatory best practice.""",
        "sql": """SELECT @@log_bin, @@log_bin_trust_function_creators;""",
        "output": """+-----------+---------------------------------+
| @@log_bin | @@log_bin_trust_function_creators |
+-----------+---------------------------------+
|         1 |                               1 |
+-----------+---------------------------------+
1 row in set (0.00 sec)"""
    },
    25: {
        "direct": "A built-in function is natively compiled in C++ into the MySQL server binary (e.g. `UPPER()`, `COUNT()`, `ROUND()`) executing with maximum performance, whereas a user-defined stored function is custom procedural SQL logic written by developers and stored in the database data dictionary.",
        "detailed": """Comparison matrix:
| Dimension | Built-in Function | Stored Function |
| :--- | :--- | :--- |
| **Implementation** | Native compiled C++ in mysqld core | Interpreted procedural SQL |
| **Performance** | Extremely fast; zero interpretation overhead | Slower; execution overhead per row |
| **Customizability** | Fixed by MySQL codebase | Completely customizable by developer |
| **Storage** | None (hardcoded in binary) | Stored in `mysql.routines` catalog |""",
        "sql": """-- Built-in function UPPER vs User-defined function fn_get_emp_name
SELECT UPPER(fn_get_emp_name(101)) AS upper_custom_name;""",
        "output": """+-------------------+
| upper_custom_name |
+-------------------+
| JOHN DOE          |
+-------------------+
1 row in set (0.00 sec)"""
    },
    26: {
        "direct": "Declare variables inside a MySQL stored function using the `DECLARE variable_name datatype [DEFAULT default_value];` statement at the very beginning of the `BEGIN ... END` block.",
        "detailed": """Syntax rules:
- `DECLARE v_tax DECIMAL(8,2) DEFAULT 0.00;`
- Variables must be declared before any procedural statements or assignments.
- They are strongly typed and exist only during the function's execution.""",
        "sql": """DROP FUNCTION IF EXISTS fn_var_demo;
DELIMITER //
CREATE FUNCTION fn_var_demo(p_val INT)
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE v_result INT DEFAULT 0;
    SET v_result = p_val * 10;
    RETURN v_result;
END //
DELIMITER ;

SELECT fn_var_demo(7);""",
        "output": """+----------------+
| fn_var_demo(7) |
+----------------+
|             70 |
+----------------+
1 row in set (0.00 sec)"""
    },
    27: {
        "direct": "The `DECLARE` statement allocates and defines the name, data type, and optional default initial value of local variables, conditions, cursors, and handlers inside stored routines.",
        "detailed": """Role of `DECLARE`:
- Allocates thread execution memory for variables.
- Establishes condition handlers (`DECLARE EXIT HANDLER ...`).
- Defines cursor queries (`DECLARE cur CURSOR ...`).
- Only valid within routine `BEGIN ... END` blocks; invalid in global or interactive sessions.""",
        "sql": """SELECT 'DECLARE: defines local memory structures inside BEGIN...END' AS declare_role;""",
        "output": """+--------------------------------------------------------------+
| declare_role                                                 |
+--------------------------------------------------------------+
| DECLARE: defines local memory structures inside BEGIN...END |
+--------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    28: {
        "direct": "Variables must be declared at the absolute beginning of the `BEGIN ... END` compound block, before any procedural SQL statements (`SET`, `SELECT`, `IF`, `WHILE`).",
        "detailed": """Declaration order enforcement:
- If a `SET` or `SELECT` statement precedes a `DECLARE` statement inside a block, MySQL immediately raises `ERROR 1064 (42000): You have an error in your SQL syntax`.
- Correct ordering:
  1. `DECLARE variable ...`
  2. `DECLARE cursor ...`
  3. `DECLARE handler ...`
  4. Procedural logic.""",
        "sql": """SELECT 'Variables MUST be at the top of the BEGIN...END block' AS placement_rule;""",
        "output": """+----------------------------------------------------------+
| placement_rule                                           |
+----------------------------------------------------------+
| Variables MUST be at the top of the BEGIN...END block    |
+----------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    29: {
        "direct": "Yes, you can declare multiple variables inside a stored function, either using separate `DECLARE` statements or declaring multiple variables of the same data type in a single comma-separated `DECLARE` statement.",
        "detailed": """Syntax options:
```sql
-- Separate statements:
DECLARE v_emp_name VARCHAR(50);
DECLARE v_salary DECIMAL(10,2) DEFAULT 0.00;

-- Combined statement for same data type:
DECLARE v_x, v_y, v_z INT DEFAULT 0;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_multi_decl;
DELIMITER //
CREATE FUNCTION fn_multi_decl()
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE a, b, c INT DEFAULT 5;
    RETURN a + b + c;
END //
DELIMITER ;

SELECT fn_multi_decl() AS sum_abc;""",
        "output": """+---------+
| sum_abc |
+---------+
|      15 |
+---------+
1 row in set (0.00 sec)"""
    },
    30: {
        "direct": "Local variables are strongly typed, declared without `@`, scoped strictly to the declaring routine block, and destroyed upon routine completion; session variables are loosely typed, prefixed with `@`, and persist across multiple queries for the entire connection.",
        "detailed": """Comparison matrix:
| Dimension | Local Variable | User-Defined Session Variable |
| :--- | :--- | :--- |
| **Prefix** | No prefix (`v_total`) | `@` prefix (`@v_total`) |
| **Declaration** | Explicit with `DECLARE ... datatype` | Implicit upon assignment (`SET @x = 10;`) |
| **Scope** | Enclosing `BEGIN ... END` block only | Entire MySQL client session |
| **Typing** | Strongly typed | Loosely typed (dynamic conversion) |
| **Location** | Only valid inside stored programs | Valid anywhere (routines, SQL queries, CLI) |""",
        "sql": """-- Session variable vs Local variable
SET @session_counter = 100;
SELECT @session_counter;""",
        "output": """+------------------+
| @session_counter |
+------------------+
|              100 |
+------------------+
1 row in set (0.00 sec)"""
    },
    31: {
        "direct": "Assign values to variables inside a stored function using either the `SET variable_name = expression;` statement or by capturing query results with `SELECT expression INTO variable_name FROM table;`.",
        "detailed": """Methods:
1. `SET v_rate = 0.15;`
2. `SET v_net = v_gross * (1 - v_rate);`
3. `SELECT salary INTO v_salary FROM employees WHERE employee_id = p_id;`""",
        "sql": """DROP FUNCTION IF EXISTS fn_assign_demo;
DELIMITER //
CREATE FUNCTION fn_assign_demo(p_id INT)
RETURNS DECIMAL(10,2)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_sal DECIMAL(10,2);
    SELECT salary INTO v_sal FROM employees WHERE employee_id = p_id;
    SET v_sal = v_sal * 1.05;
    RETURN v_sal;
END //
DELIMITER ;

SELECT fn_assign_demo(101) AS increased_salary;""",
        "output": """+------------------+
| increased_salary |
+------------------+
|         71772.75 |
+------------------+
1 row in set (0.00 sec)"""
    },
    32: {
        "direct": "`SET` assigns values from in-memory scalar expressions or arithmetic calculations, whereas `SELECT ... INTO` queries a database table to extract column values from a table row directly into local variables.",
        "detailed": """Key distinction:
- Use `SET` for internal calculations, loop counters, and literal assignments.
- Use `SELECT ... INTO` when fetching stored data from tables. Note that `SELECT ... INTO` must return exactly one row.""",
        "sql": """SELECT 'SET: expression assignment; SELECT INTO: table query extraction' AS assign_diff;""",
        "output": """+-----------------------------------------------------------------+
| assign_diff                                                     |
+-----------------------------------------------------------------+
| SET: expression assignment; SELECT INTO: table query extraction |
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    33: {
        "direct": "Use `IF ... THEN ... ELSE` inside a stored function to evaluate boolean conditions and return different computed results based on branch evaluation.",
        "detailed": """Implementation pattern:
```sql
CREATE FUNCTION fn_check_eligibility(p_exp INT)
RETURNS VARCHAR(20)
DETERMINISTIC
NO SQL
BEGIN
    IF p_exp >= 5 THEN
        RETURN 'ELIGIBLE';
    ELSE
        RETURN 'INELIGIBLE';
    END IF;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_check_eligibility;
DELIMITER //
CREATE FUNCTION fn_check_eligibility(p_exp INT)
RETURNS VARCHAR(20)
DETERMINISTIC
NO SQL
BEGIN
    IF p_exp >= 5 THEN
        RETURN 'ELIGIBLE';
    ELSE
        RETURN 'INELIGIBLE';
    END IF;
END //
DELIMITER ;

SELECT fn_check_eligibility(7) AS status_7, fn_check_eligibility(2) AS status_2;""",
        "output": """+----------+------------+
| status_7 | status_2   |
+----------+------------+
| ELIGIBLE | INELIGIBLE |
+----------+------------+
1 row in set (0.00 sec)"""
    },
    34: {
        "direct": "`IF` evaluates sequential boolean conditions and terminates with `END IF`, whereas `CASE` maps discrete values or predicates across structured `WHEN ... THEN` clauses and terminates with `END CASE`.",
        "detailed": """Differences inside functions:
- `IF`: Best for compound boolean logic involving multiple variables.
- `CASE`: Best for evaluating a single variable against discrete constants (e.g. enum codes or status codes).
- Note: Both procedural `IF/CASE` (in the function body) and SQL expression `CASE ... END` (inside a `SELECT`) can be used.""",
        "sql": """SELECT 'IF: procedural boolean logic; CASE: multi-branch value matching' AS if_case_diff;""",
        "output": """+---------------------------------------------------------------+
| if_case_diff                                                  |
+---------------------------------------------------------------+
| IF: procedural boolean logic; CASE: multi-branch value matching|
+---------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    35: {
        "direct": "Implement multiple conditions using `ELSEIF` by chaining sequential conditional tests between `IF` and `ELSE`, testing conditions from most specific to least specific.",
        "detailed": """Syntax:
```sql
IF condition_1 THEN
    -- action 1
ELSEIF condition_2 THEN
    -- action 2
ELSEIF condition_3 THEN
    -- action 3
ELSE
    -- fallback
END IF;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_grade_score;
DELIMITER //
CREATE FUNCTION fn_grade_score(p_score INT)
RETURNS CHAR(1)
DETERMINISTIC
NO SQL
BEGIN
    IF p_score >= 90 THEN
        RETURN 'A';
    ELSEIF p_score >= 80 THEN
        RETURN 'B';
    ELSEIF p_score >= 70 THEN
        RETURN 'C';
    ELSE
        RETURN 'F';
    END IF;
END //
DELIMITER ;

SELECT fn_grade_score(85) AS grade;""",
        "output": """+-------+
| grade |
+-------+
| B     |
+-------+
1 row in set (0.00 sec)"""
    }
}
