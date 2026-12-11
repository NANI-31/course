# **Topic 33: Prepared Statements, Dynamic SQL, and Routine Error Handling — Interview Questions**

## **1. Prepared Statements Architecture & Lifecycle**
1. What is a Prepared Statement in MySQL, and how does its execution lifecycle differ from direct query execution?
2. Explain the two-phase execution protocol (`PREPARE` and `EXECUTE`) and the role of `DEALLOCATE PREPARE`.
3. What is the difference between client-side prepared statement emulation (e.g. PDO/JDBC text protocol) and true server-side prepared statements (Binary Protocol)?
4. What parameter placeholder symbol is supported in MySQL prepared statements, and how are parameters bound via `USING`?
5. How does MySQL manage the scope and lifetime of a prepared statement? Can a prepared statement be shared across database sessions?
6. What system variable limits the maximum number of simultaneous prepared statements server-wide, and what error occurs if this limit is breached?

## **2. Performance, Parsing, and Execution Plan Mechanics**
7. What computational stages (lexing, parsing, semantic resolution, optimization) are saved when executing a prepared statement multiple times?
8. Does MySQL 8.4 globally cache query execution plans for prepared statements across multiple sessions? Explain how plan optimization behaves with varying parameter values.
9. In what scenarios does using prepared statements introduce higher latency or overhead compared to single one-off direct executions?
10. How does the Binary Client/Server Protocol optimize network bandwidth and serialization overhead for numeric and temporal data types?
11. How do you monitor prepared statement utilization and server-wide statement counts using `SHOW GLOBAL STATUS`?

## **3. Security, Parameterization, and SQL Injection Mitigation**
12. Why do prepared statement parameter placeholders (`?`) mathematically eliminate SQL injection vulnerabilities?
13. What is the fundamental boundary between SQL commands (grammar/syntax) and literal data values during statement compilation?
14. Why can parameter placeholders (`?`) NOT be used for table names, column identifiers, SQL keywords (`ASC`/`DESC`), or clause operators?
15. What security vulnerability arises if dynamic SQL strings are constructed via string concatenation (`CONCAT`) without strict identifier validation?
16. How should dynamic table and column identifiers be sanitized and escaped when constructing dynamic SQL queries inside stored routines?

## **4. Dynamic SQL Engineering in Stored Procedures**
17. Why is dynamic SQL necessary inside stored procedures, and what SQL statements cannot accept procedural local variables directly?
18. How do you construct and execute a dynamic `SELECT` query with variable column projection and dynamic `WHERE` clauses inside a stored procedure?
19. How do you pass local procedure variables into a dynamic prepared statement using session user variables (`@var`)?
20. Can a prepared statement populate a procedural local variable directly using `SELECT ... INTO`? What is the correct workaround?
21. What happens if `DEALLOCATE PREPARE` is omitted inside a stored procedure that executes dynamic SQL in a high-frequency loop?

## **5. Limitations and Engine Boundaries**
22. Which SQL statements are explicitly permitted or prohibited inside MySQL `PREPARE` statements?
23. Can transaction control statements (`START TRANSACTION`, `COMMIT`, `ROLLBACK`) or administrative commands (`GRANT`, `CREATE USER`) be executed dynamically via prepared statements?
24. How does statement preparation interact with schema mutations (DDL) performed concurrently on the referenced tables?
25. Can a cursor be declared dynamically over a prepared statement result set in MySQL? Explain the language limitation.

## **6. Stored Program Condition Handling, Diagnostics, and Signals**
26. What is the syntax and execution model of `DECLARE ... HANDLER` inside MySQL stored programs?
27. What is the precise behavioral difference between a `CONTINUE` handler and an `EXIT` handler?
28. Explain the precedence and scope differences between generic condition classes (`SQLEXCEPTION`, `SQLWARNING`, `NOT FOUND`) and specific MySQL error numbers or SQLSTATE codes.
29. How does the `GET DIAGNOSTICS` statement retrieve error metadata, error numbers, and message text inside an active handler block?
30. What is the difference between `SIGNAL` and `RESIGNAL`, and when should `RESIGNAL` be used to rethrow an exception up the call stack?
