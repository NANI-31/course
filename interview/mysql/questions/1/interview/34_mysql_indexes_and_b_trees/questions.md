# **Topic 34: MySQL Indexes and Optimization Strategies — Interview Questions**

## **1. InnoDB B+ Tree Architecture & Clustered Indexes**
1. How does MySQL InnoDB physically implement a B+ Tree index, and how does a B+ Tree differ from a standard B-Tree?
2. What is a Clustered Index, and why can an InnoDB table have strictly one clustered index?
3. What is the fallback mechanism if a developer creates an InnoDB table without declaring an explicit `PRIMARY KEY`?
4. What is a Secondary Index in InnoDB, and what exact data is stored inside its leaf pages?
5. Explain the mechanical steps of a "Bookmark Lookup" (Double Lookup) when querying data via a secondary index.
6. What is the fan-out of an InnoDB B+ Tree, and why can a 3-level B+ Tree support tens of millions of records within 16 KiB pages?

## **2. Specialized Index Types and Design Strategies**
7. What is a Composite Index, and how are multi-column keys physically ordered inside B+ tree pages?
8. What is a Prefix Index, and what are its performance advantages and architectural limitations on string columns?
9. How do Functional (Expression-Based) Indexes work in MySQL 8.4, and what problems do they solve?
10. What is an Invisible Index, and how do DBAs use invisible indexes to safely deprecate and drop unused indexes in production?
11. How do Descending Indexes function natively in MySQL 8.4 compared to earlier versions that scanned indexes backward?
12. What is the fundamental architectural difference between an InnoDB B+ Tree index, a Full-Text Inverted Index, and a Spatial R-Tree index?

## **3. Covering Indexes and Query Plan Elimination**
13. What is a Covering Index, and what specific notation in `EXPLAIN` (`Extra: Using index`) indicates an index-only scan?
14. Why does a covering index completely eliminate random I/O during query execution?
15. In an InnoDB secondary index, are primary key columns automatically included in the index leaf pages? How does this enable unexpected covering indexes?
16. How does Index Condition Pushdown (ICP) differ from a Covering Index?
17. What are the storage and memory trade-offs of expanding an index to make it fully covering?

## **4. The Leftmost-Prefix Rule & Composite Index Mechanics**
18. Explain the Leftmost-Prefix Rule for composite indexes. Given an index on `(A, B, C)`, which `WHERE` clause permutations can perform an index seek?
19. What happens to composite index utilization when a range condition (`>`, `<`, `BETWEEN`, `LIKE 'prefix%'`) is evaluated on column `B` in an index `(A, B, C)`?
20. What is the recommended heuristic for column ordering when designing composite indexes across equality, sorting, and range predicates?
21. Why does `WHERE col_b = 10 AND col_a = 5` successfully use an index on `(col_a, col_b)` even though the query order is reversed?
22. How does the presence of `ORDER BY` and `GROUP BY` influence composite index column ordering?

## **5. Selectivity, Cardinality, and Optimizer Cost Modeling**
23. What is Index Selectivity, and how is it mathematically calculated from Cardinality and Total Table Rows?
24. Why does the MySQL Cost-Based Optimizer (CBO) choose a Full Table Scan over an index seek when a query matches 20% to 30% of rows in a table?
25. How does InnoDB estimate index cardinality, and why is the cardinality displayed in `SHOW INDEX` an approximation rather than an exact count?
26. What does `ANALYZE TABLE` do under the hood, and when should it be scheduled in production database maintenance?
27. How does implicit data type conversion (e.g. comparing a `VARCHAR` column to an unquoted integer literal) invalidate index usage?

## **6. Write Amplification, Page Splits, and Maintenance**
28. What is Write Amplification, and how does maintaining multiple secondary indexes degrade `INSERT`, `UPDATE`, and `DELETE` throughput?
29. What is a B+ Tree Page Split, when does it occur, and why do sequential `AUTO_INCREMENT` keys avoid the page split penalty associated with random UUID keys?
30. What causes B+ tree index fragmentation, and what commands (`OPTIMIZE TABLE` or `ALTER TABLE ... FORCE`) reclaim physical disk space?
