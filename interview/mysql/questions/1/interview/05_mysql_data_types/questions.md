# Topic 05: MySQL Data Types — Interview Questions

> **Category**: Foundations & Architecture (Phase 1, Section 5)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 05 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/05_mysql_data_types/answers.md)

---

## 1. Numeric Data Types & Precision
1. What are the storage requirements and range boundaries for `TINYINT`, `SMALLINT`, `MEDIUMINT`, `INT`, and `BIGINT`?
2. What is the difference between `SIGNED` and `UNSIGNED` integers in MySQL?
3. What is the fundamental difference between fixed-point `DECIMAL(M, D)` and floating-point `FLOAT` / `DOUBLE`?
4. Why is `DECIMAL` mandatory for financial currency calculations rather than `FLOAT` or `DOUBLE`?
5. What does the display width in legacy integer definitions like `INT(11)` signify, and did it alter storage bounds?
6. How does the `BIT(M)` data type work, and what is its maximum bit length?

---

## 2. String Data Types (CHAR, VARCHAR, BINARY, VARBINARY)
7. What is the architectural difference between `CHAR(M)` and `VARCHAR(M)` in terms of physical storage and space padding?
8. When should an engineer prefer `CHAR` over `VARCHAR`? Provide three concrete examples.
9. How does `VARCHAR` store length information, and how many bytes of overhead does it require for lengths over 255?
10. What is the maximum row size limit in MySQL, and how does it restrict the maximum size of a `VARCHAR` column?
11. How do `BINARY(M)` and `VARBINARY(M)` differ from `CHAR(M)` and `VARCHAR(M)`?
12. Why is storing UUIDs as `BINARY(16)` vastly superior to storing them as `VARCHAR(36)`?

---

## 3. Enumerations, Sets & Large Text Objects
13. How does MySQL physically store `ENUM` columns, and what is the maximum number of distinct elements it supports?
14. Why can ordering by an `ENUM` column produce unexpected sort results in query output?
15. What is the `SET` data type, and how does its internal binary bitmask representation work?
16. What are the four variants of the `TEXT` family (`TINYTEXT`, `TEXT`, `MEDIUMTEXT`, `LONGTEXT`), and what are their maximum capacities?
17. What performance penalty occurs when queries sort or aggregate tables containing `TEXT` or `BLOB` columns?
18. Can `TEXT` or `BLOB` columns be assigned default values in MySQL 8.0?

---

## 4. Temporal Data Types (DATETIME vs. TIMESTAMP)
19. What is the defining architectural difference between `DATETIME` and `TIMESTAMP` in MySQL?
20. What is the "Year 2038 Problem", and how does it specifically affect MySQL `TIMESTAMP` columns?
21. What is the storage size in bytes for `DATE`, `TIME`, `DATETIME`, and `TIMESTAMP` in modern MySQL?
22. How do you configure microsecond or millisecond fractional seconds precision on temporal columns?
23. How do `DEFAULT CURRENT_TIMESTAMP` and `ON UPDATE CURRENT_TIMESTAMP` automate row audit logging?
24. Why is wrapping an indexed date column in a function like `YEAR(created_at) = 2026` an anti-pattern?

---

## 5. Specialized Types (JSON, BLOB, Spatial) & Type Conversion
25. What are the key differences between the `TEXT` and `BLOB` data type families?
26. How does MySQL physically store native `JSON` documents to achieve high-performance key lookups?
27. What are OpenGIS spatial data types, and what is the purpose of `SRID 4326`?
28. What is the difference between `POINT`, `LINESTRING`, and `POLYGON` in MySQL GIS?
29. How does implicit type coercion in a `WHERE` clause suppress B+tree index usage when comparing strings to numbers?
30. Explain Three-Valued Logic (3VL) and why `NULL = NULL` evaluates to `NULL` rather than `TRUE`.
