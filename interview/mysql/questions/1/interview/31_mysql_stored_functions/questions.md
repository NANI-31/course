# **Topic 31: MySQL Stored Functions — Interview Questions**

## **1. Stored Function Fundamentals and Anatomy**
1. What is a stored function in MySQL, and how does it fundamentally differ from a stored procedure?
2. What is the syntactic role of the `RETURNS` clause vs. the `RETURN` statement in a stored function?
3. Can a stored function return multiple values or an entire result set? Explain why or why not.
4. What data types are eligible to be returned by a stored function in MySQL 8.4?
5. How do you inspect existing stored functions using `SHOW FUNCTION STATUS` and `information_schema.routines`?
6. What privileges are required to create and execute stored functions, and what is the role of `log_bin_trust_function_creators`?

## **2. Function Characteristics and Replication**
7. What does the `DETERMINISTIC` characteristic signify, and why is it critical for query optimization and replication?
8. What is the default assumption if neither `DETERMINISTIC` nor `NOT DETERMINISTIC` is specified during function creation?
9. Explain the data access characteristics: `NO SQL`, `CONTAINS SQL`, `READS SQL DATA`, and `MODIFIES SQL DATA`.
10. Why does MySQL require `log_bin_trust_function_creators = 1` when binary logging is enabled if a function is non-deterministic?
11. How does declaring a function as `DETERMINISTIC` allow MySQL to optimize query evaluation?
12. What happens if a function declared as `DETERMINISTIC` actually produces non-deterministic results (e.g., calls `NOW()` or reads changing tables)?

## **3. Implementation, Parameters, and Variables**
13. What parameter modes (`IN`, `OUT`, `INOUT`) are supported in stored functions, and why?
14. How are local variables declared, initialized, and scoped within a stored function?
15. Can stored functions execute iterative looping constructs (`WHILE`, `REPEAT`, `LOOP`)? Provide a concrete use case.
16. How does `SELECT ... INTO` operate inside a stored function, and what happens if no rows or multiple rows match?
17. Can stored functions call other stored functions or procedures? Are recursive function calls permitted?
18. What is the maximum recursion depth for stored routines in MySQL, and what system variable controls it?

## **4. Query Integration and SQL Execution**
19. In what parts of a SQL statement can a stored function be called (e.g., `SELECT`, `WHERE`, `ORDER BY`, `HAVING`, `JOIN ON`)?
20. Why are Data Modification Language (DML) statements on base tables (`INSERT`, `UPDATE`, `DELETE`) prohibited inside stored functions invoked from a `SELECT` statement?
21. What error is raised if a stored function attempts an explicit or implicit commit (`START TRANSACTION` or `COMMIT`)?
22. Can a stored function access temporary tables, and what restrictions exist regarding creating temporary tables inside functions?
23. Can stored functions be used in the definition of generated columns or check constraints in MySQL 8.0/8.4? Explain determinism requirements.

## **5. Procedures vs. Functions Comparison**
24. Provide a comprehensive architectural comparison between stored procedures and stored functions across invocation, parameters, and transaction control.
25. When should an enterprise database architect choose a stored procedure over a stored function, and vice versa?
26. Why can stored procedures return multiple tabular result sets to a client driver, while stored functions cannot?
27. How does error handling differ between stored procedures and stored functions?

## **6. Performance, Optimization, and Anti-Patterns**
28. What is the "Row-by-Row Context Switch" overhead when invoking a stored function inside a `SELECT` statement scanning millions of rows?
29. Why does using a stored function on an indexed column in a `WHERE` clause (e.g., `WHERE MyFunc(col) = 10`) prevent the query optimizer from using B-tree indexes?
30. How can a slow query relying on scalar stored functions in the `SELECT` projection list be refactored into a high-performance set-based query?
