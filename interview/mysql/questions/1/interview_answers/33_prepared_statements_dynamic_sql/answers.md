# **Topic 33: Prepared Statements, Dynamic SQL, and Routine Error Handling — Interview Answers & Explanations**

---

### **Q1: What is a Prepared Statement in MySQL, and how does its execution lifecycle differ from direct query execution?**
**Direct Answer:**  
A Prepared Statement is a database feature that decouples the SQL compilation and optimization phase from parameter binding and execution. In direct execution, the server must lex, parse, validate, optimize, and execute the query text on every call. In a prepared statement, the server parses and optimizes the query template once during `PREPARE`, creating an internal statement handle; subsequent `EXECUTE` commands supply parameter values directly to the pre-compiled template, saving parsing overhead and eliminating injection risks.

**Detailed Technical Explanation:**  
The execution lifecycle consists of three distinct phases:
1. **Prepare Phase (`PREPARE stmt FROM '...'`)**: The SQL text template with `?` parameter placeholders is sent to the MySQL parser. The server verifies syntax, validates table and column privileges, builds an Abstract Syntax Tree (AST), and assigns an integer Statement ID.
2. **Execute Phase (`EXECUTE stmt USING @param1, ...`)**: The client passes only the Statement ID and raw parameter binary data. The server binds values directly to the AST leaf nodes, executes the query plan, and streams the result set.
3. **Deallocate Phase (`DEALLOCATE PREPARE stmt`)**: The server frees the cached AST, statement metadata, and associated memory structures from the session's memory pool.

```sql
PREPARE stmt_emp FROM 'SELECT employee_id, first_name, salary FROM course_db.employees WHERE department_id = ?';
SET @dept = 1;
EXECUTE stmt_emp USING @dept;
DEALLOCATE PREPARE stmt_emp;
```

---

### **Q2: Explain the two-phase execution protocol (`PREPARE` and `EXECUTE`) and the role of `DEALLOCATE PREPARE`.**
**Direct Answer:**  
`PREPARE` transmits the parameterized SQL string to the server for syntactic and semantic verification, creating a session-scoped compiled statement object. `EXECUTE` invokes that pre-compiled object by supplying the required runtime parameter values. `DEALLOCATE PREPARE` terminates the statement object, freeing memory allocations on the server and preventing session memory leaks.

**Detailed Technical Explanation:**  
When `PREPARE` is executed, MySQL allocates memory for the statement structure inside the connection thread's memory arena. If a connection repeatedly executes `PREPARE` in a loop without running `DEALLOCATE PREPARE`, the session accumulates allocated statement handles until it exhausts memory or hits `max_prepared_stmt_count`. `DEALLOCATE PREPARE` immediately de-registers the handle and releases the allocated parse tree. If not explicitly deallocated, all prepared statements in a session are automatically freed when the database connection terminates.

---

### **Q3: What is the difference between client-side prepared statement emulation (e.g. PDO/JDBC text protocol) and true server-side prepared statements (Binary Protocol)?**
**Direct Answer:**  
Client-side emulation formats parameterized queries locally by quoting and concatenating parameters into a standard text SQL string before transmitting it over the network via the regular Text Protocol. True server-side prepared statements transmit the SQL template once, and subsequently transmit parameters in native binary formats via the MySQL Binary Protocol (COM_STMT_PREPARE, COM_STMT_EXECUTE), completely bypassing string formatting and client-side escaping.

**Detailed Technical Explanation:**  
| Dimension | Client-Side Emulation (Text Protocol) | True Server-Side (Binary Protocol) |
| :--- | :--- | :--- |
| **Network Messages** | 1 round-trip per execution (full text query sent each time). | 1 round-trip to PREPARE, 1 round-trip per EXECUTE with compact binary data. |
| **Data Serialization** | Integers, floats, dates converted to ASCII text strings. | Data transferred in native binary memory representations. |
| **Server Parsing** | Server must parse and optimize the full query on every execution. | Server parses query structure once; reuses handle on execute. |
| **Injection Safety** | Relies on client library string escaping correctness. | Guaranteed by architectural separation of code and data AST nodes. |
| **Driver Configuration** | `PDO::ATTR_EMULATE_PREPARES => true` (PHP default). | `PDO::ATTR_EMULATE_PREPARES => false`, `useServerPrepStmts=true` (JDBC). |

---

### **Q4: What parameter placeholder symbol is supported in MySQL prepared statements, and how are parameters bound via `USING`?**
**Direct Answer:**  
MySQL prepared statements strictly support the positional question mark (`?`) placeholder. Named placeholders (such as `:dept_id` or `@param`) are not supported natively at the MySQL engine level. Parameters are bound during execution using the `USING` clause followed by comma-separated session user variables (`EXECUTE stmt USING @var1, @var2`).

**Detailed Technical Explanation:**  
In SQL-level prepared statements, parameters must be stored in session variables (`@variable_name`) before calling `EXECUTE`. Procedural local variables declared with `DECLARE` cannot be passed directly into the `USING` clause; they must first be assigned to session user variables.

```sql
SET @min_sal = 60000.00;
SET @dept_id = 2;

PREPARE stmt_filter FROM 
  'SELECT employee_id, first_name, salary 
   FROM course_db.employees 
   WHERE salary >= ? AND department_id = ?';

EXECUTE stmt_filter USING @min_sal, @dept_id;
DEALLOCATE PREPARE stmt_filter;
```

---

### **Q5: How does MySQL manage the scope and lifetime of a prepared statement? Can a prepared statement be shared across database sessions?**
**Direct Answer:**  
**No.** Prepared statements in MySQL are strictly **session-scoped**. A prepared statement created in Connection A is completely invisible and inaccessible to Connection B. When a connection terminates or resets, all prepared statements associated with that session are automatically destroyed and their memory is reclaimed.

**Detailed Technical Explanation:**  
Prepared statements exist in the connection-specific thread memory context. Because statement identifiers are local strings (or integer IDs in the binary protocol), two concurrent sessions can both create a prepared statement named `stmt_find` without any naming collision. Furthermore, when connection pools reuse physical connections, failure to deallocate prepared statements can lead to statement handle leaks or "Prepared statement already exists" errors unless the connection pool explicitly issues `mysql_reset_connection()` or deallocates statements upon returning connections to the pool.

---

### **Q6: What system variable limits the maximum number of simultaneous prepared statements server-wide, and what error occurs if this limit is breached?**
**Direct Answer:**  
The global system variable **`max_prepared_stmt_count`** controls the maximum number of prepared statements that can exist simultaneously across all active sessions on the MySQL server (default is 16,382; range is 0 to 4,194,304). If the limit is exceeded, any subsequent `PREPARE` statement fails with **`ERROR 1461 (42000): Can't create more than max_prepared_stmt_count statements`**.

**Detailed Technical Explanation:**  
This threshold protects the MySQL server from denial-of-service (DoS) conditions caused by buggy application connection pools that continuously create prepared statements without deallocating them.
```sql
-- Check current server limit and current active count:
SHOW GLOBAL VARIABLES LIKE 'max_prepared_stmt_count';
SHOW GLOBAL STATUS LIKE 'Prepared_stmt_count';
```
If an application leaks prepared statements, the server reaches this cap and rejects all new prepared queries across the entire database instance, causing widespread application outages.

---

### **Q7: What computational stages (lexing, parsing, semantic resolution, optimization) are saved when executing a prepared statement multiple times?**
**Direct Answer:**  
Executing a prepared statement multiple times saves the lexical analysis (tokenization) and syntactic parsing (grammar tree generation) phases. The query structure and column references are verified once. On subsequent executions, MySQL only evaluates the bound parameter values and passes them to the query execution plan, eliminating repetitive parsing CPU cycles.

**Detailed Technical Explanation:**  
When an application executes the same complex query 10,000 times in a batch job:
- **Direct SQL Execution**: 10,000 tokenizations + 10,000 parse tree constructions + 10,000 privilege validations + 10,000 optimization passes.
- **Prepared Statement Execution**: 1 tokenization + 1 parse tree construction + 1 privilege validation + 10,000 parameter evaluations and plan executions.
For high-throughput, microsecond-critical OLTP workloads, saving parsing overhead can reduce CPU consumption by 10% to 25%.

---

### **Q8: Does MySQL 8.4 globally cache query execution plans for prepared statements across multiple sessions? Explain how plan optimization behaves with varying parameter values.**
**Direct Answer:**  
**No.** MySQL does **not** maintain a global execution plan cache (unlike Oracle or SQL Server). Prepared statement handles and their parsed representations are connection-local. In MySQL 8.4, the Cost-Based Optimizer (CBO) re-evaluates index selectivity and parameter cardinality during `EXECUTE` when range scans or index lookups depend on the specific parameter values supplied, ensuring that parameter skew does not result in a suboptimal cached plan.

**Detailed Technical Explanation:**  
If a query uses `WHERE status = ?`, and `status = 'COMPLETED'` matches 99% of rows while `status = 'PENDING'` matches 0.01% of rows:
- If MySQL locked in a single plan at `PREPARE` time, it might choose a full table scan or an index scan that performs terribly when the parameter changes.
- Instead, MySQL performs parameter-dependent optimization during `EXECUTE` to select between an index range scan and a table scan based on the actual parameter value supplied, avoiding the classic "parameter sniffing" bugs common in other database systems.

---

### **Q9: In what scenarios does using prepared statements introduce higher latency or overhead compared to single one-off direct executions?**
**Direct Answer:**  
For single-execution, one-off queries, a prepared statement introduces higher latency because it requires **two round trips** across the network (`COM_STMT_PREPARE` followed by `COM_STMT_EXECUTE`) plus a third if explicitly deallocated (`COM_STMT_CLOSE`), compared to a **single round trip** (`COM_QUERY`) for direct text execution.

**Detailed Technical Explanation:**  
If network round-trip time (RTT) between the application server and MySQL database is 2 milliseconds:
- **Direct Query**: 1 RTT = 2 ms total latency.
- **Prepared Query (Executed Once)**: 2 RTTs (Prepare + Execute) = 4 ms total latency (100% latency penalty).
Prepared statements deliver net performance benefits only when the prepared handle is retained and executed **multiple times** across the lifetime of the connection, or when the security guarantees of parameterization are mandatory.

---

### **Q10: How does the Binary Client/Server Protocol optimize network bandwidth and serialization overhead for numeric and temporal data types?**
**Direct Answer:**  
The MySQL Binary Protocol transmits data in native machine memory layouts rather than formatted ASCII strings. For example, a 4-byte `INT` is transmitted as exactly 4 binary bytes rather than an ASCII string of up to 11 bytes (e.g., `-2147483648`). Similarly, `DATETIME` and `DOUBLE` values are sent in compact binary structures, reducing network payload size and eliminating ASCII-to-binary string parsing on both client and server.

**Detailed Technical Explanation:**  
In the classical Text Protocol:
- The integer `123456789` is serialized as 9 ASCII bytes: `0x31 0x32 0x33 0x34 0x35 0x36 0x37 0x38 0x39`.
- In the Binary Protocol: The integer is packed into 4 bytes: `0x15 0xCD 0x5B 0x07`.
Furthermore, `NULL` values in the binary protocol are represented compactly using a bitmask header rather than explicit strings, significantly reducing network serialization overhead for wide tables with nullable columns.

---

### **Q11: How do you monitor prepared statement utilization and server-wide statement counts using `SHOW GLOBAL STATUS`?**
**Direct Answer:**  
Prepared statement metrics can be inspected using `SHOW GLOBAL STATUS LIKE '%prepared_stmt%'` or by querying `performance_schema.global_status`. Key metrics include `Prepared_stmt_count` (currently open statements), `Com_stmt_prepare` (total prepared), `Com_stmt_execute` (total executed), and `Com_stmt_close` (total deallocated).

**Detailed Technical Explanation:**  
```sql
SHOW GLOBAL STATUS WHERE Variable_name IN (
  'Prepared_stmt_count',
  'Com_stmt_prepare',
  'Com_stmt_execute',
  'Com_stmt_close'
);
```
**Diagnostic Insights:**
- If `Prepared_stmt_count` continually increases over time, the application has a prepared statement resource leak.
- If `Com_stmt_execute / Com_stmt_prepare` is approximately `1.0`, the application is preparing queries and executing them only once, incurring unnecessary network round-trips. In healthy OLTP systems reusing prepared statements, this ratio is typically `> 10.0`.

---

### **Q12: Why do prepared statement parameter placeholders (`?`) mathematically eliminate SQL injection vulnerabilities?**
**Direct Answer:**  
Parameter placeholders separate the SQL **code (Abstract Syntax Tree structure)** from the runtime **data (literal values)**. The SQL parser builds the complete grammatical execution tree during `PREPARE` before parameters are ever provided. When parameter values arrive during `EXECUTE`, the database engine treats them exclusively as literal scalar data operands inside existing leaf nodes; parameter bytes cannot alter the grammar tree, inject new operators, or break out of string boundaries.

**Detailed Technical Explanation:**  
Consider an injection payload: `' OR '1'='1`.
- **String Concatenation**: `SELECT * FROM users WHERE username = '' OR '1'='1'` alters the AST, adding an `OR` binary operator node that evaluates to true for all rows.
- **Prepared Statement**: `SELECT * FROM users WHERE username = ?`. The AST is compiled with a single equality condition node comparing `username` to a parameter value. When `' OR '1'='1'` is bound, MySQL literally searches for a user whose username is the exact 12-character string `' OR '1'='1`. No grammatical mutation is possible.

---

### **Q13: What is the fundamental boundary between SQL commands (grammar/syntax) and literal data values during statement compilation?**
**Direct Answer:**  
The SQL compilation pipeline strictly distinguishes between **syntactic tokens** (keywords, identifiers, operators, clause delimiters) and **data literals** (numbers, strings, booleans, dates). Syntactic tokens dictate the structure of the AST and execution plan; data literals simply provide evaluation inputs to leaf expressions. Parameter placeholders (`?`) are permitted **strictly** in positions where a literal value is expected.

**Detailed Technical Explanation:**  
The SQL engine grammar cannot compile an AST if structural components (such as the target table or join condition) are unknown. Because parameter values are resolved after the AST is finalized, the compiler cannot accept a placeholder where syntax rules require an identifier or keyword.

---

### **Q14: Why can parameter placeholders (`?`) NOT be used for table names, column identifiers, SQL keywords (`ASC`/`DESC`), or clause operators?**
**Direct Answer:**  
Because table names, column identifiers, keywords, and operators define the **structure and semantics** of the SQL statement itself, which the parser and optimizer must resolve during the `PREPARE` phase. The database cannot build an execution plan or verify column access privileges if the table or column being accessed is unknown at compile time.

**Detailed Technical Explanation:**  
Attempting to parameterize a table name:
```sql
-- FAILS with syntax error:
PREPARE stmt FROM 'SELECT * FROM ? WHERE employee_id = 1';
-- ERROR 1064 (42000): You have an error in your SQL syntax
```
The database engine must verify that the table exists, inspect its schema, check user permissions, and choose index access paths during `PREPARE`. Because a placeholder provides no schema information, parameterizing identifiers is syntactically invalid.

---

### **Q15: What security vulnerability arises if dynamic SQL strings are constructed via string concatenation (`CONCAT`) without strict identifier validation?**
**Direct Answer:**  
Concatenating raw, untrusted user inputs directly into dynamic SQL queries re-introduces classic **Second-Order SQL Injection** or identifier injection vulnerabilities. An attacker can supply malicious table names or column fragments (e.g., `employees WHERE 1=1; DROP TABLE users; --`) that mutate the dynamically compiled statement, bypassing application controls and leading to data theft or destruction.

**Detailed Technical Explanation:**  
```sql
-- VULNERABLE DYNAMIC SQL PATTERN:
SET @sql_cmd = CONCAT('SELECT * FROM course_db.', user_input_table, ' ORDER BY ', user_input_col);
PREPARE stmt FROM @sql_cmd; -- Attacker-controlled table/column executes with definer privileges!
```
If `user_input_table` contains malicious SQL syntax, the dynamic `PREPARE` compiles and executes the injected command with the full privileges of the procedure's `DEFINER`.

---

### **Q16: How should dynamic table and column identifiers be sanitized and escaped when constructing dynamic SQL queries inside stored routines?**
**Direct Answer:**  
Dynamic identifiers must be validated against a strict **allowlist** of approved schema objects or sanitized using MySQL's backtick quoting mechanism. The safest approach is validating the input identifier against `information_schema.tables` or `information_schema.columns` and escaping embedded backticks via `REPLACE(identifier, '`', '``')`.

**Detailed Technical Explanation:**  
```sql
-- Safe Dynamic Identifier Sanitation Pattern:
CREATE PROCEDURE course_db.sp_safe_dynamic_query(
    IN p_table_name VARCHAR(64),
    IN p_status VARCHAR(20)
)
BEGIN
    DECLARE v_is_valid INT DEFAULT 0;
    
    -- 1. Whitelist validation against information_schema
    SELECT COUNT(*) INTO v_is_valid 
    FROM information_schema.tables 
    WHERE table_schema = 'course_db' AND table_name = p_table_name;
    
    IF v_is_valid = 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Invalid table identifier specified.';
    END IF;
    
    -- 2. Backtick escaping and parameterized literal value
    SET @sql_text = CONCAT('SELECT * FROM course_db.`', REPLACE(p_table_name, '`', '``'), '` WHERE status = ?');
    SET @status_val = p_status;
    
    PREPARE dyn_stmt FROM @sql_text;
    EXECUTE dyn_stmt USING @status_val;
    DEALLOCATE PREPARE dyn_stmt;
END;
```

---

### **Q17: Why is dynamic SQL necessary inside stored procedures, and what SQL statements cannot accept procedural local variables directly?**
**Direct Answer:**  
Standard static SQL inside stored routines only permits local variables in place of scalar literal expressions (e.g. `WHERE col = v_local`). Local variables cannot be used for dynamic table names, dynamic column projections, conditional sorting (`ORDER BY v_sort_col`), variable `LIMIT`/`OFFSET` clauses in older versions, or dynamic `IN (...)` lists. Dynamic SQL via `PREPARE` is the only mechanism to construct and run these variable queries at runtime.

**Detailed Technical Explanation:**  
In static SQL:
- `SELECT * FROM v_table_name;` looks for a physical table literally named `v_table_name`.
- `ORDER BY v_col_name;` evaluates `v_col_name` as a constant scalar expression (e.g. sorting by the constant literal `'salary'`), which is a no-op that leaves the sort order undefined.
Dynamic SQL constructs the raw statement string with the desired identifiers and then compiles it via `PREPARE`.

---

### **Q18: How do you construct and execute a dynamic `SELECT` query with variable column projection and dynamic `WHERE` clauses inside a stored procedure?**
**Direct Answer:**  
Assemble the query string conditionally using `CONCAT()` inside procedural logic, store the result in a session user variable (`@sql_string`), compile it with `PREPARE`, bind any scalar parameters using `USING`, execute with `EXECUTE`, and clean up with `DEALLOCATE PREPARE`.

**Detailed Technical Explanation:**  
```sql
CREATE PROCEDURE course_db.sp_filter_employees_dynamic(
    IN p_dept_id INT,
    IN p_min_salary DECIMAL(10,2)
)
BEGIN
    SET @query = 'SELECT employee_id, first_name, last_name, salary FROM course_db.employees WHERE 1=1';
    
    IF p_dept_id IS NOT NULL THEN
        SET @query = CONCAT(@query, ' AND department_id = ', CAST(p_dept_id AS UNSIGNED));
    END IF;
    
    IF p_min_salary IS NOT NULL THEN
        SET @query = CONCAT(@query, ' AND salary >= ', CAST(p_min_salary AS DECIMAL(10,2)));
    END IF;
    
    PREPARE stmt FROM @query;
    EXECUTE stmt;
    DEALLOCATE PREPARE stmt;
END;
```

---

### **Q19: How do you pass local procedure variables into a dynamic prepared statement using session user variables (`@var`)?**
**Direct Answer:**  
Because the `USING` clause of `EXECUTE` only accepts session-level user variables (`@name`) and not procedural local variables (`DECLARE name ...`), you must copy local procedural variables into session user variables using `SET @session_var = local_var;` immediately before calling `EXECUTE ... USING @session_var`.

**Detailed Technical Explanation:**  
```sql
CREATE PROCEDURE course_db.sp_bind_example(IN p_emp_id INT)
BEGIN
    DECLARE v_multiplier INT DEFAULT 2;
    
    -- Copy local variables to session variables for EXECUTE USING
    SET @p1 = p_emp_id;
    SET @p2 = v_multiplier;
    
    SET @sql_cmd = 'SELECT employee_id, salary, salary * ? AS boosted FROM course_db.employees WHERE employee_id = ?';
    PREPARE stmt FROM @sql_cmd;
    EXECUTE stmt USING @p2, @p1;
    DEALLOCATE PREPARE stmt;
    
    -- Clean up session variables to prevent leakage
    SET @p1 = NULL, @p2 = NULL;
END;
```

---

### **Q20: Can a prepared statement populate a procedural local variable directly using `SELECT ... INTO`? What is the correct workaround?**
**Direct Answer:**  
**No.** A dynamic prepared statement cannot write directly into a local procedural variable declared with `DECLARE` because the prepared statement is evaluated in the session scope rather than the local stack frame. The workaround is to write into a session variable (`SELECT ... INTO @session_result`) inside the dynamic SQL, and then copy the session variable into the procedural local variable.

**Detailed Technical Explanation:**  
```sql
CREATE PROCEDURE course_db.sp_get_dynamic_count(IN p_table VARCHAR(64), OUT p_total INT)
BEGIN
    -- Whitelist validation omitted for brevity
    SET @sql_text = CONCAT('SELECT COUNT(*) INTO @temp_cnt FROM course_db.`', p_table, '`');
    
    PREPARE stmt FROM @sql_text;
    EXECUTE stmt;
    DEALLOCATE PREPARE stmt;
    
    -- Assign session variable back to procedural OUT parameter
    SET p_total = @temp_cnt;
    SET @temp_cnt = NULL;
END;
```

---

### **Q21: What happens if `DEALLOCATE PREPARE` is omitted inside a stored procedure that executes dynamic SQL in a high-frequency loop?**
**Direct Answer:**  
The session leaks prepared statement handles. On each iteration of the loop, a new prepared statement is allocated in memory. Eventually, the session will trigger **`ERROR 1461 (42000): Can't create more than max_prepared_stmt_count statements`**, causing the procedure and subsequent queries to abort.

**Detailed Technical Explanation:**  
Even if the same statement name (e.g. `stmt`) is reused inside a loop without `DEALLOCATE PREPARE`, MySQL implicitly deallocates the previous statement of the same name before preparing the new one. However, if dynamic names are generated or if prepared statements fail before reaching deallocation in an unhandled exception, handles remain open. Explicitly calling `DEALLOCATE PREPARE` or enclosing the code in an `EXIT HANDLER` ensures robust cleanup.

---

### **Q22: Which SQL statements are explicitly permitted or prohibited inside MySQL `PREPARE` statements?**
**Direct Answer:**  
Most DML statements (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REPLACE`), administrative DDL statements (`CREATE TABLE`, `DROP TABLE`, `ALTER TABLE`, `TRUNCATE TABLE`), and maintenance statements (`ANALYZE TABLE`, `OPTIMIZE TABLE`) can be prepared. Prohibited statements include procedural flow control (`IF`, `WHILE`, `LOOP`), compound blocks (`BEGIN ... END`), `CREATE PROCEDURE/FUNCTION/TRIGGER`, and another `PREPARE` or `EXECUTE` (nested dynamic preparation).

**Detailed Technical Explanation:**  
| Category | Permitted in PREPARE | Prohibited in PREPARE |
| :--- | :--- | :--- |
| **DML** | `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REPLACE`, `DO` | `LOAD DATA INFILE` (pre-8.0.22) |
| **DDL** | `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`, `TRUNCATE`, `CREATE INDEX` | `CREATE PROCEDURE`, `CREATE FUNCTION`, `CREATE TRIGGER`, `CREATE VIEW` |
| **Control Flow** | None | `IF`, `CASE`, `LOOP`, `WHILE`, `REPEAT`, `LEAVE` |
| **Transactions** | `COMMIT`, `ROLLBACK`, `SET TRANSACTION` | `START TRANSACTION` (historically restricted) |
| **Meta / Dynamic**| None | `PREPARE`, `EXECUTE`, `DEALLOCATE PREPARE` |

---

### **Q23: Can transaction control statements (`START TRANSACTION`, `COMMIT`, `ROLLBACK`) or administrative commands (`GRANT`, `CREATE USER`) be executed dynamically via prepared statements?**
**Direct Answer:**  
In MySQL 8.4, `COMMIT` and `ROLLBACK` can be prepared and executed dynamically. However, administrative security commands like `GRANT`, `REVOKE`, and `CREATE USER` are **not supported** in prepared statements. Attempting to prepare unsupported commands raises `ERROR 1295 (HY000): This command is not supported in the prepared statement protocol yet`.

**Detailed Technical Explanation:**  
To execute administrative statements (such as automated user creation or credential rotation) dynamically from stored routines, database administrators must use external orchestration scripts (e.g., Python, Bash) rather than internal MySQL dynamic SQL stored procedures.

---

### **Q24: How does statement preparation interact with schema mutations (DDL) performed concurrently on the referenced tables?**
**Direct Answer:**  
MySQL 8.4 uses **Metadata Locks (MDL)**. When a statement is prepared, it acquires a read metadata lock on the referenced tables. If another transaction attempts a concurrent DDL operation (e.g. `ALTER TABLE`), the DDL operation blocks waiting for the metadata lock to release. Conversely, if a table is altered, existing prepared statement plans referencing that table are automatically invalidated and re-prepared transparently on their next execution.

**Detailed Technical Explanation:**  
Prior to automatic statement invalidation, running an `ALTER TABLE` while a session held a prepared statement on that table would cause crashes or inconsistent execution. In modern MySQL, the server detects that the table's schema version has changed, automatically flushes the pre-compiled AST, and re-compiles the prepared statement against the new table definition during `EXECUTE`.

---

### **Q25: Can a cursor be declared dynamically over a prepared statement result set in MySQL? Explain the language limitation.**
**Direct Answer:**  
**No.** In MySQL, cursor declarations (`DECLARE cursor_name CURSOR FOR select_statement;`) require a static `SELECT` query at compile time. MySQL stored program syntax **does not support opening a cursor for a dynamic or prepared statement**.

**Detailed Technical Explanation:**  
Attempting to declare a cursor over a dynamic statement triggers compilation errors. If an application requires row-by-row iteration over dynamically generated result sets, the standard architectural workaround is:
1. Execute dynamic SQL to populate a temporary table: `INSERT INTO temp_results SELECT ... (dynamic)`.
2. Declare a static cursor over the temporary table: `DECLARE cur CURSOR FOR SELECT * FROM temp_results;`.
3. Iterate over the static cursor and drop the temporary table upon completion.

---

### **Q26: What is the syntax and execution model of `DECLARE ... HANDLER` inside MySQL stored programs?**
**Direct Answer:**  
`DECLARE handler_action HANDLER FOR condition_value statement;` specifies an error handling routine that activates when a matching condition (error, warning, or not found) is raised during stored program execution. The `handler_action` is either **`CONTINUE`** or **`EXIT`**, and the `statement` can be a single SQL statement or a `BEGIN ... END` compound block.

**Detailed Technical Explanation:**  
```sql
DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
BEGIN
    -- Handler logic executed when any SQLEXCEPTION occurs
    GET DIAGNOSTICS CONDITION 1 
        v_err_code = MYSQL_ERRNO, v_err_msg = MESSAGE_TEXT;
    INSERT INTO course_db.error_log (error_code, error_message, logged_at)
    VALUES (v_err_code, v_err_msg, NOW());
END;
```
Handlers must be declared in the declaration section of a `BEGIN ... END` block strictly *after* variables and cursors, but *before* executable statements.

---

### **Q27: What is the precise behavioral difference between a `CONTINUE` handler and an `EXIT` handler?**
**Direct Answer:**  
- **`CONTINUE` Handler**: Executes the handler code block when an exception occurs, and then **resumes execution at the very next statement** immediately following the statement that raised the error.
- **`EXIT` Handler**: Executes the handler code block and then **immediately terminates the current `BEGIN ... END` compound block** in which the handler was declared.

**Detailed Technical Explanation:**  
```sql
-- EXIT Handler Example:
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET p_status = 'FAILED';
    END;
    
    START TRANSACTION;
    INSERT INTO course_db.departments (department_id, department_name) VALUES (1, 'Duplicate'); -- Fails
    UPDATE course_db.employees SET salary = salary * 1.1; -- NEVER REACHED due to EXIT
    COMMIT;
END;
```
If this were a `CONTINUE` handler, the update would still execute despite the failed insert.

---

### **Q28: Explain the precedence and scope differences between generic condition classes (`SQLEXCEPTION`, `SQLWARNING`, `NOT FOUND`) and specific MySQL error numbers or SQLSTATE codes.**
**Direct Answer:**  
Specific handlers take precedence over generic handlers. When an error occurs, MySQL searches for a matching handler in the following order of descending specificity:
1. Exact MySQL Error Code (e.g., `FOR 1062`)
2. Exact SQLSTATE value (e.g., `FOR SQLSTATE '23000'`)
3. Named Condition declared with `DECLARE condition_name CONDITION ...`
4. Generic Class (`SQLEXCEPTION`, `SQLWARNING`, or `NOT FOUND`)

**Detailed Technical Explanation:**  
If a block defines both `DECLARE CONTINUE HANDLER FOR 1062 ...` (Duplicate Key) and `DECLARE EXIT HANDLER FOR SQLEXCEPTION ...`, a duplicate key error invokes the specific `1062` continue handler, while any other database error invokes the generic `SQLEXCEPTION` exit handler. Handlers declared in inner blocks override handlers in outer blocks for statements within that inner block.

---

### **Q29: How does the `GET DIAGNOSTICS` statement retrieve error metadata, error numbers, and message text inside an active handler block?**
**Direct Answer:**  
`GET DIAGNOSTICS` inspects the MySQL Diagnostics Area populated by the server when a condition occurs. It can extract statement-level metrics (`NUMBER` of conditions) and condition-level details (`MYSQL_ERRNO`, `RETURNED_SQLSTATE`, `MESSAGE_TEXT`) into local variables for structured error logging.

**Detailed Technical Explanation:**  
```sql
DECLARE EXIT HANDLER FOR SQLEXCEPTION
BEGIN
    DECLARE v_errno INT;
    DECLARE v_sqlstate VARCHAR(5);
    DECLARE v_msg TEXT;
    
    GET DIAGNOSTICS CONDITION 1
        v_errno = MYSQL_ERRNO,
        v_sqlstate = RETURNED_SQLSTATE,
        v_msg = MESSAGE_TEXT;
        
    ROLLBACK;
    INSERT INTO course_db.error_log (sql_state, error_code, error_message)
    VALUES (v_sqlstate, v_errno, v_msg);
END;
```
`GET DIAGNOSTICS` must be the first statement executed inside the handler, because executing other statements can overwrite the contents of the Diagnostics Area.

---

### **Q30: What is the difference between `SIGNAL` and `RESIGNAL`, and when should `RESIGNAL` be used to rethrow an exception up the call stack?**
**Direct Answer:**  
- **`SIGNAL`**: Explicitly raises a new custom application error or warning, specifying an SQLSTATE code and custom `MESSAGE_TEXT`. It can be invoked anywhere in procedural code.
- **`RESIGNAL`**: Can be used **only inside an active error handler**. It rethrows the currently caught error up the call stack to the outer block or caller, either intact or with modified attributes (e.g. appending additional contextual messages).

**Detailed Technical Explanation:**  
```sql
DECLARE EXIT HANDLER FOR SQLEXCEPTION
BEGIN
    -- Log the error locally or clean up transactions
    ROLLBACK;
    INSERT INTO course_db.audit_failures (event_time, details) VALUES (NOW(), 'Transaction aborted');
    
    -- Rethrow the original exception to notify the client application
    RESIGNAL;
END;
```
Using `RESIGNAL` ensures that the client receives the native database error code and rollback notification while allowing the stored procedure to safely clean up locks, transactions, and temporary resources before exiting.
