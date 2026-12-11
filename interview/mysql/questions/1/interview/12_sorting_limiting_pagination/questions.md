# Topic 12: Sorting, Limiting & Pagination — Interview Questions

> **Category**: Relational Modeling & Core DML (Phase 2, Section 12)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 12 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/12_sorting_limiting_pagination/answers.md)

---

## 1. ORDER BY Mechanics & Filesort Algorithms
1. Why does the SQL standard state that table relations have no inherent ordering unless an explicit `ORDER BY` clause is specified?
2. What is the difference between an index-ordered scan and an InnoDB Filesort?
3. How does the MySQL Filesort algorithm decide between single-pass sorting and modified two-pass sorting based on `max_length_for_sort_data`?
4. What role does the `sort_buffer_size` system variable play during sorting, and what happens when sorted data exceeds this buffer?
5. How does MySQL optimize queries combining `ORDER BY` with `LIMIT N` using priority queue heap structures?
6. Why is sorting by positional column numbers (e.g. `ORDER BY 2, 4`) dangerous in production code?

---

## 2. Multi-Column Sorting, Expressions & NULL Value Handling
7. In a multi-column sort `ORDER BY col_a ASC, col_b DESC`, how does the engine evaluate row ordering?
8. How does MySQL treat `NULL` values during ascending (`ASC`) versus descending (`DESC`) sorts by default?
9. In PostgreSQL, developers can write `ORDER BY col ASC NULLS LAST`. How is this exact behavior achieved in MySQL 8.4?
10. Can you order by an expression or column alias defined in the `SELECT` list, and why is this permitted while aliases fail in `WHERE`?
11. How do you implement custom categorical sorting using a `CASE` expression (e.g. prioritizing `'CRITICAL'`, `'HIGH'`, `'MEDIUM'`)?
12. How does the active character set collation (e.g. `utf8mb4_0900_ai_ci` vs `utf8mb4_bin`) affect textual string sorting?

---

## 3. LIMIT, OFFSET & The Large Offset Performance Problem
13. What is the fundamental operational difference between `LIMIT 10` and `LIMIT 10 OFFSET 100`?
14. Explain the mechanics of the "Large OFFSET Problem": why does `LIMIT 1000000, 20` consume excessive database resources?
15. What is "Page Drift" in offset-based pagination, and how does concurrent insertion or deletion cause duplicate or skipped records?
16. How does the "Deferred Join" optimization pattern dramatically accelerate queries with deep offsets?
17. What is a "Top-N" query, and how does an indexed `ORDER BY ... LIMIT N` avoid reading the entire table?
18. Why should every pagination query include an unambiguous unique tie-breaker column (such as the primary key)?

---

## 4. Keyset (Cursor-Based) Pagination Architecture
19. What is Keyset (or Cursor-based) pagination, and how does it achieve constant-time `O(1)` performance regardless of pagination depth?
20. How is a forward pagination cursor structured when paginating by an auto-incrementing primary key?
21. How do you construct a keyset pagination query when the primary sorting column is non-unique (e.g. `created_at DESC`)?
22. How does keyset pagination completely eliminate the Page Drift problem?
23. What are the operational limitations of keyset pagination compared to traditional offset pagination?
24. How do you implement backward pagination (scrolling up) in a keyset cursor architecture?

---

## 5. Random Ordering, Statistical Sampling & High-Scale Pitfalls
25. What physical steps occur inside the MySQL query execution engine when executing `SELECT * FROM table ORDER BY RAND() LIMIT 1`?
26. Why does `ORDER BY RAND()` cause high CPU and I/O bottlenecks on tables with more than 100,000 rows?
27. How can you pick a single random record from a large table in sub-millisecond constant time `O(1)` using primary key seeks?
28. What is the "ID Gap" selection bias problem when picking random records via `WHERE id >= random_target_id`?
29. How does Bernoulli sampling (`WHERE RAND() < 0.05`) extract a 5% statistical random sample without performing a filesort?
30. When should random sampling be performed at the application layer (e.g. in Redis/Go/Python) rather than inside the database?
