# **Topic 32: MySQL Triggers and Scheduled Events — Interview Questions**

## **1. Trigger Fundamentals and Timing Events**
1. What is a database trigger, and what are the six distinct timing events supported by MySQL?
2. What is the fundamental operational difference between a `BEFORE` trigger and an `AFTER` trigger?
3. Can a trigger be attached to a View, Temporary Table, or System Table? Explain MySQL's restrictions.
4. What privileges are required to create and manage triggers in MySQL 8.4?
5. How do you inspect all triggers defined on a table using `SHOW TRIGGERS` and `information_schema.triggers`?
6. Can a single table have multiple triggers defined on the exact same event (e.g., two `BEFORE INSERT` triggers)? How is execution order governed?

## **2. OLD and NEW Pseudo-Records**
7. Explain the availability and mutability of the `OLD` and `NEW` pseudo-record references across `INSERT`, `UPDATE`, and `DELETE` triggers.
8. In which specific trigger event can column values be modified in-place using `SET NEW.column = value;`?
9. Why does attempting to access `OLD` in an `INSERT` trigger or `NEW` in a `DELETE` trigger result in a compilation error?
10. How should field-level modifications be compared in an `UPDATE` trigger when columns can contain `NULL` values?
11. What happens if an unhandled error or `SIGNAL SQLSTATE '45000'` occurs inside a `BEFORE INSERT` trigger?

## **3. Trigger Applications and Business Patterns**
12. How do triggers implement Change Data Capture (CDC) and immutable audit logging for regulatory compliance?
13. How can a `BEFORE` trigger be used to enforce complex multi-table validation constraints that standard `CHECK` constraints cannot express?
14. How are derived values (such as parent table counter caches or total balances) maintained automatically via triggers?
15. Explain how triggers can enforce soft-delete patterns or automatically archive deleted rows into history tables.
16. What happens if an `INSERT IGNORE` statement encounters a `SIGNAL SQLSTATE '45000'` inside a `BEFORE INSERT` trigger?
17. Can triggers be used to replicate data to an external database or message broker? What are the architectural downsides?

## **4. Trigger Constraints, Limitations, and Mutating Table Errors**
18. What is the "Mutating Table" error (`ERROR 1442`), and why does MySQL forbid a trigger from updating the table it is attached to?
19. Why are transaction management statements (`START TRANSACTION`, `COMMIT`, `ROLLBACK`) strictly prohibited inside trigger definitions?
20. Can a trigger return tabular result sets to the client application? What error is raised if a raw `SELECT` is executed?
21. Can foreign key cascading actions (`ON DELETE CASCADE`, `ON UPDATE CASCADE`) fire triggers on child tables?
22. What are "Trigger Cascades" and how can circular trigger chains cause server deadlocks?

## **5. MySQL Event Scheduler Architecture**
23. What is the MySQL Event Scheduler, and what is the difference between a scheduled event and an operating system cron job?
24. What system variable controls the Event Scheduler, and what are the three possible states (`ON`, `OFF`, `DISABLED`)?
25. How do you configure a One-Time event vs. a Recurring event using `CREATE EVENT`?
26. What is the role of `ON COMPLETION PRESERVE` in event scheduling?
27. How does MySQL handle scheduled events on read-only replicas in a replication topology (`DISABLE ON SLAVE`)?

## **6. Event Management, Diagnostics, and Production Hazards**
28. How do you inspect scheduled event execution history and upcoming run times using `information_schema.events`?
29. What is the "Overlapping Execution Hazard" in high-frequency recurring events, and how do advisory locks (`GET_LOCK`) mitigate it?
30. How are errors in scheduled event execution logged and monitored, given that events have no interactive client terminal?
