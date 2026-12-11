# Topic 07: Relational Database Design — Interview Questions

> **Category**: Relational Modeling & Core DML (Phase 2, Section 7)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 07 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/07_relational_database_design/answers.md)

---

## 1. Conceptual Modeling & Entity-Relationship Architecture
1. What are the three core design phases in relational database engineering (Conceptual, Logical, Physical), and what is the artifact produced at each phase?
2. What defines a strong entity versus a weak entity in Entity-Relationship (ER) modeling?
3. How do simple, composite, multi-valued, and derived attributes differ, and how is each mapped into a physical relational schema?
4. What is the difference between Cardinality and Modality (Participation) in an ER diagram?
5. How does Crow's Foot notation represent optional one, mandatory one, optional many, and mandatory many relationships?
6. Why does conceptual ER modeling remain technology-agnostic while physical schema design depends heavily on MySQL InnoDB internals?

---

## 2. Relational Cardinality & Mapping Patterns
7. How is a One-to-One (1:1) relationship physically implemented in MySQL, and what constraint prevents it from degrading into a 1:N relationship?
8. In a One-to-Many (1:N) relationship, which table must contain the foreign key column (parent or child)?
9. Why can a Many-to-Many (M:N) relationship never be implemented directly between two tables in relational algebra without an associative junction table?
10. What columns should comprise the Primary Key of an associative junction table?
11. How do you model a Self-Referencing (recursive) relationship in MySQL, and give two production enterprise use cases?
12. When modeling a self-referencing hierarchy (such as an organizational tree), what query construct is required in MySQL 8.0+ to retrieve all ancestors or descendants?

---

## 3. Foreign Key Constraints, Cascades & Referential Integrity
13. What is referential integrity, and how does the InnoDB storage engine enforce it?
14. What are the differences between `ON DELETE CASCADE`, `ON DELETE SET NULL`, and `ON DELETE RESTRICT`?
15. What is the difference between `RESTRICT` and `NO ACTION` in MySQL InnoDB?
16. Does MySQL require an index on a foreign key column in the child table, and what happens if one does not exist when the constraint is added?
17. Why is `ON DELETE CASCADE` dangerous when applied to a self-referencing management hierarchy?
18. Can a foreign key reference a column in another table that is not a `PRIMARY KEY`?

---

## 4. Enterprise Schema Design & Data Type Choices
19. What factors influence whether a table should use a surrogate key (`BIGINT AUTO_INCREMENT`) versus a natural composite primary key?
20. Why should financial amounts in transaction tables never be stored as `FLOAT` or `DOUBLE`?
21. When designing an order processing schema, why must `order_items` record a historical price rather than dynamically joining to `products.price`?
22. What are the trade-offs of storing user authentication passwords using `CHAR(60)` versus `VARCHAR(255)`?
23. What are the database schema naming conventions for tables, primary keys, foreign keys, and indexes?
24. How should soft deletes be implemented in enterprise user schemas, and what index considerations arise with soft-delete flags?

---

## 5. Anti-Patterns, Performance & High-Scale Relational Pitfalls
25. Explain the "Comma-Separated Values in a Single Column" anti-pattern and why it destroys relational database performance.
26. What performance problem arises when using random UUIDv4 strings as InnoDB clustered primary keys compared to auto-incrementing integers?
27. How does an "idempotency key" in a payment transactions table prevent duplicate billing during network timeouts?
28. What is an orphan record, how does it occur in unconstrained schemas, and how do you identify orphan records with SQL?
29. Why should you avoid having too many nullable columns in high-throughput transactional tables?
30. When is an Entity-Attribute-Value (EAV) pattern considered an anti-pattern in relational databases, and what modern MySQL feature replaces it?
