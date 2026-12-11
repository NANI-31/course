# Topic 06: Table Creation & DDL — Interview Answers & Explanations

> **Category**: Foundations & Architecture (Phase 1, Section 6)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Questions Companion**: [Topic 06 Questions](file:///d:/Data/Github/course/mysql/interview/06_table_creation_and_ddl/questions.md)  
> **Database Environment**: MySQL 8.4 LTS / 8.0 (`course_db`)

---

## 1. Table Creation & Basic Constraints

### Question 1: What occurs internally inside the MySQL Data Dictionary and filesystem when a `CREATE TABLE` statement executes?
- **Direct Answer**: When `CREATE TABLE` executes, MySQL records metadata (columns, constraints, data types, indexes) into internal Data Dictionary tables within the `mysql` schema, creates a physical file-per-table tablespace (`.ibd`) inside the schema directory, and initializes root pages for the primary clustered index B+tree.
- **Detailed Explanation**: In MySQL 8.0+, DDL operations are fully atomic. The creation of dictionary records and physical tablespaces is logged in an internal DDL log (`innodb_ddl_log`), guaranteeing that if the server crashes midway through table creation, the operation rolls back cleanly without leaving orphaned `.ibd` files.

---

### Question 2: What is the difference between a column-level constraint and a table-level constraint?
- **Direct Answer**: A column-level constraint is declared immediately following a single column definition and applies strictly to that column. A table-level constraint is declared separately after all columns are defined and can span multiple composite columns.
- **Detailed Explanation**: Single-column constraints (e.g., `email VARCHAR(100) NOT NULL UNIQUE`) can be defined at the column level. Multi-column constraints (such as composite primary keys `PRIMARY KEY (tenant_id, user_id)` or composite unique indexes) must be defined at the table level.

---

### Question 3: Why is it an architectural best practice to assign explicit names to constraints?
- **Direct Answer**: Naming constraints ensures that when an integrity rule is violated during an `INSERT` or `UPDATE`, MySQL includes the human-readable constraint name in the error message, making debugging straightforward in application logs.
- **Detailed Explanation**: If a constraint is anonymous (e.g., `CHECK (salary > 0)`), MySQL assigns an auto-generated identifier like `employees_chk_1`. In production alerts, identifying which business rule failed requires querying `information_schema.CHECK_CONSTRAINTS`. Using `CONSTRAINT chk_salary_positive CHECK (salary > 0)` immediately clarifies the failure reason.

---

### Question 4: How did the enforcement of `CHECK` constraints change between MySQL 5.7 and MySQL 8.0?
- **Direct Answer**: In MySQL 5.7 and earlier, `CHECK` constraints were syntactically accepted by the parser but completely ignored by the storage engine. Starting in MySQL 8.0.16, `CHECK` constraints are **actively enforced** for both `INSERT` and `UPDATE` statements.
- **Detailed Explanation**: In modern MySQL, if a row modification evaluates a `CHECK` constraint predicate to `FALSE`, the transaction aborts with `ERROR 3819 (HY000): Check constraint '...' is violated`. The predicate must evaluate to `TRUE` or `UNKNOWN` (NULL) to succeed.

---

### Question 5: How does a `UNIQUE` constraint handle multiple `NULL` values according to SQL standards?
- **Direct Answer**: According to SQL standards, `NULL <> NULL`. Therefore, in an indexed `UNIQUE` column that permits nulls, MySQL allows multiple rows to store `NULL` without violating uniqueness.
- **Detailed Explanation**: If true single-row uniqueness is required and missing data is disallowed, combine `NOT NULL` with `UNIQUE`: `email VARCHAR(100) NOT NULL UNIQUE`.

---

### Question 6: Can a column with a `DEFAULT` constraint evaluate dynamic runtime expressions in MySQL 8.0?
- **Direct Answer**: Yes. Starting in MySQL 8.0.13, default values can be written as dynamic scalar expressions enclosed in parentheses (e.g., `DEFAULT (CURRENT_DATE)` or `DEFAULT (UUID_TO_BIN(UUID()))`).
- **Detailed Explanation**: In older MySQL versions, `DEFAULT` was strictly restricted to literal constants, with the single exception of `CURRENT_TIMESTAMP` on temporal types. Modern MySQL permits arbitrary non-deterministic expression defaults.

---

## 2. Primary Keys, Auto-Increment & Clustered Indexes

### Question 7: Explain how the `PRIMARY KEY` dictates the physical on-disk clustered index layout in InnoDB.
- **Direct Answer**: In InnoDB, every table is an Index-Organized Table (Clustered Index). The Primary Key forms the search key of the primary B+tree, and its leaf nodes physically store the entire row's data.
- **Detailed Explanation**: Because row data resides directly in the leaf pages of the primary key B+tree, point lookups by primary key require zero secondary pointer lookups, completing in O(log N) page reads. Secondary indexes store the primary key value as their lookup pointer.

---

### Question 8: What happens physically inside InnoDB if a table is created without an explicit `PRIMARY KEY`?
- **Direct Answer**: InnoDB first attempts to use the first `NOT NULL UNIQUE` index as the Clustered Index. If none exists, InnoDB generates an internal hidden 6-byte row ID named `GENCLUST_INDEX`.
- **Detailed Explanation**: Tables lacking an explicit primary key share a single global sequence counter protected by a global mutex. Under high-concurrency writes, transactions bottleneck waiting on this shared mutex, degrading insert throughput. Every table should have an explicit primary key.

---

### Question 9: Why are sequentially increasing integers (`BIGINT AUTO_INCREMENT`) preferred as primary keys over random UUID strings?
- **Direct Answer**: Monotonically increasing integers append new records sequentially to the end of the clustered index B+tree leaf pages. Random UUID strings force random writes into arbitrary leaf pages, triggering frequent 16KB page splits, fragmentation, and severe disk I/O.
- **Detailed Explanation**: When random UUIDs are inserted, if a target 16KB leaf page is full, InnoDB must split the page in half, move half the records to a newly allocated page, and update parent pointers. This degrades write throughput by up to 80% and inflates table size on disk.

---

### Question 10: Can a table have multiple `AUTO_INCREMENT` columns in MySQL?
- **Direct Answer**: No. A table can have at most **one** `AUTO_INCREMENT` column, and that column must be defined as part of an index (typically the `PRIMARY KEY`).
- **Detailed Explanation**: Attempting to define two auto-increment columns fails with `ERROR 1075 (42000): Incorrect table definition; there can be only one auto column and it must be defined as a key`.

---

### Question 11: Why does an `AUTO_INCREMENT` sequence exhibit numerical gaps, and does `ROLLBACK` reset the counter?
- **Direct Answer**: `AUTO_INCREMENT` values are allocated outside of transaction rollback segments; if a transaction inserts a row and subsequently rolls back, the allocated ID is consumed and never reclaimed, resulting in permanent numerical gaps.
- **Detailed Explanation**: Reclaiming rolled-back auto-increment IDs would require serializing concurrent transactions, crippling write concurrency. To maintain high throughput, MySQL does not lock the auto-increment counter across transaction lifecycles (`innodb_autoinc_lock_mode = 2`).

---

### Question 12: What is a composite primary key, and in which database modeling scenarios is it required?
- **Direct Answer**: A composite primary key is a primary key composed of two or more columns. It is primarily used in junction (bridge) tables to uniquely identify relationships in Many-to-Many data models.
- **Detailed Explanation**:
  ```sql
  -- Junction table for employee project assignments:
  CREATE TABLE employee_projects (
      employee_id INT NOT NULL,
      project_id INT NOT NULL,
      assigned_date DATE NOT NULL,
      PRIMARY KEY (employee_id, project_id)
  );
  ```
  This guarantees that an employee cannot be assigned to the exact same project more than once.

---

## 3. Schema Introspection & Metadata Exploration

### Question 13: What is the difference between `DESCRIBE table_name;` and `SHOW CREATE TABLE table_name;`?
- **Direct Answer**: `DESCRIBE` displays a concise tabular summary of column names, data types, nullability, default values, and index keys. `SHOW CREATE TABLE` outputs the complete, exact executable DDL statement used to create the table, including all constraints, foreign keys, and engine options.
- **Detailed Explanation**: `DESCRIBE` is convenient for quick column reference, whereas `SHOW CREATE TABLE` is essential for reverse-engineering schemas, reviewing constraint names, or duplicating table architectures.

---

### Question 14: How do you inspect all secondary and primary indexes defined on a table using SQL?
- **Direct Answer**: Execute `SHOW INDEX FROM table_name;` or query `information_schema.STATISTICS`.
- **Detailed Explanation**: `SHOW INDEX` reveals the index name (`Key_name`), whether it is unique (`Non_unique: 0`), column sequence in composite keys (`Seq_in_index`), index type (`Index_type: BTREE`), and estimated cardinality.

---

### Question 15: What is the architectural role of `information_schema.TABLES` versus `information_schema.COLUMNS`?
- **Direct Answer**: `information_schema.TABLES` provides table-level metadata (storage engine, row format, estimated row count, data and index byte lengths). `information_schema.COLUMNS` provides granular column-level metadata (data types, character lengths, nullability, ordinal positions).
- **Detailed Explanation**: These views provide a standard ANSI SQL interface for automated migration scripts and database audit tooling.

---

### Question 16: Why is `information_schema.TABLES.TABLE_ROWS` only an approximation for InnoDB tables?
- **Direct Answer**: For InnoDB tables, `TABLE_ROWS` is an estimate generated by the Cost-Based Optimizer randomly sampling data pages, rather than performing an exhaustive table scan.
- **Detailed Explanation**: Maintaining an exact row counter in a high-concurrency transactional engine would cause transaction serialization bottlenecks. If an exact row count is required, execute `SELECT COUNT(*) FROM table_name;`.

---

### Question 17: How can you query all tables across an entire MySQL server that contain a specific column name?
- **Direct Answer**: Query `information_schema.COLUMNS` filtering by `COLUMN_NAME`:
  `SELECT TABLE_SCHEMA, TABLE_NAME FROM information_schema.COLUMNS WHERE COLUMN_NAME = 'user_id';`
- **Detailed Explanation**: This query is invaluable during enterprise database refactoring, auditing foreign key coverage, or locating shared tenant identifiers across hundreds of microservice schemas.

---

### Question 18: What information does the `Extra` column provide in `DESCRIBE` output?
- **Direct Answer**: The `Extra` column displays additional metadata attributes, such as `auto_increment`, `DEFAULT_GENERATED`, `STORED GENERATED`, `VIRTUAL GENERATED`, or `on update CURRENT_TIMESTAMP`.
- **Detailed Explanation**: It informs the developer if a column's value is generated automatically by the engine rather than supplied explicitly in DML statements.

---

## 4. Table Alteration & Online DDL Algorithms

### Question 19: What are the three Online DDL algorithms supported by InnoDB (`INSTANT`, `INPLACE`, `COPY`)?
- **Direct Answer**:
  - `ALGORITHM=INSTANT`: Modifies only Data Dictionary metadata; completes in milliseconds without touching data pages.
  - `ALGORITHM=INPLACE`: Rebuilds tables or indexes in-place within InnoDB, permitting concurrent DML writes (`LOCK=NONE`).
  - `ALGORITHM=COPY`: Creates a full copy of the table, blocks writes with a shared lock, and swaps tables upon completion.
- **Detailed Explanation**: In production, DBAs explicitly specify `ALGORITHM=INPLACE, LOCK=NONE` or `ALGORITHM=INSTANT` to prevent accidental fallback to `COPY`, which locks application writes.

---

### Question 20: Which common schema alteration operations can be completed using `ALGORITHM=INSTANT` in MySQL 8.0?
- **Direct Answer**: Operations include adding a column (at the end or at any position in 8.0.29+), dropping a column (8.0.29+), setting/dropping a default value, renaming a column, adding/dropping virtual generated columns, and renaming a table.
- **Detailed Explanation**: These operations update internal metadata pointers without requiring row-by-row data restructuring, executing in sub-seconds even on billion-row tables.

---

### Question 21: What is the difference between `MODIFY COLUMN`, `CHANGE COLUMN`, and `RENAME COLUMN`?
- **Direct Answer**: `MODIFY COLUMN` changes a column's data type, width, or constraints without renaming it. `CHANGE COLUMN` can rename a column and modify its data type simultaneously. `RENAME COLUMN` is modern syntax that renames a column without requiring re-stating its data type.
- **Detailed Explanation**:
  ```sql
  -- MODIFY (Keeps name, changes type/nullability):
  ALTER TABLE users MODIFY COLUMN email VARCHAR(150) NOT NULL;

  -- RENAME COLUMN (Keeps type, changes name):
  ALTER TABLE users RENAME COLUMN email TO primary_email;

  -- CHANGE COLUMN (Old syntax for rename and/or modify):
  ALTER TABLE users CHANGE COLUMN primary_email user_email VARCHAR(150) NOT NULL;
  ```

---

### Question 22: Why can running `MODIFY COLUMN` without restating all original constraints inadvertently drop `NOT NULL` rules?
- **Direct Answer**: `MODIFY COLUMN` replaces the entire column definition. If original attributes (such as `NOT NULL`, `DEFAULT 'Active'`, or `COMMENT`) are omitted from the new definition, MySQL defaults the column to nullable and removes the default value.
- **Detailed Explanation**: Always check `SHOW CREATE TABLE` to capture the complete column definition before executing `MODIFY COLUMN`.

---

### Question 23: How does `LOCK=NONE` allow concurrent read and write operations during an in-place table alteration?
- **Direct Answer**: During an in-place DDL with `LOCK=NONE`, InnoDB records all concurrent incoming `INSERT`, `UPDATE`, and `DELETE` mutations into an in-memory **Online DDL Log** (`innodb_online_alter_log_max_size`), and applies those deltas to the rebuilt table before finalizing the swap.
- **Detailed Explanation**: This allows high-traffic web applications to perform index additions and table rebuilds without service downtime.

---

### Question 24: What happens when an `ALTER TABLE` statement attempts to drop a column referenced by an active foreign key?
- **Direct Answer**: The operation is rejected immediately with `ERROR 1828 (HY000): Cannot drop column '...': needed in a foreign key constraint '...'`.
- **Detailed Explanation**: MySQL enforces referential integrity strictly. The referencing child foreign key constraint must be explicitly dropped via `ALTER TABLE child_tbl DROP FOREIGN KEY fk_name;` before the parent column can be dropped.

---

## 5. Table Cloning, Truncation & Physical Maintenance

### Question 25: What is the critical structural difference between `CREATE TABLE ... LIKE` and `CREATE TABLE ... AS SELECT` (CTAS)?
- **Direct Answer**: `CREATE TABLE ... LIKE` clones the exact schema definition—including all primary keys, indexes, auto-increment settings, and constraints—but copies zero data. `CREATE TABLE ... AS SELECT` copies the query data, but **omits** all primary keys, indexes, and auto-increment properties.
- **Detailed Explanation**: To clone a table with both complete indexing and existing data, combine both:
  ```sql
  CREATE TABLE backup_tbl LIKE original_tbl;
  INSERT INTO backup_tbl SELECT * FROM original_tbl;
  ```

---

### Question 26: How does `TRUNCATE TABLE` differ from `DELETE FROM table;` in terms of performance and undo logging?
- **Direct Answer**: `TRUNCATE TABLE` is a DDL operation that drops and recreates the underlying `.ibd` tablespace file instantaneously with zero row-by-row undo logging. `DELETE FROM table;` is a DML operation that deletes rows sequentially, writing full undo logs for every row, resulting in high CPU, disk I/O, and lock contention.
- **Detailed Explanation**: Furthermore, `TRUNCATE TABLE` resets the `AUTO_INCREMENT` counter back to 1, whereas `DELETE FROM` retains the current sequence counter.

---

### Question 27: Why does `TRUNCATE TABLE` fail if the target table is referenced by a foreign key constraint?
- **Direct Answer**: MySQL blocks `TRUNCATE TABLE` on any parent table referenced by an active foreign key constraint to prevent orphaned records in child tables, throwing `ERROR 1701 (42000): Cannot truncate a table referenced in a foreign key constraint`.
- **Detailed Explanation**: Unlike `DELETE`, which can evaluate `ON DELETE CASCADE` triggers, `TRUNCATE` does not scan individual rows and cannot cascade deletions. To truncate during testing, temporarily set `SET foreign_key_checks = 0;`.

---

### Question 28: What physical action does `OPTIMIZE TABLE` perform on an InnoDB table, and why does it require free disk space?
- **Direct Answer**: `OPTIMIZE TABLE` rebuilds the table in-place, eliminating whitespace inside 16KB B+tree pages, reclaiming fragmented disk space, and updating index statistics. It requires free disk space equal to the table size because InnoDB writes a complete new `.ibd` file alongside the original before swapping them.
- **Detailed Explanation**: For InnoDB, `OPTIMIZE TABLE` maps internally to `ALTER TABLE tbl_name ENGINE = InnoDB;`. If available free disk space is less than the table size, the operation fails with `The table is full`.

---

### Question 29: What is the purpose of `CHECK TABLE`, and how does it detect physical tablespace corruption?
- **Direct Answer**: `CHECK TABLE` scans the physical data and index pages of a table, recalculating page checksums and verifying pointer consistency between secondary indexes and the clustered index to detect storage or memory corruption.
- **Detailed Explanation**: If page checksums do not match, or leaf pointers point to invalid offsets, `CHECK TABLE` flags the corruption with error messages, warning administrators to initiate crash recovery or restore from backup.

---

### Question 30: Why is `REPAIR TABLE` unsupported for InnoDB tables, and how are corrupted InnoDB tables recovered?
- **Direct Answer**: `REPAIR TABLE` was designed exclusively for legacy MyISAM `.MYI` index files and is not supported by InnoDB. Corrupted InnoDB tables are recovered automatically via Write-Ahead Logging (WAL) during boot crash recovery, or by restarting `mysqld` with `innodb_force_recovery = 1` through `6` to dump data via `mysqldump`.
- **Detailed Explanation**: InnoDB's transactional architecture relies on Redo and Undo logs. If physical corruption prevents normal startup, `innodb_force_recovery` bypasses background rollback and purge threads, allowing administrators to salvage records and rebuild the schema cleanly.
