# Technical Interview Questions: Set Operations

## 1. Mathematical Set Theory and Relational Algebra
1. What is the fundamental difference between relational `JOIN` operations and set operations (`UNION`, `INTERSECT`, `EXCEPT`)?
2. What is the difference between a mathematical set and a multiset (bag) in relational databases?
3. Which set operator implements multiset union without duplicate elimination?
4. When were `INTERSECT` and `EXCEPT` natively introduced in MySQL, and how were they emulated in earlier versions?
5. How does the relational algebra of `A EXCEPT B` differ from `B EXCEPT A`?

## 2. Execution Mechanics: UNION vs. UNION ALL
6. What physical mechanism does MySQL use to eliminate duplicate rows in a standard `UNION`?
7. Why is `UNION ALL` significantly faster and less resource-intensive than `UNION`?
8. Under what circumstances will `UNION` spill from memory to disk during execution?
9. When is it safe and recommended to replace `UNION` with `UNION ALL`?
10. How does the Cost-Based Optimizer process `UNION ALL` query branches in parallel or streaming mode?

## 3. Strict Schema and Compatibility Rules
11. What error occurs if two queries participating in a set operation have different numbers of projected columns?
12. How does MySQL handle differing data types between corresponding columns in a set operation?
13. If Query 1 projects `INT` and Query 2 projects `VARCHAR`, what is the resolved data type of the result set?
14. Which query in a set operation determines the resulting column names and aliases?
15. What happens if a developer attempts to use a column alias defined in the second query in an `ORDER BY` clause?

## 4. Sorting, Limiting, and Parentheses Precedence
16. Where must the `ORDER BY` clause be placed to sort the entire consolidated result of a set operation?
17. How do you apply `ORDER BY` and `LIMIT` to an individual query branch participating in a `UNION`?
18. Why are parentheses mandatory when combining branch-level `ORDER BY` with set operations?
19. Does a branch-level `ORDER BY` without a `LIMIT` clause have any guaranteed effect on the final set output?
20. How do you implement global pagination across a multi-source `UNION ALL` query?

## 5. INTERSECT and EXCEPT Operators in MySQL 8.4
21. What is the syntax and behavior of `INTERSECT DISTINCT` versus `INTERSECT ALL`?
22. How does `INTERSECT` treat `NULL` values when comparing rows between two result sets?
23. How does `EXCEPT` treat duplicate rows in the first query when comparing with the second query?
24. How can `INTERSECT` be expressed alternatively using an `INNER JOIN` or `EXISTS` subquery?
25. How can `EXCEPT` be expressed alternatively using a `LEFT JOIN ... WHERE right.pk IS NULL` anti-join?

## 6. Real-World Architectural Patterns and Use Cases
26. How do set operations facilitate partitioning and historical table archiving in high-volume OLTP systems?
27. How can `UNION ALL` be used to combine heterogeneous entity feeds (e.g., invoices, payments, credits) into a single ledger?
28. How is `FULL OUTER JOIN` emulated in MySQL using `LEFT JOIN`, `RIGHT JOIN`, and `UNION ALL`?
29. How do you write a query to detect whether two tables have identical contents using set operations?
30. What memory buffer variables control internal temporary table sizes during massive set operations?
