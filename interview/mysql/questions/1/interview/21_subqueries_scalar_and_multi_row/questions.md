# Technical Interview Questions: Subqueries (Scalar, Multi-Row, and Correlated)

## 1. Subquery Classifications and Clause Placement
1. What is the technical definition of a subquery in MySQL, and where can subqueries be placed within a `SELECT` statement?
2. What is a "Scalar Subquery", and what error occurs if a scalar subquery returns multiple rows?
3. What is a "Row Subquery" (multi-column subquery), and how is it used with tuple comparison syntax `(a, b) = (SELECT x, y ...)`?
4. What is a "Derived Table" (table subquery in the `FROM` clause), and why must it always be given an explicit table alias?
5. How does MySQL 8.4's optimizer decide whether to merge a derived table into the outer query or materialize it?

## 2. Correlated vs. Non-Correlated Mechanics
6. What is the fundamental difference in execution mechanics between a Correlated Subquery and a Non-Correlated Subquery?
7. Why are correlated subqueries in `SELECT` or `WHERE` clauses traditionally prone to quadratic `O(N · M)` execution bottlenecks?
8. What is "Subquery Decorrelation", and how does the MySQL query optimizer automatically transform correlated subqueries into joins?
9. Can a correlated subquery reference outer query tables that are nested more than one level above it?
10. How do you rewrite a correlated subquery calculating departmental averages into a high-performance join against a derived table?

## 3. Subquery Predicates and Set Quantifiers
11. How does the `IN` operator evaluate a subquery, and what is its relationship to `= ANY`?
12. What is the difference between `ANY` (or `SOME`) and `ALL` when applied to inequality operators (`>`, `<`)?
13. What does `WHERE salary > ALL (SELECT salary FROM employees WHERE dept_id = 3)` evaluate to?
14. How does `> ALL` behave when the subquery returns zero rows (an empty set)?
15. How does `> ALL` behave when the subquery returns a single `NULL` value among valid numbers?

## 4. Existential Predicates and Anti-Join Engineering
16. How does the `EXISTS` operator evaluate a correlated subquery? Does the column projection in `SELECT 1` versus `SELECT *` affect performance?
17. Why is `NOT EXISTS` strictly preferred over `NOT IN` when the subquery column permits `NULL` values?
18. What is the "FirstMatch" strategy in MySQL's semijoin execution engine?
19. How does MySQL's optimizer transform an `IN` or `EXISTS` subquery into a "MaterializeScan" or "MaterializeLookup"?
20. What is "LooseScan" semijoin execution, and what index structure is required to trigger it?

## 5. Analytical and Comparative Subquery Patterns
21. Why can't aggregate functions like `AVG()` or `MAX()` be placed directly in a `WHERE` clause without a subquery?
22. How do you write a query to retrieve the single employee record holding the maximum salary across an enterprise?
23. How do you locate duplicate records in a table using a subquery with `GROUP BY` and `HAVING COUNT(*) > 1`?
24. How do you find "orphaned" child records whose foreign key does not exist in a parent table using subqueries?
25. How do you construct a multi-level nested subquery to find employees working in departments whose average salary exceeds the overall company average?

## 6. Subquery vs. JOIN and DML Limitations
26. When is a `JOIN` architecturally superior to a subquery, and when is an `EXISTS` subquery superior to an `INNER JOIN`?
27. Why does using an `INNER JOIN` purely for existential filtering risk the "Fan-Out Problem" (duplicate row inflation)?
28. What is MySQL `ERROR 1093 (HY000): You can't specify target table for update in FROM clause`, and how is it bypassed using a derived subquery?
29. How does `EXPLAIN` represent subquery execution strategies (e.g., `<subquery2>`, `DEPENDENT SUBQUERY`, `MATERIALIZED`)?
30. How do Common Table Expressions (CTEs) compare in readability, reusability, and optimizer treatment to complex nested subqueries?
