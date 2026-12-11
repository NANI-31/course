# **Topic 30: MySQL Stored Procedures — Interview Answers & Explanations**

---

### **Q1: What is a stored procedure in MySQL, and what architectural advantages does it offer over client-side application queries?**
**Direct Answer:**  
A stored procedure is a compiled set of SQL statements and procedural logic stored directly on the database server. It provides three primary architectural advantages: **reduced network traffic** (a single call executes multi-step logic), **centralized business rules** (consistent logic across multiple applications), and **enhanced security** (users can be granted `EXECUTE` privileges on procedures without direct table access).

**Detailed Technical Explanation:**  
In traditional application architectures, complex business workflows require multiple network round-trips: the application queries a balance, performs conditional checks in Python or Java, updates a row, and writes an audit log. 

A stored procedure bundles these operations into a single server-side routine:
1. **Network Efficiency**: The client issues `CALL ProcessOrder(501, 120.00)`—one network request.
2. **Pre-Parsed Execution**: The query parsing and compilation are performed once and cached in the server's thread memory.
3. **Strict Abstraction**: Applications interact with procedural API contracts, shielding client code from underlying table schema migrations.

---

### **Q2: Why is the `DELIMITER` command necessary when defining stored procedures via the MySQL command-line client?**
**Direct Answer:**  
The MySQL client treats the semicolon (`;`) as the default statement terminator. Because a stored procedure body contains multiple internal SQL statements that each end with `;`, the `DELIMITER` command temporarily redefines the client's termination character (e.g., to `//` or `$$`) so the entire routine definition is submitted to the server as a single compilation unit.

**Detailed Technical Explanation:**  
```sql
-- Without DELIMITER, MySQL client stops reading at line 4:
CREATE PROCEDURE Test()
BEGIN
    SELECT 1; -- Client thinks CREATE statement ends here! -> Syntax Error!
END;

-- With DELIMITER //:
DELIMITER //

CREATE PROCEDURE Test()
BEGIN
    SELECT 1; -- Internal semicolon is preserved!
    SELECT 2;
END //        -- Client compiles the entire procedure here

DELIMITER ;   -- Restores default semicolon delimiter
```

---

### **Q3: Where does MySQL store the metadata and compiled bytecode of stored routines?**
**Direct Answer:**  
In MySQL 8.0 and 8.4, stored procedure metadata and definitions are stored in the internal **Data Dictionary** (`mysql.routines` system table) and exposed via `information_schema.routines` and `performance_schema.events_statements_summary_by_program`.

**Detailed Technical Explanation:**  
Prior to MySQL 8.0, routine metadata was kept in the MyISAM table `mysql.proc`. In MySQL 8.4, all metadata resides in transactional InnoDB data dictionary tables. 
When a thread calls a stored procedure, MySQL loads its parsed internal parse tree into the session's **Stored Program Memory Cache** (`sp_cache`), reusing execution plans across invocations within that connection thread.

---

### **Q4: What administrative privileges (`CREATE ROUTINE`, `ALTER ROUTINE`, `EXECUTE`) are required to manage and invoke stored procedures?**
**Direct Answer:**  
- **`CREATE ROUTINE`**: Required to create new stored procedures or functions.
- **`ALTER ROUTINE`**: Required to alter characteristics or drop existing procedures.
- **`EXECUTE`**: Required to invoke a procedure using `CALL`. (By default, MySQL automatically grants `ALTER ROUTINE` and `EXECUTE` to the routine's creator).

**Detailed Technical Explanation:**  
```sql
-- Granting execution access on a specific procedure to an application user:
GRANT EXECUTE ON PROCEDURE course_db.ProcessPayment TO 'app_user'@'%';

-- Revoking direct table access while retaining procedure execution:
REVOKE ALL PRIVILEGES ON course_db.accounts FROM 'app_user'@'%';
-- 'app_user' cannot run SELECT or UPDATE on 'accounts', but CAN run ProcessPayment!
```

---

### **Q5: How do you inspect the definition and characteristics of an existing procedure using `SHOW CREATE PROCEDURE` and `information_schema.routines`?**
**Direct Answer:**  
Use `SHOW CREATE PROCEDURE procedure_name\G` to retrieve the exact SQL creation DDL, or query the `information_schema.routines` catalog view for structured attributes like parameter definitions, creation timestamps, and deterministic flags.

**Detailed Technical Explanation:**  
```sql
-- 1. Inspect complete DDL definition
SHOW CREATE PROCEDURE course_db.GetDepartmentMetrics\G

-- 2. Query structured metadata catalog
SELECT 
    ROUTINE_NAME, 
    ROUTINE_TYPE, 
    DEFINER, 
    CREATED, 
    LAST_ALTERED, 
    SECURITY_TYPE, 
    ROUTINE_DEFINITION 
FROM information_schema.routines 
WHERE ROUTINE_SCHEMA = 'course_db' AND ROUTINE_NAME = 'GetDepartmentMetrics';
```

---

### **Q6: What is the difference between `SQL SECURITY DEFINER` and `SQL SECURITY INVOKER` on a stored procedure?**
**Direct Answer:**  
- **`DEFINER` (Default)**: The procedure executes with the database privileges of the user who **created** (defined) it, regardless of who invokes it.
- **`INVOKER`**: The procedure executes strictly with the database privileges of the user who **calls** (invokes) it.

**Detailed Technical Explanation:**  
- **`DEFINER` Pattern (Privilege Elevation)**: An administrator (`root`) creates a procedure modifying sensitive `salaries`. An unprivileged user `reporting_user` (who has zero `SELECT` privileges on `employees`) is granted `EXECUTE`. When `reporting_user` calls the procedure, it succeeds because it runs with `root` privileges.
- **`INVOKER` Pattern (Least Privilege)**: If configured with `SQL SECURITY INVOKER`, the procedure checks `reporting_user`'s actual privileges at runtime. If `reporting_user` lacks `SELECT` on `employees`, the call aborts with `ERROR 1142 (42000): SELECT command denied to user`.

---

### **Q7: Explain the operational differences between `IN`, `OUT`, and `INOUT` parameters in stored procedures.**
**Direct Answer:**  
- **`IN`**: Passes a read-only value from caller to procedure; internal modifications do not affect caller variables.
- **`OUT`**: Passes an uninitialized reference (starts as `NULL`) to return a computed value back to the caller's session variable.
- **`INOUT`**: Passes an initialized session variable that the procedure can read, modify, and overwrite back into the caller's session.

**Detailed Technical Explanation:**  
| Parameter Mode | Passed From | Can Be Initialized by Caller? | Overwrites Caller Variable? | Allowed Caller Input |
| :--- | :--- | :--- | :--- | :--- |
| **`IN`** | Caller -> Proc | **Yes** | **No** | Constant literal, variable, expression |
| **`OUT`** | Proc -> Caller | **No** (Starts as `NULL`) | **Yes** | **User Session Variable only** (`@var`) |
| **`INOUT`** | Both | **Yes** | **Yes** | **User Session Variable only** (`@var`) |

---

### **Q8: Why does passing a literal value or arithmetic expression to an `OUT` parameter fail with Error 1414?**
**Direct Answer:**  
Because an `OUT` parameter represents an assignment destination (l-value) where MySQL writes the procedure's output upon return. A literal constant (e.g., `100`) or expression (`50 + 25`) has no mutable memory address in the caller's session, triggering `ERROR 1414 (42000)`.

**Detailed Technical Explanation:**  
```sql
-- Fails with ERROR 1414:
CALL GetMetrics(1, 0); 

-- Output:
-- ERROR 1414 (42000): OUT or INOUT argument 2 for routine is not a variable

-- Must supply an allocatable user variable:
CALL GetMetrics(1, @output_result);
```

---

### **Q9: What initial value does an `OUT` parameter hold when execution enters the procedure body?**
**Direct Answer:**  
An `OUT` parameter **always initializes to `NULL`** when execution enters the procedure body, regardless of whether the caller's variable held a prior value before the `CALL`.

**Detailed Technical Explanation:**  
```sql
SET @my_var = 500;

DELIMITER //
CREATE PROCEDURE TestOut(OUT p_val INT)
BEGIN
    -- Even though @my_var was 500, p_val IS NULL here!
    IF p_val IS NULL THEN
        SET p_val = 1;
    END IF;
END //
DELIMITER ;

CALL TestOut(@my_var);
SELECT @my_var; -- Returns 1 (Prior value 500 was discarded upon entering the routine!)
```
If a procedure needs to read the incoming value, it must use `INOUT`.

---

### **Q10: What is "parameter name shadowing", and why can naming a parameter after an existing table column cause catastrophic accidental data deletion?**
**Direct Answer:**  
Parameter name shadowing occurs when a procedure parameter shares the exact same name as a table column. MySQL's identifier resolution rules prioritize local parameter names over column names inside routine SQL statements, turning predicates like `WHERE emp_id = emp_id` into tautologies (`TRUE = TRUE`) that affect every row in the table.

**Detailed Technical Explanation:**  
```sql
-- CATASTROPHIC BUG: Parameter named 'emp_id' shadows column 'emp_id'
CREATE PROCEDURE RemoveStaff(IN emp_id INT)
BEGIN
    -- MySQL evaluates 'emp_id = emp_id' as 'parameter = parameter' (Always TRUE!)
    -- Result: DELETES ALL EMPLOYEES IN THE ENTIRE TABLE!
    DELETE FROM employees WHERE emp_id = emp_id;
END;

-- BEST PRACTICE: Always prefix routine parameters with 'p_' and variables with 'v_'
CREATE PROCEDURE RemoveStaff(IN p_emp_id INT)
BEGIN
    DELETE FROM employees WHERE emp_id = p_emp_id;
END;
```

---

### **Q11: How do session user variables (`@variable`) interact with `OUT` and `INOUT` parameters during procedure calls?**
**Direct Answer:**  
Session user variables (prefixed with `@`) live in the client's connection memory. When passed into an `OUT` or `INOUT` parameter, MySQL binds the parameter to that session variable name; when the procedure executes `SET p_out = val` or `SELECT INTO p_out`, the engine updates the session variable upon routine return.

**Detailed Technical Explanation:**  
User variables are loosely typed and session-scoped:
```sql
CALL GetDepartmentMetrics(1, @count, @payroll, @average);
-- Variables @count, @payroll, and @average persist across statements in this session
SELECT @count, @payroll, @average;
```

---

### **Q12: How does the procedural `CASE` statement differ from the expression `CASE` used inside a `SELECT` statement?**
**Direct Answer:**  
An expression `CASE` (used in `SELECT` or `SET`) evaluates expressions and **returns a scalar value**, ending with `END`. A procedural `CASE` statement (used inside routine blocks) directs **execution control flow** to execute statements, ending with `END CASE;`.

**Detailed Technical Explanation:**  
```sql
-- 1. Expression CASE (returns a value):
SELECT emp_id, CASE WHEN salary > 100000 THEN 'High' ELSE 'Low' END AS bracket FROM employees;

-- 2. Procedural CASE (executes statements):
CASE
    WHEN v_score >= 90 THEN
        UPDATE employees SET rating = 'A' WHERE emp_id = v_id;
    WHEN v_score >= 70 THEN
        UPDATE employees SET rating = 'B' WHERE emp_id = v_id;
    ELSE
        UPDATE employees SET rating = 'C' WHERE emp_id = v_id;
END CASE;
```

---

### **Q13: What happens at runtime if a procedural `CASE` statement evaluates a value with no matching `WHEN` clause and no `ELSE` clause?**
**Direct Answer:**  
MySQL throws a fatal runtime exception: **`ERROR 1339 (20000): Case not found for CASE statement`**, causing the procedure execution to fail and abort (unless trapped by an error handler).

**Detailed Technical Explanation:**  
While expression `CASE` returns `NULL` when no match occurs, procedural `CASE` considers an unhandled branch a logic violation. Production best practice dictates **always providing an `ELSE` clause** in procedural `CASE` statements to act as a defensive fallback.

---

### **Q14: Compare the execution mechanics, evaluation timing, and minimum execution counts of `WHILE`, `REPEAT`, and `LOOP` constructs.**
**Direct Answer:**  
- **`WHILE`**: Pre-test loop; checks condition *before* iteration; executes while condition is **TRUE**; minimum executions = **0**.
- **`REPEAT`**: Post-test loop; checks condition *after* iteration; executes while condition is **FALSE** (terminates when **TRUE**); minimum executions = **1**.
- **`LOOP`**: Unconditional loop; executes indefinitely until an explicit **`LEAVE`** statement breaks out.

**Detailed Technical Explanation:**  
| Loop Type | Evaluation Point | Continuation Rule | Termination Rule | Minimum Iterations |
| :--- | :--- | :--- | :--- | :--- |
| **`WHILE`** | Top (Pre-test) | While condition is `TRUE` | Condition is `FALSE` / `NULL` | 0 |
| **`REPEAT`** | Bottom (Post-test) | While condition is `FALSE` | Condition becomes `TRUE` | 1 |
| **`LOOP`** | Manual | Unconditional | Explicit `LEAVE label;` | 1 |

---

### **Q15: Explain how `LEAVE` and `ITERATE` control loop execution, and how labels enable breaking out of nested loops.**
**Direct Answer:**  
- **`LEAVE label;`**: Immediately terminates the execution of the labeled compound statement or loop (equivalent to `break` in C/Java).
- **`ITERATE label;`**: Aborts the remainder of the current loop iteration and jumps immediately to the next iteration (equivalent to `continue`).

**Detailed Technical Explanation:**  
Labels can be applied to `BEGIN ... END`, `WHILE`, `REPEAT`, or `LOOP` blocks. In nested loops, `LEAVE` allows breaking directly out of the outer parent loop:
```sql
outer_loop: LOOP
    -- ...
    inner_loop: LOOP
        IF v_fatal_error THEN
            LEAVE outer_loop; -- Breaks OUT of both inner and outer loops in one jump!
        END IF;
    END LOOP inner_loop;
END LOOP outer_loop;
```

---

### **Q16: How does lexical variable scoping work across nested `BEGIN ... END` compound blocks?**
**Direct Answer:**  
Variables declared with `DECLARE` in an outer `BEGIN ... END` block are visible to all nested inner blocks. Variables declared inside an inner block are local to that inner block and are destroyed when the inner block terminates. If an inner variable shares the same name as an outer variable, it **shadows** the outer variable within the inner block.

**Detailed Technical Explanation:**  
```sql
outer_block: BEGIN
    DECLARE v_val INT DEFAULT 10;
    
    inner_block: BEGIN
        DECLARE v_val INT DEFAULT 50; -- Shadows outer v_val
        SELECT v_val;                 -- Returns 50
    END inner_block;
    
    SELECT v_val;                     -- Returns 10 (outer variable unaffected)
END outer_block;
```

---

### **Q17: What is the mandatory declaration sequence inside a MySQL `BEGIN ... END` block (Variables, Cursors, Handlers), and what error occurs if it is violated?**
**Direct Answer:**  
Declarations must appear in strict order at the very beginning of the block:
1. **Local Variables and Conditions** (`DECLARE var ...; DECLARE cond CONDITION ...;`)
2. **Cursors** (`DECLARE cur CURSOR ...;`)
3. **Handlers** (`DECLARE ... HANDLER ...;`)  
Violating this sequence raises **`ERROR 1337 (42000): Variable or condition declaration after cursor or handler declaration`**.

---

### **Q18: What is the difference between local variables declared with `DECLARE` and session user variables prefixed with `@`?**
**Direct Answer:**  
- **Local Variables (`DECLARE`)**: Strictly typed (e.g., `INT`, `VARCHAR(100)`), scoped exclusively to the compound `BEGIN ... END` block in which they are declared, and deallocated automatically upon block exit.
- **Session User Variables (`@var`)**: Loosely typed, connection-scoped (accessible anywhere in the current session across multiple queries and procedures), and persist until the client disconnects.

---

### **Q19: How does `SELECT ... INTO` assign values to local variables, and what error occurs if the query returns multiple rows or zero rows?**
**Direct Answer:**  
`SELECT col1, col2 INTO var1, var2 FROM ...` assigns query column values to declared local variables. If the query returns **more than one row**, MySQL throws **`ERROR 1172 (42000): Result consisted of more than one row`**. If it returns **zero rows**, MySQL triggers a **`NOT FOUND` condition (Error 1329 / SQLSTATE 02000)**.

**Detailed Technical Explanation:**  
To prevent unexpected crashes:
- When zero rows are possible: declare a `CONTINUE HANDLER FOR NOT FOUND`.
- When multiple rows are possible: use `LIMIT 1` or a **Cursor**.

---

### **Q20: What is the default value of a local variable declared without an explicit `DEFAULT` clause?**
**Direct Answer:**  
A local variable declared without an explicit `DEFAULT` clause defaults to **`NULL`**.

**Detailed Technical Explanation:**  
`DECLARE v_count INT;` initializes `v_count` to `NULL`. Performing arithmetic operations without setting an initial value (e.g., `SET v_count = v_count + 1;`) results in `NULL + 1 = NULL`. Always initialize counters explicitly: `DECLARE v_count INT DEFAULT 0;`.

---

### **Q21: What is a database cursor, and what is the difference between a cursor in MySQL and set-based SQL operations?**
**Direct Answer:**  
A cursor is a procedural database construct that allows an application to iterate through query results row-by-row. While set-based SQL processes entire datasets concurrently via relational algebra and vectorization, a cursor evaluates imperative procedural statements on individual tuples sequentially.

---

### **Q22: Walk through the four lifecycle states of a MySQL cursor: `DECLARE`, `OPEN`, `FETCH`, `CLOSE`.**
**Direct Answer:**  
1. **`DECLARE cur CURSOR FOR SELECT ...`**: Defines the cursor's query specification (does not execute).
2. **`OPEN cur`**: Executes the query, evaluates the result set, and initializes the cursor pointer.
3. **`FETCH cur INTO var1, var2`**: Retrieves the current row into variables and advances the pointer to the next row.
4. **`CLOSE cur`**: Releases cursor memory and deallocates the temporary result set.

---

### **Q23: Are MySQL cursors read-only, forward-only, or scrollable/updatable?**
**Direct Answer:**  
MySQL stored routine cursors are **Read-Only**, **Non-Scrollable (Forward-Only)**, and **Asensitive**:
- **Read-Only**: Cannot update rows through the cursor directly (must use separate `UPDATE` statements).
- **Forward-Only**: Can only move forward row-by-row with `FETCH`; cannot scroll backward or skip to arbitrary positions.
- **Asensitive**: The server may or may not create a temporary copy of the result set.

---

### **Q24: How does a `DECLARE CONTINUE HANDLER FOR NOT FOUND` cleanly terminate a cursor iteration loop?**
**Direct Answer:**  
When `FETCH` advances past the last row in the cursor, MySQL raises a `NOT FOUND` condition (SQLSTATE `02000`). The `CONTINUE HANDLER` intercepts this condition, sets a flag variable (`SET v_done = TRUE`), and permits execution to continue to an `IF v_done THEN LEAVE loop_label; END IF;` check that cleanly breaks out of the loop.

**Detailed Technical Explanation:**  
```sql
DECLARE v_done INT DEFAULT FALSE;
DECLARE cur CURSOR FOR SELECT id FROM employees;
DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = TRUE;

OPEN cur;
my_loop: LOOP
    FETCH cur INTO v_id;
    IF v_done THEN
        LEAVE my_loop; -- Clean exit when rows are exhausted!
    END IF;
    -- Process v_id...
END LOOP my_loop;
CLOSE cur;
```

---

### **Q25: Why is cursor-based row-by-agonizing-row (RBAR) processing considered an anti-pattern for large-scale data modifications?**
**Direct Answer:**  
Cursors process data iteratively in procedural memory, executing thousands of discrete statement interpretations that monopolize CPU cores, defeat database query optimizer parallelism, hold locks over prolonged time windows, and run orders of magnitude slower than native set-based SQL queries.

**Detailed Technical Explanation:**  
- **Cursor (RBAR)**: Updating 100,000 rows row-by-row in a cursor issues 100,000 separate `FETCH` operations and 100,000 individual `UPDATE` statements, taking minutes.
- **Set-Based**: `UPDATE employees SET salary = salary * 1.05 WHERE dept_id = 1;` executes in a single vectorized engine call, completing in milliseconds.

---

### **Q26: How do you implement robust transaction management and exception handling (`DECLARE EXIT HANDLER FOR SQLEXCEPTION`) inside a stored procedure?**
**Direct Answer:**  
Declare an `EXIT HANDLER FOR SQLEXCEPTION` at the start of the routine block that issues a `ROLLBACK` and optionally resignals the error. Inside the body, enclose statements between `START TRANSACTION` and `COMMIT`.

**Detailed Technical Explanation:**  
```sql
DELIMITER //
CREATE PROCEDURE SafeTransfer(IN p_from INT, IN p_to INT, IN p_amt DECIMAL(10,2))
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL; -- Passes error back to calling client
    END;

    START TRANSACTION;
    UPDATE accounts SET balance = balance - p_amt WHERE id = p_from;
    UPDATE accounts SET balance = balance + p_amt WHERE id = p_to;
    COMMIT;
END //
DELIMITER ;
```

---

### **Q27: How does `SIGNAL SQLSTATE '45000'` allow stored procedures to raise custom business exceptions?**
**Direct Answer:**  
`SIGNAL SQLSTATE '45000'` allows a procedure to throw a user-defined exception with a custom error message. SQLSTATE class `'45'` is reserved in standard SQL for unhandled user-defined exceptions.

**Detailed Technical Explanation:**  
```sql
IF p_amount <= 0 THEN
    SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Transfer error: Amount must be strictly positive',
            MYSQL_ERRNO = 3001;
END IF;
```
When triggered, execution halts immediately and the custom error message is returned to the client driver.

---

### **Q28: How do dynamic SQL and prepared statements (`PREPARE`, `EXECUTE`, `DEALLOCATE PREPARE`) function inside stored procedures?**
**Direct Answer:**  
Dynamic SQL constructs an SQL statement as a text string at runtime, prepares it into an executable plan using `PREPARE stmt FROM @string`, binds parameter variables and runs it via `EXECUTE stmt USING @params`, and deallocates memory with `DEALLOCATE PREPARE stmt`.

**Detailed Technical Explanation:**  
Stored procedures cannot accept column names or table names as standard routine parameters. Dynamic SQL circumvents this limitation:
```sql
SET @sql = CONCAT('SELECT * FROM employees ORDER BY ', p_col_name);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;
```

---

### **Q29: What are the security risks of constructing dynamic SQL with string concatenation inside stored procedures, and how are they mitigated?**
**Direct Answer:**  
Concatenating unsanitized user inputs into dynamic SQL creates severe **SQL Injection** vulnerabilities. It is mitigated by **whitelisting identifiers** (comparing table/column names against valid catalogs) and **using parameter markers (`?`)** with `EXECUTE ... USING` for all user-supplied data values.

**Detailed Technical Explanation:**  
- **Vulnerability**: If `p_input` contains `' OR '1'='1`, concatenating it compromises data.
- **Defense**:
  ```sql
  -- 1. Whitelist dynamic column names:
  IF p_sort NOT IN ('salary', 'hire_date') THEN SET p_sort = 'salary'; END IF;
  
  -- 2. Bind data values through parameterized placeholders:
  SET @sql = CONCAT('SELECT * FROM employees WHERE dept_id = ? ORDER BY ', p_sort);
  PREPARE stmt FROM @sql;
  EXECUTE stmt USING @dept_id;
  DEALLOCATE PREPARE stmt;
  ```

---

### **Q30: What are enterprise best practices for stored procedure versioning, schema migration, and CI/CD deployment?**
**Direct Answer:**  
Store procedure definitions as version-controlled `.sql` files in Git repositories, manage deployments through automated migration frameworks (e.g., Flyway, Liquibase), use idempotent DDL (`DROP PROCEDURE IF EXISTS` followed by `CREATE PROCEDURE`), and write unit tests using database test harnesses.

**Detailed Technical Explanation:**  
1. **Source of Truth**: Stored procedures must never be edited manually on production servers; the Git repository is the sole source of truth.
2. **Idempotent Migration Scripts**:
   ```sql
   DROP PROCEDURE IF EXISTS ProcessOrder;
   DELIMITER //
   CREATE PROCEDURE ProcessOrder(...)
   -- ...
   DELIMITER ;
   ```
3. **Repeatable Migrations**: Use tools like Flyway's `R__` repeatable migrations, which automatically reapply procedure definitions whenever their file checksum changes.
4. **CI/CD Integration**: Run automated regression test suites against containerized MySQL instances before deploying procedure changes to staging or production environments.
