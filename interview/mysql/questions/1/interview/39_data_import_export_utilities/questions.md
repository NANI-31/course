# **Topic 39: Data Import, Export, and Utilities — Interview Questions**

## **1. High-Speed Ingestion & `LOAD DATA INFILE` Architecture**
1. How does `LOAD DATA INFILE` achieve 20x to 50x higher throughput compared to standard row-by-row `INSERT` statements?
2. What is the fundamental operational difference between `LOAD DATA INFILE` (server-side) and `LOAD DATA LOCAL INFILE` (client-side)?
3. What security risks are associated with `LOAD DATA LOCAL INFILE`, and why is `local_infile` disabled by default in MySQL 8.4?
4. How does the `secure_file_priv` system variable govern server-side file ingestion and export?
5. How do you handle Windows (`\r\n`) versus Linux (`\n`) line ending mismatches when importing CSV files?

## **2. Ingestion Transformations & Missing Values**
6. How do you skip CSV header rows during ingestion using `IGNORE N LINES`?
7. How do you handle missing values or empty strings in CSV files so they are inserted as true SQL `NULL` values rather than empty strings or zeros?
8. How can incoming CSV text columns be transformed on-the-fly (e.g. converting `DD/MM/YYYY` strings into native `DATE` format) using session variables?
9. What happens if an imported data line has more or fewer columns than declared in the table schema?
10. How do `SHOW WARNINGS` and strict SQL mode (`STRICT_TRANS_TABLES`) interact during bulk data loading?

## **3. Server-Side Data Extraction with `SELECT ... INTO OUTFILE`**
11. What is `SELECT ... INTO OUTFILE`, and why is direct server disk streaming superior to application-layer row fetching?
12. Why does MySQL intentionally refuse to overwrite existing files on disk (`ERROR 1086`), and how is this handled in automated ETL pipelines?
13. How does `SELECT ... INTO OUTFILE` format `NULL` values by default, and how can you customize null representations?
14. How do you export a CSV file containing an explicit column header row using SQL queries?
15. What character set considerations must be addressed when exporting multi-byte UTF-8 data to prevent character corruption?

## **4. Classical Logical Backups with `mysqldump`**
16. How does `mysqldump` work mechanically, and what statements are contained in its output `.sql` file?
17. What is the critical role of `--single-transaction` in `mysqldump`, and why does it eliminate table locks on InnoDB tables?
18. What does the `--quick` flag do in `mysqldump`, and why is it essential for preventing client-side Out-Of-Memory (OOM) crashes?
19. Why are Stored Procedures, Triggers, and Scheduled Events omitted by default in `mysqldump`, and what flags include them?
20. What is the purpose of `--set-gtid-purged=OFF` when taking logical backups intended for import into non-replicated environments?

## **5. Next-Generation Tools: MySQL Shell Dump & Load Utilities**
21. What are the performance limitations of `mysqldump` on multi-hundred-gigabyte databases, and why is single-threaded restore a bottleneck?
22. How does MySQL Shell's `util.dumpSchemas` and `util.dumpTables` achieve 10x to 30x faster backup throughput?
23. Explain how `util.loadDump` utilizes multi-threaded parallel workers to ingest table data chunks concurrently.
24. What compression algorithms (such as `zstd` and `gzip`) are supported natively by MySQL Shell dump utilities?
25. What was `mysqlpump`, and why has it been largely superseded by MySQL Shell utilities in modern engineering?

## **6. High-Performance Bulk Restoration & Disaster Recovery**
26. What database session variables should be tuned prior to importing a multi-gigabyte SQL dump to maximize restoration speed?
27. Why should foreign key checks (`foreign_key_checks = 0`) and unique checks (`unique_checks = 0`) be disabled during bulk data restores?
28. How does disabling binary logging (`sql_log_bin = 0`) during initial data ingestion protect replication clusters and storage space?
29. How do you monitor bulk import progress when restoring a massive `.sql` dump via the command line?
30. What is the difference between a Logical Backup (via `mysqldump` or MySQL Shell) and a Physical Backup (via Percona XtraBackup or MySQL Enterprise Backup)?
