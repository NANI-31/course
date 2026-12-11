# **Topic 29: Transaction Isolation Levels and MVCC — Interview Questions**

## **1. Transaction Isolation Levels**
1. What is transaction isolation, and why does ANSI SQL define four distinct isolation levels?
2. What is the default transaction isolation level in MySQL InnoDB, and how does it differ from PostgreSQL and Oracle defaults?
3. How do you check and modify the transaction isolation level at global, session, and single-transaction scope in MySQL 8.4?
4. What are the severe risks of using `READ UNCOMMITTED` in production systems, and is there any legitimate use case for it?
5. How does `READ COMMITTED` differ from `REPEATABLE READ` in terms of when MVCC Read Views are created and destroyed?
6. How does the `SERIALIZABLE` isolation level operate in InnoDB without relying solely on coarse two-phase table locks?

## **2. Concurrency Anomalies**
7. What is a "Dirty Read", and why is it impossible under `READ COMMITTED` and higher isolation levels?
8. What is a "Non-Repeatable Read" (Fuzzy Read), and how does `REPEATABLE READ` prevent it?
9. What is a "Phantom Read", and how does InnoDB prevent phantom reads under `REPEATABLE READ` for both non-locking reads and locking reads?
10. What is a "Lost Update" anomaly, and why doesn't standard `REPEATABLE READ` automatically prevent lost updates during blind read-modify-write cycles?
11. What is "Write Skew", and what classic application scenario illustrates this anomaly?
12. What is "Read Consistency", and why is it crucial when exporting database backups using tools like `mysqldump`?

## **3. MVCC Architecture and Internals**
13. What is Multi-Version Concurrency Control (MVCC), and what core performance problem does it solve in database engines?
14. What are the three hidden metadata columns added to every clustered index record in InnoDB, and what are their physical data sizes?
15. What is a "Roll Pointer" (`DB_ROLL_PTR`), and how does InnoDB traverse the undo log version chain to reconstruct historical row versions?
16. What is a "Read View" in InnoDB, and what four internal fields (`m_ids`, `min_trx_id`, `max_trx_id`, `m_creator_trx_id`) define its boundary?
17. Walk through the exact row visibility algorithm InnoDB uses to determine if a clustered index record or an undo log version is visible to a Read View.
18. What is the difference between how `READ COMMITTED` and `REPEATABLE READ` manage the lifecycle of an MVCC Read View?

## **4. Consistent Reads vs. Current Reads**
19. What is a "Consistent Non-Locking Read" in MySQL, and which SQL statements utilize it?
20. What is a "Current Read" (Locking Read), and which SQL statements force a current read in InnoDB?
21. Explain the surprising behavior when an `UPDATE` statement is executed under `REPEATABLE READ` on a row that was updated and committed by another transaction after the reader's snapshot was created.
22. What is the purpose of `START TRANSACTION WITH CONSISTENT SNAPSHOT`, and how does it differ from an ordinary `START TRANSACTION`?

## **5. Undo Logs, Purge Threads, and Performance**
23. How are Undo Logs categorized in InnoDB (`INSERT` undo logs vs. `UPDATE`/`DELETE` undo logs), and when can each be discarded?
24. What is the InnoDB "Purge Thread", and what is its role in garbage-collecting old row versions from undo tablespaces?
25. What is the "History List Length" (HLL), and why does an unclosed, long-running transaction cause HLL to explode and degrade database performance?
26. What is Undo Tablespace Truncation in MySQL 8.4 (`innodb_undo_log_truncate`), and how does it prevent disk space exhaustion?

## **6. Production Tuning, Trade-Offs, and Best Practices**
27. Why do high-volume e-commerce and social media platforms frequently switch their default isolation level from `REPEATABLE READ` to `READ COMMITTED`?
28. How does switching from `REPEATABLE READ` to `READ COMMITTED` affect gap locking, next-key locking, and deadlock frequency?
29. What happens to secondary index lookups under MVCC? Does a secondary index B+ tree contain `DB_TRX_ID` and `DB_ROLL_PTR`?
30. How does `mysqldump --single-transaction` leverage MVCC to take consistent, non-locking hot backups of terabyte-scale databases in production?
