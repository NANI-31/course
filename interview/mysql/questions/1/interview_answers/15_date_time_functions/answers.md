# Technical Interview Answers: Date and Time Functions

---

### Question 1: What is the fundamental operational difference between `NOW()` and `SYSDATE()` in MySQL?

#### Direct Answer
`NOW()` returns a constant timestamp captured at the exact moment the query or statement **began execution**, whereas `SYSDATE()` returns the dynamic, real-time operating system clock time at the moment the function **is physically evaluated**.

#### Detailed Technical Explanation
In MySQL's query execution engine, `NOW()` binds to `thd->query_start()`, guaranteeing that all rows evaluated within that statement see an identical, deterministic timestamp. In contrast, `SYSDATE()` queries the system clock per row.

```sql
SELECT NOW(), SLEEP(1), NOW();       -- Both NOW() return identical timestamps
SELECT SYSDATE(), SLEEP(1), SYSDATE(); -- Second SYSDATE() returns 1 second later
```

```rust
+---------------------+----------+---------------------+
| NOW()               | SLEEP(1) | NOW()               |
+---------------------+----------+---------------------+
| 2026-11-24 00:48:00 |        0 | 2026-11-24 00:48:00 |
+---------------------+----------+---------------------+
```

---

### Question 2: Why is using `SYSDATE()` dangerous in MySQL replication environments?

#### Direct Answer
Because `SYSDATE()` is non-deterministic, statements replicated using statement-based replication (SBR) evaluate at different timestamps on replicas than on the source, creating silent data drift between primary and replica nodes.

#### Detailed Technical Explanation
When binary logging is set to `statement`, the SQL string is re-executed on replicas. If a query uses `SYSDATE()`, network latency or queue delays cause the replica to write different timestamps. While `--sysdate-is-now` can force `SYSDATE()` to alias `NOW()`, production architectures rely on row-based replication (RBR) or enforce `NOW()`.

---

### Question 3: How does `CURRENT_TIMESTAMP()` relate to `NOW()`, and can either accept fractional seconds precision?

#### Direct Answer
`CURRENT_TIMESTAMP()` is a standard ANSI SQL synonym for `NOW()`. Both accept an optional fractional seconds precision parameter `fsp` from `0` to `6` (e.g., `NOW(3)` for milliseconds, `NOW(6)` for microseconds).

#### Detailed Technical Explanation
Without arguments, both default to 0 fractional digits (`'YYYY-MM-DD HH:MM:SS'`). In InnoDB row storage, 0 fractional seconds requires 5 bytes of storage; 1–2 fractional digits require +1 byte; 3–4 require +2 bytes; 5–6 require +3 bytes (up to 8 bytes total).

```sql
SELECT NOW() AS sec_ts, NOW(3) AS ms_ts, NOW(6) AS us_ts;
```

```rust
+---------------------+-------------------------+----------------------------+
| sec_ts              | ms_ts                   | us_ts                      |
+---------------------+-------------------------+----------------------------+
| 2026-11-24 00:48:15 | 2026-11-24 00:48:15.124 | 2026-11-24 00:48:15.124890 |
+---------------------+-------------------------+----------------------------+
```

---

### Question 4: What is the difference between `CURDATE()` and `CURTIME()`?

#### Direct Answer
`CURDATE()` returns only the current calendar date (`'YYYY-MM-DD'`), while `CURTIME()` returns only the current time of day (`'HH:MM:SS'`).

#### Detailed Technical Explanation
In string context, `CURDATE()` formats as `'YYYY-MM-DD'`; in numeric context (e.g., `CURDATE() + 0`), it returns the integer `YYYYMMDD`. Similarly, `CURTIME() + 0` returns integer `HHMMSS`.

---

### Question 5: How does MySQL ensure that multiple calls to `NOW()` within a long-running multi-statement transaction or complex query return identical values?

#### Direct Answer
Within a single statement, MySQL queries the thread execution context (`THD::query_start()`), which freezes the timestamp when statement parsing begins.

#### Detailed Technical Explanation
For multiple separate statements within a single transaction, MySQL resets `query_start()` per statement unless overridden by `SET TIMESTAMP = ...`. Thus, separate statements within a transaction observe distinct `NOW()` values, but within a single query scanning millions of rows, `NOW()` remains strictly constant across all rows.

---

### Question 6: How does `DATE(expr)` extract the date component from a `DATETIME` or string expression?

#### Direct Answer
`DATE(expr)` strips the time component (`HH:MM:SS`) and returns a pure `DATE` literal in `'YYYY-MM-DD'` format.

#### Detailed Technical Explanation
Internally, `DATE()` masks out the lower packed bits of the `DATETIME` representation corresponding to hour, minute, and second, returning a 3-byte packed integer representing the year, month, and day.

---

### Question 7: What range of values can `TIME` store in MySQL, and why can its hour component exceed 24 hours (up to 838 hours)?

#### Direct Answer
MySQL's `TIME` data type ranges from `'-838:59:59'` to `'838:59:59'`. The hour component can exceed 24 because `TIME` represents not only time of day, but also elapsed duration or interval between two events.

#### Detailed Technical Explanation
838 hours corresponds to approximately 34.9 days. It is stored as a 3-byte packed signed integer where the sign bit represents positive or negative duration.

---

### Question 8: What values do `YEAR()`, `MONTH()`, and `DAY()` return, and how do they handle "zero dates" like `'0000-00-00'`?

#### Direct Answer
- `YEAR()` returns `1000` to `9999` (or `0` for zero dates).
- `MONTH()` returns `1` to `12` (or `0`).
- `DAY()` returns `1` to `31` (or `0`).
For zero dates, all three extractors return `0` (or `NULL` if strict SQL mode rejects zero dates).

#### Detailed Technical Explanation
In MySQL 8.4 under default `NO_ZERO_DATE` and `STRICT_TRANS_TABLES`, inserting `'0000-00-00'` raises `ERROR 1067: Invalid default value` or `ERROR 1292: Incorrect date value`. If legacy zero dates exist from older versions, these functions evaluate to `0`.

---

### Question 9: How does `DAYNAME()` differ from `DAYOFWEEK()` or `WEEKDAY()`?

#### Direct Answer
`DAYNAME()` returns the full localized string name (e.g., `'Monday'`). `DAYOFWEEK()` returns the ODBC-standard integer `1` (Sunday) through `7` (Saturday). `WEEKDAY()` returns the 0-based index `0` (Monday) through `6` (Sunday).

#### Detailed Technical Explanation
| Function | Return Type | Indexing Standard | Monday Returns | Sunday Returns |
| :--- | :--- | :--- | :--- | :--- |
| `DAYNAME()` | `VARCHAR` | Linguistic string | `'Monday'` | `'Sunday'` |
| `DAYOFWEEK()`| Integer | ODBC Standard | `2` | `1` |
| `WEEKDAY()` | Integer | ISO / C Standard | `0` | `6` |

---

### Question 10: What system variable controls the language used by `DAYNAME()` and `MONTHNAME()`?

#### Direct Answer
The `lc_time_names` system variable (e.g., `SET lc_time_names = 'fr_FR';` switches output to French).

#### Detailed Technical Explanation
By default, `lc_time_names` is `'en_US'`. When changed, functions like `DAYNAME()` and `MONTHNAME()` format results according to the selected language locale without requiring schema or code changes.

```sql
SET lc_time_names = 'es_ES';
SELECT DAYNAME('2026-11-24') AS spanish_day; -- Returns 'martes'
SET lc_time_names = 'en_US';
```

---

### Question 11: In `DATE_FORMAT()`, what is the critical difference between the format specifiers `%m` and `%i`?

#### Direct Answer
`%m` represents the 2-digit numeric **month** (`01` to `12`), whereas `%i` represents the 2-digit numeric **minute** (`00` to `59`).

#### Detailed Technical Explanation
Because `%M` was assigned to month name (`'January'`), MySQL assigned `%i` to m**i**nutes to prevent collision with `%m` (month). Conflating `%m` and `%i` in `STR_TO_DATE()` causes parsing failures or corrupts time intervals.

---

### Question 12: What does `STR_TO_DATE()` do, and what does it return if the string format does not match the specifier?

#### Direct Answer
`STR_TO_DATE(str, format)` parses a raw textual string into a `DATE`, `TIME`, or `DATETIME` value. If the string does not match the format, it returns `NULL` and issues a warning under strict SQL mode.

#### Detailed Technical Explanation
```sql
SELECT STR_TO_DATE('24/11/2026 14:30', '%d/%m/%Y %H:%i') AS parsed_dt;
```

```rust
+---------------------+
| parsed_dt           |
+---------------------+
| 2026-11-24 14:30:00 |
+---------------------+
```

---

### Question 13: How does `EXTRACT(unit FROM date)` work, and what compound units (such as `YEAR_MONTH` or `DAY_HOUR`) does it support?

#### Direct Answer
`EXTRACT()` retrieves specific interval components using standard SQL syntax. It supports atomic units (`YEAR`, `MONTH`, `DAY`, `HOUR`) and compound units (`YEAR_MONTH`, `DAY_HOUR`, `DAY_MINUTE`, `DAY_SECOND`), returning an integer representation.

#### Detailed Technical Explanation
`EXTRACT(YEAR_MONTH FROM '2026-11-24')` returns integer `202611`, which is highly useful as an indexed integer partition key for monthly sharding.

---

### Question 14: How does `LAST_DAY(date)` determine the end of a month, and how does it handle leap years?

#### Direct Answer
`LAST_DAY()` returns the calendar date corresponding to the final day of the month for the given input. It is fully leap-year aware, returning `'2024-02-29'` for February in a leap year and `'2025-02-28'` in a non-leap year.

#### Detailed Technical Explanation
```sql
SELECT LAST_DAY('2024-02-10') AS leap_end, LAST_DAY('2025-02-10') AS non_leap_end;
```

```rust
+------------+--------------+
| leap_end   | non_leap_end |
+------------+--------------+
| 2024-02-29 | 2025-02-28   |
+------------+--------------+
```

---

### Question 15: How do you safely convert non-standard date strings (e.g., `'24/11/2026'`) into native MySQL `DATE` values during data ingestion?

#### Direct Answer
Use `STR_TO_DATE(input_col, '%d/%m/%Y')` inside your `LOAD DATA`, `INSERT`, or view definition.

#### Detailed Technical Explanation
```sql
INSERT INTO orders (order_date) 
VALUES (STR_TO_DATE('24/11/2026', '%d/%m/%Y'));
```
In `LOAD DATA INFILE`, use column variables to parse during staging:
```sql
LOAD DATA INFILE 'data.csv' INTO TABLE orders
(@raw_date, customer_id)
SET order_date = STR_TO_DATE(@raw_date, '%d/%m/%Y');
```

---

### Question 16: What is the syntax and behavior of `DATE_ADD()` versus `ADDDATE()`?

#### Direct Answer
When called with the `INTERVAL` keyword (`DATE_ADD(d, INTERVAL 1 DAY)`), `ADDDATE()` and `DATE_ADD()` are identical synonyms. Additionally, `ADDDATE(date, days)` supports a shorthand 2-argument form that directly adds integer days.

#### Detailed Technical Explanation
```sql
SELECT 
    DATE_ADD('2026-11-24', INTERVAL 7 DAY) AS date_add_syntax,
    ADDDATE('2026-11-24', INTERVAL 7 DAY) AS adddate_interval,
    ADDDATE('2026-11-24', 7) AS adddate_shorthand;
```

```rust
+-----------------+------------------+--------------------+
| date_add_syntax | adddate_interval | adddate_shorthand  |
+-----------------+------------------+--------------------+
| 2026-12-01      | 2026-12-01       | 2026-12-01         |
+-----------------+------------------+--------------------+
```

---

### Question 17: What happens when you add an interval of 1 month to January 31st using `DATE_ADD('2024-01-31', INTERVAL 1 MONTH)`?

#### Direct Answer
MySQL automatically caps the result at the last valid day of the target month. For 2024 (a leap year), adding 1 month to January 31st produces `'2024-02-29'`. For non-leap years, it produces `'2025-02-28'`.

#### Detailed Technical Explanation
MySQL avoids overflowing into March. However, note that adding 1 month to January 31st yields February 28th/29th, and then subtracting 1 month from February 28th yields January 28th, not January 31st. Month arithmetic is non-commutative on month boundaries.

---

### Question 18: How does `DATE_SUB()` handle negative interval expressions?

#### Direct Answer
Subtracting a negative interval (`DATE_SUB(d, INTERVAL -5 DAY)`) is mathematically equivalent to adding a positive interval, moving the date forward.

#### Detailed Technical Explanation
`DATE_SUB('2026-11-24', INTERVAL -1 DAY)` produces `'2026-11-25'`. Conversely, `DATE_ADD(d, INTERVAL -1 DAY)` moves the date backward.

---

### Question 19: What data type is returned when an interval containing hours or minutes is added to a pure `DATE` column?

#### Direct Answer
The return type automatically promotes from `DATE` to `DATETIME`.

#### Detailed Technical Explanation
```sql
SELECT 
    DATE_ADD(CAST('2026-11-24' AS DATE), INTERVAL 1 DAY) AS remains_date,
    DATE_ADD(CAST('2026-11-24' AS DATE), INTERVAL 2 HOUR) AS promoted_datetime;
```

```rust
+--------------+---------------------+
| remains_date | promoted_datetime   |
+--------------+---------------------+
| 2026-11-25   | 2026-11-24 02:00:00 |
+--------------+---------------------+
```

---

### Question 20: How do you calculate a rolling 90-day review date from a base hire date?

#### Direct Answer
Use `DATE_ADD(hire_date, INTERVAL 90 DAY)`.

#### Detailed Technical Explanation
```sql
SELECT 
    employee_id,
    hire_date,
    DATE_ADD(hire_date, INTERVAL 90 DAY) AS review_date
FROM employees;
```

---

### Question 21: What is the difference between `DATEDIFF()` and `TIMEDIFF()`?

#### Direct Answer
`DATEDIFF(expr1, expr2)` calculates `expr1 - expr2` strictly in **integer days**, ignoring time components. `TIMEDIFF(expr1, expr2)` calculates `expr1 - expr2` as a **time duration** (`'HH:MM:SS'`), preserving hours, minutes, and seconds.

#### Detailed Technical Explanation
```sql
SELECT 
    DATEDIFF('2026-11-25 10:00:00', '2026-11-24 09:00:00') AS diff_days,
    TIMEDIFF('2026-11-25 10:00:00', '2026-11-24 09:00:00') AS diff_time;
```

```rust
+-----------+-----------+
| diff_days | diff_time |
+-----------+-----------+
|         1 |  25:00:00 |
+-----------+-----------+
```

---

### Question 22: Why do `DATEDIFF(d1, d2)` and `TIMESTAMPDIFF(unit, d1, d2)` use opposite operand ordering?

#### Direct Answer
`DATEDIFF(d1, d2)` computes `d1 - d2` (left minus right), whereas `TIMESTAMPDIFF(unit, d1, d2)` computes `d2 - d1` (right minus left, representing end date minus start date).

#### Detailed Technical Explanation
`TIMESTAMPDIFF()` follows the SQL-92 standard parameter convention `(unit, datetime1, datetime2)` where the question answered is "how many units have elapsed between start date d1 and end date d2?". Inverting the parameters in `TIMESTAMPDIFF()` produces negative numbers.

---

### Question 23: How do you calculate an employee's exact age or tenure in completed years, correctly accounting for leap years and anniversary dates?

#### Direct Answer
Use `TIMESTAMPDIFF(YEAR, birth_or_hire_date, CURDATE())`.

#### Detailed Technical Explanation
Never use `DATEDIFF() / 365.25`, as leap-year distribution causes fractional drift that awards an extra year before the birthday occurs. `TIMESTAMPDIFF(YEAR, ...)` strictly evaluates calendar anniversary boundaries:
```sql
SELECT TIMESTAMPDIFF(YEAR, '2000-11-25', '2026-11-24') AS age_before_bday, -- 25
       TIMESTAMPDIFF(YEAR, '2000-11-24', '2026-11-24') AS age_on_bday;     -- 26
```

---

### Question 24: What does `TIMESTAMPDIFF()` return when calculating month differences across months of unequal lengths?

#### Direct Answer
It increments the count only when the day of the second date is greater than or equal to the day of the first date, or when the second date is the last day of its month.

#### Detailed Technical Explanation
`TIMESTAMPDIFF(MONTH, '2024-01-31', '2024-02-29')` returns `1` because February 29th is the end of the month, completing the month increment.

---

### Question 25: Can `TIMEDIFF()` be used across timestamps separated by more than 35 days? Explain the 838-hour boundary.

#### Direct Answer
No. Because `TIMEDIFF()` returns a `TIME` data type (maximum range `838:59:59`), any difference exceeding 838 hours (~34.9 days) silently saturates at `838:59:59` with a warning.

#### Detailed Technical Explanation
For time differences spanning weeks or months, always use `TIMESTAMPDIFF(SECOND, start, end)` or `TIMESTAMPDIFF(HOUR, start, end)`, which return 64-bit `BIGINT` integers with no saturation limits.

---

### Question 26: What is the "Year 2038 Problem", and how does it affect `TIMESTAMP` and `UNIX_TIMESTAMP()` in MySQL?

#### Direct Answer
The legacy `TIMESTAMP` type and `UNIX_TIMESTAMP()` store seconds as a 32-bit signed integer counting from `'1970-01-01 00:00:00' UTC`. On January 19, 2038 at 03:14:07 UTC, this counter overflows into negative numbers (`2³¹ - 1` limit).

#### Detailed Technical Explanation
`DATETIME` in MySQL 8.4 is unaffected because it is stored as a 5-byte packed binary integer supporting dates up to `'9999-12-31'`. Applications storing future dates (e.g., 30-year mortgages, lease contracts) must use `DATETIME`, not `TIMESTAMP`.

---

### Question 27: What is the operational difference between `DATETIME` and `TIMESTAMP` with regard to UTC storage and session time zones?

#### Direct Answer
`TIMESTAMP` values are converted from the client session's timezone to UTC for storage on disk, and converted back from UTC to the client session's timezone upon retrieval. `DATETIME` stores the exact input values literally with **zero timezone conversion**.

#### Detailed Technical Explanation
| Attribute | `DATETIME` | `TIMESTAMP` |
| :--- | :--- | :--- |
| Storage | Packed 5 bytes | Packed 4 bytes (32-bit epoch) |
| Range | `'1000-01-01'` to `'9999-12-31'` | `'1970-01-01'` to `'2038-01-19'` |
| Timezone Awareness | None (Static literal) | Automatic UTC conversion |
| Client TZ Dependency | Returns identical value in all timezones | Displays different hour depending on session `time_zone` |

---

### Question 28: How does `CONVERT_TZ()` work, and why does it return `NULL` when named time zones like `'US/Eastern'` are specified on default installations?

#### Direct Answer
`CONVERT_TZ(dt, from_tz, to_tz)` shifts a datetime across timezones. It returns `NULL` for named timezones if MySQL's system timezone tables (`mysql.time_zone`, `mysql.time_zone_name`) have not been populated using `mysql_tzinfo_to_sql`.

#### Detailed Technical Explanation
Numerical offsets (e.g., `'+00:00'`, `'-05:00'`) always work out of the box because they do not require table lookup. To enable named timezones, system administrators run:
```bash
mysql_tzinfo_to_sql /usr/share/zoneinfo | mysql -u root -p mysql
```

---

### Question 29: Why is `WHERE DATE(created_at) = CURDATE()` considered a severe performance anti-pattern on indexed columns?

#### Direct Answer
Wrapping `created_at` in the `DATE()` function prevents the query optimizer from performing an index range scan on a B+tree index, turning an `O(log N)` index seek into an `O(N)` full table scan.

#### Detailed Technical Explanation
```sql
-- ANTI-PATTERN: Scans entire table, computing DATE() for millions of rows
SELECT * FROM orders WHERE DATE(created_at) = CURDATE();

-- OPTIMAL: Sargable range seek utilizing B+Tree index
SELECT * FROM orders 
WHERE created_at >= CURDATE() 
  AND created_at <  DATE_ADD(CURDATE(), INTERVAL 1 DAY);
```

---

### Question 30: How do you design a monthly aggregation query that avoids collapsing identical months across multiple years?

#### Direct Answer
Group by both calendar year and month (e.g., `GROUP BY YEAR(order_date), MONTH(order_date)`) or group by a truncated month-start date (e.g., `GROUP BY DATE_FORMAT(order_date, '%Y-%m-01')`).

#### Detailed Technical Explanation
```sql
SELECT 
    DATE_FORMAT(hire_date, '%Y-%m-01') AS cohort_month,
    COUNT(employee_id) AS hires_count
FROM employees
GROUP BY DATE_FORMAT(hire_date, '%Y-%m-01')
ORDER BY cohort_month;
```
Grouping only by `MONTH(hire_date)` merges all Januaries (2020, 2021, 2022) into one row, destroying time series integrity.
