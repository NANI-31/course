# Technical Interview Questions: Mathematical and Numeric Functions

## 1. Floating-Point Approximations vs Exact Arithmetic
1. What is the difference between approximate-value numeric types (`FLOAT`, `DOUBLE`) and exact-value types (`DECIMAL`, `NUMERIC`) in mathematical computations?
2. Why does `0.1 + 0.2 = 0.3` frequently evaluate to `FALSE` when using floating-point types in MySQL?
3. How does MySQL determine the data type and precision of the result when evaluating mixed-type arithmetic expressions?
4. What is the maximum precision and scale supported by MySQL's `DECIMAL` data type?
5. Under what circumstances can subtraction between two `UNSIGNED` integers cause a query abortion or fatal error?

## 2. Rounding, Truncation, and Magnitude Operations
6. What is the difference in rounding strategy between `ROUND()` on exact-value `DECIMAL` numbers versus approximate `DOUBLE` numbers?
7. How does `TRUNCATE()` differ fundamentally from `ROUND()`?
8. What does `ROUND(x, -2)` do when given a negative second parameter?
9. What is the operational difference between `CEIL()` (or `CEILING()`) and `FLOOR()`?
10. How does `ABS()` handle boundary conditions such as the minimum negative value of a signed integer type (e.g., `-9223372036854775808` in `BIGINT`)?

## 3. Division, Modulo, and Division-by-Zero Handling
11. What is the difference between standard division `/` and integer division `DIV` in MySQL?
12. What system variable controls the default number of decimal places produced by division with `/`?
13. How does MySQL handle division by zero (`x / 0`) under default SQL mode versus strict SQL mode?
14. What is the safest SQL pattern to prevent division-by-zero crashes or warnings in production reporting queries?
15. In `MOD(n, m)`, what determines the sign of the result when one or both operands are negative?

## 4. Multi-Value Extremes and Random Number Generation
16. How does scalar `GREATEST()` differ from the aggregate function `MAX()`?
17. How does `GREATEST(col1, col2, col3)` behave when one of the columns contains `NULL`?
18. How can you clamp a numeric column between a lower bound of 10 and an upper bound of 100 using scalar functions?
19. How does `RAND([seed])` generate pseudorandom numbers, and why is `ORDER BY RAND()` notoriously slow on large tables?
20. How do you generate a repeatable pseudorandom sequence across query executions in MySQL?

## 5. Powers, Roots, Exponentials, and Logarithms
21. What does `SQRT()` return when passed a negative number, and does it raise an error?
22. What is the difference between `POWER(x, y)` and `POW(x, y)`?
23. What is the difference between `LN(x)`, `LOG(x)`, and `LOG10(x)` in MySQL?
24. How do you calculate a logarithm to an arbitrary base `b` in MySQL?
25. What happens when you supply `0` or a negative value to `LN()` or `LOG10()`?

## 6. Trigonometry, Constants, and Real-World Math
26. Does MySQL's `SIN()`, `COS()`, and `TAN()` functions accept angles in degrees or radians?
27. How do you convert degrees to radians and vice-versa in pure SQL?
28. What precision is returned by `PI()` in MySQL 8.4?
29. How is the great-circle Haversine formula implemented in MySQL for calculating distances between GPS latitude and longitude coordinates?
30. Why does `COS(RADIANS(90))` not evaluate to exact `0` in MySQL, and how do you handle floating-point precision drift in equality checks?
