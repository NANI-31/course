# Topic 03: MySQL Architecture & Query Processing — Interview Questions

> **Category**: Foundations & Architecture (Phase 1, Section 3)  
> **Target Level**: Mid-Level (L4) & Senior (L5) Database Engineers  
> **Answers Companion**: [Topic 03 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/03_architecture_and_query_processing/answers.md)

---

## 1. 3-Tier Server Architecture & Components
1. Describe the 3-Tier logical architecture of MySQL and the primary function of each tier.
2. How does MySQL decouple the SQL parsing and optimization engine from the physical storage layer?
3. What is the MySQL Handler API, and which low-level operations does it define?
4. What role does the MySQL Data Dictionary play in modern MySQL 8.0/8.4 architectures?
5. How does the architecture of MySQL compare to monolithic database engines like PostgreSQL or SQLite?
6. Which server components collaborate during the execution of a simple `SELECT` query?

---

## 2. Connection Handling, Threads & Thread Caching
7. Explain the default connection thread model in MySQL. How does it handle concurrent client connections?
8. What is the function of the `thread_cache_size` variable, and how does it prevent connection latency spikes?
9. What happens when the number of concurrent client connections reaches the `max_connections` limit?
10. How does the MySQL Enterprise Thread Pool plugin differ from the default one-thread-per-client model?
11. Which private memory buffers are allocated per client thread, and what are the risks of setting them too high?
12. How do you identify, inspect, and terminate an idle or long-running client connection thread?

---

## 3. Query Execution Lifecycle & Compilation
13. Outline the complete lifecycle of an SQL statement from arrival over the network to result transmission.
14. What is the difference between lexical analysis (scanning) and grammar parsing in the MySQL parser?
15. What is an Abstract Syntax Tree (AST), and at what stage of query processing is it constructed?
16. What semantic checks and query rewrites are performed by the Preprocessor before optimization?
17. Why was the MySQL Query Cache deprecated in MySQL 5.7.20 and completely removed in MySQL 8.0?
18. How do prepared statements improve execution performance and protect against SQL injection?

---

## 4. Cost-Based Optimizer (CBO) & Iterator Model
19. What is the Cost-Based Optimizer (CBO), and which catalogs provide its statistical inputs?
20. How does the optimizer decide between a Full Table Scan and a Secondary Index Range Scan?
21. What is the Volcano Iterator execution model introduced in MySQL 8.0?
22. How do you interpret an execution plan generated via `EXPLAIN FORMAT=TREE`?
23. What additional diagnostic telemetry is provided by `EXPLAIN ANALYZE` compared to standard `EXPLAIN`?
24. How does MySQL execute equi-joins when no usable indexes exist on the join condition in MySQL 8.0+?

---

## 5. InnoDB Memory & On-Disk Storage Internals
25. Describe the internal memory architecture of the InnoDB Buffer Pool and its LRU eviction algorithm.
26. What is the function of the Redo Log and Write-Ahead Logging (WAL) in guaranteeing Durability?
27. How does the Undo Log support both transaction rollback (Atomicity) and MVCC non-blocking reads (Isolation)?
28. What is the purpose of the Doublewrite Buffer, and what physical failure does it prevent?
29. How does the Change Buffer optimize secondary index write performance?
30. What is the Adaptive Hash Index (AHI), and how does InnoDB decide when to build it?
