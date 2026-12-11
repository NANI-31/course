# Topic 06: Table Creation & DDL — Interview Questions

> **Category**: Foundations & Architecture (Phase 1, Section 6)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 06 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/06_table_creation_and_ddl/answers.md)

---

## 1. Table Creation & Basic Constraints
1. What occurs internally inside the MySQL Data Dictionary and filesystem when a `CREATE TABLE` statement executes?
2. What is the difference between a column-level constraint and a table-level constraint?
3. Why is it an architectural best practice to assign explicit names to constraints?
4. How did the enforcement of `CHECK` constraints change between MySQL 5.7 and MySQL 8.0?
5. How does a `UNIQUE` constraint handle multiple `NULL` values according to SQL standards?
6. Can a column with a `DEFAULT` constraint evaluate dynamic runtime expressions in MySQL 8.0?

---

## 2. Primary Keys, Auto-Increment & Clustered Indexes
7. Explain how the `PRIMARY KEY` dictates the physical on-disk clustered index layout in InnoDB.
8. What happens physically inside InnoDB if a table is created without an explicit `PRIMARY KEY`?
9. Why are sequentially increasing integers (`BIGINT AUTO_INCREMENT`) preferred as primary keys over random UUID strings?
10. Can a table have multiple `AUTO_INCREMENT` columns in MySQL?
11. Why does an `AUTO_INCREMENT` sequence exhibit numerical gaps, and does `ROLLBACK` reset the counter?
12. What is a composite primary key, and in which database modeling scenarios is it required?

---

## 3. Schema Introspection & Metadata Exploration
13. What is the difference between `DESCRIBE table_name;` and `SHOW CREATE TABLE table_name;`?
14. How do you inspect all secondary and primary indexes defined on a table using SQL?
15. What is the architectural role of `information_schema.TABLES` versus `information_schema.COLUMNS`?
16. Why is `information_schema.TABLES.TABLE_ROWS` only an approximation for InnoDB tables?
17. How can you query all tables across an entire MySQL server that contain a specific column name?
18. What information does the `Extra` column provide in `DESCRIBE` output?

---

## 4. Table Alteration & Online DDL Algorithms
19. What are the three Online DDL algorithms supported by InnoDB (`INSTANT`, `INPLACE`, `COPY`)?
20. Which common schema alteration operations can be completed using `ALGORITHM=INSTANT` in MySQL 8.0?
21. What is the difference between `MODIFY COLUMN`, `CHANGE COLUMN`, and `RENAME COLUMN`?
22. Why can running `MODIFY COLUMN` without restating all original constraints inadvertently drop `NOT NULL` rules?
23. How does `LOCK=NONE` allow concurrent read and write operations during an in-place table alteration?
24. What happens when an `ALTER TABLE` statement attempts to drop a column referenced by an active foreign key?

---

## 5. Table Cloning, Truncation & Physical Maintenance
25. What is the critical structural difference between `CREATE TABLE ... LIKE` and `CREATE TABLE ... AS SELECT` (CTAS)?
26. How does `TRUNCATE TABLE` differ from `DELETE FROM table;` in terms of performance and undo logging?
27. Why does `TRUNCATE TABLE` fail if the target table is referenced by a foreign key constraint?
28. What physical action does `OPTIMIZE TABLE` perform on an InnoDB table, and why does it require free disk space?
29. What is the purpose of `CHECK TABLE`, and how does it detect physical tablespace corruption?
30. Why is `REPAIR TABLE` unsupported for InnoDB tables, and how are corrupted InnoDB tables recovered?
