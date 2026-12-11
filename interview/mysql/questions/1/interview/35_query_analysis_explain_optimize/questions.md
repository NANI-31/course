# **Topic 35: Query Analysis, EXPLAIN, and Optimization — Interview Questions**

## **1. Cost-Based Optimizer & EXPLAIN Architecture**
1. What is the MySQL Cost-Based Optimizer (CBO), and how does it calculate the cost of competing query execution plans?
2. What are the three distinct output formats of `EXPLAIN` in MySQL 8.4 (`TRADITIONAL`, `JSON`, and `TREE`), and what unique diagnostic information does each expose?
3. How does `EXPLAIN ANALYZE` fundamentally differ from standard `EXPLAIN`, and why is it superior for diagnosing production performance regressions?
4. What do the `actual time=start..end`, `rows=N`, and `loops=L` metrics represent inside an `EXPLAIN ANALYZE` iterator block?
5. How does the MySQL 8.4 Volcano-iterator execution model process rows through query execution trees?

## **2. Access Types Hierarchy & Plan Interpretation**
6. Explain the access type (`type`) hierarchy in `EXPLAIN` from fastest to slowest (`const`, `eq_ref`, `ref`, `range`, `index`, `ALL`).
7. What is the operational difference between `type: const` and `type: eq_ref`?
8. What is the critical distinction between `type: index` and `type: ALL`? Why is `type: index` still considered an inefficient linear scan?
9. What does the `filtered` percentage in `EXPLAIN` represent, and why is a low `filtered` percentage (e.g. 10%) alarming on a high-row table?
10. What does `Extra: Using where` signify, and how does it relate to the boundary between the storage engine and the MySQL server layer?

## **3. Internal Sorting, Filesort, and Temporary Tables**
11. What causes MySQL to output `Extra: Using filesort`, and does filesort always involve writing temporary files to disk?
12. What system variable controls the memory allocated for sorting, and what occurs when the sort size exceeds this buffer?
13. What is the difference between single-pass and two-pass sorting in MySQL's filesort algorithm?
14. What conditions trigger `Extra: Using temporary`, and how does MySQL choose between the in-memory `TempTable` engine and on-disk InnoDB temporary tables?
15. How can multi-table queries with `ORDER BY` or `GROUP BY` be restructured to eliminate temporary tables and filesort?

## **4. Sargability & Predicate Optimization**
16. What is a "Sargable" (Search Argument Able) condition, and what mathematical property allows the B+ tree to execute an index seek?
17. Why does wrapping an indexed column in a function (such as `WHERE YEAR(created_at) = 2023` or `WHERE LOWER(email) = 'x'`) render the condition non-sargable?
18. How should non-sargable arithmetic predicates (e.g. `WHERE salary * 1.10 > 100000.00`) be rewritten to restore index seeks?
19. How does leading-wildcard pattern matching (`LIKE '%term'`) invalidate B+ tree seeks, and what architectural alternatives (such as fulltext or suffix indexing) solve it?
20. Why does implicit character set or collation mismatch between joined tables disable index usage and force full table scans?

## **5. Join Optimization, Hash Joins, and Subqueries**
21. What join algorithms does MySQL 8.4 support, and when does the optimizer choose a Hash Join over an Indexed Nested Loop Join?
22. How does an in-memory Hash Join operate mechanically during the Build and Probe phases?
23. What are Semi-Join transformations, and how does MySQL optimize `IN` and `EXISTS` subqueries into flat joins?
24. What is Subquery Materialization, and when does MySQL materialize non-correlated subqueries?
25. Explain the "High-Offset Pagination Trap" (`LIMIT 1000000, 20`) and how Keyset Pagination (Seek Method) solves it in `O(1)` time.

## **6. Performance Profiling, Slow Query Logging, and System Diagnostics**
26. How do you configure and monitor the MySQL Slow Query Log using `slow_query_log`, `long_query_time`, and `log_output`?
27. What is the danger of setting `log_output = 'TABLE'` in high-throughput production environments?
28. What diagnostic views are provided by the `sys` schema (such as `sys.statement_analysis` and `sys.statements_with_full_table_scans`), and how do they aggregate performance metrics?
29. What server status variables (such as `Handler_read_rnd_next` and `Created_tmp_disk_tables`) provide immediate indicators of missing indexes across the entire instance?
30. How does `ANALYZE TABLE` update optimizer statistics, and what happens if a production table suffers from severely stale index statistics?
