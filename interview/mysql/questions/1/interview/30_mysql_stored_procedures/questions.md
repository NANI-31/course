# **Topic 30: MySQL Stored Procedures — Interview Questions**

## **1. Stored Procedure Fundamentals and Lifecycle**
1. What is a stored procedure in MySQL, and what architectural advantages does it offer over client-side application queries?
2. Why is the `DELIMITER` command necessary when defining stored procedures via the MySQL command-line client?
3. Where does MySQL store the metadata and compiled bytecode of stored routines?
4. What administrative privileges (`CREATE ROUTINE`, `ALTER ROUTINE`, `EXECUTE`) are required to manage and invoke stored procedures?
5. How do you inspect the definition and characteristics of an existing procedure using `SHOW CREATE PROCEDURE` and `information_schema.routines`?
6. What is the difference between `SQL SECURITY DEFINER` and `SQL SECURITY INVOKER` on a stored procedure?

## **2. Parameter Passing Modes**
7. Explain the operational differences between `IN`, `OUT`, and `INOUT` parameters in stored procedures.
8. Why does passing a literal value or arithmetic expression to an `OUT` parameter fail with Error 1414?
9. What initial value does an `OUT` parameter hold when execution enters the procedure body?
10. What is "parameter name shadowing", and why can naming a parameter after an existing table column cause catastrophic accidental data deletion?
11. How do session user variables (`@variable`) interact with `OUT` and `INOUT` parameters during procedure calls?

## **3. Control Flow and Scoping**
12. How does the procedural `CASE` statement differ from the expression `CASE` used inside a `SELECT` statement?
13. What happens at runtime if a procedural `CASE` statement evaluates a value with no matching `WHEN` clause and no `ELSE` clause?
14. Compare the execution mechanics, evaluation timing, and minimum execution counts of `WHILE`, `REPEAT`, and `LOOP` constructs.
15. Explain how `LEAVE` and `ITERATE` control loop execution, and how labels enable breaking out of nested loops.
16. How does lexical variable scoping work across nested `BEGIN ... END` compound blocks?
17. What is the mandatory declaration sequence inside a MySQL `BEGIN ... END` block (Variables, Cursors, Handlers), and what error occurs if it is violated?

## **4. Variables and Scalar Assignment**
18. What is the difference between local variables declared with `DECLARE` and session user variables prefixed with `@`?
19. How does `SELECT ... INTO` assign values to local variables, and what error occurs if the query returns multiple rows or zero rows?
20. What is the default value of a local variable declared without an explicit `DEFAULT` clause?

## **5. Cursors and Iterative Processing**
21. What is a database cursor, and what is the difference between a cursor in MySQL and set-based SQL operations?
22. Walk through the four lifecycle states of a MySQL cursor: `DECLARE`, `OPEN`, `FETCH`, `CLOSE`.
23. Are MySQL cursors read-only, forward-only, or scrollable/updatable?
24. How does a `DECLARE CONTINUE HANDLER FOR NOT FOUND` cleanly terminate a cursor iteration loop?
25. Why is cursor-based row-by-agonizing-row (RBAR) processing considered an anti-pattern for large-scale data modifications?

## **6. Transactions, Dynamic SQL, and Best Practices**
26. How do you implement robust transaction management and exception handling (`DECLARE EXIT HANDLER FOR SQLEXCEPTION`) inside a stored procedure?
27. How does `SIGNAL SQLSTATE '45000'` allow stored procedures to raise custom business exceptions?
28. How do dynamic SQL and prepared statements (`PREPARE`, `EXECUTE`, `DEALLOCATE PREPARE`) function inside stored procedures?
29. What are the security risks of constructing dynamic SQL with string concatenation inside stored procedures, and how are they mitigated?
30. What are enterprise best practices for stored procedure versioning, schema migration, and CI/CD deployment?
