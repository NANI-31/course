# **Topic 28: MySQL Concurrency, Locking, and Deadlocks — Interview Questions**

## **1. Concurrency and Readers vs. Writers**
1. How does MySQL's InnoDB storage engine achieve high concurrency between concurrent readers and writers without blocking?
2. Under what specific conditions does a read operation block a write operation in MySQL, and vice versa?
3. What is the operational difference between `START TRANSACTION READ ONLY` and `START TRANSACTION READ WRITE` regarding engine overhead?
4. What is "lock contention" in database systems, and what key metrics in MySQL indicate that lock contention is degrading performance?
5. Why is lock contention typically higher on tables with heavy index density during concurrent `INSERT` and `UPDATE` operations?

## **2. Lock Types and Granularities**
6. What is the fundamental difference between a Shared Lock (`S`) and an Exclusive Lock (`X`)?
7. What are Intention Locks (`IS` and `IX`) in InnoDB, and what performance problem do they solve at the table level?
8. What is a Record Lock (`LOCK_REC_NOT_GAP`), and on what physical data structure is it acquired?
9. What is a Gap Lock (`LOCK_GAP`), and what specific concurrency anomaly does it prevent?
10. What is a Next-Key Lock, and why is it the default locking unit for queries executed under `REPEATABLE READ` isolation?
11. What is an Insert Intention Lock, and how does it allow concurrent transactions to insert into the same index gap without blocking?
12. Under what specific conditions does InnoDB optimize and convert a Next-Key Lock into a simple Record Lock?

## **3. Explicit Locking Reads and Server-Level Locks**
13. What is the difference between `SELECT ... FOR SHARE` and `SELECT ... FOR UPDATE`?
14. How does `SELECT ... FOR UPDATE NOWAIT` behave when encountering a locked row, and what error is returned?
15. What is `SELECT ... FOR UPDATE SKIP LOCKED`, and why is it ideal for implementing asynchronous message queues?
16. Why should `SKIP LOCKED` never be used for financial aggregations, inventory audits, or balance calculations?
17. What are Metadata Locks (MDL) in MySQL, and how can an uncommitted `SELECT` statement paralyze an entire production database during an `ALTER TABLE`?

## **4. Lock Escalation and Memory Architecture**
18. What is lock escalation in relational database engines, and how does InnoDB's locking architecture handle millions of row locks without escalating to a table lock?
19. Where does InnoDB store lock information in memory, and how does it organize row locks by buffer pool page?
20. What happens if an `UPDATE` or `DELETE` query executes against a non-indexed column in an InnoDB table?

## **5. Deadlocks and Wait-For Graphs**
21. What is a database deadlock, and what is the mathematical model (Wait-For Graph) InnoDB uses to detect deadlocks?
22. How does InnoDB choose a "victim" transaction when a deadlock cycle is detected?
23. What error code and SQLSTATE does MySQL return to the victim transaction when a deadlock occurs?
24. What happens if `innodb_deadlock_detect` is set to `OFF`? How does InnoDB resolve deadlocks in that scenario?
25. Why is ordered locking (e.g., sorting primary keys ascending before locking) considered the primary programmatic defense against deadlocks?
26. Can deadlocks occur between two transactions inserting into a table with a `PRIMARY KEY` or `UNIQUE` index? Explain how unique key validation creates lock dependencies.

## **6. Monitoring, Diagnostics, and Retry Strategies**
27. How can an engineer extract and analyze the most recent deadlock report using `SHOW ENGINE INNODB STATUS`?
28. How do you configure MySQL to log every detected deadlock to the server error log for audit and alerting purposes?
29. How can active locks and waiting lock requests be inspected in real time using MySQL 8.4's `performance_schema.data_locks` and `data_lock_waits`?
30. What is the recommended application-layer retry pattern (exponential backoff with jitter) when catching MySQL deadlock errors?
