# Topic 04: Database Management & Collations — Interview Questions

> **Category**: Foundations & Architecture (Phase 1, Section 4)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 04 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/04_database_management_and_collations/answers.md)

---

## 1. Database Logical Namespaces & File Mapping
1. What is a "database" in MySQL, and how does it relate to the concept of a "schema"?
2. How does a logical database map to the physical operating system filesystem inside the MySQL `datadir`?
3. How does the `lower_case_table_names` system variable affect database and table naming across Linux and Windows?
4. What rules and naming conventions should be followed when choosing database names in production?
5. What occurs if a database name contains special characters or hyphens (e.g., `user-analytics-db`)?
6. How do you query the total disk space consumed by each database schema on a MySQL server instance?

---

## 2. DDL Database Operations (CREATE, ALTER, DROP)
7. What is the syntax for creating a database, and why is the `IF NOT EXISTS` clause considered a best practice?
8. What does the `USE db_name;` statement accomplish in a client connection session?
9. Can queries access tables in multiple different databases simultaneously within a single SQL statement?
10. Which database attributes can be modified using the `ALTER DATABASE` statement?
11. How does MySQL 8.0.22+ support locking a database into a global `READ ONLY` mode?
12. Why is `DROP DATABASE` an instantaneous and non-transactional operation that cannot be rolled back?

---

## 3. Character Sets & Multi-Byte Encodings (utf8mb4 vs. utf8mb3)
13. What is the fundamental difference between a character set and a collation in relational databases?
14. What is the critical distinction between `utf8mb3` (legacy `utf8`) and `utf8mb4` in MySQL?
15. What happens when an application attempts to insert a 4-byte emoji (e.g., 🚀) into a column configured with `utf8mb3`?
16. Does using `utf8mb4` increase the storage requirements for standard 1-byte ASCII characters?
17. What is the default character set in MySQL 8.0/8.4, and why was it chosen?
18. How does character set choice impact B+tree index key prefix length limits in InnoDB?

---

## 4. Collations, Case Sensitivity & Sorting Rules
19. What do the suffixes `_ci`, `_cs`, and `_bin` designate in MySQL collation names?
20. What is the difference between accent-insensitive (`_ai`) and accent-sensitive (`_as`) collations?
21. What is the default collation in MySQL 8.0/8.4 (`utf8mb4_0900_ai_ci`), and what does `0900` signify?
22. How does `utf8mb4_0900_ai_ci` differ from older collations like `utf8mb4_unicode_ci` and `utf8mb4_general_ci`?
23. How does a case-insensitive collation (`_ci`) affect `UNIQUE` index constraints?
24. How can you force a case-sensitive or binary comparison in a query without altering the underlying table schema?

---

## 5. Multi-Tier Configuration & Troubleshooting Collations
25. Explain the 4-tier inheritance hierarchy for character sets and collations in MySQL.
26. What causes the `ERROR 1267 (HY000): Illegal mix of collations` error during a table `JOIN` or `UNION`?
27. How does a collation mismatch between two joined columns degrade query optimization and index performance?
28. How do you convert an existing database, table, and all its character columns to `utf8mb4` safely?
29. Which collation should be chosen for storing cryptographic hashes, base64 strings, or case-sensitive API keys?
30. Where in the MySQL Data Dictionary (`information_schema`) can you query all supported character sets and collations?
