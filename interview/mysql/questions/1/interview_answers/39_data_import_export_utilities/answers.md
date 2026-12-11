# **Topic 39: Data Import, Export, and Utilities — Interview Answers & Explanations**

---

### **Q1: How does `LOAD DATA INFILE` achieve 20x to 50x higher throughput compared to standard row-by-row `INSERT` statements?**
**Direct Answer:**  
`LOAD DATA INFILE` bypasses the overhead of standard query compilation. In row-by-row `INSERT` statements, every row requires lexical analysis, syntactic parsing, semantic validation, execution plan generation, network packet encapsulation, and transaction commit synchronization. `LOAD DATA INFILE` reads raw file blocks directly in 64 KiB operating system chunks, tokenizes delimiters using a dedicated fast lexer in C++, builds InnoDB table pages in memory directly, and batches B+ tree index insertions via sort-merges.

**Detailed Technical Explanation:**  
Furthermore, `LOAD DATA INFILE` minimizes transaction logging overhead: rows are inserted in bulk buffer batches rather than individual mini-transactions, reducing redo log contention and doublewrite buffer churn.

---

### **Q2: What is the fundamental operational difference between `LOAD DATA INFILE` (server-side) and `LOAD DATA LOCAL INFILE` (client-side)?**
**Direct Answer:**  
- **`LOAD DATA INFILE` (Server-Side)**: The file resides physically on the **MySQL server host's filesystem**. The server process reads the file directly from local disk (restricted to `secure_file_priv`).
- **`LOAD DATA LOCAL INFILE` (Client-Side)**: The file resides on the **client machine**. The client application driver reads the local file, streams its contents over the network TCP connection to the server, and the server ingests the streamed payload.

**Detailed Technical Explanation:**  
Server-side `LOAD DATA INFILE` is faster because it eliminates network transmission bottlenecks. However, client-side `LOCAL` is widely used when developers or automated batch jobs run on remote application servers that lack filesystem access to the database host.

---

### **Q3: What security risks are associated with `LOAD DATA LOCAL INFILE`, and why is `local_infile` disabled by default in MySQL 8.4?**
**Direct Answer:**  
In the classical MySQL client-server protocol, when a client sends a `LOAD DATA LOCAL` request, the server tells the client which local file path to read and transmit. A rogue, malicious, or compromised MySQL server can exploit this by requesting arbitrary sensitive files from the client machine (such as `~/.ssh/id_rsa`, `/etc/passwd`, or AWS credential files). The client driver would automatically read and transmit the client's private files to the attacker's server.

**Detailed Technical Explanation:**  
Due to this client-side arbitrary file read vulnerability (CVE-2019-5443), modern MySQL versions disable `local_infile = OFF` by default on both the server and client connectors. To use it safely, both the server (`SET GLOBAL local_infile=1;`) and the client (`mysql --local-infile=1`) must explicitly opt in.

---

### **Q4: How does the `secure_file_priv` system variable govern server-side file ingestion and export?**
**Direct Answer:**  
`secure_file_priv` restricts the filesystem directory paths where MySQL is permitted to read files (`LOAD DATA INFILE`) and write files (`SELECT ... INTO OUTFILE`). It has three configuration modes:
1. **Specific Directory Path** (e.g. `D:\Data\mysql\mysql-files\`): Files can be read/written strictly inside that folder.
2. **Empty String (`""`)**: Disables all restrictions; MySQL can read/write anywhere the OS daemon has permissions (Dangerous!).
3. **`NULL`**: Completely disables all server-side file import and export operations instance-wide.

**Detailed Technical Explanation:**  
`secure_file_priv` is a read-only variable that cannot be changed dynamically with `SET GLOBAL`; it must be defined in `my.cnf` / `my.ini` and requires a server restart to modify.

---

### **Q5: How do you handle Windows (`\r\n`) versus Linux (`\n`) line ending mismatches when importing CSV files?**
**Direct Answer:**  
Explicitly specify the line terminator in the `LOAD DATA` clause:
- For Windows-generated files: `LINES TERMINATED BY '\r\n'`
- For Linux/macOS-generated files: `LINES TERMINATED BY '\n'`
If a Windows file with `\r\n` is imported using default Linux `\n`, the carriage return (`\r`) is not stripped and becomes part of the last column's data, silently corrupting string comparisons, foreign keys, and numeric conversions.

**Detailed Technical Explanation:**  
```sql
LOAD DATA INFILE 'data_windows.csv'
INTO TABLE course_db.my_table
FIELDS TERMINATED BY ',' 
LINES TERMINATED BY '\r\n'
IGNORE 1 LINES;
```

---

### **Q6: How do you skip CSV header rows during ingestion using `IGNORE N LINES`?**
**Direct Answer:**  
Add the clause **`IGNORE 1 LINES`** (or `IGNORE N LINES` if the file has multiple metadata header lines) to the `LOAD DATA` statement. MySQL will parse and discard the first `N` lines of the text file before mapping subsequent lines to database table columns.

**Detailed Technical Explanation:**  
```sql
LOAD DATA INFILE 'employees.csv'
INTO TABLE course_db.employees
FIELDS TERMINATED BY ','
IGNORE 1 LINES; -- Discards the column name header row!
```
Failing to skip headers causes the first row to fail type conversion (e.g. attempting to insert the string `'salary'` into a `DECIMAL` column).

---

### **Q7: How do you handle missing values or empty strings in CSV files so they are inserted as true SQL `NULL` values rather than empty strings or zeros?**
**Direct Answer:**  
Map the CSV column into a session user variable (`@var`) in the column list, and use the `SET` clause with **`NULLIF(TRIM(@var), '')`** to evaluate empty strings as `NULL`:
```sql
LOAD DATA INFILE 'contractors.csv'
INTO TABLE course_db.contractors
FIELDS TERMINATED BY ','
(contractor_id, full_name, @notes_raw)
SET notes = NULLIF(TRIM(@notes_raw), '');
```

**Detailed Technical Explanation:**  
By default, MySQL inserts an empty string `""` for missing string columns, or `0` for numeric columns in non-strict mode. Using `SET col = NULLIF(@raw, '')` guarantees that empty fields correctly populate database columns as true `NULL` values.

---

### **Q8: How can incoming CSV text columns be transformed on-the-fly (e.g. converting `DD/MM/YYYY` strings into native `DATE` format) using session variables?**
**Direct Answer:**  
Capture the raw date string in a user variable and apply MySQL's `STR_TO_DATE()` function in the `SET` clause:
```sql
LOAD DATA INFILE 'hires.csv'
INTO TABLE course_db.employees
FIELDS TERMINATED BY ','
IGNORE 1 LINES
(employee_id, first_name, last_name, salary, @date_raw)
SET hire_date = STR_TO_DATE(@date_raw, '%d/%m/%Y');
```

**Detailed Technical Explanation:**  
The `SET` clause allows arbitrary SQL expressions: hashing strings (`SHA2(@pass, 256)`), mathematical scaling (`@cents / 100.0`), string trimming, or case folding (`LOWER(@email)`), transforming dirty external data before it touches storage engine buffers.

---

### **Q9: What happens if an imported data line has more or fewer columns than declared in the table schema?**
**Direct Answer:**  
- **Fewer Columns**: The missing columns are set to their defined `DEFAULT` values (or `NULL` if nullable). A warning is raised (`Warning 1261: Row N doesn't contain data for all columns`).
- **More Columns**: The extra columns are discarded by MySQL. A warning is raised (`Warning 1262: Row N was truncated; it contained more data than there were input columns`).
In strict SQL mode (`STRICT_ALL_TABLES`), warnings are treated as fatal errors, causing the entire ingestion statement to abort and roll back.

**Detailed Technical Explanation:**  
Always execute `SHOW WARNINGS;` immediately after a bulk load to verify that no rows experienced unexpected field shifting or column truncations.

---

### **Q10: How do `SHOW WARNINGS` and strict SQL mode (`STRICT_TRANS_TABLES`) interact during bulk data loading?**
**Direct Answer:**  
Under strict SQL mode (`STRICT_TRANS_TABLES` or `STRICT_ALL_TABLES`), any data type conversion error (e.g. inserting text into an integer column or overflowing numeric ranges) triggers a fatal runtime exception, immediately terminating the `LOAD DATA` operation and rolling back all uncommitted rows. If non-strict mode is active, MySQL coerces invalid values (e.g. truncating strings or storing `'0000-00-00'`), reports `Warnings: N`, and allows the DBA to inspect the issues via `SHOW WARNINGS`.

**Detailed Technical Explanation:**  
In production, strict mode is recommended to preserve data integrity, ensuring corrupted CSV rows are rejected rather than silently polluting production datasets.

---

### **Q11: What is `SELECT ... INTO OUTFILE`, and why is direct server disk streaming superior to application-layer row fetching?**
**Direct Answer:**  
`SELECT ... INTO OUTFILE` is a query clause that instructs the MySQL engine to write the query result set directly to a text file on the database server host. It is superior to application-layer row fetching (e.g. Python `cursor.fetchall()`) because:
1. **Zero Client Memory Usage**: Avoids buffering millions of rows in application RAM, preventing Out-Of-Memory (OOM) crashes.
2. **Zero Network Serialization**: Eliminates serializing millions of tuples into TCP network packets.
3. **Maximum Throughput**: InnoDB streams pages directly from the buffer pool to disk via operating system I/O buffers at gigabytes-per-second bus speeds.

**Detailed Technical Explanation:**  
```sql
SELECT employee_id, first_name, salary 
INTO OUTFILE 'D:/Data/Chowd/mysql/mysql-files/staff.csv'
FIELDS TERMINATED BY ',' ENCLOSED BY '"' LINES TERMINATED BY '\r\n'
FROM course_db.employees;
```

---

### **Q12: Why does MySQL intentionally refuse to overwrite existing files on disk (`ERROR 1086`), and how is this handled in automated ETL pipelines?**
**Direct Answer:**  
MySQL refuses to overwrite existing files (`ERROR 1086 (HY000): File '...' already exists`) as a fundamental security and data protection measure. If MySQL allowed overwriting files, a user with `FILE` privilege could overwrite critical operating system configuration files (e.g. `/etc/hosts` or web server scripts). In automated ETL pipelines, this is handled by **appending timestamps or UUIDs to export filenames** (e.g. `export_20261124_055000.csv`) or having an external orchestrator delete previous files before running the export.

**Detailed Technical Explanation:**  
Dynamic filenames can be generated inside stored procedures using prepared statements:
```sql
SET @filename = CONCAT('D:/Data/mysql-files/export_', DATE_FORMAT(NOW(), '%Y%m%d%H%i%s'), '.csv');
SET @sql = CONCAT('SELECT * INTO OUTFILE ''', @filename, ''' FROM employees');
PREPARE stmt FROM @sql; EXECUTE stmt; DEALLOCATE PREPARE stmt;
```

---

### **Q13: How does `SELECT ... INTO OUTFILE` format `NULL` values by default, and how can you customize null representations?**
**Direct Answer:**  
By default, `SELECT ... INTO OUTFILE` formats `NULL` values as the literal two-character escape sequence **`\N`**. To customize this representation (e.g. exporting `NULL` as an empty string `""` or `'N/A'` for standard CSV parsers), wrap the column in **`IFNULL(column, '')`** or **`COALESCE(column, 'N/A')`** within the `SELECT` list.

**Detailed Technical Explanation:**  
Many external analytics engines (e.g. Pandas, Excel) misinterpret `\N` as literal string text rather than missing data. Wrapping nullable columns in `IFNULL(col, '')` ensures seamless compatibility.

---

### **Q14: How do you export a CSV file containing an explicit column header row using SQL queries?**
**Direct Answer:**  
Because `SELECT ... INTO OUTFILE` exports only raw data rows without column names, use **`UNION ALL`** to prepend a synthetic header row, casting all subsequent data columns to strings:
```sql
SELECT 'employee_id', 'first_name', 'salary'
UNION ALL
SELECT 
    CAST(employee_id AS CHAR), 
    first_name, 
    CAST(salary AS CHAR)
INTO OUTFILE 'D:/Data/Chowd/mysql/mysql-files/employees_with_headers.csv'
FIELDS TERMINATED BY ',' ENCLOSED BY '"' LINES TERMINATED BY '\r\n'
FROM course_db.employees;
```

**Detailed Technical Explanation:**  
Explicit `CAST(... AS CHAR)` is mandatory in the data select block because SQL `UNION ALL` requires matching data types across corresponding columns.

---

### **Q15: What character set considerations must be addressed when exporting multi-byte UTF-8 data to prevent character corruption?**
**Direct Answer:**  
When exporting tables containing multi-byte UTF-8 text (emojis, international alphabets, symbols), explicitly declare **`CHARACTER SET utf8mb4`** inside the `INTO OUTFILE` clause:
```sql
SELECT * INTO OUTFILE 'export.csv' CHARACTER SET utf8mb4 FIELDS TERMINATED BY ',' FROM employees;
```
If omitted, MySQL uses the connection's default character set (often `latin1`), corrupting multi-byte characters into question marks (`???`) or causing data truncation.

**Detailed Technical Explanation:**  
Ensure downstream consuming applications (such as Python or Excel) open the file specifying UTF-8 encoding (or UTF-8 with BOM for Microsoft Excel).

---

### **Q16: How does `mysqldump` work mechanically, and what statements are contained in its output `.sql` file?**
**Direct Answer:**  
`mysqldump` connects to the MySQL server as a standard client, queries table metadata from `information_schema`, issues `SELECT` queries to retrieve rows, and outputs a formatted text stream of executable SQL statements:
- Session environment setup (`SET NAMES utf8mb4`, disabling foreign key and unique checks).
- Table DDL (`DROP TABLE IF EXISTS`, `CREATE TABLE`).
- Batched multi-row DML (`INSERT INTO table VALUES (...), (...);`).
- Re-enabling checks and committing.

**Detailed Technical Explanation:**  
Because `mysqldump` outputs standard SQL text, the backup is completely human-readable, portable across different MySQL versions, and architecture-independent (e.g. migrating from x86 to ARM64).

---

### **Q17: What is the critical role of `--single-transaction` in `mysqldump`, and why does it eliminate table locks on InnoDB tables?**
**Direct Answer:**  
`--single-transaction` starts a transaction with **`REPEATABLE READ`** isolation level (`START TRANSACTION WITH CONSISTENT SNAPSHOT`) before dumping tables. Through InnoDB's Multi-Version Concurrency Control (MVCC), `mysqldump` reads a consistent, point-in-time snapshot of the database without acquiring table locks (`LOCK TABLES`). Concurrent application reads and writes continue 100% uninterrupted throughout the backup.

**Detailed Technical Explanation:**  
Crucial caveat: `--single-transaction` works **strictly for transactional engines like InnoDB**. If the schema contains legacy MyISAM or non-transactional tables, `--single-transaction` does not protect them from locking or inconsistent reads.

---

### **Q18: What does the `--quick` flag do in `mysqldump`, and why is it essential for preventing client-side Out-Of-Memory (OOM) crashes?**
**Direct Answer:**  
By default, MySQL client libraries buffer the entire result set of a query in client RAM before returning rows (`mysql_store_result()`). On a 100 GB table, `mysqldump` would attempt to buffer 100 GB in RAM, crashing with an Out-Of-Memory error. The **`--quick`** flag forces `mysqldump` to retrieve rows **one row at a time directly from the server socket** (`mysql_use_result()`), streaming data straight to disk with minimal memory overhead.

**Detailed Technical Explanation:**  
In modern `mysqldump` versions, `--quick` is enabled by default, but it should always be verified in backup automation scripts.

---

### **Q19: Why are Stored Procedures, Triggers, and Scheduled Events omitted by default in `mysqldump`, and what flags include them?**
**Direct Answer:**  
Historically in early MySQL versions, routines and events were added at different stages, and dumping them required elevated administrative privileges (`SELECT` on `mysql.proc` or `SUPER`). To maintain backward compatibility, `mysqldump` excluded them by default.
- Include Stored Procedures & Functions: **`--routines`** (or `-R`)
- Include Scheduled Events: **`--events`** (or `-E`)
- Include Triggers: Enabled by default, but explicitly ensured via **`--triggers`**.

**Detailed Technical Explanation:**  
Always mandate: `mysqldump --single-transaction --quick --routines --triggers --events ...`. A backup missing stored procedures will render restored applications completely broken.

---

### **Q20: What is the purpose of `--set-gtid-purged=OFF` when taking logical backups intended for import into non-replicated environments?**
**Direct Answer:**  
When Global Transaction Identifiers (GTID) are enabled, `mysqldump` by default includes `SET @@GLOBAL.gtid_purged = '...'` in the dump header. If an engineer attempts to import this dump into a local developer workstation or non-empty standalone database, MySQL throws an error because `gtid_purged` can only be set when `gtid_executed` is completely empty. Adding **`--set-gtid-purged=OFF`** strips this statement, allowing clean restores into any target database.

**Detailed Technical Explanation:**  
Use `--set-gtid-purged=ON` (or `AUTO`) strictly when seeding a brand-new replica in a replication topology; use `OFF` for backups intended for development sandboxes and logical data migration.

---

### **Q21: What are the performance limitations of `mysqldump` on multi-hundred-gigabyte databases, and why is single-threaded restore a bottleneck?**
**Direct Answer:**  
1. **Single-Threaded Extraction**: `mysqldump` dumps tables sequentially on a single CPU core, taking 8 to 12 hours for a 500 GB database.
2. **Single-Threaded Restore Bottleneck**: The generated `.sql` file must be executed sequentially by the `mysql` CLI (`mysql < dump.sql`). The server must parse every SQL text line, build indexes sequentially, and commit on a single thread, often taking 24 to 48 hours to restore, completely blowing past disaster recovery RTO (Recovery Time Objective) targets.

**Detailed Technical Explanation:**  
For databases exceeding 100 GB, engineering teams migrate from `mysqldump` to MySQL Shell parallel dump/load utilities or physical backups.

---

### **Q22: How does MySQL Shell's `util.dumpSchemas` and `util.dumpTables` achieve 10x to 30x faster backup throughput?**
**Direct Answer:**  
MySQL Shell partitions tables into **parallel chunks** (e.g. 64 MB chunks) based on primary key ranges. It spawns multiple concurrent worker threads (e.g. `threads: 8` or `16`), extracting chunks in parallel directly into compressed Tab-Separated Value (TSV) files. Instead of a single monolithic text file, it produces a structured directory of metadata JSON and compressed data chunks, saturating all available CPU cores and network interfaces.

**Detailed Technical Explanation:**  
```javascript
// Dump schemas using 8 threads and zstd compression:
util.dumpSchemas(['course_db'], '/var/dumps/course_db', {threads: 8, compression: 'zstd'});
```

---

### **Q23: Explain how `util.loadDump` utilizes multi-threaded parallel workers to ingest table data chunks concurrently.**
**Direct Answer:**  
`util.loadDump` reads the dump directory metadata, creates table schemas, and dispatches data chunk files across a pool of parallel worker threads. Each worker thread connects to MySQL and executes high-speed parallel `LOAD DATA LOCAL INFILE` streams for its assigned chunk. Multiple tables—and multiple chunks of the *same* table—are loaded simultaneously across CPU cores, slashing restore time from 24 hours down to 45 minutes.

**Detailed Technical Explanation:**  
`util.loadDump` also features **resumability**: if network failure occurs midway through a 500 GB load, restarting `util.loadDump` inspects progress tracking tables and resumes from the exact chunk that failed, without restarting from zero.

---

### **Q24: What compression algorithms (such as `zstd` and `gzip`) are supported natively by MySQL Shell dump utilities?**
**Direct Answer:**  
MySQL Shell dump utilities natively support **`zstd`** (Zstandard, default in modern versions) and **`gzip`**. `zstd` is vastly superior to `gzip`: it achieves 20% to 30% higher compression ratios while executing compression and decompression 3x to 5x faster, minimizing CPU overhead during both backup and restore pipelines.

**Detailed Technical Explanation:**  
Chunks are compressed on-the-fly in worker memory before writing to disk or streaming directly to cloud object storage (AWS S3, Azure Blob, OCI).

---

### **Q25: What was `mysqlpump`, and why has it been largely superseded by MySQL Shell utilities in modern engineering?**
**Direct Answer:**  
`mysqlpump` was introduced in MySQL 5.7 as a multi-threaded alternative to `mysqldump`. While it could dump multiple tables in parallel, it still dumped individual large tables on a single thread (no chunking), and more importantly, it produced a standard `.sql` file that still had to be restored **single-threaded** via `mysql < dump.sql`. MySQL Shell solved both problems: chunking individual tables and providing true multi-threaded parallel restoration.

**Detailed Technical Explanation:**  
`mysqlpump` is deprecated in MySQL 8.4 and scheduled for removal; all modern parallel logical backup engineering is standardized on MySQL Shell (`util.dump*` / `util.loadDump`).

---

### **Q26: What database session variables should be tuned prior to importing a multi-gigabyte SQL dump to maximize restoration speed?**
**Direct Answer:**  
```sql
-- High-Speed Bulk Restoration Session Tuning:
SET SESSION sql_log_bin = 0;        -- Disable binary logging (eliminates replica write overhead)
SET SESSION foreign_key_checks = 0; -- Disables FK constraint verification during inserts
SET SESSION unique_checks = 0;      -- Disables unique secondary index duplicate checks
SET SESSION autocommit = 0;         -- Commits explicitly in large transaction blocks
```

**Detailed Technical Explanation:**  
Disabling foreign key and unique checks transforms index insertions from expensive random seek verifications into sequential bulk sort-merges, accelerating import speeds by up to 400%. Re-enable checks immediately after the restore completes.

---

### **Q27: Why should foreign key checks (`foreign_key_checks = 0`) and unique checks (`unique_checks = 0`) be disabled during bulk data restores?**
**Direct Answer:**  
1. **Foreign Key Checks**: If tables are restored in alphabetical order, a child table (`employee_projects`) will be restored before its parent table (`projects`), triggering foreign key violation errors on every row. Disabling FK checks allows tables to be restored in any order.
2. **Unique Checks**: When unique checks are enabled, InnoDB must search the secondary B+ tree on every single row to verify uniqueness. Disabling unique checks postpones verification and allows bulk index insertion at the end of the load.

**Detailed Technical Explanation:**  
Because the backup was taken from a previously validated database, the data is already guaranteed to satisfy relational integrity constraints.

---

### **Q28: How does disabling binary logging (`sql_log_bin = 0`) during initial data ingestion protect replication clusters and storage space?**
**Direct Answer:**  
Binary logging records every single `INSERT` into MySQL binary log files (`binlog.000001`). During a 200 GB restore, binary logging generates 200 GB of binlog files, doubling disk space consumption, saturating disk write bandwidth, and flooding downstream replication replicas with millions of transactions that can crash replication threads or cause days of replication lag.

**Detailed Technical Explanation:**  
Setting `SET SESSION sql_log_bin = 0;` (requires `SYSTEM_VARIABLES_ADMIN` or `SUPER`) keeps the restore strictly local to the active server instance, protecting replication topologies.

---

### **Q29: How do you monitor bulk import progress when restoring a massive `.sql` dump via the command line?**
**Direct Answer:**  
Use the Linux utility **`pv` (Pipe Viewer)** or query `information_schema.tables`:
```rust
// Using Pipe Viewer (displays throughput, ETA, and progress bar):
pv large_dump.sql | mysql -u root -p course_db
```
Inside MySQL:
```sql
-- Query data size and table rows growing in real time:
SELECT table_name, table_rows, ROUND(data_length / 1024 / 1024, 2) AS data_mb
FROM information_schema.tables 
WHERE table_schema = 'course_db'
ORDER BY data_length DESC;
```

**Detailed Technical Explanation:**  
`pv` measures byte consumption through the pipeline, providing real-time percentage progress and estimated completion time for multi-gigabyte restoration jobs.

---

### **Q30: What is the difference between a Logical Backup (via `mysqldump` or MySQL Shell) and a Physical Backup (via Percona XtraBackup or MySQL Enterprise Backup)?**
**Direct Answer:**  
- **Logical Backup (`mysqldump` / MySQL Shell)**: Reads database records via SQL queries and outputs text files (DDL + DML or TSV). Universal, human-readable, schema-inspectable, and portable across architectures, but slower to restore on multi-terabyte datasets.
- **Physical Backup (XtraBackup / Enterprise Backup)**: Copies physical 16 KiB data pages directly from `.ibd` tablespace files while applying redo logs. Non-blocking, extremely fast, and restores multi-terabyte databases in minutes by copying raw files directly onto disk, but non-portable across major database versions.

**Detailed Technical Explanation:**  
| Feature | Logical Backup (`mysqldump` / MySQL Shell) | Physical Backup (XtraBackup / MEB) |
| :--- | :--- | :--- |
| **Output Type** | SQL text / Compressed TSV | Physical `.ibd` data pages + Redo logs |
| **Portability** | High (Any OS / CPU / MySQL version) | Low (Strictly identical MySQL versions) |
| **Inspection** | Easy (Can open in text editor) | Impossible (Raw binary data pages) |
| **Restore Speed** | Moderate to Fast (Parses and builds B+ trees)| **Ultra-Fast (Raw block copy onto disk)** |
| **Best Suited For** | < 200 GB, Dev sandboxes, schema migrations | > 200 GB, Enterprise production DR |
