# **Topic 27: Transactions and ACID Properties — Interview Questions**

## **1. Transaction Fundamentals and Lifecycle**
1. What is a transaction in relational database systems, and what core problem does it solve in enterprise data engineering?
2. What is the syntactic difference between `START TRANSACTION` and `BEGIN` in MySQL, and are they completely interchangeable?
3. What is the function of the `autocommit` system variable in MySQL, and how does its behavior change inside an explicit transaction block?
4. What is the purpose of `START TRANSACTION WITH CONSISTENT SNAPSHOT`, and under which isolation level does it take effect?
5. What is the difference between `START TRANSACTION READ WRITE` and `START TRANSACTION READ ONLY` in terms of InnoDB internal transaction tracking overhead?
6. What do the clauses `AND CHAIN` and `RELEASE` do when appended to a `COMMIT` or `ROLLBACK` statement?

## **2. ACID Properties and InnoDB Internals**
7. Define the four ACID properties in the context of relational database management systems.
8. How does MySQL InnoDB guarantee the Atomicity of a transaction when a system crash or an explicit `ROLLBACK` occurs?
9. What is the Write-Ahead Logging (WAL) protocol, and how does the InnoDB Redo Log ensure Durability?
10. What is the "Torn Page" problem, and how does the InnoDB Doublewrite Buffer prevent physical database corruption during power outages?
11. How does InnoDB maintain the Consistency property across transactional boundaries (referential integrity, check constraints, and crash recovery)?
12. How does InnoDB achieve transaction Isolation without requiring aggressive read locking across concurrent sessions?

## **3. Savepoints and Partial Rollbacks**
13. What is a `SAVEPOINT` in MySQL, and what operational challenge does it solve within long-running or multi-step transactions?
14. What is the syntactic difference and operational effect between a full `ROLLBACK` and a `ROLLBACK TO SAVEPOINT`?
15. What happens to existing row locks when executing `ROLLBACK TO SAVEPOINT`? Are held locks released immediately?
16. What is the purpose of `RELEASE SAVEPOINT`, and how does it differ from rolling back to a savepoint?
17. What occurs if a transaction defines multiple savepoints using the exact same identifier name?

## **4. Implicit Commits and Transaction Traps**
18. What is an "Implicit Commit" in MySQL, and what categories of SQL statements trigger an automatic commit?
19. Why does executing a Data Definition Language (DDL) statement (e.g., `CREATE TABLE`, `ALTER TABLE`, `TRUNCATE TABLE`) automatically commit an open transaction?
20. What happens to transactional guarantees if an application performs operations against both InnoDB and MyISAM or MEMORY tables within the same transaction block?
21. What are the severe operational risks of "Dangling" or uncommitted long-running transactions in production MySQL databases?
22. How does MySQL handle an active, uncommitted transaction if the client application abruptly disconnects or the network socket terminates?

## **5. Enterprise Transaction Design and Use Cases**
23. How should a high-concurrency banking money transfer transaction be structured in MySQL to prevent negative balances and race conditions?
24. Why is wrapping external HTTP API calls (e.g., payment gateways, email dispatches) inside a database transaction boundary considered a severe anti-pattern?
25. How should high-volume batch data updates (e.g., updating 10 million rows) be architected in MySQL to avoid locking tables and exhausting undo tablespaces?
26. What is the core difference between pessimistic locking (`SELECT ... FOR UPDATE`) and optimistic concurrency control (version column) in transactional applications?

## **6. Tuning, Monitoring, and Disaster Recovery**
27. What is the trade-off between ACID durability and write throughput when configuring `innodb_flush_log_at_trx_commit` (values 0, 1, 2)?
28. What is `sync_binlog`, and why must `innodb_flush_log_at_trx_commit = 1` and `sync_binlog = 1` be paired together for true ACID replication compliance?
29. How can a database administrator inspect active transactions, locked tables, and lock wait times using `information_schema` and `performance_schema`?
30. What is the difference between an in-flight transaction rollback during normal runtime versus crash recovery roll-forward and roll-backward during MySQL server startup?
