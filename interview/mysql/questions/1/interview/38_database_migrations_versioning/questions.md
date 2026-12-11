# **Topic 38: Database Migrations and Schema Versioning — Interview Questions**

## **1. Online DDL Mechanics & Algorithms**
1. What is InnoDB Online DDL in MySQL 8.4, and what are the differences between `ALGORITHM = INSTANT`, `INPLACE`, and `COPY`?
2. Which DDL operations support `ALGORITHM = INSTANT` in MySQL 8.4, and why do they complete in zero milliseconds?
3. How does `ALGORITHM = INPLACE` allow concurrent DML (`INSERT`, `UPDATE`, `DELETE`) writes while an index is being built or a table rebuilt?
4. What is the role of the Online DDL Log (`innodb_online_alter_log_max_size`), and what causes `ERROR 1799` during large table migrations?
5. What happens if an `ALTER TABLE` statement does not explicitly specify an `ALGORITHM` or `LOCK` clause?

## **2. Metadata Locks (MDL) & Production Hazards**
6. What is a Metadata Lock (MDL), and why does an `ONLINE` or `INSTANT` DDL operation still require an exclusive metadata lock?
7. Explain the "Metadata Lock Connection Pileup" catastrophe. How can an `ALTER TABLE` cause application-wide connection pool exhaustion in seconds?
8. How does configuring `lock_wait_timeout` protect production databases during migration execution?
9. How do you identify which connection thread is blocking an `ALTER TABLE` using `performance_schema.metadata_locks`?
10. What open-source tools (such as `gh-ost` and `pt-online-schema-change`) exist to bypass MySQL metadata locks entirely on legacy tables?

## **3. Zero-Downtime Migration Patterns**
11. What is the Expand and Contract (Parallel Run) migration pattern, and why is it mandatory for zero-downtime continuous deployment?
12. How do you safely rename a production database column without taking down the application during rolling deployment?
13. How do you safely split an existing column (e.g. `full_name` into `first_name` and `last_name`) using dual-writing?
14. What is the role of database triggers vs. application-layer dual-writing during the transition phase of an expand/contract migration?
15. When should the "Contract" phase (dropping old deprecated columns) be executed relative to the application release cycle?

## **4. Migration Versioning & Script Governance**
16. What is Schema Versioning, and why is manual execution of ad-hoc SQL scripts forbidden in production engineering?
17. Why are applied migration scripts considered **immutable** in version control, and what happens if a developer edits an already-applied script?
18. What is the difference between a Versioned Migration (`V<Version>__*.sql`) and a Repeatable Migration (`R__*.sql`)?
19. What is the difference between a "Forward Migration" (Roll-Forward) and a "Rollback Script", and why do high-performing engineering teams prefer rolling forward?
20. Why can executing a destructive rollback script (`DROP COLUMN`) cause irreversible data loss on a failed production release?

## **5. Batched Data Migrations & Resource Management**
21. Why is running a massive data migration in a single statement (e.g. `UPDATE users SET status = 'ACTIVE' WHERE ...`) dangerous on multi-million row tables?
22. How do single massive data updates impact the InnoDB Buffer Pool, Redo Log, Undo Log, and replication lag?
23. How do you structure a Batched Data Migration loop using primary key ranges (`WHERE id BETWEEN ? AND ?`) and explicit commits?
24. What is the purpose of adding sleep intervals (`DO SLEEP(0.05)`) between data migration batches?
25. How do you safely backfill `NOT NULL` columns with default values on billion-row tables?

## **6. Tooling Ecosystem & CI/CD Pipelines**
26. Compare the core philosophies of **Flyway**, **Liquibase**, and **Alembic**. When would you select each tool?
27. How does Liquibase use `DATABASECHANGELOGLOCK` to manage concurrency across clustered deployment workers?
28. What failure occurs when a deployment worker crashes while holding `DATABASECHANGELOGLOCK`, and how is it resolved?
29. How does Alembic's `--autogenerate` detect schema diffs between SQLAlchemy Python models and MySQL databases, and what are its blind spots?
30. How should automated migration testing be integrated into continuous integration (CI) pipelines before merging pull requests?
