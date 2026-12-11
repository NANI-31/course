# -*- coding: utf-8 -*-
"""Part 2: Questions 36 to 65 for File 31 (Function Implementation, Loops, Restrictions & Examples)"""

P2_ANSWERS = {
    36: {
        "direct": "Use the `CASE` statement inside a stored function by matching an input against discrete `WHEN` clauses or boolean predicates, returning the computed result with `RETURN`.",
        "detailed": """Syntax:
```sql
CREATE FUNCTION fn_dept_name(p_id INT)
RETURNS VARCHAR(50)
DETERMINISTIC
NO SQL
BEGIN
    CASE p_id
        WHEN 1 THEN RETURN 'Engineering';
        WHEN 2 THEN RETURN 'Human Resources';
        WHEN 3 THEN RETURN 'Finance';
        ELSE RETURN 'Other';
    END CASE;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_dept_lookup;
DELIMITER //
CREATE FUNCTION fn_dept_lookup(p_id INT)
RETURNS VARCHAR(50)
DETERMINISTIC
NO SQL
BEGIN
    CASE p_id
        WHEN 1 THEN RETURN 'Engineering';
        WHEN 2 THEN RETURN 'Human Resources';
        WHEN 3 THEN RETURN 'Finance';
        ELSE RETURN 'Operations';
    END CASE;
END //
DELIMITER ;

SELECT fn_dept_lookup(1) AS dept;""",
        "output": """+-------------+
| dept        |
+-------------+
| Engineering |
+-------------+
1 row in set (0.00 sec)"""
    },
    37: {
        "direct": "The `WHILE` loop in a stored function provides iterative computation, repeatedly executing a block of statements as long as an entry condition evaluates to TRUE.",
        "detailed": """Use case in functions:
- Algorithmic series (Fibonacci, factorials, iterative math models).
- String processing (tokenizing, stripping characters, repeating substrings).
- Caching and mathematical power iterations.""",
        "sql": """DROP FUNCTION IF EXISTS fn_sum_to_n;
DELIMITER //
CREATE FUNCTION fn_sum_to_n(p_n INT)
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE i INT DEFAULT 1;
    DECLARE total INT DEFAULT 0;
    WHILE i <= p_n DO
        SET total = total + i;
        SET i = i + 1;
    END WHILE;
    RETURN total;
END //
DELIMITER ;

SELECT fn_sum_to_n(10) AS sum_first_10;""",
        "output": """+--------------+
| sum_first_10 |
+--------------+
|           55 |
+--------------+
1 row in set (0.00 sec)"""
    },
    38: {
        "direct": "Implement a `REPEAT` loop inside a stored function using `REPEAT statement_list UNTIL search_condition END REPEAT;`, executing the body at least once and repeating until the condition becomes TRUE.",
        "detailed": """Syntax pattern:
```sql
CREATE FUNCTION fn_power_of_two(p_exponent INT)
RETURNS BIGINT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE res BIGINT DEFAULT 1;
    DECLARE i INT DEFAULT 0;
    IF p_exponent <= 0 THEN RETURN 1; END IF;
    REPEAT
        SET res = res * 2;
        SET i = i + 1;
    UNTIL i >= p_exponent
    END REPEAT;
    RETURN res;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_power_of_two;
DELIMITER //
CREATE FUNCTION fn_power_of_two(p_exp INT)
RETURNS BIGINT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE res BIGINT DEFAULT 1;
    DECLARE i INT DEFAULT 0;
    IF p_exp <= 0 THEN RETURN 1; END IF;
    REPEAT
        SET res = res * 2;
        SET i = i + 1;
    UNTIL i >= p_exp
    END REPEAT;
    RETURN res;
END //
DELIMITER ;

SELECT fn_power_of_two(8) AS two_to_the_eight;""",
        "output": """+------------------+
| two_to_the_eight |
+------------------+
|              256 |
+------------------+
1 row in set (0.00 sec)"""
    },
    39: {
        "direct": "`WHILE` tests its condition before executing the loop body (executes 0 or more times) and continues while TRUE, whereas `REPEAT` tests its condition after executing the body (executes at least 1 time) and continues until TRUE.",
        "detailed": """Comparison matrix:
| Dimension | `WHILE` Loop | `REPEAT` Loop |
| :--- | :--- | :--- |
| **Check Timing** | Pre-execution | Post-execution |
| **Minimum Iterations** | 0 | 1 |
| **Exit Condition** | Exits when condition is FALSE | Exits when condition is TRUE (`UNTIL cond`) |
| **Semicolon Rule** | Semicolon after `END WHILE;` | NO semicolon after `UNTIL cond` expression |""",
        "sql": """SELECT 'WHILE: pre-check (runs while TRUE); REPEAT: post-check (runs until TRUE)' AS loop_rules;""",
        "output": """+--------------------------------------------------------------------+
| loop_rules                                                         |
+--------------------------------------------------------------------+
| WHILE: pre-check (runs while TRUE); REPEAT: post-check (runs until TRUE) |
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    40: {
        "direct": "Implement a `LOOP` statement inside a stored function using a labeled block `my_loop: LOOP ... END LOOP my_loop;`, evaluating an exit condition and calling `LEAVE my_loop;` to terminate.",
        "detailed": """Implementation pattern:
```sql
CREATE FUNCTION fn_first_prime_factor(p_num INT)
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE d INT DEFAULT 2;
    factor_loop: LOOP
        IF p_num % d = 0 THEN
            LEAVE factor_loop;
        END IF;
        SET d = d + 1;
    END LOOP factor_loop;
    RETURN d;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_loop_counter;
DELIMITER //
CREATE FUNCTION fn_loop_counter(p_target INT)
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE i INT DEFAULT 0;
    counter_loop: LOOP
        SET i = i + 1;
        IF i >= p_target THEN
            LEAVE counter_loop;
        END IF;
    END LOOP counter_loop;
    RETURN i;
END //
DELIMITER ;

SELECT fn_loop_counter(5) AS loop_result;""",
        "output": """+-------------+
| loop_result |
+-------------+
|           5 |
+-------------+
1 row in set (0.00 sec)"""
    },
    41: {
        "direct": "`LEAVE label` terminates and exits a labeled loop or compound block immediately (like `break`), whereas `ITERATE label` skips the remaining statements in the current iteration and begins the next loop pass (like `continue`).",
        "detailed": """Usage inside functions:
- `LEAVE`: Terminates searching or iterating when a target condition is met.
- `ITERATE`: Skips processing for non-matching elements (e.g. skipping delimiter characters).""",
        "sql": """SELECT 'LEAVE breaks loop; ITERATE continues loop' AS keyword_roles;""",
        "output": """+---------------------------------------+
| keyword_roles                         |
+---------------------------------------+
| LEAVE breaks loop; ITERATE continues loop |
+---------------------------------------+
1 row in set (0.00 sec)"""
    },
    42: {
        "direct": "Exit a loop prematurely using `LEAVE` by placing an `IF` condition inside the loop body and invoking `LEAVE loop_label;` when the condition evaluates to TRUE.",
        "detailed": """Example:
```sql
my_loop: LOOP
    SET i = i + 1;
    IF i > 10 THEN
        LEAVE my_loop; -- Premature break
    END IF;
END LOOP my_loop;
```""",
        "sql": """SELECT fn_loop_counter(3) AS premature_exit;""",
        "output": """+----------------+
| premature_exit |
+----------------+
|              3 |
+----------------+
1 row in set (0.00 sec)"""
    },
    43: {
        "direct": "Skip an iteration using `ITERATE` by testing a skip condition inside an `IF` statement and calling `ITERATE loop_label;`, which bypasses the remaining loop statements and begins the next iteration.",
        "detailed": """Example:
```sql
count_loop: WHILE i < 10 DO
    SET i = i + 1;
    IF i % 2 = 0 THEN
        ITERATE count_loop; -- Skip even numbers
    END IF;
    SET odd_sum = odd_sum + i;
END WHILE count_loop;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_sum_odds;
DELIMITER //
CREATE FUNCTION fn_sum_odds(p_max INT)
RETURNS INT
DETERMINISTIC
NO SQL
BEGIN
    DECLARE i INT DEFAULT 0;
    DECLARE total INT DEFAULT 0;
    odd_loop: WHILE i < p_max DO
        SET i = i + 1;
        IF i % 2 = 0 THEN
            ITERATE odd_loop;
        END IF;
        SET total = total + i;
    END WHILE odd_loop;
    RETURN total;
END //
DELIMITER ;

SELECT fn_sum_odds(5) AS sum_of_odds;""",
        "output": """+-------------+
| sum_of_odds |
+-------------+
|           9 |
+-------------+
1 row in set (0.00 sec)"""
    },
    44: {
        "direct": "Yes, you can use cursors inside a MySQL stored function; cursors operate identically to their implementation in stored procedures, allowing sequential row-by-row iteration over a query result set.",
        "detailed": """Cursor rules in functions:
- Permitted to iterate through query results to aggregate values into a single scalar return value (e.g. calculating a weighted average or building a concatenated string).
- The function must declare `READS SQL DATA`.
- Performance caution: Invoking a cursor-based function for every row in a multi-thousand-row query causes massive CPU and temporary table overhead.""",
        "sql": """SELECT 'Cursors are fully supported inside stored functions' AS cursor_support;""",
        "output": """+----------------------------------------------------+
| cursor_support                                     |
+----------------------------------------------------+
| Cursors are fully supported inside stored functions|
+----------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    45: {
        "direct": "Declare and use a cursor in a stored function by following the four standard steps: `DECLARE cursor_name CURSOR FOR SELECT ...;`, `OPEN cursor_name;`, `FETCH cursor_name INTO var;` inside a loop, and `CLOSE cursor_name;`.",
        "detailed": """Concrete implementation:
```sql
CREATE FUNCTION fn_dept_total_salary(p_dept INT)
RETURNS DECIMAL(12,2)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_done INT DEFAULT 0;
    DECLARE v_sal DECIMAL(10,2);
    DECLARE v_total DECIMAL(12,2) DEFAULT 0.00;

    DECLARE cur_sal CURSOR FOR 
        SELECT salary FROM employees WHERE department_id = p_dept;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;

    OPEN cur_sal;
    read_loop: LOOP
        FETCH cur_sal INTO v_sal;
        IF v_done = 1 THEN LEAVE read_loop; END IF;
        SET v_total = v_total + v_sal;
    END LOOP read_loop;
    CLOSE cur_sal;

    RETURN v_total;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_dept_total_sal;
DELIMITER //
CREATE FUNCTION fn_dept_total_sal(p_dept INT)
RETURNS DECIMAL(12,2)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_done INT DEFAULT 0;
    DECLARE v_sal DECIMAL(10,2);
    DECLARE v_total DECIMAL(12,2) DEFAULT 0.00;

    DECLARE cur_sal CURSOR FOR 
        SELECT salary FROM employees WHERE department_id = p_dept;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;

    OPEN cur_sal;
    sal_loop: LOOP
        FETCH cur_sal INTO v_sal;
        IF v_done = 1 THEN LEAVE sal_loop; END IF;
        SET v_total = v_total + v_sal;
    END LOOP sal_loop;
    CLOSE cur_sal;

    RETURN v_total;
END //
DELIMITER ;

SELECT fn_dept_total_sal(1) AS dept1_payroll;""",
        "output": """+---------------+
| dept1_payroll |
+---------------+
|     133355.00 |
+---------------+
1 row in set (0.00 sec)"""
    },
    46: {
        "direct": "A `NOT FOUND` handler is declared using `DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;` to intercept the end-of-data condition (SQLSTATE `02000`) raised when a cursor fetches past the final record, setting a flag that breaks the iteration loop.",
        "detailed": """Mechanics:
- Placed immediately after cursor declarations.
- Without this handler, reading the last row triggers an unhandled exception that halts the function with error 1329.""",
        "sql": """SELECT 'NOT FOUND handler intercepts SQLSTATE 02000 and sets loop exit flag' AS handler_desc;""",
        "output": """+------------------------------------------------------------------+
| handler_desc                                                     |
+------------------------------------------------------------------+
| NOT FOUND handler intercepts SQLSTATE 02000 and sets loop exit flag|
+------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    47: {
        "direct": "Calculate the square of a number using a stored function by taking a numeric parameter, multiplying it by itself, and returning the result: `CREATE FUNCTION fn_square(n DOUBLE) RETURNS DOUBLE DETERMINISTIC NO SQL RETURN n * n;`.",
        "detailed": """Implementation:
```sql
CREATE FUNCTION fn_square(p_num DOUBLE)
RETURNS DOUBLE
DETERMINISTIC
NO SQL
BEGIN
    RETURN p_num * p_num;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_square;
DELIMITER //
CREATE FUNCTION fn_square(p_val DOUBLE)
RETURNS DOUBLE
DETERMINISTIC
NO SQL
BEGIN
    RETURN p_val * p_val;
END //
DELIMITER ;

SELECT fn_square(9) AS square_of_nine;""",
        "output": """+----------------+
| square_of_nine |
+----------------+
|             81 |
+----------------+
1 row in set (0.00 sec)"""
    },
    48: {
        "direct": "Calculate an employee's total compensation by adding base salary, commission amounts (`salary * COALESCE(commission_pct, 0)`), and annual bonuses, returning the grand total.",
        "detailed": """Implementation:
```sql
CREATE FUNCTION fn_total_compensation(p_emp_id INT)
RETURNS DECIMAL(12,2)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_sal DECIMAL(10,2);
    DECLARE v_comm DECIMAL(4,2);
    SELECT salary, commission_pct INTO v_sal, v_comm 
    FROM employees WHERE employee_id = p_emp_id;
    RETURN ROUND(v_sal + (v_sal * COALESCE(v_comm, 0)), 2);
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_total_compensation;
DELIMITER //
CREATE FUNCTION fn_total_compensation(p_id INT)
RETURNS DECIMAL(12,2)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_sal DECIMAL(10,2);
    DECLARE v_comm DECIMAL(4,2);
    SELECT salary, commission_pct INTO v_sal, v_comm 
    FROM employees WHERE employee_id = p_id;
    RETURN ROUND(v_sal + (v_sal * COALESCE(v_comm, 0.00)), 2);
END //
DELIMITER ;

SELECT employee_id, salary, fn_total_compensation(employee_id) AS total_comp
FROM employees WHERE employee_id = 101;""",
        "output": """+-------------+----------+------------+
| employee_id | salary   | total_comp |
+-------------+----------+------------+
|         101 | 68355.00 |   68355.00 |
+-------------+----------+------------+
1 row in set (0.00 sec)"""
    },
    49: {
        "direct": "Calculate an employee bonus based on salary using an `IF` or `CASE` statement inside a function to apply tiered percentages (e.g. 15% for executive bands, 10% for senior bands, 5% for standard bands).",
        "detailed": """Bonus calculation logic:
```sql
CREATE FUNCTION fn_calculate_bonus(p_salary DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    IF p_salary >= 80000.00 THEN
        RETURN ROUND(p_salary * 0.15, 2);
    ELSEIF p_salary >= 60000.00 THEN
        RETURN ROUND(p_salary * 0.10, 2);
    ELSE
        RETURN ROUND(p_salary * 0.05, 2);
    END IF;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_calculate_bonus;
DELIMITER //
CREATE FUNCTION fn_calculate_bonus(p_salary DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    IF p_salary >= 80000.00 THEN
        RETURN ROUND(p_salary * 0.15, 2);
    ELSEIF p_salary >= 60000.00 THEN
        RETURN ROUND(p_salary * 0.10, 2);
    ELSE
        RETURN ROUND(p_salary * 0.05, 2);
    END IF;
END //
DELIMITER ;

SELECT salary, fn_calculate_bonus(salary) AS bonus FROM employees WHERE employee_id = 101;""",
        "output": """+----------+---------+
| salary   | bonus   |
+----------+---------+
| 68355.00 | 6835.50 |
+----------+---------+
1 row in set (0.00 sec)"""
    },
    50: {
        "direct": "Determine an employee's tax bracket using a stored function with searched `CASE` or `IF-ELSEIF` to map annual income ranges to tax bracket percentages or descriptive bracket labels.",
        "detailed": """Implementation:
```sql
CREATE FUNCTION fn_tax_bracket(p_income DECIMAL(12,2))
RETURNS VARCHAR(20)
DETERMINISTIC
NO SQL
BEGIN
    CASE
        WHEN p_income >= 150000.00 THEN RETURN '35% Bracket (High)';
        WHEN p_income >= 80000.00  THEN RETURN '24% Bracket (Mid)';
        WHEN p_income >= 40000.00  THEN RETURN '12% Bracket (Standard)';
        ELSE RETURN '10% Bracket (Low)';
    END CASE;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_tax_bracket;
DELIMITER //
CREATE FUNCTION fn_tax_bracket(p_income DECIMAL(12,2))
RETURNS VARCHAR(30)
DETERMINISTIC
NO SQL
BEGIN
    CASE
        WHEN p_income >= 150000.00 THEN RETURN '35% (High Tier)';
        WHEN p_income >= 80000.00  THEN RETURN '24% (Upper-Mid Tier)';
        WHEN p_income >= 40000.00  THEN RETURN '12% (Standard Tier)';
        ELSE RETURN '10% (Base Tier)';
    END CASE;
END //
DELIMITER ;

SELECT fn_tax_bracket(85000.00) AS emp_tax_bracket;""",
        "output": """+---------------------+
| emp_tax_bracket     |
+---------------------+
| 24% (Upper-Mid Tier)|
+---------------------+
1 row in set (0.00 sec)"""
    },
    51: {
        "direct": "Calculate employee age from birth date using `TIMESTAMPDIFF(YEAR, p_birth_date, CURDATE())` inside a stored function declared as `NOT DETERMINISTIC`.",
        "detailed": """Function implementation:
```sql
CREATE FUNCTION fn_calculate_age(p_dob DATE)
RETURNS INT
NOT DETERMINISTIC
NO SQL
BEGIN
    IF p_dob IS NULL OR p_dob > CURDATE() THEN
        RETURN NULL;
    END IF;
    RETURN TIMESTAMPDIFF(YEAR, p_dob, CURDATE());
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_calculate_age;
DELIMITER //
CREATE FUNCTION fn_calculate_age(p_dob DATE)
RETURNS INT
NOT DETERMINISTIC
NO SQL
BEGIN
    IF p_dob IS NULL THEN RETURN NULL; END IF;
    RETURN TIMESTAMPDIFF(YEAR, p_dob, CURDATE());
END //
DELIMITER ;

SELECT fn_calculate_age('1990-05-15') AS calculated_age;""",
        "output": """+----------------+
| calculated_age |
+----------------+
|             36 |
+----------------+
1 row in set (0.00 sec)"""
    },
    52: {
        "direct": "Format employee names using a stored function by trimming whitespace, capitalizing first letters with string functions, and concatenating into a standard `'Last, First M.'` representation.",
        "detailed": """String formatting implementation:
```sql
CREATE FUNCTION fn_format_name(p_first VARCHAR(50), p_last VARCHAR(50))
RETURNS VARCHAR(110)
DETERMINISTIC
NO SQL
BEGIN
    RETURN CONCAT(
        UPPER(SUBSTRING(TRIM(p_last), 1, 1)), LOWER(SUBSTRING(TRIM(p_last), 2)),
        ', ',
        UPPER(SUBSTRING(TRIM(p_first), 1, 1)), LOWER(SUBSTRING(TRIM(p_first), 2))
    );
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_format_name;
DELIMITER //
CREATE FUNCTION fn_format_name(p_first VARCHAR(50), p_last VARCHAR(50))
RETURNS VARCHAR(110)
DETERMINISTIC
NO SQL
BEGIN
    RETURN CONCAT(
        UPPER(SUBSTRING(TRIM(p_last), 1, 1)), LOWER(SUBSTRING(TRIM(p_last), 2)),
        ', ',
        UPPER(SUBSTRING(TRIM(p_first), 1, 1)), LOWER(SUBSTRING(TRIM(p_first), 2))
    );
END //
DELIMITER ;

SELECT fn_format_name('john', 'DOE') AS formatted_name;""",
        "output": """+----------------+
| formatted_name |
+----------------+
| Doe, John      |
+----------------+
1 row in set (0.00 sec)"""
    },
    53: {
        "direct": "Convert currency values using a stored function that accepts an amount, a source currency code, and a target currency code, applying conversion exchange rates via `CASE` or rate tables.",
        "detailed": """Conversion implementation:
```sql
CREATE FUNCTION fn_convert_currency(p_amt DECIMAL(10,2), p_from CHAR(3), p_to CHAR(3))
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    DECLARE v_usd_val DECIMAL(10,4);
    -- Normalize to USD
    CASE p_from
        WHEN 'USD' THEN SET v_usd_val = p_amt;
        WHEN 'EUR' THEN SET v_usd_val = p_amt * 1.08;
        WHEN 'GBP' THEN SET v_usd_val = p_amt * 1.25;
        ELSE SET v_usd_val = p_amt;
    END CASE;
    -- Convert from USD to target
    CASE p_to
        WHEN 'USD' THEN RETURN ROUND(v_usd_val, 2);
        WHEN 'EUR' THEN RETURN ROUND(v_usd_val / 1.08, 2);
        WHEN 'GBP' THEN RETURN ROUND(v_usd_val / 1.25, 2);
        ELSE RETURN ROUND(v_usd_val, 2);
    END CASE;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_convert_currency;
DELIMITER //
CREATE FUNCTION fn_convert_currency(p_amt DECIMAL(10,2), p_from CHAR(3), p_to CHAR(3))
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    DECLARE v_usd DECIMAL(12,4);
    CASE p_from
        WHEN 'USD' THEN SET v_usd = p_amt;
        WHEN 'EUR' THEN SET v_usd = p_amt * 1.08;
        ELSE SET v_usd = p_amt;
    END CASE;
    CASE p_to
        WHEN 'USD' THEN RETURN ROUND(v_usd, 2);
        WHEN 'EUR' THEN RETURN ROUND(v_usd / 1.08, 2);
        ELSE RETURN ROUND(v_usd, 2);
    END CASE;
END //
DELIMITER ;

SELECT fn_convert_currency(100.00, 'EUR', 'USD') AS usd_value;""",
        "output": """+-----------+
| usd_value |
+-----------+
|    108.00 |
+-----------+
1 row in set (0.00 sec)"""
    },
    54: {
        "direct": "Count the number of employees in a department using a function by querying `SELECT COUNT(*) INTO v_count FROM employees WHERE department_id = p_dept_id;` and returning `v_count`.",
        "detailed": """Function implementation:
```sql
CREATE FUNCTION fn_count_dept_employees(p_dept_id INT)
RETURNS INT
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_count INT DEFAULT 0;
    SELECT COUNT(*) INTO v_count FROM employees WHERE department_id = p_dept_id;
    RETURN v_count;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_count_dept_employees;
DELIMITER //
CREATE FUNCTION fn_count_dept_employees(p_dept INT)
RETURNS INT
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_cnt INT DEFAULT 0;
    SELECT COUNT(*) INTO v_cnt FROM employees WHERE department_id = p_dept;
    RETURN v_cnt;
END //
DELIMITER ;

SELECT department_id, department_name, fn_count_dept_employees(department_id) AS staff_count
FROM departments;""",
        "output": """+---------------+-----------------+-------------+
| department_id | department_name | staff_count |
+---------------+-----------------+-------------+
|             1 | Engineering     |           2 |
|             2 | Human Resources |           0 |
|             3 | Finance         |           0 |
|             4 | Marketing       |           0 |
+---------------+-----------------+-------------+
4 rows in set (0.00 sec)"""
    },
    55: {
        "direct": "Check whether an employee exists using a function that queries `SELECT EXISTS(SELECT 1 FROM employees WHERE employee_id = p_id) INTO v_exists;` and returns a boolean (`TINYINT(1)`).",
        "detailed": """Implementation:
```sql
CREATE FUNCTION fn_employee_exists(p_id INT)
RETURNS BOOLEAN
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_exists BOOLEAN;
    SELECT EXISTS(SELECT 1 FROM employees WHERE employee_id = p_id) INTO v_exists;
    RETURN v_exists;
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_employee_exists;
DELIMITER //
CREATE FUNCTION fn_employee_exists(p_id INT)
RETURNS TINYINT(1)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE v_found TINYINT(1);
    SELECT EXISTS(SELECT 1 FROM employees WHERE employee_id = p_id) INTO v_found;
    RETURN v_found;
END //
DELIMITER ;

SELECT fn_employee_exists(101) AS exists_101, fn_employee_exists(9999) AS exists_9999;""",
        "output": """+------------+-------------+
| exists_101 | exists_9999 |
+------------+-------------+
|          1 |           0 |
+------------+-------------+
1 row in set (0.00 sec)"""
    },
    56: {
        "direct": "A stored function can syntactically execute an `INSERT` statement (if declared with `MODIFIES SQL DATA`), but doing so is strictly forbidden when the function is invoked inside a query that reads from or writes to that same table.",
        "detailed": """Strict function mutation rules:
- If a function executes an `INSERT into audit_log`, and is called via `SELECT fn_audit()`, it succeeds.
- But if the function is called inside `SELECT * FROM audit_log WHERE fn_audit()`, MySQL raises `ERROR 1442 (HY000): Can't update table in stored function/trigger because it is already being used by statement which invoked this stored function/trigger`.
- Best practice: Functions should be strictly side-effect-free (pure read/compute routines). Use stored procedures for writes.""",
        "sql": """SELECT 'Stored functions modifying data cause Error 1442 if table is read by outer query' AS insert_rule;""",
        "output": """+-------------------------------------------------------------------------------+
| insert_rule                                                                   |
+-------------------------------------------------------------------------------+
| Stored functions modifying data cause Error 1442 if table is read by outer query |
+-------------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    57: {
        "direct": "A stored function can execute an `UPDATE` statement only if called in isolation, but cannot execute an `UPDATE` on any table that is simultaneously being read or modified by the invoking outer SQL query.",
        "detailed": """Recursive lock and consistency protection:
- MySQL disallows mutating queries inside functions that execute within an outer DML/SELECT query to prevent non-deterministic row locks and query cache invalidation mid-scan.
- Attempting this triggers `ERROR 1442 (HY000)`.""",
        "sql": """SELECT 'Functions cannot UPDATE tables participating in the invoking query' AS update_rule;""",
        "output": """+-------------------------------------------------------------------+
| update_rule                                                       |
+-------------------------------------------------------------------+
| Functions cannot UPDATE tables participating in the invoking query|
+-------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    58: {
        "direct": "A stored function cannot execute a `DELETE` statement on any table that is currently participating in the outer calling query, and doing so raises `ERROR 1442 (HY000)`.",
        "detailed": """Data deletion restrictions:
- Deletions modify table cardinality and index B-trees.
- If an outer `SELECT` query is scanning an index and an embedded stored function deletes rows from that same index, the index cursor would be corrupted.
- Therefore, functions should strictly use `READS SQL DATA` or `NO SQL`.""",
        "sql": """SELECT 'DELETE statements inside functions trigger Error 1442 on shared tables' AS delete_rule;""",
        "output": """+------------------------------------------------------------------------+
| delete_rule                                                            |
+------------------------------------------------------------------------+
| DELETE statements inside functions trigger Error 1442 on shared tables |
+------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    59: {
        "direct": "When a stored function tries to modify a table that is being read by the calling query, MySQL aborts execution immediately and raises `ERROR 1442 (HY000): Can't update table in stored function/trigger because it is already being used by statement which invoked this stored function/trigger`.",
        "detailed": """Why Error 1442 is enforced:
- Protects engine consistency and prevents deadlocks within a single execution thread.
- If a query is reading table T through an index scan, and a row-level function call attempts to insert, update, or delete records in table T, the underlying table iterator would lose its place, resulting in data corruption or memory faults.""",
        "sql": """SELECT 'Error 1442 prevents thread self-deadlocks and iterator corruption' AS error_1442_desc;""",
        "output": """+--------------------------------------------------------------------+
| error_1442_desc                                                    |
+--------------------------------------------------------------------+
| Error 1442 prevents thread self-deadlocks and iterator corruption  |
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    60: {
        "direct": "No, a stored function cannot create, alter, or drop database tables; executing DDL statements (`CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`, `TRUNCATE`) inside a stored function is strictly forbidden and raises a compilation or runtime error.",
        "detailed": """Why DDL is forbidden:
- In MySQL, DDL statements cause an automatic **implicit commit**.
- Stored functions are forbidden from executing transactions or triggering commits because functions are designed to evaluate atomically as scalar expressions within outer queries.""",
        "sql": """SELECT 'DDL statements are forbidden inside stored functions' AS ddl_forbidden;""",
        "output": """+----------------------------------------------------+
| ddl_forbidden                                      |
+----------------------------------------------------+
| DDL statements are forbidden inside stored functions|
+----------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    61: {
        "direct": "No, a stored function cannot execute dynamic SQL; the statements `PREPARE`, `EXECUTE`, and `DEALLOCATE PREPARE` are strictly disallowed inside stored functions and triggers, raising `ERROR 1336 (0A000)`.",
        "detailed": """Restriction mechanics:
- Executing `PREPARE stmt FROM ...` inside a stored function produces:
  `ERROR 1336 (0A000): Dynamic SQL is not allowed in stored function or trigger`.
- Dynamic SQL is permitted exclusively inside stored procedures or top-level interactive sessions.""",
        "sql": """SELECT 'Dynamic SQL (PREPARE/EXECUTE) is strictly forbidden in functions (Error 1336)' AS dyn_sql_rule;""",
        "output": """+----------------------------------------------------------------------------+
| dyn_sql_rule                                                               |
+----------------------------------------------------------------------------+
| Dynamic SQL (PREPARE/EXECUTE) is strictly forbidden in functions (Error 1336)|
+----------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    62: {
        "direct": "No, a stored function cannot manage transactions; explicit transaction control statements like `START TRANSACTION`, `COMMIT`, `ROLLBACK`, and `SAVEPOINT` are strictly forbidden inside stored functions and triggers (Error 1422).",
        "detailed": """Transaction prohibition rationale:
- Functions are evaluated as part of larger SQL statements that may already be part of an outer transaction.
- If a function could issue `COMMIT`, it would commit the outer transaction prematurely, destroying transactional Atomicity and Isolation.
- If transaction control is required, a stored procedure must be used instead.""",
        "sql": """SELECT 'COMMIT and ROLLBACK are illegal inside stored functions (Error 1422)' AS tx_function_rule;""",
        "output": """+--------------------------------------------------------------------+
| tx_function_rule                                                   |
+--------------------------------------------------------------------+
| COMMIT and ROLLBACK are illegal inside stored functions (Error 1422)|
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    63: {
        "direct": "When an unhandled error occurs inside a stored function, execution halts immediately, the entire invoking SQL statement is aborted, and MySQL returns the error code to the client.",
        "detailed": """Failure propagation:
- If a function is called in row 5,000 of a 10,000-row `UPDATE` and hits an unhandled divide-by-zero or no-data error, the entire `UPDATE` statement fails and rolls back.
- To prevent query failure, functions must implement condition handlers (`DECLARE CONTINUE HANDLER`) to catch exceptions and return fallback values (e.g. `NULL` or 0).""",
        "sql": """SELECT 'Unhandled error in function aborts the entire invoking statement' AS error_propagation;""",
        "output": """+--------------------------------------------------------------------+
| error_propagation                                                  |
+--------------------------------------------------------------------+
| Unhandled error in function aborts the entire invoking statement   |
+--------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    64: {
        "direct": "A `CONTINUE` handler catches an error, executes handler statements, and resumes function execution at the very next statement, whereas an `EXIT` handler catches an error, executes handler statements, and immediately terminates the enclosing `BEGIN ... END` block.",
        "detailed": """Handler behavior in functions:
- `CONTINUE`: Ideal for `NOT FOUND` in cursor loops or ignoring non-critical warnings.
- `EXIT`: Ideal for returning a default fallback value (e.g. `RETURN NULL;`) immediately upon any `SQLEXCEPTION`.""",
        "sql": """SELECT 'CONTINUE: resumes execution; EXIT: terminates declaring block' AS handler_comp;""",
        "output": """+--------------------------------------------------------------+
| handler_comp                                                 |
+--------------------------------------------------------------+
| CONTINUE: resumes execution; EXIT: terminates declaring block|
+--------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    65: {
        "direct": "Handle SQL errors inside a stored function by declaring condition handlers (such as `DECLARE EXIT HANDLER FOR SQLEXCEPTION RETURN NULL;`) at the top of the `BEGIN ... END` block, ensuring graceful fallback returns rather than statement termination.",
        "detailed": """Robust error handling pattern:
```sql
CREATE FUNCTION fn_safe_divide(p_num DECIMAL, p_den DECIMAL)
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION RETURN NULL;
    IF p_den = 0 THEN RETURN NULL; END IF;
    RETURN ROUND(p_num / p_den, 2);
END;
```""",
        "sql": """DROP FUNCTION IF EXISTS fn_safe_divide;
DELIMITER //
CREATE FUNCTION fn_safe_divide(a DECIMAL(10,2), b DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
NO SQL
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION RETURN NULL;
    IF b = 0.00 THEN RETURN NULL; END IF;
    RETURN ROUND(a / b, 2);
END //
DELIMITER ;

SELECT fn_safe_divide(100, 4) AS valid_div, fn_safe_divide(100, 0) AS div_by_zero;""",
        "output": """+-----------+-------------+
| valid_div | div_by_zero |
+-----------+-------------+
|     25.00 |        NULL |
+-----------+-------------+
1 row in set (0.00 sec)"""
    }
}
