# Topic 10: SELECT & Querying Mechanics — Interview Questions

> **Category**: Relational Modeling & Core DML (Phase 2, Section 10)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 10 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/10_select_querying_mechanics/answers.md)

---

## 1. Relational Projection & Logical Execution Order
1. What is the fundamental difference between the lexical syntax order of a SQL query and its logical query execution order in the MySQL engine?
2. Why is a column alias defined in the `SELECT` clause invalid inside the `WHERE` clause, but valid inside `ORDER BY` and `HAVING`?
3. What are the performance and architectural risks of using `SELECT *` in production backend microservices?
4. How does `DISTINCT` eliminate duplicate rows, and what temporary data structures does InnoDB build in memory to execute it?
5. What is the operational distinction between `SELECT DISTINCT` on a single column versus `SELECT DISTINCT` across multiple columns?
6. Can a `SELECT` statement execute without a `FROM` clause in MySQL, and what enterprise monitoring use cases does this support?

---

## 2. WHERE Filtering, Comparison & NULL-Safe Equality
7. In relational algebra, what formal operator corresponds to the SQL `WHERE` clause?
8. How does standard equality (`=`) differ from the NULL-safe equality operator (`<=>`) when comparing against `NULL`?
9. Why does `col != 'active'` fail to return rows where `col` is `NULL` under standard SQL three-valued logic?
10. How does MySQL evaluate string comparisons by default under the `utf8mb4_0900_ai_ci` collation?
11. How does MySQL execute date comparisons when filtering with strings (e.g. `hire_date >= '2023-01-01'`)?
12. What is Index Condition Pushdown (ICP), and how does it optimize `WHERE` clause evaluation inside the storage engine layer?

---

## 3. Boolean Logic, Precedence & Three-Valued Logic
13. What is Three-Valued Logic (3VL), and what are the three possible Boolean evaluation results for any SQL condition?
14. What is the operator precedence between `NOT`, `AND`, `XOR`, and `OR` in MySQL?
15. Explain how writing `WHERE A OR B AND C` can lead to unintended data leakage if parentheses are omitted.
16. How does the `XOR` (Exclusive OR) operator behave in MySQL, and what does it return if one operand is `NULL`?
17. How does short-circuit evaluation work in MySQL's logical operator execution pipeline?
18. State De Morgan's laws and explain how to correctly invert a compound condition `WHERE NOT (status = 'ACTIVE' AND salary > 100000)`.

---

## 4. Pattern Matching, Wildcards & Regular Expressions
19. What is the difference between the `%` wildcard and the `_` wildcard in SQL `LIKE` pattern matching?
20. How do you escape literal percent signs (`%`) or underscores (`_`) when searching for values like `'20% discount'`?
21. What is the difference between `LIKE` and `REGEXP` (or `RLIKE`) in MySQL 8.0+?
22. Which regular expression engine does MySQL 8.0+ use, and does `REGEXP` support character classes and lookaheads?
23. How do you enforce case-sensitive pattern matching using `LIKE` when the table collation is case-insensitive?
24. How does `BETWEEN a AND b` behave, and are the boundary values `a` and `b` inclusive or exclusive?

---

## 5. Index Sargability, Anti-Patterns & Query Optimization
25. What is "sargability" (Search Argument Able), and why does wrapping an indexed column in a function (e.g. `YEAR(date_col) = 2024`) kill performance?
26. Why does a leading wildcard pattern (e.g. `LIKE '%enterprise'`) force a full table scan while a trailing wildcard (e.g. `LIKE 'enterprise%'`) can use an index?
27. Explain the "NOT IN with NULLs" trap: why does `WHERE col NOT IN (SELECT other_col ...)` return 0 rows if any child row has `NULL`?
28. What is the architectural difference between `IN (subquery)` and `EXISTS (subquery)` in MySQL 8.0+?
29. How do quantified comparison predicates (`> ALL`, `< ANY`) work in SQL, and what subquery rewrites do they correspond to?
30. When should an application use pagination via `LIMIT offset, count` versus keyset (cursor-based) pagination?
