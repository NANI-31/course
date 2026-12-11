# Technical Interview Questions: Conditional Logic and CASE Expressions

## 1. Syntax Forms and Execution Mechanics
1. What is the fundamental difference between a Simple `CASE` expression and a Searched `CASE` expression in MySQL?
2. How does MySQL evaluate `WHEN` branches in a `CASE` expression? Does it support short-circuit evaluation?
3. What happens if none of the `WHEN` conditions evaluate to `TRUE` and the `ELSE` clause is omitted?
4. Can a Simple `CASE` expression successfully evaluate `WHEN NULL THEN ...`? Explain why or why not.
5. What data type does MySQL assign to the result of a `CASE` expression when different `THEN` branches return different data types?

## 2. Advanced Conditional Branching and Nesting
6. What is a Nested `CASE` expression, and what are its primary architectural use cases?
7. How many levels of nesting are permitted in MySQL `CASE` expressions?
8. When should you use nested `CASE` expressions versus multi-condition searched `CASE` with boolean operators (`AND`, `OR`)?
9. How can you implement range-based discretization (bucketing/binning continuous metrics) using `CASE WHEN`?
10. Can a `CASE` expression reference subqueries within its `WHEN` condition or `THEN` return expression?

## 3. Conditional Aggregation and Pivoting
11. What is "conditional aggregation", and how does `SUM(CASE WHEN ...)` or `COUNT(CASE WHEN ...)` work?
12. How does `COUNT(CASE WHEN condition THEN 1 END)` correctly omit rows where the condition is false?
13. What is the difference between `COUNT(CASE WHEN condition THEN 1 ELSE 0 END)` and `SUM(CASE WHEN condition THEN 1 ELSE 0 END)`?
14. How do you pivot row data into columnar cross-tabulations in pure MySQL using conditional aggregation?
15. How can conditional aggregation be used to calculate cohort percentages within a single table scan?

## 4. Conditional Logic in Data Mutation (UPDATE & DELETE)
16. How can `CASE` expressions be used inside an `UPDATE` statement to modify multiple rows based on distinct conditions in a single query?
17. What catastrophic bug occurs in an `UPDATE ... SET col = CASE ...` statement if the developer forgets the `ELSE col` clause?
18. How does performing a single conditional `UPDATE` with `CASE` improve transaction concurrency and lock duration compared to multiple individual `UPDATE` queries?
19. Can a `CASE` expression be used in the `SET` clause to swap the values of two unique keys or column values atomically?
20. Can `CASE` expressions be utilized in `DELETE` statements? Where can they be placed?

## 5. Sorting and Ordering with CASE
21. How can you use a `CASE` expression in an `ORDER BY` clause to implement a custom domain sort order (e.g., `'High'`, `'Medium'`, `'Low'`)?
22. How do you pin specific VIP customer records or administrator rows to the top of a sorted query result using `ORDER BY CASE`?
23. Does using `CASE` in an `ORDER BY` clause affect the query optimizer's ability to utilize a B+Tree index for sorting?
24. How can you conditionally reverse sort direction (e.g., sorting ascending or descending based on a client parameter) in pure SQL?
25. How do you handle `NULL` ordering explicitly using `ORDER BY CASE`?

## 6. The IF() Function and Comparison with CASE
26. What is MySQL's `IF()` function, and how does its syntax differ from the standard `CASE` expression?
27. Is MySQL's `IF()` function part of standard ANSI SQL? What are the implications for application portability?
28. How does the scalar `IF()` function differ from the procedural `IF ... THEN ... ELSE` control flow statement used in stored procedures?
29. How does `IF(expr1, expr2, expr3)` evaluate when `expr1` evaluates to `NULL` (unknown)?
30. How can complex, repetitive procedural logic in application code be replaced by concise declarative conditional SQL expressions?
