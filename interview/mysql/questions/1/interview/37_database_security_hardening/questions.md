# **Topic 37: Database Security and Hardening — Interview Questions**

## **1. SQL Injection Mechanisms & Attack Vectors**
1. What is SQL Injection (SQLi), and what fundamental architectural flaw in query compilation allows it to occur?
2. Explain the difference between In-Band SQLi (UNION-based), Inferential SQLi (Blind/Time-based), and Out-of-Band SQLi.
3. How does an authentication bypass payload like `' OR '1'='1` alter the query's Abstract Syntax Tree (AST)?
4. What are Stacked Queries, and why does MySQL's default multi-statement execution configuration mitigate stacked query attacks?
5. Why are Second-Order SQL Injections harder to detect with Web Application Firewalls (WAFs)?

## **2. Parameterized Defense & Secure Dynamic SQL**
6. Why do server-side parameterized prepared statements mathematically guarantee immunity against SQL injection?
7. What is the difference between client-side string escaping and true server-side prepared statements?
8. Why can parameter placeholders (`?`) NOT be used for table names, column identifiers, or SQL keywords?
9. When dynamic SQL construction with variable table or column names is unavoidable, how should identifiers be validated and sanitized?
10. What risk is introduced by using blacklists or naive regex replacements to strip single quotes from untrusted input?

## **3. Stored Procedure Security & Privilege Escalation**
11. What is the fundamental security difference between `SQL SECURITY DEFINER` and `SQL SECURITY INVOKER` in stored routines?
12. How can an attacker execute a Privilege Escalation attack against a stored procedure created by `root@localhost`?
13. What is the danger of granting the `FILE` privilege or `SUPER` privilege to application user accounts?
14. Why should stored procedures avoid executing unvalidated dynamic SQL inside a `DEFINER` context?
15. How do you audit an existing MySQL database instance to identify all routines executing with elevated `DEFINER` privileges?

## **4. Network Hardening & TLS Wire Protection**
16. How do you configure MySQL to bind strictly to private network interfaces using `bind-address`?
17. What system variable enforces encrypted client transport globally, rejecting all unencrypted TCP connections?
18. How do you configure user accounts to mandate TLS encryption (`REQUIRE SSL`) or mutual certificate authentication (`REQUIRE X509`)?
19. What TLS protocol versions and cipher suites are supported in MySQL 8.4, and why should TLS 1.0 and 1.1 be disabled?
20. What is a Man-In-The-Middle (MITM) attack against database connections, and how does `sslMode=VERIFY_IDENTITY` prevent it?

## **5. Data-at-Rest Encryption (TDE) & Storage Protection**
21. What is Transparent Data Encryption (TDE) in MySQL InnoDB, and how does its two-tier key hierarchy operate?
22. What keyring components does MySQL 8.4 support for managing the Master Key outside the database instance?
23. Does tablespace encryption protect Redo Logs, Undo Logs, and Binary Logs? How is transient log encryption enabled?
24. What is the purpose of the `secure_file_priv` system variable, and why is setting `secure_file_priv = ""` an extreme security hazard?
25. Why is `local_infile` disabled by default in modern MySQL, and what vulnerability occurs if enabled?

## **6. Application Security, Secrets, and Session Lifecycle**
26. Why must application user passwords NEVER be hashed using MD5 or SHA-256? What key derivation functions should applications use?
27. Why should CI/CD database migration runners use separate accounts from runtime web application service accounts?
28. How does state leakage occur in reused connection pool connections, and how does `mysql_reset_connection()` remediate it?
29. What are the best practices for managing database connection strings and passwords without exposing credentials in source control?
30. How do you design an audit logging strategy in MySQL to track sensitive data access and DDL schema modifications?
