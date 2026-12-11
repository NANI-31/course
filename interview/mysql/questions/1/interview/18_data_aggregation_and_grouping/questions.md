# Technical Interview Questions: Data Aggregation and Grouping

## 1. Aggregate Accumulator Mechanics and Nullability
1. What is the fundamental operational difference between `COUNT(*)` and `COUNT(column_name)`?
2. How do aggregate functions (`SUM`, `AVG`, `MIN`, `MAX`) treat `NULL` values during calculation?
3. What does `SUM(col)` and `AVG(col)` return when executed over an empty table or a rowset where all values are `NULL`? How does that compare to `COUNT(*)`?
4. How does `AVG(column)` calculate the mean when some rows contain `NULL`? Why does this risk calculating an inaccurate metric?
5. How can you optimize `MIN()` and `MAX()` queries to run in `O(1)` constant time using InnoDB B+Tree indexes?

## 2. GROUP BY Mechanics and Query Engine Execution
6. What is the logical execution order of `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, and `ORDER BY`?
7. What are the two primary physical execution paths MySQL uses to process `GROUP BY` operations?
8. What is the difference between a "Tight Index Scan" and a "Loose Index Scan" for `GROUP BY`?
9. When does MySQL spill grouping operations from the in-memory `TempTable` storage engine to disk?
10. How does grouping by multiple columns establish a composite grouping hierarchy?

## 3. The ONLY_FULL_GROUP_BY SQL Mode and Functional Dependency
11. What is the `ONLY_FULL_GROUP_BY` SQL mode, and what standard does it enforce?
12. What causes `ERROR 1055 (42000): Expression of SELECT list is not in GROUP BY clause...`?
13. How does standard SQL-99 "Functional Dependency" allow non-aggregated columns in `SELECT` without explicitly listing them in `GROUP BY`?
14. What is the purpose of MySQL's `ANY_VALUE()` function? When should it be used?
15. Why is disabling `ONLY_FULL_GROUP_BY` considered a dangerous database anti-pattern in production?

## 4. WHERE vs. HAVING Filtering
16. What is the architectural and operational difference between the `WHERE` clause and the `HAVING` clause?
17. Why is `WHERE COUNT(*) > 5` an illegal SQL syntax error?
18. What performance penalty occurs when a query filters unaggregated column conditions in `HAVING` instead of `WHERE`?
19. Can a `HAVING` clause reference columns that are not present in the `SELECT` list?
20. How do `WHERE` and `HAVING` collaborate synergistically in a two-tier filtering pipeline?

## 5. Multi-Level Hierarchical Rollups and the GROUPING() Function
21. What does the `WITH ROLLUP` modifier do when appended to a `GROUP BY` clause?
22. For `N` grouping columns, how many levels of aggregation does `WITH ROLLUP` generate?
23. What problem does the `GROUPING()` function solve when working with `WITH ROLLUP`?
24. What does `GROUPING(col)` return for a leaf-level group versus a super-aggregate rollup row?
25. Why does MySQL 8.0/8.4 disallow combining `ORDER BY` directly with `WITH ROLLUP`? How do you sort rollup results safely?

## 6. Advanced Aggregation Patterns and Emulations
26. What is "conditional aggregation", and how do you calculate cross-tabulated matrix counts in a single query pass?
27. What are `GROUPING SETS`, and how are they emulated in MySQL since MySQL does not support the native keyword?
28. What is the difference in resource consumption between `COUNT(DISTINCT a)` and running multiple `COUNT(DISTINCT)` calls in the same query?
29. How do you calculate group proportions or percentage of total headcount within a grouped query?
30. How does MySQL evaluate `GROUP_CONCAT()`, and what memory buffer limits its output length?
