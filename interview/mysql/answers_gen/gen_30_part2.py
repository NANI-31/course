# -*- coding: utf-8 -*-
"""Part 2: Questions 36 to 65 for File 30 (Parameters, Conditional Flow & Loops)"""

P2_ANSWERS = {
    36: {
        "direct": "Calculate an employee's annual salary using an `IN` parameter for `employee_id` and an `OUT` parameter for `annual_salary`, querying the monthly or base salary with `SELECT (salary * 12) INTO p_annual_sal FROM employees WHERE employee_id = p_emp_id`.",
        "detailed": """Implementation pattern:
```sql
CREATE PROCEDURE sp_calc_annual_salary(
    IN p_emp_id INT,
    OUT p_annual_sal DECIMAL(12,2)
)
BEGIN
    SELECT salary * 12 INTO p_annual_sal 
    FROM employees 
    WHERE employee_id = p_emp_id;
END;
```
If the employee does not exist, `p_annual_sal` remains `NULL`.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_calc_annual_salary;
DELIMITER //
CREATE PROCEDURE sp_calc_annual_salary(
    IN p_emp_id INT,
    OUT p_annual_sal DECIMAL(12,2)
)
BEGIN
    SELECT salary * 12 INTO p_annual_sal 
    FROM employees 
    WHERE employee_id = p_emp_id;
END //
DELIMITER ;

CALL sp_calc_annual_salary(101, @annual_comp);
SELECT @annual_comp;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------------+
| @annual_comp |
+--------------+
|    780000.00 |
+--------------+
1 row in set (0.00 sec)"""
    },
    37: {
        "direct": "Create a stored procedure accepting two numbers and returning their sum by declaring two `IN` parameters for the operands and one `OUT` parameter for the result, assigning `SET p_sum = p_num1 + p_num2;` inside the body.",
        "detailed": """Syntax implementation:
```sql
CREATE PROCEDURE sp_add_numbers(
    IN p_a DECIMAL(10,2),
    IN p_b DECIMAL(10,2),
    OUT p_sum DECIMAL(10,2)
)
BEGIN
    SET p_sum = p_a + p_b;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_add_numbers;
DELIMITER //
CREATE PROCEDURE sp_add_numbers(IN p_a INT, IN p_b INT, OUT p_sum INT)
BEGIN
    SET p_sum = p_a + p_b;
END //
DELIMITER ;

CALL sp_add_numbers(45, 55, @total);
SELECT @total;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------+
| @total |
+--------+
|    100 |
+--------+
1 row in set (0.00 sec)"""
    },
    38: {
        "direct": "Accept an employee ID and return their name and salary by defining an `IN` parameter for `employee_id` and two `OUT` parameters for `first_name` and `salary`, querying them via `SELECT first_name, salary INTO p_name, p_salary FROM employees WHERE employee_id = p_id;`.",
        "detailed": """Implementation with `SELECT ... INTO`:
```sql
CREATE PROCEDURE sp_get_emp_profile(
    IN p_id INT,
    OUT p_name VARCHAR(50),
    OUT p_sal DECIMAL(10,2)
)
BEGIN
    SELECT first_name, salary INTO p_name, p_sal 
    FROM employees 
    WHERE employee_id = p_id;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_get_emp_profile;
DELIMITER //
CREATE PROCEDURE sp_get_emp_profile(
    IN p_id INT,
    OUT p_name VARCHAR(50),
    OUT p_sal DECIMAL(10,2)
)
BEGIN
    SELECT first_name, salary INTO p_name, p_sal 
    FROM employees 
    WHERE employee_id = p_id;
END //
DELIMITER ;

CALL sp_get_emp_profile(101, @emp_name, @emp_sal);
SELECT @emp_name, @emp_sal;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-----------+----------+
| @emp_name | @emp_sal |
+-----------+----------+
| John      | 65000.00 |
+-----------+----------+
1 row in set (0.00 sec)"""
    },
    39: {
        "direct": "No, MySQL stored procedure parameters cannot have default values in their signature definitions; callers must always pass an explicit argument for every declared parameter.",
        "detailed": """Syntax restriction:
- Statements like `CREATE PROCEDURE sp(IN p_val INT DEFAULT 10)` raise syntax errors in MySQL.
- Standard workaround: Callers pass `NULL` (e.g. `CALL sp(NULL)`), and the procedure assigns a fallback default using `COALESCE` or conditional checks:
```sql
CREATE PROCEDURE sp_example(IN p_limit INT)
BEGIN
    SET p_limit = COALESCE(p_limit, 50); -- Fallback to 50 if NULL passed
    SELECT * FROM employees LIMIT p_limit;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_default_workaround;
DELIMITER //
CREATE PROCEDURE sp_default_workaround(IN p_limit INT)
BEGIN
    SET p_limit = COALESCE(p_limit, 5);
    SELECT employee_id, first_name FROM employees LIMIT p_limit;
END //
DELIMITER ;

CALL sp_default_workaround(NULL);""",
        "output": """+-------------+------------+
| employee_id | first_name |
+-------------+------------+
|         101 | John       |
|         102 | Jane       |
|         103 | Robert     |
|         104 | Emily      |
|         105 | Michael    |
+-------------+------------+
5 rows in set (0.00 sec)"""
    },
    40: {
        "direct": "Handle `NULL` values in stored procedure parameters by using `IF p_param IS NULL THEN ...` conditional branching, applying the `COALESCE(p_param, default_val)` function, or raising an error via `SIGNAL SQLSTATE`.",
        "detailed": """Best practice defensive validation:
```sql
CREATE PROCEDURE sp_safe_lookup(IN p_id INT)
BEGIN
    IF p_id IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Error: Parameter p_id cannot be NULL';
    END IF;
    SELECT * FROM employees WHERE employee_id = p_id;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_check_null;
DELIMITER //
CREATE PROCEDURE sp_check_null(IN p_input VARCHAR(50), OUT p_clean VARCHAR(50))
BEGIN
    SET p_clean = COALESCE(p_input, 'UNKNOWN_VALUE');
END //
DELIMITER ;

CALL sp_check_null(NULL, @sanitized);
SELECT @sanitized;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------------+
| @sanitized    |
+---------------+
| UNKNOWN_VALUE |
+---------------+
1 row in set (0.00 sec)"""
    },
    41: {
        "direct": "The `IF` statement in MySQL stored procedures provides conditional branching, allowing the procedure to evaluate boolean conditions and execute different blocks of SQL statements based on whether conditions evaluate to TRUE, FALSE, or NULL.",
        "detailed": """Procedural `IF` characteristics:
- Operates inside stored procedures, stored functions, and triggers only (distinct from the scalar `IF(expr, v1, v2)` SQL function).
- Controls business logic paths (e.g. validating permissions, checking inventory thresholds, or applying tiered discounts).""",
        "sql": """DROP PROCEDURE IF EXISTS sp_if_demo;
DELIMITER //
CREATE PROCEDURE sp_if_demo(IN p_salary DECIMAL(10,2), OUT p_grade VARCHAR(10))
BEGIN
    IF p_salary >= 70000.00 THEN
        SET p_grade = 'TIER_1';
    ELSE
        SET p_grade = 'TIER_2';
    END IF;
END //
DELIMITER ;

CALL sp_if_demo(75000.00, @grade);
SELECT @grade;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------+
| @grade |
+--------+
| TIER_1 |
+--------+
1 row in set (0.00 sec)"""
    },
    42: {
        "direct": "The syntax of the procedural `IF` statement is `IF search_condition THEN statement_list [ELSEIF search_condition THEN statement_list] ... [ELSE statement_list] END IF;`.",
        "detailed": """Syntax template:
```sql
IF condition_1 THEN
    -- statements when condition_1 is TRUE
ELSEIF condition_2 THEN
    -- statements when condition_2 is TRUE
ELSE
    -- default statements when all conditions are FALSE or NULL
END IF;
```
Note: Each `statement_list` can contain multiple SQL queries and variable assignments terminated by semicolons.""",
        "sql": """-- Testing IF syntax template
SELECT 'IF condition THEN ... ELSE ... END IF;' AS if_syntax;""",
        "output": """+--------------------------------------+
| if_syntax                            |
+--------------------------------------+
| IF condition THEN ... ELSE ... END IF;|
+--------------------------------------+
1 row in set (0.00 sec)"""
    },
    43: {
        "direct": "Use `IF`, `ELSEIF`, and `ELSE` by ordering conditions hierarchically from most restrictive to least restrictive, executing the first branch that evaluates to TRUE, and providing an `ELSE` block as a fallback catch-all.",
        "detailed": """Multi-tier logic execution:
- Conditions are evaluated sequentially from top to bottom.
- Once a condition evaluates to TRUE, its corresponding block executes, and control jumps immediately to the statement following `END IF;`.
- If no condition matches and `ELSE` is omitted, no statements execute.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_calc_tax_bracket;
DELIMITER //
CREATE PROCEDURE sp_calc_tax_bracket(IN p_income DECIMAL(10,2), OUT p_rate DECIMAL(4,2))
BEGIN
    IF p_income > 100000.00 THEN
        SET p_rate = 0.35;
    ELSEIF p_income > 50000.00 THEN
        SET p_rate = 0.25;
    ELSEIF p_income > 20000.00 THEN
        SET p_rate = 0.15;
    ELSE
        SET p_rate = 0.05;
    END IF;
END //
DELIMITER ;

CALL sp_calc_tax_bracket(65000.00, @tax_rate);
SELECT @tax_rate;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-----------+
| @tax_rate |
+-----------+
|      0.25 |
+-----------+
1 row in set (0.00 sec)"""
    },
    44: {
        "direct": "Yes, you can nest `IF` statements inside other `IF`, `ELSEIF`, or `ELSE` blocks to arbitrary depths, provided each nested block is properly closed with its own matching `END IF;`.",
        "detailed": """Nested conditional evaluation:
```sql
IF condition_outer THEN
    IF condition_inner THEN
        -- statements
    ELSE
        -- statements
    END IF;
END IF;
```
Keep nesting depths moderate (typically ≤ 3 levels) to maintain readability and avoid high cyclomatic complexity.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_nested_if;
DELIMITER //
CREATE PROCEDURE sp_nested_if(IN p_dept_id INT, IN p_salary DECIMAL(10,2), OUT p_status VARCHAR(30))
BEGIN
    IF p_dept_id = 1 THEN
        IF p_salary >= 60000.00 THEN
            SET p_status = 'Senior Engineer';
        ELSE
            SET p_status = 'Junior Engineer';
        END IF;
    ELSE
        SET p_status = 'Other Department Staff';
    END IF;
END //
DELIMITER ;

CALL sp_nested_if(1, 65000.00, @job_level);
SELECT @job_level;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-----------------+
| @job_level      |
+-----------------+
| Senior Engineer |
+-----------------+
1 row in set (0.00 sec)"""
    },
    45: {
        "direct": "The `CASE` statement in stored procedures provides structured multi-way conditional branching, offering a cleaner and more readable syntax than long chains of `IF-ELSEIF-ELSE` when evaluating discrete expressions or complex predicates.",
        "detailed": """Procedural `CASE` syntax forms:
1. **Simple CASE**: Matches an expression against literal values (`CASE expr WHEN val1 THEN ... END CASE;`).
2. **Searched CASE**: Evaluates multiple independent boolean expressions (`CASE WHEN cond1 THEN ... END CASE;`).
Note: The procedural `CASE` statement inside procedures terminates with `END CASE;`, whereas the scalar `CASE` expression in SQL queries terminates with `END`.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_case_demo;
DELIMITER //
CREATE PROCEDURE sp_case_demo(IN p_code VARCHAR(5), OUT p_desc VARCHAR(30))
BEGIN
    CASE p_code
        WHEN 'ENG' THEN SET p_desc = 'Engineering';
        WHEN 'HR'  THEN SET p_desc = 'Human Resources';
        WHEN 'FIN' THEN SET p_desc = 'Finance';
        ELSE SET p_desc = 'General Operations';
    END CASE;
END //
DELIMITER ;

CALL sp_case_demo('ENG', @dept_name);
SELECT @dept_name;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------------+
| @dept_name  |
+-------------+
| Engineering |
+-------------+
1 row in set (0.00 sec)"""
    },
    46: {
        "direct": "A simple `CASE` tests a single target expression for equality against multiple discrete values (`CASE expr WHEN val THEN ...`), whereas a searched `CASE` evaluates multiple independent boolean conditions (`CASE WHEN condition THEN ...`).",
        "detailed": """Comparison:
- **Simple CASE**:
  ```sql
  CASE status_code
      WHEN 1 THEN SET desc = 'Pending';
      WHEN 2 THEN SET desc = 'Approved';
  END CASE;
  ```
- **Searched CASE**:
  ```sql
  CASE 
      WHEN salary >= 100000 AND dept = 1 THEN SET band = 'Exec Tech';
      WHEN salary < 50000 THEN SET band = 'Entry';
  END CASE;
  ```""",
        "sql": """-- Searched CASE demonstration
DROP PROCEDURE IF EXISTS sp_searched_case;
DELIMITER //
CREATE PROCEDURE sp_searched_case(IN p_sal DECIMAL(10,2), OUT p_band VARCHAR(20))
BEGIN
    CASE
        WHEN p_sal >= 80000 THEN SET p_band = 'Executive';
        WHEN p_sal >= 60000 THEN SET p_band = 'Mid-Senior';
        ELSE SET p_band = 'Associate';
    END CASE;
END //
DELIMITER ;

CALL sp_searched_case(65000.00, @band);
SELECT @band;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------------+
| @band      |
+------------+
| Mid-Senior |
+------------+
1 row in set (0.00 sec)"""
    },
    47: {
        "direct": "`IF` evaluates boolean conditions sequentially with `ELSEIF` and terminates with `END IF`, whereas `CASE` evaluates a target expression or predicates across discrete `WHEN ... THEN` clauses and terminates with `END CASE` (raising an error if no `WHEN` matches and `ELSE` is omitted).",
        "detailed": """Crucial behavioral difference:
- In `IF`: If no condition matches and no `ELSE` branch exists, execution simply continues past `END IF;` without error.
- In procedural `CASE`: If no `WHEN` condition evaluates to TRUE and no `ELSE` clause is defined, MySQL raises `ERROR 1339 (20000): Case not found for CASE statement`!""",
        "sql": """-- Demonstrating safe CASE with ELSE
DROP PROCEDURE IF EXISTS sp_safe_case;
DELIMITER //
CREATE PROCEDURE sp_safe_case(IN p_val INT, OUT p_out VARCHAR(10))
BEGIN
    CASE p_val
        WHEN 1 THEN SET p_out = 'ONE';
        ELSE SET p_out = 'OTHER';
    END CASE;
END //
DELIMITER ;

CALL sp_safe_case(99, @res);
SELECT @res;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------+
| @res  |
+-------+
| OTHER |
+-------+
1 row in set (0.00 sec)"""
    },
    48: {
        "direct": "Use `CASE` instead of `IF-ELSEIF-ELSE` when testing a single expression against multiple discrete constant values (e.g. enum/status codes) or when structuring mutually exclusive categorical partitions, improving code clarity and readability.",
        "detailed": """Guidelines:
- Choose Simple `CASE` when switching on a status flag (`'P'`, `'A'`, `'C'`, `'R'`).
- Choose Searched `CASE` when assigning values based on mutually exclusive numeric ranges.
- Choose `IF-ELSEIF` when conditions involve disparate logical expressions across unrelated variables and function calls.""",
        "sql": """-- Categorizing order status via CASE
DROP PROCEDURE IF EXISTS sp_order_category;
DELIMITER //
CREATE PROCEDURE sp_order_category(IN p_status VARCHAR(20), OUT p_action VARCHAR(30))
BEGIN
    CASE p_status
        WHEN 'Pending'    THEN SET p_action = 'Send to Warehouse';
        WHEN 'Processing' THEN SET p_action = 'Pack Items';
        WHEN 'Shipped'    THEN SET p_action = 'Track Courier';
        WHEN 'Delivered'  THEN SET p_action = 'Request Feedback';
        ELSE SET p_action = 'Investigate Status';
    END CASE;
END //
DELIMITER ;

CALL sp_order_category('Shipped', @action_required);
SELECT @action_required;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-----------------+
| @action_required|
+-----------------+
| Track Courier   |
+-----------------+
1 row in set (0.00 sec)"""
    },
    49: {
        "direct": "Determine employee performance ratings using an `IF` statement by comparing performance metrics (such as completed projects or billable hours) against defined numeric thresholds, setting an `OUT` parameter to the corresponding rating tier.",
        "detailed": """Performance calculation procedure:
```sql
CREATE PROCEDURE sp_rate_employee(IN p_emp_id INT, OUT p_rating VARCHAR(20))
BEGIN
    DECLARE v_hours DECIMAL(6,2);
    SELECT SUM(hours_allocated) INTO v_hours FROM employee_projects WHERE employee_id = p_emp_id;
    IF v_hours >= 40.00 THEN
        SET p_rating = 'Exceeds Expectations';
    ELSEIF v_hours >= 20.00 THEN
        SET p_rating = 'Meets Expectations';
    ELSE
        SET p_rating = 'Needs Improvement';
    END IF;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_rate_employee;
DELIMITER //
CREATE PROCEDURE sp_rate_employee(IN p_emp_id INT, OUT p_rating VARCHAR(30))
BEGIN
    DECLARE v_hours DECIMAL(6,2) DEFAULT 0;
    SELECT COALESCE(SUM(hours_allocated), 0) INTO v_hours 
    FROM employee_projects 
    WHERE employee_id = p_emp_id;

    IF v_hours >= 35.00 THEN
        SET p_rating = 'Outstanding Contribution';
    ELSEIF v_hours >= 15.00 THEN
        SET p_rating = 'Satisfactory Progress';
    ELSE
        SET p_rating = 'Under-allocated';
    END IF;
END //
DELIMITER ;

CALL sp_rate_employee(101, @perf_rating);
SELECT @perf_rating;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------------------------+
| @perf_rating             |
+--------------------------+
| Outstanding Contribution |
+--------------------------+
1 row in set (0.00 sec)"""
    },
    50: {
        "direct": "Categorize employees based on salary using a searched `CASE` statement by checking salary ranges in descending order (`WHEN salary >= 70000 THEN 'Grade A'`), assigning the grade to an `OUT` parameter or query result.",
        "detailed": """Implementation with searched CASE:
```sql
CREATE PROCEDURE sp_categorize_salary(IN p_emp_id INT, OUT p_tier VARCHAR(20))
BEGIN
    DECLARE v_sal DECIMAL(10,2);
    SELECT salary INTO v_sal FROM employees WHERE employee_id = p_emp_id;
    CASE
        WHEN v_sal >= 80000.00 THEN SET p_tier = 'Band 1 (Executive)';
        WHEN v_sal >= 60000.00 THEN SET p_tier = 'Band 2 (Senior)';
        WHEN v_sal >= 40000.00 THEN SET p_tier = 'Band 3 (Mid)';
        ELSE SET p_tier = 'Band 4 (Junior)';
    END CASE;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_categorize_salary;
DELIMITER //
CREATE PROCEDURE sp_categorize_salary(IN p_emp_id INT, OUT p_tier VARCHAR(30))
BEGIN
    DECLARE v_sal DECIMAL(10,2) DEFAULT 0;
    SELECT salary INTO v_sal FROM employees WHERE employee_id = p_emp_id;
    CASE
        WHEN v_sal >= 70000.00 THEN SET p_tier = 'Band 1 (Senior)';
        WHEN v_sal >= 50000.00 THEN SET p_tier = 'Band 2 (Mid-Level)';
        ELSE SET p_tier = 'Band 3 (Entry)';
    END CASE;
END //
DELIMITER ;

CALL sp_categorize_salary(101, @sal_band);
SELECT @sal_band;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+--------------------+
| @sal_band          |
+--------------------+
| Band 2 (Mid-Level) |
+--------------------+
1 row in set (0.00 sec)"""
    },
    51: {
        "direct": "MySQL stored procedures support three procedural looping constructs: `WHILE` (pre-test loop), `REPEAT` (post-test loop), and `LOOP` (simple unconditional loop exited via `LEAVE`).",
        "detailed": """Looping constructs overview:
1. **`WHILE ... DO ... END WHILE`**: Tests condition at the beginning; body executes 0 or more times.
2. **`REPEAT ... UNTIL ... END REPEAT`**: Tests condition at the end; body executes at least 1 time.
3. **`[label:] LOOP ... END LOOP [label]`**: Unconditional loop; requires an explicit `LEAVE label` statement to exit.""",
        "sql": """SELECT 'Supported loops: WHILE, REPEAT, LOOP' AS loops_supported;""",
        "output": """+-----------------------------------------+
| loops_supported                         |
+-----------------------------------------+
| Supported loops: WHILE, REPEAT, LOOP    |
+-----------------------------------------+
1 row in set (0.00 sec)"""
    },
    52: {
        "direct": "The `WHILE` loop in MySQL stored procedures is a pre-test loop that evaluates a boolean condition before each iteration, executing the loop body repeatedly as long as the condition evaluates to TRUE.",
        "detailed": """Pre-test mechanics:
- If the condition is FALSE or NULL on the very first evaluation, the loop body is bypassed entirely (0 executions).
- The body statements must modify variables that eventually cause the condition to become FALSE; otherwise, an infinite loop occurs.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_while_demo;
DELIMITER //
CREATE PROCEDURE sp_while_demo(OUT p_sum INT)
BEGIN
    DECLARE i INT DEFAULT 1;
    SET p_sum = 0;
    WHILE i <= 5 DO
        SET p_sum = p_sum + i;
        SET i = i + 1;
    END WHILE;
END //
DELIMITER ;

CALL sp_while_demo(@total_sum);
SELECT @total_sum;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------------+
| @total_sum |
+------------+
|         15 |
+------------+
1 row in set (0.00 sec)"""
    },
    53: {
        "direct": "The syntax of the `WHILE` loop is `[begin_label:] WHILE search_condition DO statement_list END WHILE [end_label];`.",
        "detailed": """Syntax template:
```sql
[loop_label:] WHILE condition DO
    -- Statements to execute
    -- Increment or state change
END WHILE [loop_label];
```
Labels are optional but required if using `LEAVE` or `ITERATE` inside the loop.""",
        "sql": """-- Testing syntax validity
SELECT '[label:] WHILE cond DO ... END WHILE [label];' AS while_syntax;""",
        "output": """+------------------------------------------------+
| while_syntax                                   |
+------------------------------------------------+
| [label:] WHILE cond DO ... END WHILE [label];  |
+------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    54: {
        "direct": "The `REPEAT` loop in MySQL stored procedures is a post-test loop that executes its body first and then evaluates a termination condition, continuing to repeat until the condition evaluates to TRUE.",
        "detailed": """Syntax:
```sql
[begin_label:] REPEAT
    statement_list
UNTIL search_condition
END REPEAT [end_label];
```
Critical difference: Notice there is NO semicolon after the `search_condition` in `UNTIL search_condition`! Adding a semicolon there causes a syntax error.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_repeat_demo;
DELIMITER //
CREATE PROCEDURE sp_repeat_demo(OUT p_val INT)
BEGIN
    DECLARE i INT DEFAULT 0;
    REPEAT
        SET i = i + 1;
    UNTIL i >= 3
    END REPEAT;
    SET p_val = i;
END //
DELIMITER ;

CALL sp_repeat_demo(@repeat_out);
SELECT @repeat_out;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------------+
| @repeat_out |
+-------------+
|           3 |
+-------------+
1 row in set (0.00 sec)"""
    },
    55: {
        "direct": "The `WHILE` loop tests its condition before executing the body (can execute 0 times) and runs while the condition is TRUE, whereas `REPEAT` executes the body before testing the condition (always executes at least 1 time) and runs until the condition becomes TRUE.",
        "detailed": """Comparison matrix:
| Dimension | `WHILE` Loop | `REPEAT` Loop |
| :--- | :--- | :--- |
| **Condition Check Timing** | Pre-test (before execution) | Post-test (after execution) |
| **Minimum Iterations** | 0 times | 1 time |
| **Termination Logic** | Terminates when condition is FALSE | Terminates when condition is TRUE (`UNTIL cond`) |
| **Syntax Note** | `WHILE cond DO ... END WHILE` | `REPEAT ... UNTIL cond END REPEAT` |""",
        "sql": """-- Verification
SELECT 'WHILE: pre-test (runs while TRUE), REPEAT: post-test (runs until TRUE)' AS comparison;""",
        "output": """+------------------------------------------------------------------------+
| comparison                                                             |
+------------------------------------------------------------------------+
| WHILE: pre-test (runs while TRUE), REPEAT: post-test (runs until TRUE) |
+------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    56: {
        "direct": "The `LOOP` statement in MySQL stored procedures is an unconditional looping construct that executes repeatedly without a built-in termination test, requiring an explicit `LEAVE` statement inside an `IF` block to exit.",
        "detailed": """Syntax template:
```sql
loop_label: LOOP
    -- Statements
    IF exit_condition THEN
        LEAVE loop_label;
    END IF;
END LOOP loop_label;
```
If `LEAVE` is never invoked, the loop runs infinitely, locking the server thread until killed.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_loop_demo;
DELIMITER //
CREATE PROCEDURE sp_loop_demo(OUT p_count INT)
BEGIN
    DECLARE i INT DEFAULT 0;
    my_loop: LOOP
        SET i = i + 1;
        IF i >= 5 THEN
            LEAVE my_loop;
        END IF;
    END LOOP my_loop;
    SET p_count = i;
END //
DELIMITER ;

CALL sp_loop_demo(@cnt);
SELECT @cnt;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------+
| @cnt |
+------+
|    5 |
+------+
1 row in set (0.00 sec)"""
    },
    57: {
        "direct": "`WHILE` evaluates an entry condition and terminates automatically when the condition is FALSE, whereas `LOOP` has no entry condition and executes indefinitely until explicitly broken using a `LEAVE label` statement.",
        "detailed": """Comparison summary:
- `WHILE`: Ideal when loop bounds or conditions are known prior to entering each iteration (`WHILE i < limit DO`).
- `LOOP`: Ideal when termination conditions must be evaluated mid-body or across multiple break points (e.g. cursor fetching where `IF done = 1 THEN LEAVE my_loop; END IF;` occurs after fetch).""",
        "sql": """SELECT 'WHILE: condition-bound, LOOP: unconditional with LEAVE' AS loop_diff;""",
        "output": """+----------------------------------------------------------+
| loop_diff                                                |
+----------------------------------------------------------+
| WHILE: condition-bound, LOOP: unconditional with LEAVE   |
+----------------------------------------------------------+
1 row in set (0.00 sec)"""
    },
    58: {
        "direct": "The `LEAVE label` statement exits and terminates a labeled compound statement or loop construct immediately, analogous to the `break` keyword in C, Java, or Python.",
        "detailed": """Rules for `LEAVE`:
- Requires a labeled block or loop (`my_loop: LOOP ... LEAVE my_loop; ... END LOOP my_loop;`).
- Can exit `LOOP`, `WHILE`, `REPEAT`, or labeled `BEGIN ... END` blocks.
- When `LEAVE label;` executes, control jumps immediately to the statement following the end of the labeled block.""",
        "sql": """DROP PROCEDURE IF EXISTS sp_leave_demo;
DELIMITER //
CREATE PROCEDURE sp_leave_demo(OUT p_res INT)
proc_label: BEGIN
    SET p_res = 100;
    -- Early exit from procedure block:
    LEAVE proc_label;
    SET p_res = 200; -- Never executed
END //
DELIMITER ;

CALL sp_leave_demo(@final_val);
SELECT @final_val;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+------------+
| @final_val |
+------------+
|        100 |
+------------+
1 row in set (0.00 sec)"""
    },
    59: {
        "direct": "The `ITERATE label` statement skips the remaining statements in the current iteration of a labeled loop and jumps directly to the beginning of the next iteration, analogous to the `continue` keyword in other languages.",
        "detailed": """Rules for `ITERATE`:
- Can only be used inside labeled looping constructs (`LOOP`, `WHILE`, `REPEAT`).
- When executed, statements between `ITERATE` and the end of the loop body are bypassed, and the loop restarts (re-evaluating the loop condition in `WHILE`).""",
        "sql": """DROP PROCEDURE IF EXISTS sp_iterate_demo;
DELIMITER //
CREATE PROCEDURE sp_iterate_demo(OUT p_even_sum INT)
BEGIN
    DECLARE i INT DEFAULT 0;
    SET p_even_sum = 0;
    
    count_loop: LOOP
        SET i = i + 1;
        IF i > 6 THEN
            LEAVE count_loop;
        END IF;
        
        -- Skip odd numbers
        IF i % 2 != 0 THEN
            ITERATE count_loop;
        END IF;
        
        SET p_even_sum = p_even_sum + i;
    END LOOP count_loop;
END //
DELIMITER ;

CALL sp_iterate_demo(@even_total);
SELECT @even_total;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------------+
| @even_total |
+-------------+
|          12 |
+-------------+
1 row in set (0.00 sec)"""
    },
    60: {
        "direct": "`LEAVE` completely aborts and exits the labeled loop (like `break`), whereas `ITERATE` skips the remainder of the current pass and begins the next iteration of the loop (like `continue`).",
        "detailed": """Comparison matrix:
| Statement | Programming Equivalent | Action on Loop Execution |
| :--- | :--- | :--- |
| `LEAVE label` | `break` | Immediately terminates the loop and jumps to statements after `END LOOP` |
| `ITERATE label` | `continue` | Aborts current iteration and re-evaluates the loop condition for the next pass |""",
        "sql": """SELECT 'LEAVE = break, ITERATE = continue' AS keyword_comparison;""",
        "output": """+----------------------------------+
| keyword_comparison               |
+----------------------------------+
| LEAVE = break, ITERATE = continue|
+----------------------------------+
1 row in set (0.00 sec)"""
    },
    61: {
        "direct": "Assign labels to loops by placing an identifier followed by a colon before the loop keyword (`loop_label: WHILE ...`), and optionally repeating the identifier after the closing keyword (`END WHILE loop_label;`).",
        "detailed": """Syntax template:
```sql
my_outer_loop: WHILE cond1 DO
    my_inner_loop: LOOP
        IF exit_all THEN
            LEAVE my_outer_loop; -- Can break out of outer loop from inside inner loop!
        END IF;
    END LOOP my_inner_loop;
END WHILE my_outer_loop;
```
Labels allow nested loops to target specific outer loop levels with `LEAVE` and `ITERATE`.""",
        "sql": """-- Labeled nested loop demonstration
DROP PROCEDURE IF EXISTS sp_labeled_loops;
DELIMITER //
CREATE PROCEDURE sp_labeled_loops(OUT p_out INT)
BEGIN
    DECLARE x INT DEFAULT 0;
    outer_loop: LOOP
        SET x = x + 10;
        LEAVE outer_loop;
    END LOOP outer_loop;
    SET p_out = x;
END //
DELIMITER ;
CALL sp_labeled_loops(@test_x);
SELECT @test_x;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------+
| @test_x |
+---------+
|      10 |
+---------+
1 row in set (0.00 sec)"""
    },
    62: {
        "direct": "Exit a loop when a condition is satisfied by checking the condition with an `IF` statement and executing `LEAVE label;` inside the `IF` block.",
        "detailed": """Pattern:
```sql
loop_mark: LOOP
    -- Logic
    IF condition_met THEN
        LEAVE loop_mark;
    END IF;
END LOOP loop_mark;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_exit_condition;
DELIMITER //
CREATE PROCEDURE sp_exit_condition(OUT p_final INT)
BEGIN
    DECLARE i INT DEFAULT 1;
    exit_loop: LOOP
        IF i = 7 THEN
            LEAVE exit_loop;
        END IF;
        SET i = i + 1;
    END LOOP exit_loop;
    SET p_final = i;
END //
DELIMITER ;

CALL sp_exit_condition(@result_seven);
SELECT @result_seven;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------------+
| @result_seven |
+---------------+
|             7 |
+---------------+
1 row in set (0.00 sec)"""
    },
    63: {
        "direct": "Skip the current iteration and continue with the next iteration by evaluating a condition inside an `IF` block and executing `ITERATE label;`.",
        "detailed": """Pattern:
```sql
my_while: WHILE i < 10 DO
    SET i = i + 1;
    IF i % 2 = 0 THEN
        ITERATE my_while; -- Skips even numbers
    END IF;
    -- Process odd numbers only
END WHILE my_while;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_skip_iter;
DELIMITER //
CREATE PROCEDURE sp_skip_iter(OUT p_odd_count INT)
BEGIN
    DECLARE i INT DEFAULT 0;
    SET p_odd_count = 0;
    iter_while: WHILE i < 5 DO
        SET i = i + 1;
        IF i % 2 = 0 THEN
            ITERATE iter_while;
        END IF;
        SET p_odd_count = p_odd_count + 1;
    END WHILE iter_while;
END //
DELIMITER ;

CALL sp_skip_iter(@odds);
SELECT @odds;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+-------+
| @odds |
+-------+
|     3 |
+-------+
1 row in set (0.00 sec)"""
    },
    64: {
        "direct": "Write a stored procedure to print numbers from 1 to 10 by declaring a counter `DECLARE i INT DEFAULT 1;` and a string accumulator, looping `WHILE i <= 10 DO`, appending `i` to the string, incrementing `i`, and selecting the result string upon completion.",
        "detailed": """Implementation:
```sql
CREATE PROCEDURE sp_print_1_to_10()
BEGIN
    DECLARE i INT DEFAULT 1;
    DECLARE res VARCHAR(100) DEFAULT '';
    WHILE i <= 10 DO
        SET res = CONCAT(res, i, IF(i < 10, ', ', ''));
        SET i = i + 1;
    END WHILE;
    SELECT res AS numbers_1_to_10;
END;
```""",
        "sql": """DROP PROCEDURE IF EXISTS sp_print_1_to_10;
DELIMITER //
CREATE PROCEDURE sp_print_1_to_10()
BEGIN
    DECLARE i INT DEFAULT 1;
    DECLARE v_result VARCHAR(100) DEFAULT '';
    WHILE i <= 10 DO
        SET v_result = CONCAT(v_result, i, IF(i < 10, ', ', ''));
        SET i = i + 1;
    END WHILE;
    SELECT v_result AS printed_numbers;
END //
DELIMITER ;

CALL sp_print_1_to_10();""",
        "output": """+------------------------------------+
| printed_numbers                    |
+------------------------------------+
| 1, 2, 3, 4, 5, 6, 7, 8, 9, 10      |
+------------------------------------+
1 row in set (0.00 sec)

Query OK, 0 rows affected (0.00 sec)"""
    },
    65: {
        "direct": "Calculate the factorial of a number using a stored procedure by initializing a result variable to 1, running a `WHILE` loop from the input number down to 2 multiplying `SET p_fact = p_fact * n;`, and returning the final product.",
        "detailed": """Mathematical formulation:
`n! = n × (n - 1) × ... × 1` with `0! = 1`.
Implementation handles edge cases (0 and 1 return 1, negative returns NULL or error).""",
        "sql": """DROP PROCEDURE IF EXISTS sp_factorial;
DELIMITER //
CREATE PROCEDURE sp_factorial(IN p_num INT, OUT p_result BIGINT)
BEGIN
    DECLARE i INT;
    IF p_num < 0 THEN
        SET p_result = NULL;
    ELSEIF p_num IN (0, 1) THEN
        SET p_result = 1;
    ELSE
        SET p_result = 1;
        SET i = p_num;
        WHILE i > 1 DO
            SET p_result = p_result * i;
            SET i = i - 1;
        END WHILE;
    END IF;
END //
DELIMITER ;

CALL sp_factorial(5, @fact_5);
SELECT @fact_5;""",
        "output": """Query OK, 0 rows affected (0.00 sec)

+---------+
| @fact_5 |
+---------+
|     120 |
+---------+
1 row in set (0.00 sec)"""
    }
}
