# Topic 08: Normalization & Referential Integrity — Interview Questions

> **Category**: Relational Modeling & Core DML (Phase 2, Section 8)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 08 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/08_normalization_and_integrity/answers.md)

---

## 1. Normalization Foundations & Functional Dependencies
1. What is database normalization, and what three fundamental anomalies does it eliminate?
2. What is a functional dependency, and what is the difference between a determinant and a dependent attribute?
3. What is the formal distinction between a Superkey, a Candidate Key, and a Primary Key?
4. What is a prime attribute versus a non-prime attribute in relational dependency theory?
5. What is a partial functional dependency, and how does it differ from a transitive functional dependency?
6. Can a database relation suffer from information loss when decomposed during normalization, and what guarantees lossless-join decomposition?

---

## 2. The Normal Forms (1NF, 2NF, 3NF, BCNF, 4NF)
7. What are the strict conditions required for a table to satisfy First Normal Form (1NF)?
8. Why does a table with a single-column primary key automatically satisfy Second Normal Form (2NF) if it is already in 1NF?
9. Explain Third Normal Form (3NF) using the informal rule: "the key, the whole key, and nothing but the key".
10. In what scenario can a table be in 3NF but fail Boyce-Codd Normal Form (BCNF)?
11. What is a Multi-Valued Dependency (MVD), and how does Fourth Normal Form (4NF) prevent combinatorial Cartesian explosion?
12. Why do production enterprise relational systems rarely normalize beyond BCNF or 4NF (such as 5NF or 6NF)?

---

## 3. Foreign Key Internals & Engine Locking
13. How does InnoDB physically enforce a `FOREIGN KEY` constraint when an `INSERT` occurs on the child table?
14. What type of lock does InnoDB acquire on the parent table when validating a child foreign key insert, and how does this affect concurrent writes?
15. Why does InnoDB require an index on child foreign key columns, and what happens if the index is missing?
16. What causes MySQL `ERROR 1215 (HY000): Cannot add foreign key constraint` or `ERROR 3780 (HY000)`?
17. How does the session variable `foreign_key_checks` work, and what are the operational risks of setting it to 0 in production?
18. Can you establish a foreign key constraint between two tables residing in different MySQL schemas (databases) on the same instance?

---

## 4. Cascading Rules & Referential Constraint Enforcement
19. What is the operational difference between `ON DELETE RESTRICT` and `ON DELETE NO ACTION` in MySQL InnoDB?
20. How does `ON DELETE CASCADE` handle parent deletions across multiple hierarchical tiers (Grandparent -> Parent -> Child)?
21. What prerequisite must the child foreign key column satisfy for `ON DELETE SET NULL` to function without throwing an error?
22. What happens if a transaction executes an `UPDATE` that modifies a parent table's primary key value when `ON UPDATE CASCADE` is configured?
23. Why is `ON DELETE CASCADE` dangerous in high-volume production tables containing millions of rows?
24. How can you handle MySQL foreign key error codes `1451` and `1452` gracefully inside a stored procedure?

---

## 5. Denormalization, Anomalies & High-Concurrency Pitfalls
25. What is denormalization, and what are the legitimate architectural justifications for introducing redundancy?
26. What is the fundamental trade-off between write throughput in 3NF and read throughput in denormalized OLAP schemas?
27. How does uncontrolled denormalization lead to data drift and inconsistent reporting?
28. What pattern allows maintaining high-performance denormalized rollups without sacrificing 3NF transactional integrity?
29. How does foreign key validation impact the throughput of bulk insertion pipelines, and what is the recommended optimization strategy?
30. In distributed microservice architectures, why are physical database foreign keys across service boundaries replaced by eventual consistency and domain events?
