# Topic 11: Modifying & Deleting Data — Interview Questions

> **Category**: Relational Modeling & Core DML (Phase 2, Section 11)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 11 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/11_modifying_and_deleting_data/answers.md)

---

## 1. UPDATE Statements & Expression Mutations
1. What occurs physically inside the InnoDB storage engine when an `UPDATE` statement executes on a single row?
2. How does an in-place update differ from a delete-and-insert update within an InnoDB 16KB leaf page?
3. What is the difference between setting a column to an absolute literal value versus updating with a relative expression?
4. How do you update structured JSON documents in MySQL 8.0+ using `JSON_SET()`, `JSON_REPLACE()`, and `JSON_REMOVE()`?
5. How can you update multiple columns conditionally within a single `UPDATE` statement using a `CASE` expression?
6. When updating a table with millions of rows, why should you append an explicit `LIMIT` clause?

---

## 2. Multi-Table Mutations (UPDATE & DELETE with JOIN)
7. How does an `UPDATE ... JOIN` statement work, and what syntax specifies which joined table gets modified?
8. What dangerous non-deterministic bug occurs when updating a parent table joined to a 1:N child table without pre-aggregation?
9. How do you delete rows from one table based on matching or non-matching records in another table using `DELETE with JOIN`?
10. In `DELETE t1 FROM table_1 t1 INNER JOIN table_2 t2 ...`, why must the target alias `t1` appear before the `FROM` keyword?
11. How can you update or delete records based on subqueries, and why does MySQL throw `ERROR 1093 (HY000)` if you target the same table in a subquery?
12. What workaround resolves MySQL error 1093 when updating a table based on an aggregate subquery on the same table?

---

## 3. DELETE vs TRUNCATE vs DROP Deep-Dive
13. What are the fundamental differences between `DELETE`, `TRUNCATE TABLE`, and `DROP TABLE` in terms of SQL category, transactions, and rollback?
14. Why is `TRUNCATE TABLE` substantially faster than `DELETE FROM table` on tables containing tens of millions of rows?
15. What happens to the `AUTO_INCREMENT` sequence counter after executing `DELETE FROM table` versus `TRUNCATE TABLE`?
16. How do `DELETE` and `TRUNCATE TABLE` handle database triggers (`BEFORE DELETE` / `AFTER DELETE`)?
17. Why does `TRUNCATE TABLE` fail with `ERROR 1701` on tables referenced by a foreign key, even if both tables are empty?
18. Does running `DELETE FROM table` reclaim physical disk space back to the operating system filesystem?

---

## 4. Engine Internals: Row Locks, Undo Logs & Rollback Mechanics
19. What lock types does InnoDB acquire during an `UPDATE` or `DELETE` statement, and how does index usage affect lock granularity?
20. Why does updating an unindexed column under `REPEATABLE READ` lock every row in the table?
21. What information is recorded in the Undo Log during an `UPDATE` versus a `DELETE`?
22. How does `ROLLBACK` reconstruct previous row states using the Undo Log after an erroneous `DELETE` or `UPDATE`?
23. Why does rolling back an `INSERT` or `UPDATE` never restore or reset the `AUTO_INCREMENT` sequence counter?
24. What causes deadlocks between concurrent `UPDATE` statements running on the same table?

---

## 5. Defensive Operational Practices & High-Risk Mitigation
25. What is safe update mode (`sql_safe_updates`), and what specific query patterns does it block?
26. What is the pre-mutation "Dry Run" verification protocol, and why must you run `SELECT COUNT(*)` before any manual `UPDATE` or `DELETE`?
27. Why should database administrators and engineers disable autocommit (`START TRANSACTION;`) before performing manual data patching?
28. How does `ON DELETE RESTRICT` protect parent records from accidental deletion when child dependencies exist?
29. How should massive data purge operations (e.g. deleting 10 million old logs) be structured to prevent lock escalation and replication lag?
30. What is a "Soft Delete" pattern (`deleted_at TIMESTAMP NULL`), and what are its trade-offs compared to physical `DELETE`?
