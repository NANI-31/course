# Topic 24: MySQL Window Functions and Analytics — 100 Technical Interview Questions

> **Category**: Advanced SQL & Analytical Queries (Phase 4, Section 24)  
> **Target Level**: Mid-Level (L4) & Senior (L5) Database Engineers / Data Engineers  
> **Answers Companion**: [Topic 24 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/24_window_functions_and_analytics/answers.md)

---

## 24.1 Window Function Basics (Questions 1–25)

### 1. Window Function Fundamentals & Mental Model
1. What is a Window Function in MySQL 8.4, and how does its fundamental mathematical contract differ from a standard aggregate function?
2. Why do window functions preserve the original row identity and cardinality of the input rowset while aggregate functions collapse rows into a single summary tuple?
3. What is the exact execution order of Window Functions within the logical SQL query processing pipeline (relative to `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `WINDOW`, `SELECT`, `DISTINCT`, and `ORDER BY`)?
4. Why is it syntactically invalid in ANSI SQL and MySQL to place a window function inside a `WHERE` clause or `HAVING` clause?
5. How can you filter query results based on the computed output of a window function since the `WHERE` clause cannot access window results?

### 2. The OVER() Clause Mechanics
6. What is the syntax anatomy of the `OVER()` clause, and what three optional specifications can it contain?
7. What does an empty `OVER()` clause (e.g., `COUNT(*) OVER()`) evaluate across a query result set?
8. Can an `OVER()` clause be applied to standard aggregate functions (`SUM`, `AVG`, `COUNT`, `MIN`, `MAX`) without turning the query into a `GROUP BY` query?
9. Can window functions be nested inside other window functions (e.g., `SUM(ROW_NUMBER() OVER()) OVER()`)? Explain why or why not.

### 3. PARTITION BY Clause
10. What is the operational purpose of `PARTITION BY` inside the `OVER()` clause, and how does it physically differ from `GROUP BY`?
11. How does MySQL evaluate window functions when the `PARTITION BY` clause is omitted entirely?
12. What occurs when multiple columns are specified in the `PARTITION BY` clause (e.g., `PARTITION BY department_id, job_level`)?
13. How does `PARTITION BY` handle `NULL` values? Are `NULL` values separated into distinct partitions or grouped together into a single partition?

### 4. ORDER BY Inside Windows
14. How does including an `ORDER BY` clause inside an `OVER()` definition alter the default evaluation behavior of aggregate functions like `SUM()` and `AVG()`?
15. Why does `SUM(salary) OVER (PARTITION BY dept_id)` calculate the department grand total for every row, whereas `SUM(salary) OVER (PARTITION BY dept_id ORDER BY hire_date)` computes a cumulative running total?
16. Is `ORDER BY` strictly mandatory for ranking functions (`ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`), and what happens if you omit it in MySQL?
17. How does the sorting direction (`ASC` vs. `DESC`) inside `OVER(ORDER BY ...)` impact analytical calculations, and does it dictate the final query presentation order?
18. If a query contains `OVER(ORDER BY hire_date ASC)` in its `SELECT` list and an outer query `ORDER BY employee_name DESC`, which sorting specification determines the final row order returned to the client?

### 5. Window Definitions & Optimizer Execution
19. How does the MySQL Cost-Based Optimizer (CBO) handle multiple window functions that share identical window specifications versus differing window specifications?
20. What are the performance implications of defining five window functions with five differing `PARTITION BY` and `ORDER BY` specifications within a single query?
21. How can MySQL leverage composite B-Tree indexes to satisfy window function partitioning and ordering without creating internal temporary tables or running `filesort`?
22. Which execution plan markers in `EXPLAIN` or `EXPLAIN ANALYZE` indicate that window functions are being evaluated using an index scan versus an internal temporary buffer?

### 6. Named Windows (WINDOW Clause)
23. What is a Named Window defined via the `WINDOW` clause, and what architectural problem does it solve in complex SQL queries?
24. Where is the `WINDOW` clause placed within the formal syntax grammar of a `SELECT` statement?
25. Can a named window inherit from or extend another named window (window chaining/extension)? What are the syntactic rules and restrictions governing window inheritance?

---

## 24.2 Ranking Functions (Questions 26–50)

### 1. ROW_NUMBER()
26. What is `ROW_NUMBER()`, and what guarantee does it make regarding the sequential numbering of rows in an ordered partition?
27. How does `ROW_NUMBER()` break ties when two or more rows contain identical values in the `ORDER BY` columns?
28. How can you make `ROW_NUMBER()` strictly deterministic across query executions when duplicate sort keys are present in the dataset?
29. How can `ROW_NUMBER()` be utilized to deduplicate records in a staging table without deleting the original unique row?

### 2. RANK()
30. What is `RANK()`, and what mathematical logic does it use to assign numerical ranks to rows sharing identical sort values?
31. How does `RANK()` introduce gaps in the assigned sequence following a tie?
32. If four employees tie for the 2nd highest salary in a department, what ranks are assigned to these four employees, and what rank is assigned to the next employee under `RANK()`?

### 3. DENSE_RANK()
33. What is `DENSE_RANK()`, and how does its numerical sequence assignment differ fundamentally from `RANK()`?
34. In the same scenario of four employees tying for the 2nd highest salary, what rank does `DENSE_RANK()` assign to the subsequent employee?
35. In an Olympic medal competition or leaderboard scoring model, when would you choose `RANK()` versus `DENSE_RANK()` versus `ROW_NUMBER()`?

### 4. NTILE()
36. What is `NTILE(n)`, and how does it divide an ordered partition into `n` discrete quantile buckets?
37. How does `NTILE(n)` distribute rows across buckets when the total row count of the partition is not evenly divisible by `n` (e.g., distributing 10 rows into 4 buckets)?
38. Which buckets receive the extra remainder rows when `NTILE(n)` distributes uneven partitions: the lower-numbered buckets or the higher-numbered buckets?
39. What happens if the argument `n` passed to `NTILE(n)` exceeds the total number of rows in the partition?
40. What error or behavior occurs if `n` in `NTILE(n)` evaluates to `NULL`, zero, or a negative integer?
41. Write an idiomatic query using `NTILE(4)` to segment customer purchase volumes into spending quartiles within each geographical sales region.

### 5. Ranking Within Groups
42. How do you implement ranking within groups by combining ranking functions with `PARTITION BY`?
43. Write a query to assign an internal performance rank to employees based on sales totals strictly within their own assigned branch office.
44. How does ranking behave when an entire partition consists of rows where the sort column contains only `NULL` values?

### 6. Finding Top-N Records Per Group
45. What is the classic "Top-N records per group" problem, and why is it impossible to solve accurately using a simple `GROUP BY` and `LIMIT` in standard SQL?
46. How do you solve the Top-N per group problem using a Common Table Expression (CTE) and `DENSE_RANK()`?
47. Why should you prefer `DENSE_RANK()` over `ROW_NUMBER()` when an interviewer asks for the "Top 3 highest salary levels per department" in an organization with tied salaries?
48. Why is solving Top-N per group with a window function inside a CTE substantially more efficient in MySQL 8.4 than using correlated subqueries or `GROUP_CONCAT` hacks?
49. Does MySQL 8.4 support the ANSI SQL `QUALIFY` clause to filter window function outputs directly without nesting a CTE or subquery?
50. How do you construct the most performant, production-grade equivalent of `QUALIFY ROW_NUMBER() OVER (...) <= 3` in MySQL?

---

## 24.3 Analytical Value Functions (Questions 51–75)

### 1. LAG()
51. What is `LAG()`, and what is its primary analytical role in time-series and sequential data processing?
52. What are the three parameters accepted by `LAG(expr [, offset [, default]])`, and what are their default values when omitted?
53. What does `LAG()` return when the requested offset references a row that falls prior to the first row of the partition?
54. Write an SQL query using `LAG()` to calculate the day-over-day (DoD) or month-over-month (MoM) revenue growth percentage for an e-commerce platform.
55. How does `LAG()` behave when the target offset is 0, or when a negative integer is passed as the offset in MySQL?

### 2. LEAD()
56. What is `LEAD()`, and how does its forward-looking evaluation direction contrast with `LAG()`?
57. Write an SQL query using `LEAD()` to determine the idle duration (in minutes or seconds) between consecutive user session events.
58. Can `LEAD()` and `LAG()` be used simultaneously within the same `SELECT` statement across different partitions?
59. How do `LAG()` and `LEAD()` handle partitions that contain only a single row?

### 3. FIRST_VALUE()
60. What is `FIRST_VALUE(expr)`, and what does it evaluate across the current window frame?
61. How does `FIRST_VALUE()` determine which row is considered the "first" row within a partition?
62. How can you write a query using `FIRST_VALUE()` to calculate the salary disparity between each individual employee and the lowest-paid employee in their department?

### 4. LAST_VALUE()
63. What is `LAST_VALUE(expr)`, and why does executing `LAST_VALUE(salary) OVER (PARTITION BY dept_id ORDER BY hire_date)` frequently return the current row's salary rather than the final row's salary?
64. How must the window frame be explicitly formulated (`ROWS BETWEEN ...`) to allow `LAST_VALUE()` to evaluate the true final row of the entire partition?
65. What is the fundamental difference between `FIRST_VALUE(expr) OVER (ORDER BY col DESC)` and `LAST_VALUE(expr) OVER (ORDER BY col ASC)` in terms of framing requirements?

### 5. NTH_VALUE()
66. What is `NTH_VALUE(expr, N)`, and what does it evaluate across an ordered partition?
67. What does `NTH_VALUE(expr, N)` return when the current window frame contains fewer than `N` rows?
68. Write an SQL query using `NTH_VALUE()` to extract the second-highest salary in each department.
69. What are the `FROM FIRST` and `FROM LAST` modifiers in ANSI SQL value functions, and does MySQL 8.4 support `FROM LAST` for `NTH_VALUE()`?

### 6. PERCENT_RANK()
70. What is `PERCENT_RANK()`, and what exact mathematical formula does MySQL use to calculate it?
71. What is the computed value of `PERCENT_RANK()` for the very first row in an ordered partition, and why?
72. If a partition contains exactly one row, what value does MySQL return for `PERCENT_RANK()`?
73. How do tied values in the ordering column influence the output of `PERCENT_RANK()`?

### 7. CUME_DIST()
74. What is `CUME_DIST()`, and what exact mathematical formula does MySQL use to determine cumulative distribution?
75. Compare `PERCENT_RANK()` and `CUME_DIST()` across: minimum possible value, maximum possible value, and behavior on identical duplicate values.

---

## 24.4 Window Frames and Running Aggregations (Questions 76–100)

### 1. ROWS Frame Specification
76. What is a Window Frame in SQL analytics, and how does it define a sliding subset of rows within a partition?
77. What is the physical meaning of the `ROWS` frame specification in MySQL?
78. What does `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` evaluate when the current row is the first row of a partition?
79. Explain the frame specification `ROWS BETWEEN 3 PRECEDING AND 1 FOLLOWING`. How many rows are included in the frame when the current row is row index 2?

### 2. RANGE Frame Specification
80. What is the logical meaning of the `RANGE` frame specification, and how does it fundamentally differ from `ROWS`?
81. How do duplicate/tied values in the `ORDER BY` column cause sudden unexpected multi-row value jumps in running totals when using `RANGE`?
82. Why does `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` avoid the duplicate-value aggregation jump encountered with `RANGE`?
83. Does MySQL 8.4 support temporal range offsets (e.g., `RANGE BETWEEN INTERVAL 7 DAY PRECEDING AND CURRENT ROW`)? What data type restrictions apply to the `ORDER BY` column?

### 3. Frame Boundaries & Defaults
84. What is the default window frame applied by MySQL when an `ORDER BY` clause is present inside `OVER()` without an explicit frame clause?
85. What is the default window frame applied when neither `ORDER BY` nor an explicit frame clause is present inside `OVER()`?
86. What is the meaning of `UNBOUNDED PRECEDING` as a frame starting boundary?
87. What is the meaning of `CURRENT ROW` as a frame boundary under `ROWS` versus under `RANGE`?
88. What is the meaning of `UNBOUNDED FOLLOWING` as a frame ending boundary?
89. Is the frame specification `ROWS BETWEEN 2 FOLLOWING AND 5 FOLLOWING` valid in MySQL 8.4? When would you use a forward-only window frame?
90. What error or behavior occurs if a developer attempts to write an inverted frame boundary, such as `ROWS BETWEEN CURRENT ROW AND 2 PRECEDING`?

### 4. Running Totals & Cumulative Aggregations
91. Write an SQL query to calculate a cumulative running total of daily customer payments using `SUM()` and an explicit window frame.
92. Write an SQL query to calculate a reverse running balance (from the current row to the end of the partition) using `ROWS BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING`.
93. How do you compute a running count of distinct customer orders per account without collapsing individual order line items?

### 5. Moving Averages & Rolling Windows
94. Write an SQL query to compute a 7-day rolling moving average of sales volume using `ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`.
95. What is the operational difference between a 7-day moving average calculated using physical row counts (`ROWS`) versus calendar date intervals (`RANGE INTERVAL 6 DAY PRECEDING`) when transaction days are missing?
96. How do you construct a centered moving average (e.g., 2 rows before, current row, and 2 rows after) for financial trend smoothing?

### 6. Window Functions vs. GROUP BY
97. Compare `GROUP BY` aggregation with Window Function aggregation across: row preservation, output cardinality, memory buffering, and execution plan structure.
98. Can you combine `GROUP BY` and Window Functions in the same `SELECT` statement (e.g., `SUM(SUM(sales)) OVER (PARTITION BY region)`)? How does MySQL resolve the evaluation order between them?
99. How does MySQL's Volcano iterator model evaluate sliding window frames: does it re-aggregate all frame rows from scratch for every row, or does it utilize incremental addition and subtraction (sliding window optimization)?
100. Provide a comprehensive checklist of production best practices for indexing, memory sizing (`windowing_use_high_mem`), and query structuring to ensure high-performance execution of window functions in MySQL 8.4.
