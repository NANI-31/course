# Technical Interview Questions: NULL Handling and Three-Valued Logic

## 1. Relational Concept and Physical Storage of NULL
1. What is `NULL` in relational database management systems, and how does it differ from zero `0` and an empty string `''`?
2. How does the InnoDB storage engine physically store `NULL` values inside table pages and record headers?
3. Does declaring a column `NOT NULL` save physical disk space in InnoDB?
4. How does Three-Valued Logic (3VL) work, and what are its three truth values?
5. Why does `col = NULL` or `col != NULL` always evaluate to `UNKNOWN` instead of `TRUE` or `FALSE`?

## 2. NULL-Safe Operators and Boolean Evaluation
6. What is the operational purpose of `IS NULL` and `IS NOT NULL`?
7. What is the MySQL NULL-safe equality operator `<=>`, and how does its truth table differ from standard `=`?
8. What does `NULL = NULL` return versus `NULL <=> NULL`?
9. In boolean expressions, what does `TRUE AND UNKNOWN`, `FALSE AND UNKNOWN`, and `TRUE OR UNKNOWN` evaluate to?
10. What does `NOT (UNKNOWN)` evaluate to, and why does inverting a failed `WHERE` condition still not match `NULL` rows?

## 3. Subquery Traps and the NOT IN Anti-Pattern
11. What is the classic "NOT IN with NULL" trap in SQL subqueries?
12. Why does `WHERE id NOT IN (SELECT foreign_id FROM t2)` return 0 rows if `t2` contains even a single `NULL` value?
13. How does `NOT EXISTS` avoid the NULL poisoning issue inherent in `NOT IN`?
14. How does an anti-join using `LEFT JOIN ... WHERE right_table.id IS NULL` compare in performance and safety to `NOT EXISTS`?
15. How does MySQL evaluate `ALL` and `ANY` operators when the subquery contains `NULL` values?

## 4. Defensive NULL Replacement Functions
16. What is the difference between `IFNULL()` and `COALESCE()` in MySQL?
17. What standard defines `COALESCE()`, and how does it handle variable numbers of arguments?
18. What is `NULLIF(expr1, expr2)`, and what is its most common real-world use case?
19. How does `IF(expr1, expr2, expr3)` evaluate when `expr1` evaluates to `NULL`?
20. How do you design a cascading fallback priority hierarchy across multiple contact phone numbers using `COALESCE()`?

## 5. NULL in Aggregations and Arithmetic Calculations
21. What happens when an arithmetic operator (`+`, `-`, `*`, `/`) encounters a `NULL` operand?
22. How does `COUNT(*)` differ from `COUNT(column_name)` when a table contains rows with `NULL`?
23. How do aggregate functions like `SUM()`, `AVG()`, `MIN()`, and `MAX()` handle `NULL` values within a group?
24. What does `SUM(col)` return for a table group that contains exclusively `NULL` values? How does that compare to `COUNT(col)`?
25. Why can computing an unshielded average `AVG(bonus)` lead to inflated or misleading business statistics?

## 6. NULL in Indexing, Joins, and Sorting
26. Can `NULL` values be indexed in MySQL InnoDB B+Tree indexes?
27. How does MySQL enforce a `UNIQUE` constraint on a column that permits `NULL` values?
28. How does `ORDER BY column ASC` versus `ORDER BY column DESC` treat `NULL` values in MySQL?
29. How can you force `NULL` values to sort last in an ascending (`ASC`) query without changing the column collation?
30. How do relational `JOIN` operations behave when foreign key columns on both sides contain `NULL`?
