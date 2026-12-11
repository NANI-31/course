# Topic 01: Introduction to MySQL & Relational Foundations — Interview Answers & Explanations

> **Category**: Foundations & Architecture (Phase 1, Section 1)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Questions Companion**: [Topic 01 Questions](file:///d:/Data/Github/course/mysql/interview/01_intro_and_relational_foundations/questions.md)  
> **Database Environment**: MySQL 8.4 LTS / 8.0 (`course_db`)

---

## 1. What is MySQL?

### Question 1: What is MySQL, and who owns and develops it today?
- **Direct Answer**: MySQL is an open-source Relational Database Management System (RDBMS) that stores structured data in tabular relations and provides high-concurrency access via Structured Query Language (SQL). It is owned, maintained, and actively developed by Oracle Corporation.
- **Detailed Explanation**: Originally created in 1995 by the Swedish company MySQL AB (founded by Michael "Monty" Widenius, David Axmark, and Allan Larsson), MySQL was acquired by Sun Microsystems in 2008 for approximately $1 billion, which was subsequently acquired by Oracle Corporation in 2010. MySQL powers the transactional data backbones of major internet applications (such as Meta/Facebook, Twitter/X, Uber, Netflix, and GitHub). It operates on a multi-threaded client-server architecture with a pluggable storage engine interface.

---

### Question 2: Is MySQL open source? Explain its licensing model.
- **Direct Answer**: Yes, MySQL is open source and distributed under a dual-licensing model: the GNU General Public License version 2 (GPLv2) for open-source community usage, and commercial proprietary licenses from Oracle for enterprise deployments.
- **Detailed Explanation**: Under the GNU GPLv2 license (MySQL Community Edition), users can inspect, modify, and run MySQL free of charge. However, if proprietary commercial software embeds or statically links MySQL client libraries or server binaries and distributes that software to third parties without publishing their proprietary source code under GPLv2, they must purchase an Oracle Commercial License. This dual-licensing model allows independent developers and cloud platforms to deploy MySQL freely as an external database service while protecting Oracle's intellectual property when proprietary software bundles MySQL directly.

---

### Question 3: What is the default storage engine in MySQL 8.0/8.4, and why was it chosen?
- **Direct Answer**: The default storage engine is **InnoDB**. It was chosen because it provides full ACID compliance, row-level locking for high write concurrency, foreign key referential integrity constraints, and crash recovery via Write-Ahead Logging (WAL).
- **Detailed Explanation**: Before MySQL 5.5, MyISAM was the default storage engine. MyISAM offered fast full-table sequential scans and a compact disk footprint, but it only supported table-level locking (causing severe write contention) and suffered catastrophic index corruption during ungraceful server power outages. InnoDB resolves these architectural limitations:
  - **Row-Level Locking**: Writers modifying different rows in the same table do not block one another.
  - **Crash Recovery**: Changes are written sequentially to the Redo Log (`ib_logfile` / redo logs) before dirty pages are flushed from the buffer pool to tablespaces.
  - **Foreign Keys**: Enforces parent-child cascading updates and deletes at the engine layer.
  - **MVCC (Multi-Version Concurrency Control)**: Consistent non-locking read snapshots (`SELECT` never blocks `UPDATE` or `INSERT`).

---

### Question 4: What is the primary architectural difference between MySQL and SQL?
- **Direct Answer**: SQL is an abstract declarative query language and ANSI/ISO specification, whereas MySQL is a concrete software implementation (a database server daemon and storage engine) that parses, compiles, optimizes, and executes SQL commands against physical storage.
- **Detailed Explanation**: 
  - **SQL (Structured Query Language)** defines *what* data to retrieve or mutate without specifying *how* the disk blocks, memory buffers, or index trees are navigated.
  - **MySQL (`mysqld`)** is the runtime software application. It contains the networking protocol layer, authentication subsystems, query lexer/parser, cost-based optimizer (CBO), memory manager (Buffer Pool), and physical storage engine (InnoDB) that converts SQL statements into physical disk I/O operations.

| Dimension | SQL | MySQL |
| :--- | :--- | :--- |
| **Nature** | Declarative query specification | Executable database server application |
| **Standardization** | ANSI / ISO international standard | Oracle Corporation software product |
| **Execution** | Cannot execute independently | Executes queries on host OS/hardware |
| **Examples** | `SELECT`, `JOIN`, `GROUP BY` | `mysqld.exe`, MySQL Workbench, `mysql.sock` |

---

### Question 5: Which operating systems and platforms can MySQL run on?
- **Direct Answer**: MySQL is cross-platform and natively runs on Linux (Red Hat, Ubuntu, Debian, CentOS, Rocky Linux), Microsoft Windows (x86_64), macOS (Intel and Apple Silicon), FreeBSD, and Unix variants, as well as containerized environments (Docker, Kubernetes) and managed cloud platforms (AWS RDS, GCP Cloud SQL, Azure Database for MySQL, Oracle HeatWave).
- **Detailed Explanation**: MySQL abstracts operating-system-specific primitives (thread scheduling, asynchronous I/O, memory page allocation, network sockets) through a platform abstraction layer in C++. On Linux, MySQL leverages `epoll` and `libaio` for high-throughput non-blocking asynchronous disk I/O. On Windows, it binds to I/O Completion Ports (IOCP) and can run either as a foreground console process (`mysqld --console`) or as a native Windows Service registered via `mysqld --install`.

---

## 2. Features of MySQL

### Question 6: What are the primary enterprise features of MySQL?
- **Direct Answer**: Key enterprise features include multi-threaded connection handling, pluggable storage engines, ACID transactions with row-level locking, B-tree and hash indexing, binary log replication (asynchronous, semi-synchronous, group replication), SSL/TLS network encryption, Role-Based Access Control (RBAC), and JSON document support.
- **Detailed Explanation**: In enterprise deployments, MySQL delivers:
  1. **High Availability (HA)**: MySQL InnoDB Cluster and Group Replication provide multi-primary and single-primary automatic failover via Paxos-based consensus algorithms.
  2. **Pluggable Storage Engine Architecture**: Decouples the query parser and optimizer from the underlying storage mechanics, allowing tables within the same database to use InnoDB, MEMORY, or CSV.
  3. **Enterprise Security**: Transparent Data Encryption (TDE) at rest, SASL/LDAP authentication, audit logging, and TLS 1.3 in-transit encryption.
  4. **Hybrid Relational/Document Storage**: Native `JSON` column types with binary storage format and generated column indexing via JSON functional indexes.

---

### Question 7: Why is MySQL considered a lightweight and high-throughput database engine?
- **Direct Answer**: MySQL features an efficient C/C++ memory footprint, minimal background process bloat, optimized connection threading, and the ability to serve tens of thousands of read/write queries per second using lightweight B+tree traversal and in-memory buffer pool caching.
- **Detailed Explanation**: Unlike process-per-connection database architectures (such as PostgreSQL, which spawns a discrete operating system process with dedicated virtual address space for every connected client), MySQL utilizes a multi-threaded architecture. Each client connection is handled by a lightweight OS thread allocated from an internal `thread_cache`. This drastically reduces context-switching overhead and operating system memory consumption. Furthermore, InnoDB's buffer pool caches data pages and index leaves in shared memory, allowing repeated reads and updates to complete entirely in RAM without synchronous disk read operations.

---

### Question 8: Does MySQL natively support stored procedures, triggers, and scheduled events?
- **Direct Answer**: Yes. MySQL provides full procedural SQL support including Stored Procedures, User-Defined Stored Functions, Row-Level Triggers (`BEFORE`/`AFTER` `INSERT`, `UPDATE`, `DELETE`), and an internal Event Scheduler for automated cron-like background jobs.
- **Detailed Explanation**:
  - **Stored Procedures**: Compiled blocks of SQL statements supporting control flow (`IF`, `CASE`, `WHILE`, `LOOP`), local variables, and input/output parameters (`IN`, `OUT`, `INOUT`).
  - **Stored Functions**: Deterministic or non-deterministic scalar functions callable directly inside `SELECT` and `WHERE` clauses.
  - **Triggers**: Event-driven hooks tied to table DML mutations that enforce complex business audit trails using pseudo-row variables `NEW` and `OLD`.
  - **Event Scheduler**: A dedicated background thread (`event_scheduler = ON`) that executes recurring or one-time SQL tasks at specified timestamps without external cron daemons.

---

### Question 9: Is MySQL horizontally or vertically scalable? Explain how scaling is achieved.
- **Direct Answer**: MySQL scales vertically out-of-the-box by adding CPU cores, RAM, and NVMe SSD throughput, and scales horizontally through binary log read replication, sharding (application-level or middleware like Vitess), and MySQL Group Replication/InnoDB Cluster.
- **Detailed Explanation**:
  - **Vertical Scaling (Scale-Up)**: Increasing server hardware specifications (e.g., allocating a 128 GB InnoDB Buffer Pool and 32 CPU cores). InnoDB scales well up to large memory configurations through partitioned buffer pool instances (`innodb_buffer_pool_instances`).
  - **Horizontal Read Scaling (Scale-Out)**: A primary (master) node records write transactions to its Binary Log (`binlog`). Multiple read replicas replicate these transactions asynchronously or semi-synchronously, allowing read traffic to be distributed across dozens of replica instances behind a proxy/load balancer (e.g., ProxySQL).
  - **Horizontal Write Scaling (Sharding)**: Because a single MySQL primary instance has a single write timeline, multi-terabyte write-intensive workloads shard tables across multiple autonomous database clusters based on a shard key (e.g., `user_id % N`), commonly managed by orchestration layers such as Vitess or Citus.

---

### Question 10: What are some architectural limitations of MySQL compared to distributed databases?
- **Direct Answer**: MySQL has a single-writer primary architecture by default, lacks native automatic distributed table partitioning across multi-node clusters without third-party middleware (like Vitess), and does not support distributed ACID cross-node transactions as cleanly as Spanner-like distributed databases.
- **Detailed Explanation**: 
  1. **Single-Primary Bottleneck**: Standard MySQL replication directs all DML write transactions to a single primary instance. Even in MySQL Group Replication Multi-Primary mode, concurrent write conflicts on the same row trigger certification rollbacks.
  2. **Lack of Hash Distributed Sharding**: Unlike CockroachDB, Google Spanner, or YugabyteDB, MySQL cannot automatically split a single logical table into range-partitioned tablets distributed across 50 independent machines natively.
  3. **Heavy DDL Locking History**: Although MySQL 8.0 introduced `ALGORITHM=INSTANT` for adding columns, complex schema alterations on multi-million row tables can still cause replication lag on read replicas.

---

## 3. MySQL vs. SQL

### Question 11: What is the fundamental difference between MySQL and SQL?
- **Direct Answer**: SQL is the standardized language syntax used to communicate with relational databases, whereas MySQL is the specific database engine software program that interprets that syntax and manages the physical storage of data.
- **Detailed Explanation**: 
  - **Analogy**: SQL is English (the spoken and written language), while MySQL is a person who listens to English commands, performs the work, and speaks back in English. Other people (such as PostgreSQL, Oracle DB, SQL Server) also understand English, but have different internal personalities, memories, and performance characteristics.

```rust
  [Developer / Client App]
            │
            │  Sends Declarative SQL String:
            │  "SELECT full_name, salary FROM employees WHERE salary > 70000;"
            ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ MySQL Server (mysqld)                                         │
  │  ├── 1. Connection Handler (Authenticates & allocates thread) │
  │  ├── 2. Parser & Preprocessor (Validates SQL grammar/schema) │
  │  ├── 3. Cost-Based Optimizer (Evaluates index execution plan)│
  │  ├── 4. Storage Engine (InnoDB fetches 16KB pages from disk) │
  │  └── 5. Result Formatter (Transmits binary rowset back)       │
  └──────────────────────────────────────────────────────────────┘
```

---

### Question 12: Is SQL a programming language, a specification, or a database?
- **Direct Answer**: SQL is a domain-specific declarative programming language and an ANSI/ISO standard specification; it is not a database.
- **Detailed Explanation**: SQL was designed at IBM by Donald D. Chamberlin and Raymond F. Boyce in the early 1970s (originally named SEQUEL). It was standardized by ANSI in 1986 and ISO in 1987. Unlike general-purpose imperative programming languages (like Python, C++, or Java) that dictate the exact operational sequence and loop conditions, SQL is declarative: the programmer writes *what* data they require, and the relational database's query optimizer independently determines the optimal algorithmic access path (e.g., Index Seek vs. Full Table Scan vs. Hash Join).

---

### Question 13: Can SQL execute or function without an underlying DBMS engine?
- **Direct Answer**: No. SQL is merely text syntax representing relational algebra statements; it cannot execute, allocate memory, or persist data without an underlying DBMS engine to parse, optimize, and evaluate it.
- **Detailed Explanation**: A raw SQL string stored in a text file or script has no runtime execution capability. A database management system (such as MySQL, SQLite, PostgreSQL) is strictly required to provide:
  1. The Lexical Analyzer and Grammar Parser to parse the SQL tokens into an Abstract Syntax Tree (AST).
  2. The Catalog/Data Dictionary to verify that requested tables, columns, and privilege grants exist.
  3. The Cost-Based Optimizer to compute cardinality estimates and choose index structures.
  4. The Storage Subsystem to read physical bytes from non-volatile storage and manage operating system memory.

---

### Question 14: Name at least four major relational database engines other than MySQL that use SQL.
- **Direct Answer**: Four major relational database engines are **PostgreSQL**, **Oracle Database**, **Microsoft SQL Server**, and **SQLite**.
- **Detailed Explanation**:
  1. **PostgreSQL**: An advanced open-source object-relational database known for strict standards compliance, powerful extensibility (extensions like PostGIS), and advanced data types.
  2. **Oracle Database**: A high-end commercial enterprise RDBMS renowned for massive scale, RAC (Real Application Clusters), sophisticated partitioning, and high-security enterprise features.
  3. **Microsoft SQL Server**: A commercial enterprise RDBMS tightly integrated into the Microsoft Windows Server ecosystem, .NET framework, and Azure cloud infrastructure.
  4. **SQLite**: An in-process, serverless, self-contained C-library RDBMS embedded directly into mobile applications (Android/iOS), web browsers, and desktop software.

---

### Question 15: How do MySQL dialect-specific extensions (e.g., `LIMIT`, `IFNULL`) differ from the ANSI SQL standard?
- **Direct Answer**: MySQL provides vendor-specific syntax extensions like `LIMIT ... OFFSET`, `IFNULL()`, and `ON DUPLICATE KEY UPDATE` for convenience and performance, whereas the ANSI SQL standard defines standard equivalents like `FETCH FIRST n ROWS ONLY`, `COALESCE()`, and `MERGE INTO`.
- **Detailed Explanation**: While MySQL adheres closely to ANSI SQL:2016 for core DML and DDL, it provides popular proprietary enhancements:
  - **Pagination**: MySQL popularized `LIMIT 10 OFFSET 20`. ANSI standard SQL specifies `OFFSET 20 ROWS FETCH NEXT 10 ROWS ONLY`. (MySQL 8.0 supports both).
  - **Null Coalescing**: MySQL provides `IFNULL(a, b)` which takes exactly two arguments. ANSI standard SQL mandates `COALESCE(a, b, ...)`, which accepts an arbitrary number of arguments and returns the first non-null expression.
  - **Upserts**: MySQL historically used `INSERT INTO ... ON DUPLICATE KEY UPDATE`, whereas ANSI standard SQL defines the complex `MERGE INTO ... WHEN MATCHED THEN UPDATE ... WHEN NOT MATCHED THEN INSERT` construct.

---

## 4. RDBMS vs. DBMS

### Question 16: What is the defining difference between a flat-file DBMS and a Relational DBMS (RDBMS)?
- **Direct Answer**: A basic DBMS stores data as independent, unstructured or flat records without mathematically enforced inter-table relationships, whereas an RDBMS organizes data into normalized mathematical relations (tables) and strictly enforces relational integrity constraints (Primary Keys, Foreign Keys) between them.
- **Detailed Explanation**:
  - In a traditional flat-file DBMS or key-value file store, data is stored in discrete silos (like CSV files or XML trees). Cross-referencing records requires manual application-level file scanning, leading to severe data redundancy, inconsistent duplicate updates (anomalies), and no centralized relationship enforcement.
  - In an RDBMS (based on E.F. Codd's Relational Model), entities are represented as two-dimensional tables (relations) comprising rows (tuples) and columns (attributes). Data relationships are defined via shared key attributes (Foreign Keys), allowing the database engine to guarantee referential validity across tables automatically.

---

### Question 17: Provide two real-world examples of a traditional DBMS and an RDBMS.
- **Direct Answer**: 
  - **Traditional / Non-Relational DBMS**: Berkeley DB (key-value file store) and FoxPro / dBase (flat file navigation systems).
  - **RDBMS**: MySQL and PostgreSQL.
- **Detailed Explanation**: 
  - In Berkeley DB, an application stores raw byte arrays mapped to keys. If an application developer deletes a "Department" key, Berkeley DB has no awareness that "Employee" records hold references to that department.
  - In MySQL (an RDBMS), tables `departments` and `employees` are linked via a `FOREIGN KEY (department_id) REFERENCES departments(id)`. If an attempt is made to drop a department that still has active employees, the InnoDB engine rejects the query with an integrity violation error (`Error 1451: Cannot delete or update a parent row: a foreign key constraint fails`).

---

### Question 18: Why is MySQL classified specifically as an RDBMS?
- **Direct Answer**: MySQL is classified as an RDBMS because it implements E.F. Codd's Relational Model: data is structured into two-dimensional relational tables with defined schemas, tables are joined using relational algebra operators, and entity/referential integrity is enforced via Primary and Foreign Keys.
- **Detailed Explanation**: MySQL complies with foundational RDBMS requirements:
  1. **Tabular Storage**: Information is modeled purely as sets of tuples in relations.
  2. **Relational Operators**: Supports relational algebra operations: Selection (`WHERE`), Projection (`SELECT cols`), Cartesian Product (`CROSS JOIN`), Natural/Theta Join (`INNER JOIN`), Union (`UNION`), and Difference (`EXCEPT` in MySQL 8.0.31+).
  3. **Integrity Constraints**: Enforces Domain Integrity (data types, `CHECK` constraints), Entity Integrity (`PRIMARY KEY`, `NOT NULL`), and Referential Integrity (`FOREIGN KEY ... REFERENCES ... ON DELETE CASCADE`).

---

### Question 19: How does an RDBMS differ from raw file system storage in terms of data integrity and concurrency?
- **Direct Answer**: Raw file systems allow uncontrolled concurrent writes leading to file corruption or lost updates and have no automated schema enforcement, whereas an RDBMS provides multi-user concurrency control (ACID transactions, locking, MVCC) and guarantees atomic, valid, durable mutations.
- **Detailed Explanation**:

| Feature | Raw File System Storage (e.g., CSV / JSON) | RDBMS (MySQL with InnoDB) |
| :--- | :--- | :--- |
| **Concurrency** | OS locks entire file or allows overwriting; race conditions corrupt data | Fine-grained row-level locking + MVCC non-blocking snapshots |
| **Data Integrity** | Any text can be appended; no type, range, or relational checks | Strict data typing, `CHECK` constraints, foreign keys, not-null rules |
| **Crash Safety** | Server power outage during `file.write()` corrupts the file | Write-Ahead Redo Log ensures instant crash recovery to clean state |
| **Search Efficiency** | Sequential full scan: O(N) scanning every byte on disk | Indexed B+tree searches: O(log N) logarithmic disk seek operations |

---

### Question 20: Why is an RDBMS inherently more secure than a flat-file database system?
- **Direct Answer**: An RDBMS enforces granular security access control at the database, table, column, and row level via user authentication and Role-Based Access Control (RBAC), whereas flat files rely solely on coarse-grained operating system file read/write permissions.
- **Detailed Explanation**: In a flat-file system, granting a user or service read access to `financial_records.csv` exposes the entire file, including employee salaries, social security numbers, and corporate margins. In an RDBMS like MySQL:
  - Privileges can be restricted to specific commands (e.g., allow `SELECT` and `INSERT`, but forbid `UPDATE` and `DELETE`).
  - Column-level privileges can hide sensitive columns (e.g., grant `SELECT (id, full_name)` but restrict `salary`).
  - SQL Views and Virtual Private Database policies restrict row visibility based on the logged-in session user (`WHERE department_id = CURRENT_USER_DEPT()`).
  - Client connections are authenticated using cryptographically secure hashing (`caching_sha2_password`) and encrypted via TLS 1.3 over TCP/IP sockets.

---

## 5. ACID Properties & Transaction Foundations

### Question 21: What does Atomicity mean in the context of relational transactions?
- **Direct Answer**: Atomicity guarantees that an entire sequence of database operations within a transaction executes as an indivisible "all-or-nothing" unit: either all statements commit successfully, or if any statement fails, the entire transaction is rolled back leaving the database unchanged.
- **Detailed Explanation**: In financial operations, transferring 500.00 from Account A to Account B requires two distinct operations: deducting 500.00 from A, and adding 500.00 to B. If the server crashes or an error occurs after deducting from A, Atomicity ensures the database uses the Undo Log to reverse the deduction from Account A, preventing money from vanishing into an invalid intermediate state.

```sql
START TRANSACTION;
UPDATE accounts SET balance = balance - 500.00 WHERE account_id = 101;
-- If an error or crash occurs here:
UPDATE accounts SET balance = balance + 500.00 WHERE account_id = 202;
COMMIT; -- If any step fails, ROLLBACK restores balance of 101
```

---

### Question 22: Explain Consistency in ACID with a concrete banking or financial transfer example.
- **Direct Answer**: Consistency ensures that a transaction transforms the database from one valid state to another valid state, maintaining all predefined schema rules, constraints (Foreign Keys, `CHECK`, `UNIQUE`), and invariant business logic before and after execution.
- **Detailed Explanation**: 
  - Consider a banking rule: `CHECK (balance >= 0)` and a total system balance invariant (`Balance_A + Balance_B = 1,000.00`).
  - If Account A has 200.00 and attempts to transfer 500.00 to Account B, the operation would reduce Account A's balance to -300.00.
  - The database engine detects a violation of the `CHECK (balance >= 0)` constraint, immediately aborts the transaction, rolls back any partial changes, and keeps the database in its prior valid state.

---

### Question 23: What is Isolation in ACID? Provide a real-world analogy.
- **Direct Answer**: Isolation guarantees that concurrently executing transactions operate independently of one another without intermediate, uncommitted states bleeding across transactions, preventing race conditions like Dirty Reads, Non-Repeatable Reads, and Phantom Reads.
- **Detailed Explanation**:
  - **Analogy**: Imagine multiple shoppers booking seats in a movie theater at the exact same second. Isolation ensures that while User 1 has selected Seat F12 and is entering their credit card, User 2 cannot purchase or view Seat F12 as available.
  - MySQL achieves Isolation through **Isolation Levels** (`READ UNCOMMITTED`, `READ COMMITTED`, `REPEATABLE READ` [default], and `SERIALIZABLE`). InnoDB implements this using a combination of two-phase locking (2PL) and Multi-Version Concurrency Control (MVCC) via read views and undo logs.

---

### Question 24: What is Durability in ACID, and how does write-ahead logging (WAL) guarantee it?
- **Direct Answer**: Durability guarantees that once a transaction commits successfully, its modifications are permanently recorded in non-volatile storage and will never be lost, even in the event of an immediate operating system crash or total power failure.
- **Detailed Explanation**: In high-performance databases, writing modified 16KB data pages randomly to disk at the moment of every commit would cause severe I/O bottlenecks. Instead, InnoDB uses **Write-Ahead Logging (WAL)**:
  1. When a transaction commits, the exact delta modifications are written sequentially to an in-memory Redo Log Buffer.
  2. The Redo Log Buffer is flushed synchronously to disk (`ib_logfile` / redo log file) via `fsync()`.
  3. The transaction is marked committed and success is returned to the client.
  4. The actual dirty data pages in the Buffer Pool are written to the tablespace (`.ibd`) files lazily in the background.
  5. If the server suddenly loses power, upon restart MySQL performs **crash recovery**: it reads the sequential Redo Log from disk, replays all committed transactions into the data pages, and uses the Undo Log to roll back any uncommitted transactions that were in-flight during the crash.

---

### Question 25: Does MySQL fully support ACID properties across all of its storage engines? Explain the role of InnoDB vs. MyISAM.
- **Direct Answer**: No, MySQL does not support ACID across all storage engines; ACID compliance in MySQL depends strictly on the storage engine chosen. **InnoDB** fully supports ACID, whereas legacy engines like **MyISAM**, **MEMORY**, and **CSV** do not support transactions or crash-safe durability.
- **Detailed Explanation**:
  - **InnoDB**: Has a Redo Log for Durability, Undo Logs for Atomicity and MVCC, row-level locking for Isolation, and schema constraint enforcement for Consistency. It is 100% ACID compliant.
  - **MyISAM**: Has no transactions (`START TRANSACTION` and `ROLLBACK` are ignored). Every individual DML statement commits immediately. If a multi-row `UPDATE` fails halfway through updating 10,000 rows, the already updated rows remain modified (violating Atomicity). Furthermore, MyISAM has no write-ahead redo log; an unexpected server reboot during a write operation leaves the index (.MYI) corrupted, requiring a slow `REPAIR TABLE` operation.

| ACID Attribute | InnoDB | MyISAM |
| :--- | :--- | :--- |
| **Atomicity** | Supported (Undo Log rollback) | Not Supported (Partial writes persist) |
| **Consistency** | Full (Foreign Keys, Constraints) | Partial (No Foreign Keys) |
| **Isolation** | 4 Levels (MVCC snapshot isolation) | None (Table-level locking only) |
| **Durability** | Full (Redo Log WAL crash recovery) | None (Crash prone, requires repair) |
| **Transaction Support** | Full (`COMMIT`, `ROLLBACK`) | None (Each statement auto-commits) |
