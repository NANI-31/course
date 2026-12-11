# Technical Interview Answers: Mathematical and Numeric Functions

---

### Question 1: What is the difference between approximate-value numeric types (`FLOAT`, `DOUBLE`) and exact-value types (`DECIMAL`, `NUMERIC`) in mathematical computations?

#### Direct Answer
`FLOAT` and `DOUBLE` use IEEE 754 binary floating-point representation, which cannot represent all decimal fractions exactly, leading to rounding inaccuracies. `DECIMAL` and `NUMERIC` store numbers as packed binary representations of base-10 digits, guaranteeing exact arithmetic and zero roundoff drift.

#### Detailed Technical Explanation
In IEEE 754 64-bit floating point, fractions like `0.1` produce an infinite repeating binary fraction (`0.0001100110011...₂`), which is truncated at 53 bits of mantissa. In contrast, MySQL's `DECIMAL(M, D)` engine allocates 4 bytes for every 9 decimal digits before and after the radix point, executing exact integer math on each 9-digit chunk. For financial ledgers, billing systems, and inventory, `DECIMAL` is mandatory.

---

### Question 2: Why does `0.1 + 0.2 = 0.3` frequently evaluate to `FALSE` when using floating-point types in MySQL?

#### Direct Answer
Because neither `0.1` nor `0.2` can be represented exactly in binary floating point. Their sum in double precision evaluates to `0.3000000000000000444...`, which does not equal the binary representation of `0.3`.

#### Detailed Technical Explanation
```sql
SELECT 
    (CAST(0.1 AS DOUBLE) + CAST(0.2 AS DOUBLE)) = CAST(0.3 AS DOUBLE) AS float_equality,
    (0.1 + 0.2) = 0.3 AS decimal_equality;
```

```rust
+----------------+------------------+
| float_equality | decimal_equality |
+----------------+------------------+
|              0 |                1 |
+----------------+------------------+
```
Literal numbers in MySQL containing decimal points (without exponential `E` notation) are treated as exact `DECIMAL` types by default. When explicitly cast to `DOUBLE`, IEEE 754 drift causes equality comparison to fail.

---

### Question 3: How does MySQL determine the data type and precision of the result when evaluating mixed-type arithmetic expressions?

#### Direct Answer
MySQL applies standard type promotion hierarchy: if any operand is approximate (`DOUBLE` or `FLOAT`), the entire expression promotes to `DOUBLE`. If all operands are exact, integers combine to `BIGINT`, and any `DECIMAL` operand promotes the entire expression to `DECIMAL`.

#### Detailed Technical Explanation
For `DECIMAL` addition or subtraction:
- Result precision integer digits = `max(i1, i2) + 1`
- Result scale = `max(s1, s2)`
For multiplication:
- Result scale = `s1 + s2`
- Result precision = `p1 + p2` (capped at MySQL's maximum 65 digits).

---

### Question 4: What is the maximum precision and scale supported by MySQL's `DECIMAL` data type?

#### Direct Answer
MySQL supports a maximum precision `M` of **65 digits** and a maximum scale `D` of **30 digits** (where `D <= M`).

#### Detailed Technical Explanation
If undeclared, `DECIMAL` defaults to `DECIMAL(10, 0)`. The maximum precision of 65 decimal digits provides far greater precision than standard 64-bit integers (which top out at `~1.84 × 10¹⁹` or 19 digits) or IEEE 754 double precision (which has ~15–17 significant digits).

---

### Question 5: Under what circumstances can subtraction between two `UNSIGNED` integers cause a query abortion or fatal error?

#### Direct Answer
When subtracting a larger unsigned integer from a smaller unsigned integer (producing a negative result), MySQL raises `ERROR 1690 (22003): BIGINT UNSIGNED value is out of range` unless the `NO_UNSIGNED_SUBTRACTION` SQL mode is activated.

#### Detailed Technical Explanation
By default, subtracting unsigned numbers assumes the result must also be unsigned. Because an unsigned type cannot store negative values, an arithmetic underflow exception is triggered.
```sql
-- Solution: Cast operands to SIGNED
SELECT CAST(col_a AS SIGNED) - CAST(col_b AS SIGNED) FROM table_name;
```

---

### Question 6: What is the difference in rounding strategy between `ROUND()` on exact-value `DECIMAL` numbers versus approximate `DOUBLE` numbers?

#### Direct Answer
For `DECIMAL` arguments, `ROUND()` performs deterministic "round half away from zero" (e.g., `2.5` rounds to `3`, `-2.5` rounds to `-3`). For `DOUBLE` arguments, `ROUND()` relies on the C runtime library, which frequently uses "round half to even" (banker's rounding).

#### Detailed Technical Explanation
```sql
SELECT 
    ROUND(2.5) AS dec_half_up,
    ROUND(-2.5) AS dec_half_down,
    ROUND(CAST(2.5 AS DOUBLE)) AS double_round;
```

```rust
+-------------+---------------+--------------+
| dec_half_up | dec_half_down | double_round |
+-------------+---------------+--------------+
|           3 |            -3 |            3 |
+-------------+---------------+--------------+
```
For financial accounting where rounding consistency is legally audited, operands must always be formatted as exact `DECIMAL`.

---

### Question 7: How does `TRUNCATE()` differ fundamentally from `ROUND()`?

#### Direct Answer
`ROUND()` inspects the next trailing digit to decide whether to increment the target digit, whereas `TRUNCATE()` purely discards all digits beyond the specified scale without adjusting the preceding digit.

#### Detailed Technical Explanation
```sql
SELECT 
    ROUND(9.999, 2) AS rounded_val,
    TRUNCATE(9.999, 2) AS truncated_val;
```

```rust
+-------------+---------------+
| rounded_val | truncated_val |
+-------------+---------------+
|       10.00 |          9.99 |
+-------------+---------------+
```
`TRUNCATE()` is an `O(1)` digit-masking operation, whereas `ROUND()` involves rounding carry-propagation logic.

---

### Question 8: What does `ROUND(x, -2)` do when given a negative second parameter?

#### Direct Answer
A negative second parameter instructs MySQL to round digits to the **left** of the decimal point (e.g., `-2` rounds to the nearest hundred, `-3` rounds to the nearest thousand).

#### Detailed Technical Explanation
```sql
SELECT 
    ROUND(1482.75, -1) AS nearest_ten,
    ROUND(1482.75, -2) AS nearest_hundred,
    ROUND(1482.75, -3) AS nearest_thousand;
```

```rust
+-------------+-----------------+------------------+
| nearest_ten | nearest_hundred | nearest_thousand |
+-------------+-----------------+------------------+
|      1480.0 |          1500.0 |           1000.0 |
+-------------+-----------------+------------------+
```

---

### Question 9: What is the operational difference between `CEIL()` (or `CEILING()`) and `FLOOR()`?

#### Direct Answer
`CEIL()` returns the smallest integer greater than or equal to `x` (rounding upward toward `+∞`), while `FLOOR()` returns the largest integer less than or equal to `x` (rounding downward toward `-∞`).

#### Detailed Technical Explanation
The difference is especially prominent on negative numbers:
- `CEIL(-2.3)` returns `-2`
- `FLOOR(-2.3)` returns `-3`

```sql
SELECT 
    CEIL(4.1) AS pos_ceil, FLOOR(4.9) AS pos_floor,
    CEIL(-4.9) AS neg_ceil, FLOOR(-4.1) AS neg_floor;
```

```rust
+----------+-----------+----------+-----------+
| pos_ceil | pos_floor | neg_ceil | neg_floor |
+----------+-----------+----------+-----------+
|        5 |         4 |       -4 |        -5 |
+----------+-----------+----------+-----------+
```

---

### Question 10: How does `ABS()` handle boundary conditions such as the minimum negative value of a signed integer type (e.g., `-9223372036854775808` in `BIGINT`)?

#### Direct Answer
In two's complement arithmetic, the magnitude of the minimum negative number `-(2⁶³)` exceeds the maximum positive value `2⁶³ - 1`. In MySQL, calling `ABS(-9223372036854775808)` results in an arithmetic overflow error under strict mode.

#### Detailed Technical Explanation
The engine throws: `ERROR 1690 (22003): BIGINT value is out of range in 'abs(-9223372036854775808)'`. To safely process such numbers, cast the operand to `DECIMAL` before applying `ABS()`:
```sql
SELECT ABS(CAST(-9223372036854775808 AS DECIMAL(25, 0))) AS safe_abs;
```

---

### Question 11: What is the difference between standard division `/` and integer division `DIV` in MySQL?

#### Direct Answer
Standard division `/` returns a fractional number (`DECIMAL` or `DOUBLE`), whereas integer division `DIV` computes the division and truncates the fractional portion, returning a `BIGINT`.

#### Detailed Technical Explanation
```sql
SELECT 
    17 / 5 AS standard_div,
    17 DIV 5 AS integer_div;
```

```rust
+--------------+-------------+
| standard_div | integer_div |
+--------------+-------------+
|       3.4000 |           3 |
+--------------+-------------+
```

---

### Question 12: What system variable controls the default number of decimal places produced by division with `/`?

#### Direct Answer
The system variable `div_precision_increment` (default value is `4`).

#### Detailed Technical Explanation
When two exact-value numbers are divided, MySQL calculates the result scale as:
`scale = scale(dividend) + div_precision_increment`
If `div_precision_increment = 4`, `10 / 3` produces `3.3333`. Modifying `SET SESSION div_precision_increment = 6` increases precision to `3.333333`.

---

### Question 13: How does MySQL handle division by zero (`x / 0`) under default SQL mode versus strict SQL mode?

#### Direct Answer
Under strict SQL mode (with `ERROR_FOR_DIVISION_BY_ZERO` enabled), division by zero in `SELECT` returns `NULL` and issues `Warning 1365: Division by 0`. In data modifying statements (`INSERT`, `UPDATE`), it terminates the query with a fatal error.

#### Detailed Technical Explanation
If `ERROR_FOR_DIVISION_BY_ZERO` is disabled, division by zero returns `NULL` without raising errors or warnings, silently injecting `NULL` values into the target table.

---

### Question 14: What is the safest SQL pattern to prevent division-by-zero crashes or warnings in production reporting queries?

#### Direct Answer
Use `NULLIF(denominator, 0)`. If the denominator is zero, `NULLIF()` transforms it into `NULL`, causing the division to safely evaluate to `NULL` without triggering warnings or errors.

#### Detailed Technical Explanation
```sql
SELECT 
    total_revenue / NULLIF(total_orders, 0) AS safe_average_order_value,
    COALESCE(total_revenue / NULLIF(total_orders, 0), 0.00) AS default_if_zero
FROM sales_summary;
```

---

### Question 15: In `MOD(n, m)`, what determines the sign of the result when one or both operands are negative?

#### Direct Answer
In MySQL, the sign of the result in `MOD(n, m)` is **always identical to the sign of the dividend `n`**, completely ignoring the sign of the divisor `m`.

#### Detailed Technical Explanation
```sql
SELECT 
    MOD(10, 3) AS p_p,
    MOD(-10, 3) AS n_p,
    MOD(10, -3) AS p_n,
    MOD(-10, -3) AS n_n;
```

```rust
+-----+-----+-----+-----+
| p_p | n_p | p_n | n_n |
+-----+-----+-----+-----+
|   1 |  -1 |   1 |  -1 |
+-----+-----+-----+-----+
```
This behavior matches the ANSI SQL standard and C/C++ runtime `%` semantics.

---

### Question 16: How does scalar `GREATEST()` differ from the aggregate function `MAX()`?

#### Direct Answer
`GREATEST()` operates horizontally across multiple columns or expressions **within a single row**. `MAX()` operates vertically across multiple rows for **a single column or expression**.

#### Detailed Technical Explanation
```sql
-- GREATEST: Across columns in one row
SELECT employee_id, GREATEST(base_salary, bonus, commission) FROM compensation;

-- MAX: Across all rows in a table
SELECT MAX(salary) FROM employees;
```

---

### Question 17: How does `GREATEST(col1, col2, col3)` behave when one of the columns contains `NULL`?

#### Direct Answer
`GREATEST()` returns `NULL` if **any argument** is `NULL`.

#### Detailed Technical Explanation
Unlike aggregate `MAX()`, which skips `NULL` records, scalar `GREATEST()` adheres strictly to Three-Valued Logic. To safeguard against NULL propagation:
```sql
SELECT GREATEST(COALESCE(col1, 0), COALESCE(col2, 0), COALESCE(col3, 0)) AS safe_max;
```

---

### Question 18: How can you clamp a numeric column between a lower bound of 10 and an upper bound of 100 using scalar functions?

#### Direct Answer
Nest `LEAST()` and `GREATEST()`: `LEAST(GREATEST(val, 10), 100)`.

#### Detailed Technical Explanation
```sql
SELECT 
    val,
    LEAST(GREATEST(val, 10), 100) AS clamped_val
FROM (
    SELECT 5 AS val UNION ALL SELECT 45 UNION ALL SELECT 150
) AS test_data;
```

```rust
+-----+-------------+
| val | clamped_val |
+-----+-------------+
|   5 |          10 |
|  45 |          45 |
| 150 |         100 |
+-----+-------------+
```

---

### Question 19: How does `RAND([seed])` generate pseudorandom numbers, and why is `ORDER BY RAND()` notoriously slow on large tables?

#### Direct Answer
`RAND()` uses a Mersenne Twister pseudorandom number generator. `ORDER BY RAND()` is slow because it assigns a random float to every row, builds an entire temporary table in memory/disk, and performs a complete `O(N log N)` filesort over all records.

#### Detailed Technical Explanation
For a 10-million row table, `ORDER BY RAND() LIMIT 1` creates 10 million random numbers, copies the rows into a temporary table, sorts all 10 million rows, and discards all but 1 row.
- Production alternative: Random primary key offset seek (`WHERE id >= FLOOR(RAND() * MAX(id)) LIMIT 1`).

---

### Question 20: How do you generate a repeatable pseudorandom sequence across query executions in MySQL?

#### Direct Answer
Pass an integer constant `seed` to `RAND(seed)` (e.g., `RAND(42)`).

#### Detailed Technical Explanation
```sql
SELECT RAND(42) AS run_1, RAND(42) AS run_2;
```
Providing an explicit seed resets the internal state of the pseudorandom generator, ensuring identical values are generated on every execution. This is essential for reproducible unit tests and repeatable data sampling.

---

### Question 21: What does `SQRT()` return when passed a negative number, and does it raise an error?

#### Direct Answer
`SQRT()` returns `NULL` and issues `Warning 3020: Invalid argument for square root`. It does not abort the query with an error.

#### Detailed Technical Explanation
In relational databases, imaginary/complex numbers are not supported in standard numeric domains. To prevent warnings in calculations where numbers may be slightly negative due to floating-point drift:
```sql
SELECT SQRT(GREATEST(variance, 0.0)) AS standard_deviation;
```

---

### Question 22: What is the difference between `POWER(x, y)` and `POW(x, y)`?

#### Direct Answer
`POW(x, y)` is an exact synonym for `POWER(x, y)`. There is zero operational or performance difference.

#### Detailed Technical Explanation
Both functions calculate xʸ. If `x` is negative and `y` is not an integer (such as `POWER(-4, 0.5)`), MySQL returns `NULL` with a warning because the result is a complex number.

---

### Question 23: What is the difference between `LN(x)`, `LOG(x)`, and `LOG10(x)` in MySQL?

#### Direct Answer
`LN(x)` and single-argument `LOG(x)` calculate the natural logarithm (base `e`). `LOG10(x)` calculates the common logarithm (base 10).

#### Detailed Technical Explanation
- `LN(x)`: Natural log base `e` (~2.71828)
- `LOG(x)`: Alias for `LN(x)`
- `LOG(b, x)`: Two-argument form calculates logarithm to arbitrary base `b` (`LN(x) / LN(b)`)
- `LOG10(x)`: Logarithm base 10 (`LOG(10, x)`)

---

### Question 24: How do you calculate a logarithm to an arbitrary base `b` in MySQL?

#### Direct Answer
Use `LOG(b, x)` or the change-of-base identity `LN(x) / LN(b)`.

#### Detailed Technical Explanation
```sql
SELECT 
    LOG(2, 64) AS log2_result,       -- 6
    LOG(16, 256) AS log16_result,    -- 2
    LN(64) / LN(2) AS identity_check; -- 6
```

```rust
+-------------+--------------+----------------+
| log2_result | log16_result | identity_check |
+-------------+--------------+----------------+
|           6 |            2 |              6 |
+-------------+--------------+----------------+
```

---

### Question 25: What happens when you supply `0` or a negative value to `LN()` or `LOG10()`?

#### Direct Answer
It returns `NULL` and issues `Warning 3020: Invalid argument for logarithm`.

#### Detailed Technical Explanation
Logarithms are undefined for `x <= 0`. In feature engineering or statistical queries, protect against zero values by using `LN(val + 1)` (commonly known as log1p) or `LN(NULLIF(val, 0))`.

---

### Question 26: Does MySQL's `SIN()`, `COS()`, and `TAN()` functions accept angles in degrees or radians?

#### Direct Answer
They strictly accept angles in **radians**.

#### Detailed Technical Explanation
Passing degrees without converting to radians produces mathematically invalid results. To evaluate trigonometric functions on degrees, always wrap the angle in `RADIANS(degrees)`.

---

### Question 27: How do you convert degrees to radians and vice-versa in pure SQL?

#### Direct Answer
Use `RADIANS(degrees)` to convert degrees to radians, and `DEGREES(radians)` to convert radians to degrees.

#### Detailed Technical Explanation
```sql
SELECT 
    RADIANS(180) AS rad_pi,           -- 3.141592653589793
    DEGREES(PI()) AS deg_180,         -- 180
    DEGREES(PI() / 2) AS deg_90;      -- 90
```

```rust
+-------------------+---------+--------+
| rad_pi            | deg_180 | deg_90 |
+-------------------+---------+--------+
| 3.141592653589793 |     180 |     90 |
+-------------------+---------+--------+
```

---

### Question 28: What precision is returned by `PI()` in MySQL 8.4?

#### Direct Answer
`PI()` returns standard IEEE 754 64-bit double precision, displaying `3.141592653589793` (16 significant decimal digits).

#### Detailed Technical Explanation
Internally, `PI()` is stored as the double-precision constant `M_PI` defined in `<cmath>` (`3.14159265358979323846`).

---

### Question 29: How is the great-circle Haversine formula implemented in MySQL for calculating distances between GPS latitude and longitude coordinates?

#### Direct Answer
The Haversine formula computes the spherical distance between two points on Earth using `SIN()`, `COS()`, `ASIN()`, `SQRT()`, and `RADIANS()` multiplied by the mean Earth radius (~6,371 km or 3,959 miles).

#### Detailed Technical Explanation
```sql
-- Distance in km between (lat1, lon1) and (lat2, lon2)
SELECT 
    6371.0 * 2 * ASIN(
        SQRT(
            POWER(SIN(RADIANS(lat2 - lat1) / 2), 2) +
            COS(RADIANS(lat1)) * COS(RADIANS(lat2)) *
            POWER(SIN(RADIANS(lon2 - lon1) / 2), 2)
        )
    ) AS distance_km;
```
For modern MySQL 8.4 spatial workloads, `ST_Distance_Sphere(POINT(lon1, lat1), POINT(lon2, lat2))` is preferred because it is optimized and natively spatial-indexed.

---

### Question 30: Why does `COS(RADIANS(90))` not evaluate to exact `0` in MySQL, and how do you handle floating-point precision drift in equality checks?

#### Direct Answer
Because `PI()` cannot be represented with infinite precision in binary floating point, `RADIANS(90)` is an approximation of π/2. Computing the cosine of an approximate π/2 yields `6.123233995736766e-17` rather than exact zero.

#### Detailed Technical Explanation
In floating-point math, never test for exact equality (`val = 0.0`). Instead:
1. Apply rounding: `ROUND(COS(RADIANS(90)), 6) = 0.0`
2. Test within an epsilon tolerance: `ABS(COS(RADIANS(90)) - 0.0) < 1e-9`

```sql
SELECT 
    COS(RADIANS(90)) AS raw_cos_90,
    ROUND(COS(RADIANS(90)), 6) AS clean_cos_90;
```

```rust
+------------------------+--------------+
| raw_cos_90             | clean_cos_90 |
+------------------------+--------------+
| 6.123233995736766e-17  |     0.000000 |
+------------------------+--------------+
```
