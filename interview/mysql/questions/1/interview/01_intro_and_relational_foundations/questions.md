# Topic 01: Introduction to MySQL & Relational Foundations — Interview Questions

> **Category**: Foundations & Architecture (Phase 1, Section 1)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Answers Companion**: [Topic 01 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/01_intro_and_relational_foundations/answers.md)

---

## 1. What is MySQL?
1. What is MySQL, and who owns and develops it today?
2. Is MySQL open source? Explain its licensing model.
3. What is the default storage engine in MySQL 8.0/8.4, and why was it chosen?
4. What is the primary architectural difference between MySQL and SQL?
5. Which operating systems and platforms can MySQL run on?

---

## 2. Features of MySQL
6. What are the primary enterprise features of MySQL?
7. Why is MySQL considered a lightweight and high-throughput database engine?
8. Does MySQL natively support stored procedures, triggers, and scheduled events?
9. Is MySQL horizontally or vertically scalable? Explain how scaling is achieved.
10. What are some architectural limitations of MySQL compared to distributed databases?

---

## 3. MySQL vs. SQL
11. What is the fundamental difference between MySQL and SQL?
12. Is SQL a programming language, a specification, or a database?
13. Can SQL execute or function without an underlying DBMS engine?
14. Name at least four major relational database engines other than MySQL that use SQL.
15. How do MySQL dialect-specific extensions (e.g., `LIMIT`, `IFNULL`) differ from the ANSI SQL standard?

---

## 4. RDBMS vs. DBMS
16. What is the defining difference between a flat-file DBMS and a Relational DBMS (RDBMS)?
17. Provide two real-world examples of a traditional DBMS and an RDBMS.
18. Why is MySQL classified specifically as an RDBMS?
19. How does an RDBMS differ from raw file system storage in terms of data integrity and concurrency?
20. Why is an RDBMS inherently more secure than a flat-file database system?

---

## 5. ACID Properties & Transaction Foundations
21. What does Atomicity mean in the context of relational transactions?
22. Explain Consistency in ACID with a concrete banking or financial transfer example.
23. What is Isolation in ACID? Provide a real-world analogy.
24. What is Durability in ACID, and how does write-ahead logging (WAL) guarantee it?
25. Does MySQL fully support ACID properties across all of its storage engines? Explain the role of InnoDB vs. MyISAM.
