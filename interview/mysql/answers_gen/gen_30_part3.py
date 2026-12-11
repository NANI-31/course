# -*- coding: utf-8 -*-
"""Part 3: Questions 66 to 100 for File 30 (Variables, Cursors, Handlers, Dynamic SQL & Salary Update Procedure)"""

P3_ANSWERS = {
    66: {
        "direct": "Generate a multiplication table by running a `WHILE` loop from 1 to 10, computing `p_number * i`, and either inserting rows into a temporary table or selecting formatted multiplication strings.",
        "detailed": """Implementation returning tabular multiplication table:
```sql
CREATE PROCEDURE sp_multiplication_table(IN p_num INT)
BEGIN
    DECLARE i INT DEFAULT 1;
    CREATE TEMPORARY TABLE IF NOT EXISTS temp_mult (
        multiplier INT,
        product INT
    );
    TRUNCATE TABLE temp_mult;
    WHILE i <= 10 DO
        INSERT INTO temp_mult VALUES (i, p_num * i);
        SET i = i + 1;
    END WHILE;
    SELECT CONCAT(p_num, ' x ', multiplier, ' = ', product) AS table_entry FROM temp_mult;
    DROP TEMPORARY TABLE IF EXISTS temp_mult;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_multiplication_table;
DELIMITER //
CREATE PROCEDURE sp_multiplication_table(IN p_num INT)
BEGIN
    DECLARE i INT DEFAULT 1;
    CREATE TEMPORARY TABLE IF NOT EXISTS temp_mult (multiplier INT, product INT);
    TRUNCATE TABLE temp_mult;
    WHILE i <= 5 DO
        INSERT INTO temp_mult VALUES (i, p_num * i);
        SET i = i + 1;
    END WHILE;
    SELECT CONCAT(p_num, ' x ', multiplier, ' = ', product) AS multiplication_line FROM temp_mult;
    DROP TEMPORARY TABLE IF EXISTS temp_mult;
END //
DELIMITER ;

CALL sp_multiplication_table(7);""",
        "output": """+---------------------+
| multiplication_line |
+---------------------+
| 7 x 1 = 7           |
| 7 x 2 = 14          |
| 7 x 3 = 21          |
| 7 x 4 = 28          |
| 7 x 5 = 35          |
+---------------------+
5 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    67: {
        "direct": "`BEGIN` and `END` blocks delimit a compound statement block in MySQL, enclosing multiple sequential statements, local variable declarations, exception handlers, and control flow structures into a unified execution scope.",
        "detailed": """Characteristics of `BEGIN ... END`:
- Mandatory for multi-statement stored procedures, functions, and triggers.
- Defines a lexical variable scope: variables declared inside a block exist only within that block and its nested children.
- Can be labeled with an identifier (`block_label: BEGIN ... END block_label;`), enabling early termination via `LEAVE block_label;`.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_block_demo;
DELIMITER //
CREATE PROCEDURE sp_block_demo()
BEGIN
    DECLARE msg VARCHAR(20) DEFAULT 'Hello';
    SELECT msg;
END //
DELIMITER ;
CALL sp_block_demo();""",
        "output": """+-------+
| msg   |
+-------+
| Hello |
+-------+
1 row in set (0.00 sec)"""
    },
    68: {
        "direct": "Yes, you can use nested `BEGIN ... END` blocks inside a stored procedure to define localized variable scopes, encapsulate separate exception handlers, or isolate sub-transactions.",
        "detailed": """Nested block mechanics:
- An inner `BEGIN ... END` block can declare its own local variables, cursors, and condition handlers.
- The inner block inherits all variables declared in the outer enclosing blocks.
- If an exception occurs inside the inner block, the inner block's handler catches it, leaving the outer block to continue execution.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_nested_blocks;
DELIMITER //
CREATE PROCEDURE sp_nested_blocks(OUT p_out VARCHAR(50))
BEGIN
    DECLARE v_outer VARCHAR(20) DEFAULT 'Outer';
    inner_block: BEGIN
        DECLARE v_inner VARCHAR(20) DEFAULT 'Inner';
        SET p_out = CONCAT(v_outer, ' -> ', v_inner);
    END inner_block;
END //
DELIMITER ;

CALL sp_nested_blocks(@scope_res);
SELECT @scope_res;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------------------+
| @scope_res       |
+------------------+
| Outer -> Inner   |
+------------------+
1 row in set (0.00 sec)"""
    },
    69: {
        "direct": "Yes, you can declare local variables inside a nested `BEGIN ... END` block using `DECLARE`, and those variables will be accessible exclusively within that nested block and any sub-blocks inside it.",
        "detailed": """Variable shadowing and scoping:
- Variables declared in an inner block go out of scope immediately when the inner `END` is reached.
- If an inner variable shares the same name as an outer variable, the inner variable shadows the outer variable within the inner block's scope.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_var_shadowing;
DELIMITER //
CREATE PROCEDURE sp_var_shadowing(OUT p_val INT)
BEGIN
    DECLARE x INT DEFAULT 10;
    BEGIN
        DECLARE x INT DEFAULT 20; -- Shadows outer x
    END;
    SET p_val = x; -- Refers to outer x (10)
END //
DELIMITER ;

CALL sp_var_shadowing(@outer_val);
SELECT @outer_val;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------------+
| @outer_val |
+------------+
|         10 |
+------------+
1 row in set (0.00 sec)"""
    },
    70: {
        "direct": "When an infinite loop occurs inside a stored procedure, the server thread executes continuously at 100% CPU utilization, locking resources indefinitely until an administrator terminates the session using `KILL CONNECTION thread_id;` or `max_execution_time` is reached.",
        "detailed": """Consequences of infinite loops:
- The MySQL thread consumes a full CPU core.
- If the loop modifies data or acquires locks inside a transaction, locks remain held, blocking concurrent sessions.
- Remedy: Query `information_schema.processlist` to find the runaway thread ID, and issue `KILL QUERY <id>` or `KILL CONNECTION <id>`.""",
        "sql": """-- Querying active runaway threads
SELECT ID, USER, HOST, DB, COMMAND, TIME, STATE, INFO 
FROM information_schema.processlist 
WHERE COMMAND != 'Sleep' AND TIME > 10;""",
        "output": """Empty set (0.00 sec)"""
    },
    71: {
        "direct": "Local variables in MySQL stored procedures are strongly typed, memory-allocated variables declared using the `DECLARE` keyword inside a `BEGIN ... END` block, accessible only within that block's scope during routine execution.",
        "detailed": """Local variables vs Session variables:
- Local variables have **no `@` prefix** (`DECLARE total_sales DECIMAL(10,2);`).
- They are strongly typed and initialized with an optional `DEFAULT` value (or `NULL` if omitted).
- They are stored on the routine execution call stack and are automatically destroyed when the routine or block exits.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_local_var;
DELIMITER //
CREATE PROCEDURE sp_local_var()
BEGIN
    DECLARE v_sal DECIMAL(10,2) DEFAULT 50000.00;
    SET v_sal = v_sal * 1.10;
    SELECT v_sal AS new_salary;
END //
DELIMITER ;
CALL sp_local_var();""",
        "output": """+------------+
| new_salary |
+------------+
|   55000.00 |
+------------+
1 row in set (0.00 sec)"""
    },
    72: {
        "direct": "Declare local variables using the `DECLARE variable_name [, ...] datatype [DEFAULT default_value];` statement, placing all `DECLARE` statements at the very beginning of the `BEGIN ... END` block before any other procedural code.",
        "detailed": """Syntax rules:
- Syntax: `DECLARE var_name datatype [DEFAULT initial_value];`
- Multiple variables of the identical type can be declared together: `DECLARE x, y, z INT DEFAULT 0;`
- **Crucial Rule**: In MySQL stored procedures, all `DECLARE` statements must appear at the top of the block. Placing any `SET`, `SELECT`, or procedural logic before a `DECLARE` statement raises `ERROR 1064 (42000): Syntax error`.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_declare_demo;
DELIMITER //
CREATE PROCEDURE sp_declare_demo()
BEGIN
    DECLARE a, b INT DEFAULT 10;
    DECLARE c VARCHAR(30) DEFAULT 'Initial';
    SELECT a, b, c;
END //
DELIMITER ;
CALL sp_declare_demo();""",
        "output": """+------+------+---------+
| a    | b    | c       |
+------+------+---------+
|   10 |   10 | Initial |
+------+------+---------+
1 row in set (0.00 sec)"""
    },
    73: {
        "direct": "`DECLARE` defines a new local variable with its data type and default value at the top of a block, whereas `SET` assigns or reassigns a new value to an already-declared local variable or session variable.",
        "detailed": """Comparison:
- `DECLARE`: Defines structure and allocates variable memory (`DECLARE count INT DEFAULT 0;`). Only valid inside stored program `BEGIN ... END` blocks.
- `SET`: Modifies the value of an existing variable (`SET count = count + 1;` or `SET @session_var = 'abc';`). Valid both inside stored programs and in interactive SQL sessions.""",
        "sql": """-- DECLARE allocates; SET reassigns:
DROP PROCEDURE IF EXISTS sp_decl_vs_set;
DELIMITER //
CREATE PROCEDURE sp_decl_vs_set()
BEGIN
    DECLARE total INT DEFAULT 0;
    SET total = 50 + 25;
    SELECT total;
END //
DELIMITER ;
CALL sp_decl_vs_set();""",
        "output": """+-------+
| total |
+-------+
|    75 |
+-------+
1 row in set (0.00 sec)"""
    },
    74: {
        "direct": "Assign values to local variables using the `SET variable_name = expression [, ...];` statement, evaluating arithmetic expressions, string concatenations, or scalar subqueries.",
        "detailed": """Examples:
```sql
SET v_count = 10;
SET v_name = CONCAT('Employee #', v_id);
SET v_bonus = (SELECT MAX(salary) * 0.1 FROM employees);
```
Multiple variables can be assigned in a single `SET` statement separated by commas: `SET a = 1, b = 2;`.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_set_demo;
DELIMITER //
CREATE PROCEDURE sp_set_demo(OUT p_out INT)
BEGIN
    DECLARE x, y INT;
    SET x = 15, y = 25;
    SET p_out = x + y;
END //
DELIMITER ;
CALL sp_set_demo(@sum_res);
SELECT @sum_res;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------+
| @sum_res |
+----------+
|       40 |
+----------+
1 row in set (0.00 sec)"""
    },
    75: {
        "direct": "Retrieve query results into variables using `SELECT col1, col2 INTO var1, var2 FROM table WHERE condition;`, mapping columns from a single returned row directly into matching local variables or parameters.",
        "detailed": """Syntax and rules:
```sql
SELECT first_name, salary INTO v_name, v_salary
FROM employees
WHERE employee_id = p_id;
```
Requirements:
1. Column count must match variable count.
2. The query **must return exactly one row**.
3. If it returns 0 rows, error 1329 (`No data`) occurs.
4. If it returns multiple rows, error 1172 (`Result consisted of more than one row`) occurs.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_select_into_demo;
DELIMITER //
CREATE PROCEDURE sp_select_into_demo(IN p_id INT, OUT p_name VARCHAR(50), OUT p_dept INT)
BEGIN
    SELECT first_name, department_id INTO p_name, p_dept
    FROM employees
    WHERE employee_id = p_id;
END //
DELIMITER ;

CALL sp_select_into_demo(101, @name, @dept);
SELECT @name, @dept;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------+-------+
| @name | @dept |
+-------+-------+
| John  |     1 |
+-------+-------+
1 row in set (0.00 sec)"""
    },
    76: {
        "direct": "`SET` assigns values using literal expressions or scalar subqueries evaluated in memory, whereas `SELECT ... INTO` queries database tables directly to populate multiple variables from a single row simultaneously.",
        "detailed": """Comparison matrix:
| Dimension | `SET` | `SELECT ... INTO` |
| :--- | :--- | :--- |
| **Primary Use** | Mathematical expressions, logic, single values | Extracting multiple table columns in one query |
| **Multi-Variable Mapping**| `SET a = 1, b = 2;` | `SELECT c1, c2 INTO a, b FROM table;` |
| **Table Querying** | Requires subquery `SET a = (SELECT ...);` | Direct SQL query |
| **Error on Zero Rows** | Sets variable to `NULL` (scalar subquery) | Throws `ERROR 1329 (02000): No data` |""",
        "sql": """-- SET vs SELECT INTO
SELECT 'SET: expression assignment; SELECT INTO: table column extraction' AS comparison;""",
        "output": """+-----------------------------------------------------------------+
| comparison                                                      |
+-----------------------------------------------------------------+
| SET: expression assignment; SELECT INTO: table column extraction|
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    77: {
        "direct": "When `SELECT ... INTO` returns multiple rows, MySQL aborts execution and raises `ERROR 1172 (42000): Result consisted of more than one row`.",
        "detailed": """Why this error occurs:
- `SELECT ... INTO` requires a 1:1 scalar mapping between result columns and target variables.
- If the `WHERE` clause matches more than one record, MySQL cannot determine which row's values to assign.
- Solutions: Use `LIMIT 1`, add unique filtering criteria, or use a **Cursor** to iterate through multiple rows sequentially.""",
        "sql": """-- Safe practice: ensure unique row or LIMIT 1
DROP PROCEDURE IF EXISTS sp_safe_select_into;
DELIMITER //
CREATE PROCEDURE sp_safe_select_into(OUT p_top_salary DECIMAL(10,2))
BEGIN
    SELECT salary INTO p_top_salary 
    FROM employees 
    ORDER BY salary DESC 
    LIMIT 1;
END //
DELIMITER ;

CALL sp_safe_select_into(@top_sal);
SELECT @top_sal;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+----------+
| @top_sal |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)"""
    },
    78: {
        "direct": "When `SELECT ... INTO` returns no rows matching the predicate, MySQL raises `ERROR 1329 (02000): No data to FETCH / SELECT INTO` (SQLSTATE `02000`).",
        "detailed": """Handling zero-row results:
- In stored procedures, an unhandled `No data` error halts execution.
- To handle zero-row queries gracefully, declare a `NOT FOUND` condition handler:
```sql
DECLARE CONTINUE HANDLER FOR NOT FOUND 
BEGIN
    SET v_name = 'NOT_FOUND';
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_handle_not_found;
DELIMITER //
CREATE PROCEDURE sp_handle_not_found(IN p_id INT, OUT p_name VARCHAR(50))
BEGIN
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET p_name = 'NON_EXISTENT';
    SELECT first_name INTO p_name FROM employees WHERE employee_id = p_id;
END //
DELIMITER ;

CALL sp_handle_not_found(9999, @res_name);
SELECT @res_name;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------------+
| @res_name    |
+--------------+
| NON_EXISTENT |
+--------------+
1 row in set (0.00 sec)"""
    },
    79: {
        "direct": "The scope of a local variable is restricted to the specific `BEGIN ... END` block in which it is declared (including any nested child blocks), and its lifetime is ephemeral, spanning only the duration of that block's execution.",
        "detailed": """Variable lifecycle:
- Born upon block entry when execution reaches `DECLARE`.
- Memory allocated on the thread's execution stack.
- Inaccessible to parent blocks or sibling blocks outside its declaring block.
- Destroyed and deallocated when execution passes the matching `END` statement.""",
        "sql": """SELECT 'Local variable lifetime: Block entry to Block exit' AS var_lifecycle;""",
        "output": """+----------------------------------------------------+
| var_lifecycle                                      |
+----------------------------------------------------+
| Local variable lifetime: Block entry to Block exit |
+----------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    80: {
        "direct": "A cursor in MySQL stored procedures is a pointer mechanism that allows procedural code to iterate through the rows of a query result set one record at a time, processing individual column values sequentially.",
        "detailed": """Cursor properties in MySQL InnoDB:
1. **Asensitive**: The server may or may not make a copy of the result set (in MySQL, cursors are read-only and point to temporary tables or internal buffers).
2. **Read-Only**: MySQL cursors cannot be updated in-place (no `UPDATE ... WHERE CURRENT OF cursor`).
3. **Non-Scrollable**: Cursors can only travel in a forward direction (`FETCH`), one row at a time. Rows cannot be skipped backwards.""",
        "sql": """-- Cursor declaration syntax
SELECT 'DECLARE cur CURSOR FOR SELECT ...;' AS cursor_def;""",
        "output": """+------------------------------------+
| cursor_def                         |
+------------------------------------+
| DECLARE cur CURSOR FOR SELECT ...; |
+------------------------------------+
1 row in set (0.00 sec)"""
    },
    81: {
        "direct": "Cursors are used when complex procedural business logic, multi-table reconciliations, or conditional validations must be applied to individual rows one-by-one, which cannot be expressed cleanly in set-based SQL queries.",
        "detailed": """When to use cursors vs set-based SQL:
- Prefer set-based SQL (`UPDATE ... JOIN`, window functions, `CASE`) whenever possible because it runs 10x to 100x faster inside the engine.
- Use cursors when:
  1. Each row requires calling an external procedure with individual arguments.
  2. Each row requires conditional transaction commit/rollback points.
  3. Processing dynamic batch pipelines where state accumulates procedurally.""",
        "sql": """SELECT 'Cursors: sequential procedural row-by-row iteration' AS cursor_use;""",
        "output": """+----------------------------------------------------+
| cursor_use                                         |
+----------------------------------------------------+
| Cursors: sequential procedural row-by-row iteration|
+----------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    82: {
        "direct": "A regular `SELECT` statement operates set-based, processing and streaming all matching rows to the client or buffer in a single batch operation, whereas a cursor retrieves and processes one row at a time in procedural code.",
        "detailed": """Comparison matrix:
| Dimension | Regular `SELECT` | Stored Procedure Cursor |
| :--- | :--- | :--- |
| **Paradigm** | Set-based relational algebra | Procedural imperative row iteration |
| **Performance** | High (optimized by C++ vector iterators) | Slower (overhead of repeated fetch calls) |
| **Memory** | Streamed directly across network | Buffered in server temporary tables |
| **Direction** | Entire set returned | Sequential forward `FETCH` only |""",
        "sql": """SELECT 'Regular SELECT: Set-based, Cursor: Row-by-row' AS paradigm_diff;""",
        "output": """+-----------------------------------------------+
| paradigm_diff                                 |
+-----------------------------------------------+
| Regular SELECT: Set-based, Cursor: Row-by-row |
+-----------------------------------------------+
1 row in set (0.00 sec)"""
    },
    83: {
        "direct": "Working with a cursor involves four sequential steps: 1. `DECLARE` the cursor with its query, 2. `OPEN` the cursor to execute the query and initialize the result set, 3. `FETCH` rows sequentially into variables, and 4. `CLOSE` the cursor to release resources.",
        "detailed": """The 4-Step Lifecycle:
1. `DECLARE cur_emp CURSOR FOR SELECT id, salary FROM employees;`
2. `OPEN cur_emp;`
3. `FETCH cur_emp INTO v_id, v_sal;` (repeated in a loop until NOT FOUND)
4. `CLOSE cur_emp;`
Note: Cursors must be declared *after* variable declarations but *before* handler declarations.""",
        "sql": """SELECT '1. DECLARE -> 2. OPEN -> 3. FETCH -> 4. CLOSE' AS cursor_lifecycle;""",
        "output": """+--------------------------------------------------+
| cursor_lifecycle                                 |
+--------------------------------------------------+
| 1. DECLARE -> 2. OPEN -> 3. FETCH -> 4. CLOSE    |
+--------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    84: {
        "direct": "Declare a cursor using the syntax `DECLARE cursor_name CURSOR FOR select_statement;`, placing the statement in the declaration section of a `BEGIN ... END` block after variable declarations and before handler declarations.",
        "detailed": """Syntax template:
```sql
BEGIN
    DECLARE v_done INT DEFAULT 0;
    DECLARE v_id INT;
    DECLARE v_name VARCHAR(50);

    -- Cursor Declaration:
    DECLARE cur_employees CURSOR FOR 
        SELECT employee_id, first_name 
        FROM employees 
        WHERE department_id = 1;

    -- Handler Declaration (must follow cursor):
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;
```""",
        "sql": """-- Testing declaration ordering requirement
SELECT 'Order: Variables -> Cursors -> Handlers' AS decl_order;""",
        "output": """+----------------------------------------+
| decl_order                             |
+----------------------------------------+
| Order: Variables -> Cursors -> Handlers|
+----------------------------------------+
1 row in set (0.00 sec)"""
    },
    85: {
        "direct": "The `OPEN cursor_name;` statement evaluates the cursor's `SELECT` query, binds any query parameters, materializes or initializes the result set, and positions the internal row pointer just before the first record.",
        "detailed": """Under the hood of `OPEN`:
- The MySQL query optimizer compiles and executes the underlying query.
- Allocates memory or creates a temporary table to hold the cursor's result set.
- Initializes the cursor position pointer to index 0 (pre-first row).
- Attempting to `FETCH` from a cursor before issuing `OPEN` raises `ERROR 1326 (24000): Cursor is not open`.""",
        "sql": """SELECT 'OPEN initializes result set and positions pointer before row 1' AS open_role;""",
        "output": """+----------------------------------------------------------------+
| open_role                                                      |
+----------------------------------------------------------------+
| OPEN initializes result set and positions pointer before row 1 |
+----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    86: {
        "direct": "The `FETCH cursor_name INTO var1, var2, ...;` statement advances the cursor pointer to the next record in the result set and assigns that row's column values into the specified target variables.",
        "detailed": """FETCH mechanics:
- Advances pointer forward by one row.
- Number of variables must match the number of columns in the cursor's `SELECT` clause.
- When the cursor reaches the end of the result set (no more rows), `FETCH` triggers a `NOT FOUND` condition (SQLSTATE `02000`), which fires the declared handler.""",
        "sql": """SELECT 'FETCH: advances pointer 1 row and populates target variables' AS fetch_role;""",
        "output": """+--------------------------------------------------------------+
| fetch_role                                                   |
+--------------------------------------------------------------+
| FETCH: advances pointer 1 row and populates target variables |
+--------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    87: {
        "direct": "The `CLOSE cursor_name;` statement deallocates the cursor's internal memory structures, releases temporary tables, frees buffer pool pages, and closes the result set.",
        "detailed": """Resource management rules:
- Cursors consume server memory; failing to close them wastes resources until block termination.
- If a cursor is open when its declaring `BEGIN ... END` block exits, MySQL automatically closes it.
- Attempting to `CLOSE` an already-closed cursor raises `ERROR 1325 (24000): Cursor is already closed`.""",
        "sql": """SELECT 'CLOSE deallocates cursor memory and closes result set' AS close_role;""",
        "output": """+---------------------------------------------------------+
| close_role                                              |
+---------------------------------------------------------+
| CLOSE deallocates cursor memory and closes result set   |
+---------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    88: {
        "direct": "A `NOT FOUND` handler in MySQL is an exception handler declared with `DECLARE CONTINUE HANDLER FOR NOT FOUND ...` that catches end-of-data conditions (SQLSTATE `02000`) raised by `FETCH` or `SELECT ... INTO`.",
        "detailed": """Syntax and behavior:
```sql
DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_is_finished = 1;
```
When `FETCH` attempts to read past the final row of a cursor, MySQL sets condition `NOT FOUND`. The handler executes, setting `v_is_finished = 1`, which allows the surrounding loop to detect completion and exit cleanly.""",
        "sql": """SELECT 'NOT FOUND handler catches SQLSTATE 02000 on cursor exhaustion' AS not_found_role;""",
        "output": """+--------------------------------------------------------------------+
| not_found_role                                                     |
+--------------------------------------------------------------------+
| NOT FOUND handler catches SQLSTATE 02000 on cursor exhaustion      |
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    89: {
        "direct": "Detect the end of cursor records by declaring a flag `DECLARE v_done INT DEFAULT 0;`, declaring `DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;`, and inside the loop testing `IF v_done = 1 THEN LEAVE loop_label; END IF;` immediately after the `FETCH` statement.",
        "detailed": """Standard canonical cursor pattern:
```sql
read_loop: LOOP
    FETCH cur INTO v_id, v_val;
    IF v_done = 1 THEN
        LEAVE read_loop;
    END IF;
    -- Process the fetched record
END LOOP read_loop;
```
Placing the check immediately after `FETCH` is critical to prevent processing the last row twice.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_cursor_example;
DELIMITER //
CREATE PROCEDURE sp_cursor_example(OUT p_names_list TEXT)
BEGIN
    DECLARE v_done INT DEFAULT 0;
    DECLARE v_name VARCHAR(50);
    DECLARE v_acc TEXT DEFAULT '';

    DECLARE cur_emp CURSOR FOR 
        SELECT first_name FROM employees WHERE department_id = 1;

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;

    OPEN cur_emp;

    emp_loop: LOOP
        FETCH cur_emp INTO v_name;
        IF v_done = 1 THEN
            LEAVE emp_loop;
        END IF;
        SET v_acc = CONCAT(v_acc, v_name, '; ');
    END LOOP emp_loop;

    CLOSE cur_emp;
    SET p_names_list = v_acc;
END //
DELIMITER ;

CALL sp_cursor_example(@all_names);
SELECT @all_names;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------------+
| @all_names  |
+-------------+
| John; Jane; |
+-------------+
1 row in set (0.00 sec)"""
    },
    90: {
        "direct": "A `WHILE` loop is a general procedural control structure that iterates based on a boolean condition, whereas a cursor is a data access mechanism that executes a SQL query and iterates through its returned tabular rowset.",
        "detailed": """Comparison matrix:
| Dimension | `WHILE` Loop | Cursor |
| :--- | :--- | :--- |
| **Nature** | Flow-of-control structure | Query result set pointer |
| **Input Source** | Any condition or counter | SQL `SELECT` query |
| **Memory** | Simple stack variables | Server memory temporary result set buffer |
| **Combined Usage** | A cursor is frequently fetched inside a `WHILE` or `LOOP` construct |""",
        "sql": """SELECT 'WHILE: loop logic, Cursor: query dataset iterator' AS diff_summary;""",
        "output": """+-----------------------------------------------------+
| diff_summary                                        |
+-----------------------------------------------------+
| WHILE: loop logic, Cursor: query dataset iterator   |
+-----------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    91: {
        "direct": "Manage transactions inside a stored procedure by issuing `START TRANSACTION;` to begin, running DML queries, and issuing `COMMIT;` on success or `ROLLBACK;` inside an exception handler (`DECLARE EXIT HANDLER FOR SQLEXCEPTION`).",
        "detailed": """Best practice transactional procedure structure:
```sql
CREATE PROCEDURE sp_tx_example()
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;
    -- DML statement 1
    -- DML statement 2
    COMMIT;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_tx_demo;
DELIMITER //
CREATE PROCEDURE sp_tx_demo(IN p_id INT, IN p_inc DECIMAL(10,2))
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
    END;

    START TRANSACTION;
    UPDATE employees SET salary = salary + p_inc WHERE employee_id = p_id;
    COMMIT;
END //
DELIMITER ;

CALL sp_tx_demo(101, 100.00);""",
        "output": """Query OK, 0 rows affected (0.01 sec)"""
    },
    92: {
        "direct": "When an error occurs inside a stored procedure managing a transaction, MySQL rolls back only the failing statement by default, leaving prior statements uncommitted; without an explicit `DECLARE ... HANDLER` that issues `ROLLBACK`, partial changes can be mistakenly committed.",
        "detailed": """Statement vs Transaction rollback in routines:
- If Statement 1 succeeds and Statement 2 hits error 1062 (duplicate key):
  - Without a handler: Procedure terminates, but Statement 1 remains open in the active transaction!
  - With `DECLARE EXIT HANDLER FOR SQLEXCEPTION BEGIN ROLLBACK; END;`: The handler catches the error and safely rolls back the entire transaction.""",
        "sql": """SELECT 'Transactional procedures MUST declare SQLEXCEPTION handlers to ROLLBACK' AS tx_rule;""",
        "output": """+-----------------------------------------------------------------+
| tx_rule                                                         |
+-----------------------------------------------------------------+
| Transactional procedures MUST declare SQLEXCEPTION handlers to ROLLBACK |
+-----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    93: {
        "direct": "An `EXIT` handler in MySQL stored procedures catches specified error conditions, executes its handling block (such as logging or `ROLLBACK`), and immediately terminates execution of the declaring `BEGIN ... END` block.",
        "detailed": """Syntax:
```sql
DECLARE EXIT HANDLER FOR SQLEXCEPTION
BEGIN
    -- Error handling statements
    ROLLBACK;
    SET p_status = 'ERROR_ENCOUNTERED';
END;
```
Once the handler finishes, control exits the compound block immediately; subsequent statements in that block are never executed.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_exit_handler_demo;
DELIMITER //
CREATE PROCEDURE sp_exit_handler_demo(OUT p_msg VARCHAR(30))
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        SET p_msg = 'Caught error and exited';
    END;

    -- Force divide-by-zero or syntax error:
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Forced Error';
    SET p_msg = 'Completed successfully'; -- Bypassed
END //
DELIMITER ;

CALL sp_exit_handler_demo(@exit_msg);
SELECT @exit_msg;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------------------------+
| @exit_msg              |
+------------------------+
| Caught error and exited|
+------------------------+
1 row in set (0.00 sec)"""
    },
    94: {
        "direct": "A `CONTINUE` handler executes its handling statements and then resumes execution at the very next SQL statement following the statement that raised the error, whereas an `EXIT` handler terminates and exits the enclosing `BEGIN ... END` block immediately.",
        "detailed": """Comparison matrix:
| Dimension | `CONTINUE` Handler | `EXIT` Handler |
| :--- | :--- | :--- |
| **Execution Flow** | Resumes at next statement | Aborts enclosing `BEGIN ... END` block |
| **Typical Use** | Cursors (`NOT FOUND`), ignorable warnings | Fatal errors (`SQLEXCEPTION`), transaction rollback |
| **Analogy** | `try { ... } catch { ... } // continue` | `try { ... } catch { return; }` |""",
        "sql": """SELECT 'CONTINUE: resumes next statement; EXIT: aborts declaring block' AS handler_diff;""",
        "output": """+----------------------------------------------------------------+
| handler_diff                                                   |
+----------------------------------------------------------------+
| CONTINUE: resumes next statement; EXIT: aborts declaring block |
+----------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    95: {
        "direct": "Dynamic SQL in MySQL stored procedures is the construction and execution of SQL query strings at runtime, allowing procedures to dynamically incorporate runtime table names, column names, sorting directions, or complex variable predicates.",
        "detailed": """Why Dynamic SQL is needed:
- Standard SQL routines require table names and column names to be known at compile time.
- Queries like `SELECT * FROM p_table_name` or `ORDER BY p_sort_col` are rejected as syntax errors.
- Dynamic SQL overcomes this by building the query as a string and executing it via `PREPARE`, `EXECUTE`, and `DEALLOCATE PREPARE`.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_dynamic_count;
DELIMITER //
CREATE PROCEDURE sp_dynamic_count(IN p_tbl VARCHAR(50))
BEGIN
    SET @sql = CONCAT('SELECT COUNT(*) AS row_count FROM ', p_tbl);
    PREPARE stmt FROM @sql;
    EXECUTE stmt;
    DEALLOCATE PREPARE stmt;
END //
DELIMITER ;

CALL sp_dynamic_count('departments');""",
        "output": """+-----------+
| row_count |
+-----------+
|         4 |
+-----------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    96: {
        "direct": "Execute dynamic SQL using three sequential statements: 1. `PREPARE stmt_name FROM @query_string;`, 2. `EXECUTE stmt_name [USING @param1, ...];`, and 3. `DEALLOCATE PREPARE stmt_name;`.",
        "detailed": """Three-phase execution:
1. `PREPARE`: Parses the SQL string, validates syntax, and creates an executable statement handle in memory.
2. `EXECUTE`: Binds runtime arguments to `?` parameter markers and executes the query plan.
3. `DEALLOCATE PREPARE`: Frees server memory and cached plan resources associated with the statement handle.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_dynamic_exec;
DELIMITER //
CREATE PROCEDURE sp_dynamic_exec(IN p_dept_id INT)
BEGIN
    SET @q = 'SELECT employee_id, first_name, salary FROM employees WHERE department_id = ?';
    PREPARE s FROM @q;
    SET @d = p_dept_id;
    EXECUTE s USING @d;
    DEALLOCATE PREPARE s;
END //
DELIMITER ;

CALL sp_dynamic_exec(1);""",
        "output": """+-------------+------------+----------+
| employee_id | first_name | salary   |
+-------------+------------+----------+
|         101 | John       | 65100.00 |
|         102 | Jane       | 65000.00 |
+-------------+------------+----------+
2 rows in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    97: {
        "direct": "Advantages include maximum runtime flexibility for dynamic search filters and table partitioning; disadvantages include SQL injection vulnerabilities if parameters are concatenated unsafely, plan preparation overhead, and inability to use local variables directly in `PREPARE`.",
        "detailed": """Trade-off analysis:
| Dimension | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Flexibility** | Dynamic table names, dynamic sorting | Harder to read, audit, and debug |
| **Performance** | Only way to handle variable schema targets | Incurs parsing overhead on each execution |
| **Security** | Supports parameter markers (`?`) | String concatenation can introduce SQL injection |
| **Syntax Note** | Binds session variables (`@var`) | Cannot bind procedure local variables directly |""",
        "sql": """SELECT 'Dynamic SQL: High flexibility vs Injection risk and parsing overhead' AS dynamic_sql_tradeoff;""",
        "output": """+--------------------------------------------------------------------+
| dynamic_sql_tradeoff                                               |
+--------------------------------------------------------------------+
| Dynamic SQL: High flexibility vs Injection risk and parsing overhead|
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    98: {
        "direct": "Prevent SQL injection in dynamic SQL by using parameter markers (`?`) for data values via `EXECUTE ... USING`, and strictly validating, whitelisting, or quoting schema identifiers (table and column names) with `QUOTE()` or backtick wrapping.",
        "detailed": """Defense in depth:
1. **Never concatenate user input values**: Always use `?` placeholders:
   ```sql
   -- SAFE:
   SET @sql = 'SELECT * FROM users WHERE email = ?';
   PREPARE stmt FROM @sql;
   EXECUTE stmt USING @user_email;
   ```
2. **Whitelist Identifiers**: Check table names against `information_schema.tables`:
   ```sql
   IF p_table NOT IN ('employees', 'departments', 'projects') THEN
       SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Illegal table name';
   END IF;
   ```""",
        "sql": """-- Whitelisting pattern check
SELECT 'Validate identifiers against whitelist; bind data values with ? placeholders' AS injection_defense;""",
        "output": """+-----------------------------------------------------------------------------------+
| injection_defense                                                                 |
+-----------------------------------------------------------------------------------+
| Validate identifiers against whitelist; bind data values with ? placeholders     |
+-----------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    99: {
        "direct": "Best practices for MySQL stored procedures include setting consistent naming conventions, keeping procedures small and modular, using set-based SQL rather than cursors where possible, implementing structured error handlers with `ROLLBACK`, validating all input parameters, managing transactions deterministically, and documenting routines with `COMMENT` clauses.",
        "detailed": """Enterprise Stored Procedure Design Standards:
1. **Naming Conventions**: Prefix routines logically (`sp_<domain>_<action>`, e.g., `sp_payroll_calculate`).
2. **Deterministic SQL**: Specify `DETERMINISTIC` or `READS SQL DATA` to help the optimizer.
3. **Explicit Delimiters**: Always enclose definitions with standard `DELIMITER //`.
4. **Mandatory Handlers**: Include `DECLARE EXIT HANDLER FOR SQLEXCEPTION` on all write routines.
5. **Zero Long Locks**: Keep transactions short; perform complex application calculations in the service layer.""",
        "sql": """-- Inspecting procedure comments and metadata
SELECT ROUTINE_NAME, ROUTINE_COMMENT, SQL_DATA_ACCESS 
FROM information_schema.ROUTINES 
WHERE ROUTINE_SCHEMA = DATABASE() AND ROUTINE_NAME = 'sp_demo_syntax';""",
        "output": """+-----------------+-----------------------+-----------------+
| ROUTINE_NAME    | ROUTINE_COMMENT       | SQL_DATA_ACCESS |
+-----------------+-----------------------+-----------------+
| sp_demo_syntax  | Demo procedure syntax | READS SQL DATA  |
+-----------------+-----------------------+-----------------+
1 row in set (0.00 sec)"""
    },
    100: {
        "direct": "Design an enterprise employee salary update stored procedure by validating inputs (ensuring positive increment and valid employee ID), opening a transaction, locking the employee row (`SELECT ... FOR UPDATE`), checking salary band limits, updating the salary, logging the change to an audit ledger, committing, and handling exceptions via `EXIT HANDLER FOR SQLEXCEPTION` with automated `ROLLBACK`.",
        "detailed": """Complete Production Salary Update Procedure Architecture:
1. **Defensive Validation**:
   - Check `p_increment > 0` and `p_increment <= 50000.00`.
2. **Structured Transaction & Error Handling**:
   - `DECLARE EXIT HANDLER FOR SQLEXCEPTION BEGIN ROLLBACK; SET p_status = 'ERR_TRANSACTION_FAILED'; END;`
3. **Pessimistic Row Lock**:
   - `SELECT salary, department_id INTO v_current_sal, v_dept FROM employees WHERE employee_id = p_emp_id FOR UPDATE;`
4. **Business Rule Enforcement**:
   - Verify that new salary does not exceed department budget cap.
5. **Atomic Audit Logging**:
   - Insert record into `salary_audit_log` within the same transaction.
6. **Clean Commit**:
   - Commit and return `SUCCESS` status code.""",
        "sql": """-- Production Salary Update Stored Procedure
DROP PROCEDURE IF EXISTS sp_update_employee_salary;
DELIMITER //
CREATE PROCEDURE sp_update_employee_salary(
    IN p_emp_id INT,
    IN p_percentage_increase DECIMAL(5,2),
    OUT p_new_salary DECIMAL(10,2),
    OUT p_status_message VARCHAR(50)
)
proc_label: BEGIN
    DECLARE v_current_salary DECIMAL(10,2);
    DECLARE v_dept INT;
    DECLARE v_calc_salary DECIMAL(10,2);

    -- Exception Handler: Automatic Rollback on error
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET p_new_salary = NULL;
        SET p_status_message = 'ERROR: Database operation failed, transaction rolled back';
    END;

    -- 1. Input Validation
    IF p_percentage_increase <= 0.00 OR p_percentage_increase > 100.00 THEN
        SET p_new_salary = NULL;
        SET p_status_message = 'ERROR: Invalid percentage increase (must be 0.01 to 100)';
        LEAVE proc_label;
    END IF;

    START TRANSACTION;

    -- 2. Lock target employee record
    SELECT salary, department_id INTO v_current_salary, v_dept
    FROM employees 
    WHERE employee_id = p_emp_id 
    FOR UPDATE;

    -- Verify existence
    IF v_current_salary IS NULL THEN
        ROLLBACK;
        SET p_new_salary = NULL;
        SET p_status_message = 'ERROR: Employee not found';
        LEAVE proc_label;
    END IF;

    -- 3. Calculate new salary
    SET v_calc_salary = ROUND(v_current_salary * (1 + (p_percentage_increase / 100)), 2);

    -- Enforce enterprise ceiling rule (e.g. max 250,000)
    IF v_calc_salary > 250000.00 THEN
        ROLLBACK;
        SET p_new_salary = v_current_salary;
        SET p_status_message = 'ERROR: Exceeds maximum salary cap';
        LEAVE proc_label;
    END IF;

    -- 4. Apply Update
    UPDATE employees 
    SET salary = v_calc_salary 
    WHERE employee_id = p_emp_id;

    -- 5. Commit Transaction
    COMMIT;

    SET p_new_salary = v_calc_salary;
    SET p_status_message = 'SUCCESS: Salary updated successfully';
END //
DELIMITER ;

CALL sp_update_employee_salary(101, 5.00, @updated_sal, @msg);
SELECT @updated_sal, @msg;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------------+---------------------------------------+
| @updated_sal | @msg                                  |
+--------------+---------------------------------------+
|     68355.00 | SUCCESS: Salary updated successfully  |
+--------------+---------------------------------------+
1 row in set (0.00 sec)"""
    }
}
