# **Topic 23: MySQL Views and Materialization — Interview Questions**

## **1. View Fundamentals and Mental Model**
1. What is a View in MySQL, and how does its physical execution differ from querying a permanent base table?
2. What are the primary software engineering and security benefits of deploying database views?
3. What is the difference between a declarative Virtual View and a physically stored Materialized View?
4. Does MySQL natively support Materialized Views? If not, what architectural patterns simulate materialized views in MySQL 8.4?
5. How do you inspect the SQL definition and metadata of an existing view using `SHOW CREATE VIEW` and `information_schema.views`?

## **2. View Processing Algorithms: MERGE vs. TEMPTABLE**
6. Explain the three view processing algorithms supported by MySQL (`UNDEFINED`, `MERGE`, and `TEMPTABLE`).
7. How does the `MERGE` algorithm operate under the hood, and why is it preferred for query optimization and index utilization?
8. Under what structural query conditions does the MySQL optimizer automatically reject `MERGE` and fall back to `TEMPTABLE`?
9. Why does querying a view evaluated via `TEMPTABLE` prevent the Cost-Based Optimizer from pushing down `WHERE` clause predicates to base table indexes?
10. How do you identify whether a view was executed using `MERGE` or `TEMPTABLE` by analyzing `EXPLAIN`?

## **3. Updatable Views & DML Operations**
11. What is an Updatable View in MySQL, and what strict relational criteria must a view satisfy to permit `INSERT`, `UPDATE`, or `DELETE` statements?
12. Why are views containing aggregate functions (`SUM`, `AVG`), `DISTINCT`, `GROUP BY`, `HAVING`, or `UNION` inherently non-updatable?
13. Can an `UPDATE` statement be executed against a view built from an `INNER JOIN` of two base tables? What are the limitations?
14. Can an `INSERT` statement be executed against a multi-table joined view in MySQL?
15. What happens if an `UPDATE` on a view attempts to modify columns originating from more than one underlying base table?

## **4. Data Integrity with WITH CHECK OPTION**
16. What is the purpose of the `WITH CHECK OPTION` clause in view definitions?
17. What is the fundamental behavioral difference between `WITH LOCAL CHECK OPTION` and `WITH CASCADED CHECK OPTION` on nested views?
18. If a view is defined with `WHERE salary >= 50000 WITH CHECK OPTION`, what error occurs if a user attempts to update a row to `salary = 40000`?
19. Does `WITH CHECK OPTION` apply to `INSERT` statements as well as `UPDATE` statements?
20. Why does omitting `WITH CHECK OPTION` allow rows to "vanish" from a view following an update?

## **5. View Security Models & Privileges**
21. Explain the difference between `SQL SECURITY DEFINER` and `SQL SECURITY INVOKER` in MySQL view definitions.
22. How do views implement column-level and row-level security without granting direct table privileges to end users?
23. What privileges are required to create a view (`CREATE VIEW`) versus querying an existing view (`SELECT`)?
24. If a view is created with `SQL SECURITY DEFINER = 'root@localhost'`, what happens when a low-privileged user queries the view?
25. How do you audit an instance to identify views whose `DEFINER` account no longer exists in `mysql.user` (Orphaned Views)?

## **6. Materialized View Simulation Patterns**
26. How do database engineers simulate real-time materialized views in MySQL using summary tables and triggers?
27. How are scheduled background batch refreshes implemented using the MySQL Event Scheduler and `CREATE TABLE ... AS SELECT`?
28. What are the concurrency and locking trade-offs of using `RENAME TABLE` for atomic, zero-downtime materialized summary table swaps?
29. How does an incremental materialized view pattern using Change Data Capture (CDC) differ from full table recomputation?
30. What performance bottlenecks and write amplification hazards arise when maintaining real-time trigger-based summary tables?
