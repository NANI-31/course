# Topic 09: INSERT & Upsert Operations — Interview Questions

> **Category**: Relational Modeling & Core DML (Phase 2, Section 9)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 09 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/09_insert_and_upsert_operations/answers.md)

---

## 1. INSERT Grammar, Defaults & Column Mapping
1. Why is it considered an architectural anti-pattern to omit the target column list in production `INSERT` statements?
2. How does MySQL assign default values during an `INSERT` when a column is omitted versus when the keyword `DEFAULT` is explicitly passed?
3. What is the operational difference between inserting a literal `NULL` value versus omitting a nullable column with a declared `DEFAULT`?
4. How does `INSERT INTO ... SELECT` work internally, and what table locks does it acquire on the source and target tables?
5. How does `INSERT IGNORE` behave when encountering duplicate keys, and what dangerous side effects does it have on data validation?
6. When inserting multiple rows in a single batch, what does `LAST_INSERT_ID()` return, and how can an application calculate the full range of generated IDs?

---

## 2. Data Type Parsing & Type Coercion Internals
7. How does MySQL handle integer overflows when inserting numbers exceeding a column's defined bounds (e.g. inserting 300 into `TINYINT`) under strict SQL mode?
8. Why must financial monetary values be inserted into `DECIMAL` columns rather than `FLOAT` or `DOUBLE`?
9. What happens when inserting string literals containing single quotes or backslashes, and how does SQL escaping prevent syntax errors?
10. How does MySQL physically store `DATE` vs `TIMESTAMP` values, and how does the active session `time_zone` affect timestamp insertion?
11. How does MySQL validate and store structured JSON documents during an `INSERT`, and what error occurs if invalid JSON is provided?
12. How do you insert raw binary bytes into `VARBINARY` or `BLOB` columns using hex literal syntax?

---

## 3. Upsert Operations & Duplicate Key Conflicts
13. What is an UPSERT operation, and what two native MySQL statements implement it?
14. Explain the physical execution difference between `INSERT ... ON DUPLICATE KEY UPDATE` and `REPLACE INTO`.
15. Why is `REPLACE INTO` dangerous on tables that have foreign key relationships with `ON DELETE CASCADE`?
16. How does the modern MySQL 8.0.19+ row alias syntax (`AS new_row`) replace the deprecated `VALUES(col)` function in `ON DUPLICATE KEY UPDATE`?
17. What do the different "rows affected" return values (0, 1, 2) signify in an `INSERT ... ON DUPLICATE KEY UPDATE` statement?
18. How can you trick `LAST_INSERT_ID()` to return the existing primary key when `ON DUPLICATE KEY UPDATE` updates an existing row?

---

## 4. Engine Internals: Redo Logs, Undo Logs & Buffer Pool
19. What physical actions occur inside the InnoDB storage engine when an `INSERT` commits?
20. Why does every `INSERT` statement generate an Undo Log record in InnoDB?
21. What is the role of the InnoDB Change Buffer during secondary index insertions?
22. How does the `innodb_flush_log_at_trx_commit` configuration setting impact `INSERT` throughput?
23. What is an `AUTO_INCREMENT` lock (`innodb_autoinc_lock_mode`), and how does mode 2 (interleaved) optimize concurrent multi-threaded inserts?
24. How does an `INSERT` statement coordinate with the Binary Log (binlog) via Two-Phase Commit (2PC)?

---

## 5. High-Throughput Bulk Ingest & High-Concurrency Pitfalls
25. Why is batching 5,000 rows in a single `INSERT` statement drastically faster than executing 5,000 individual `INSERT` statements?
26. What MySQL configuration parameter limits the maximum payload size of a multi-row batch `INSERT` statement?
27. When performing massive data loads (e.g. 50 million rows), why is wrapping batches in explicit transactions (`START TRANSACTION ... COMMIT`) mandatory?
28. How does disabling `foreign_key_checks` and `unique_checks` accelerate bulk data loading?
29. Does MySQL support the `INSERT ... RETURNING` clause available in PostgreSQL, and what architectural alternatives exist in MySQL?
30. What causes deadlocks between concurrent `INSERT ... ON DUPLICATE KEY UPDATE` statements operating on the same unique index?
