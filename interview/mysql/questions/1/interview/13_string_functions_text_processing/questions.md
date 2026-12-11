# Technical Interview Questions: String Functions and Text Processing

## 1. String Length and Multibyte Character Encoding
1. What is the fundamental operational difference between `LENGTH()` and `CHAR_LENGTH()` in MySQL?
2. How does MySQL's `OCTET_LENGTH()` relate to `LENGTH()` and storage memory?
3. What happens when you run `LENGTH()` versus `CHAR_LENGTH()` on a column storing 4-byte UTF-8 emojis under `utf8mb4`?
4. How does character set encoding affect the performance of string length calculations on large tables?
5. Under what circumstances can slicing a string by byte offset corrupt textual data?

## 2. Concatenation and NULL Handling
6. How does `CONCAT()` behave when one of the concatenated arguments is `NULL`? Explain the SQL three-valued logic rationale.
7. What is the syntax and advantage of `CONCAT_WS()` over standard `CONCAT()`?
8. How does `CONCAT_WS()` handle a `NULL` separator versus a `NULL` value argument?
9. How can you concatenate an arbitrary number of rows into a single delimited string in MySQL?
10. What MySQL system variable limits the maximum allowable length of a concatenated string result, and what happens when that limit is exceeded?

## 3. Substring Extraction, Slicing, and Indexing
11. Are string indices in MySQL 0-based or 1-based? What does an index of 0 return in `SUBSTRING()`?
12. How does `SUBSTRING()` behave when supplied with a negative starting position?
13. What is the difference between `LEFT()`, `RIGHT()`, and `SUBSTRING()`?
14. How does `SUBSTRING_INDEX()` work, and how can it be used to parse delimited text such as email domains or IP addresses?
15. What are the performance implications of applying `SUBSTRING()` in a `WHERE` filter on an indexed column?

## 4. Searching and Pattern Matching in Text
16. What is the difference between `INSTR()` and `LOCATE()` in MySQL?
17. What does `LOCATE()` return when the searched substring is not found?
18. How does `LOCATE()` support offset-based searching, and how does it compare to `INSTR()`?
19. How does `REPLACE()` handle substring replacement, and is it case-sensitive or case-insensitive by default?
20. When should you use `REPLACE()` versus `REGEXP_REPLACE()` in MySQL 8.4?

## 5. Casing, Whitespace Cleansing, and Padding
21. What is the difference between `TRIM()`, `LTRIM()`, and `RTRIM()`?
22. How do you remove arbitrary leading or trailing non-whitespace characters using `TRIM()`?
23. What are `LPAD()` and `RPAD()`, and what happens if the target padding length is smaller than the original string length?
24. How do `UPPER()` and `LOWER()` interact with language-specific character sets (e.g., German sharp S `ß` or Turkish dotted `i`)?
25. How do you construct fixed-width reports or padded numeric IDs in pure SQL?

## 6. Collations, Comparisons, and Empty Strings
26. How does MySQL evaluate the equality `'admin' = 'Admin'` by default under `utf8mb4_0900_ai_ci`?
27. How can you force a strictly binary, case-sensitive string comparison in a query without altering the table schema?
28. What is `STRCMP()`, and what do its return values `0`, `1`, and `-1` represent?
29. How does MySQL distinguish between an empty string `''` and `NULL` in storage, indexing, and aggregations like `COUNT(col)`?
30. How do you handle and clean user input that contains only whitespace, converting it safely to `NULL`?
