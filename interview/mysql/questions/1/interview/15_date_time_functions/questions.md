# Technical Interview Questions: Date and Time Functions

## 1. System Clocks, Timestamp Capture, and Determinism
1. What is the fundamental operational difference between `NOW()` and `SYSDATE()` in MySQL?
2. Why is using `SYSDATE()` dangerous in MySQL replication environments?
3. How does `CURRENT_TIMESTAMP()` relate to `NOW()`, and can either accept fractional seconds precision?
4. What is the difference between `CURDATE()` and `CURTIME()`?
5. How does MySQL ensure that multiple calls to `NOW()` within a long-running multi-statement transaction or complex query return identical values?

## 2. Temporal Part Extraction and Discrete Units
6. How does `DATE(expr)` extract the date component from a `DATETIME` or string expression?
7. What range of values can `TIME` store in MySQL, and why can its hour component exceed 24 hours (up to 838 hours)?
8. What values do `YEAR()`, `MONTH()`, and `DAY()` return, and how do they handle "zero dates" like `'0000-00-00'`?
9. How does `DAYNAME()` differ from `DAYOFWEEK()` or `WEEKDAY()`?
10. What system variable controls the language used by `DAYNAME()` and `MONTHNAME()`?

## 3. Date Formatting, Parsing, and Extraction
11. In `DATE_FORMAT()`, what is the critical difference between the format specifiers `%m` and `%i`?
12. What does `STR_TO_DATE()` do, and what does it return if the string format does not match the specifier?
13. How does `EXTRACT(unit FROM date)` work, and what compound units (such as `YEAR_MONTH` or `DAY_HOUR`) does it support?
14. How does `LAST_DAY(date)` determine the end of a month, and how does it handle leap years?
15. How do you safely convert non-standard date strings (e.g., `'24/11/2026'`) into native MySQL `DATE` values during data ingestion?

## 4. Date Arithmetic and Interval Calculations
16. What is the syntax and behavior of `DATE_ADD()` versus `ADDDATE()`?
17. What happens when you add an interval of 1 month to January 31st using `DATE_ADD('2024-01-31', INTERVAL 1 MONTH)`?
18. How does `DATE_SUB()` handle negative interval expressions?
19. What data type is returned when an interval containing hours or minutes is added to a pure `DATE` column?
20. How do you calculate a rolling 90-day review date from a base hire date?

## 5. Differences, Durations, and Age Calculations
21. What is the difference between `DATEDIFF()` and `TIMEDIFF()`?
22. Why do `DATEDIFF(d1, d2)` and `TIMESTAMPDIFF(unit, d1, d2)` use opposite operand ordering?
23. How do you calculate an employee's exact age or tenure in completed years, correctly accounting for leap years and anniversary dates?
24. What does `TIMESTAMPDIFF()` return when calculating month differences across months of unequal lengths?
25. Can `TIMEDIFF()` be used across timestamps separated by more than 35 days? Explain the 838-hour boundary.

## 6. Unix Epoch, Timezones, and Reporting Analytics
26. What is the "Year 2038 Problem", and how does it affect `TIMESTAMP` and `UNIX_TIMESTAMP()` in MySQL?
27. What is the operational difference between `DATETIME` and `TIMESTAMP` with regard to UTC storage and session time zones?
28. How does `CONVERT_TZ()` work, and why does it return `NULL` when named time zones like `'US/Eastern'` are specified on default installations?
29. Why is `WHERE DATE(created_at) = CURDATE()` considered a severe performance anti-pattern on indexed columns?
30. How do you design a monthly aggregation query that avoids collapsing identical months across multiple years?
