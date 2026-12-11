# **Topic 37: Database Security and Hardening — Interview Answers & Explanations**

---

### **Q1: What is SQL Injection (SQLi), and what fundamental architectural flaw in query compilation allows it to occur?**
**Direct Answer:**  
SQL Injection is a vulnerability that occurs when untrusted user input is directly concatenated or interpolated into a dynamic SQL command string, allowing an attacker to inject syntax tokens that mutate the query's grammar. The fundamental architectural flaw is the **failure to separate code from data**: the query parser cannot distinguish between instructions provided by the developer and malicious commands injected inside data literals, compiling both together into the Abstract Syntax Tree (AST).

**Detailed Technical Explanation:**  
In compiled programming languages, program binary instructions and input data buffers reside in separate memory segments. In raw SQL string concatenation, SQL commands and data strings are mixed into a single ASCII text payload. When the MySQL lexical analyzer tokenizes the payload, an attacker's input (such as `' OR 1=1 --`) generates syntax tokens (logical operators and comments) that alter the parse tree and bypass all application logic.

---

### **Q2: Explain the difference between In-Band SQLi (UNION-based), Inferential SQLi (Blind/Time-based), and Out-of-Band SQLi.**
**Direct Answer:**  
- **In-Band SQLi**: The attacker uses the same channel to launch the attack and gather results (e.g. `UNION SELECT username, password FROM users`), displaying exfiltrated data directly on the web page.
- **Inferential (Blind) SQLi**: No data is reflected in web responses. The attacker asks the database binary True/False questions by observing differences in page responses (Boolean-based) or measuring server response delays using functions like `SLEEP(5)` (Time-based).
- **Out-of-Band SQLi**: Used when direct or blind responses are blocked. The attacker triggers the database server to make external network connections (e.g. DNS lookups or HTTP requests via `LOAD_FILE` or UDFs) to an attacker-controlled server to leak data.

**Detailed Technical Explanation:**  
Time-based blind injection (`' AND IF(ASCII(SUBSTRING((SELECT password FROM users WHERE id=1), 1, 1))=97, SLEEP(5), 0) --`) can extract entire database contents character-by-character even through opaque web forms that return generic "Invalid Search" pages.

---

### **Q3: How does an authentication bypass payload like `' OR '1'='1` alter the query's Abstract Syntax Tree (AST)?**
**Direct Answer:**  
In a vulnerable query `SELECT * FROM users WHERE user = '$u' AND pass = '$p'`, supplying `$u = 'admin' OR '1'='1` breaks out of the string literal delimiter (`'`), adds a boolean `OR` operator, and appends a tautology (`'1'='1'`). In the compiled AST, the condition tree shifts from `(user = ? AND pass = ?)` to `(user = 'admin') OR ('1'='1' AND pass = '')`. Because `'1'='1'` is always true, the entire `WHERE` clause evaluates to true for every row in the table, logging the attacker in as the first user (typically the administrator).

**Detailed Technical Explanation:**  
If the attacker appends a comment sequence (`-- ` or `/*`), the parser discards the subsequent password check entirely:
`SELECT * FROM users WHERE user = 'admin' -- ' AND pass = '...'`
The query becomes literally `WHERE user = 'admin'`, bypassing authentication with zero knowledge of the password.

---

### **Q4: What are Stacked Queries, and why does MySQL's default multi-statement execution configuration mitigate stacked query attacks?**
**Direct Answer:**  
Stacked Queries involve terminating the primary SQL query with a semicolon (`;`) and executing an entirely new, independent SQL statement (e.g. `'; DROP TABLE users; --`). By default, MySQL client drivers (such as PHP PDO, JDBC, and mysql2) **disable multi-statement execution** (`CLIENT_MULTI_STATEMENTS = false`), causing the MySQL parser to reject stacked queries with a syntax error, preventing attackers from executing destructive DDL or secondary DML commands through injection points.

**Detailed Technical Explanation:**  
While stacked queries are blocked by default in MySQL, single-query injection attacks (like `UNION SELECT` or blind time-based attacks) remain 100% effective within the primary statement. Never rely on multi-statement disabling as a substitute for parameterized queries.

---

### **Q5: Why are Second-Order SQL Injections harder to detect with Web Application Firewalls (WAFs)?**
**Direct Answer:**  
Second-Order SQL Injection is a two-step attack: in Step 1, the attacker submits a malicious payload (e.g. registering a username as `admin'--`) which is stored safely in the database via parameterized insert. The WAF sees a benign registration and allows it. In Step 2, a different application module reads the stored username from the database and concatenates it unsafely into a secondary query (e.g. `UPDATE profile SET email = '...' WHERE user = '$username'`), triggering the injection from *trusted database data*.

**Detailed Technical Explanation:**  
Because the payload originates from the internal database rather than an external HTTP request during the execution phase, external WAFs inspecting incoming HTTP traffic cannot detect the injection. The only defense is ensuring that *every* query across the entire system uses parameterized statements, even when querying internal data.

---

### **Q6: Why do server-side parameterized prepared statements mathematically guarantee immunity against SQL injection?**
**Direct Answer:**  
Because the SQL template is compiled into a fixed Abstract Syntax Tree (AST) during the `PREPARE` phase **before** parameter values are ever transmitted to the server. When runtime parameters arrive during `EXECUTE`, MySQL treats the parameter bytes strictly as literal scalar data operands inside designated leaf nodes; parameter bytes cannot alter the tree's grammatical structure, introduce new operators, or escape literal boundaries, mathematically eliminating injection.

**Detailed Technical Explanation:**  
If a user passes `' OR '1'='1` to a parameterized query `WHERE username = ?`, MySQL literally searches for a record whose username is the exact 12-character string `' OR '1'='1`. The parser never evaluates `'` as a quote delimiter or `OR` as a logical operator.

---

### **Q7: What is the difference between client-side string escaping and true server-side prepared statements?**
**Direct Answer:**  
- **Client-Side String Escaping**: The client library formats the SQL statement locally by inspecting parameter strings and adding escape backslashes (e.g. `addslashes` or `mysqli_real_escape_string`) before transmitting a raw text SQL string over the Text Protocol. It is vulnerable to multibyte character encoding bypasses, truncation bugs, and developer omission.
- **True Server-Side Prepared Statements**: The SQL structure is sent once via the Binary Protocol (`COM_STMT_PREPARE`), and parameters are sent separately in native binary format (`COM_STMT_EXECUTE`), completely bypassing string parsing and escaping.

**Detailed Technical Explanation:**  
In legacy applications using multibyte encodings like GBK or BIG5, client-side escaping can be bypassed: an attacker sends byte sequence `0xbf27`. The client escaping function prepends a backslash `0x5c` to the quote `0x27`, producing `0xbf5c27`. In GBK, `0xbf5c` is treated as a valid single multibyte character, leaving the single quote `0x27` unescaped! True prepared statements are completely immune to this flaw.

---

### **Q8: Why can parameter placeholders (`?`) NOT be used for table names, column identifiers, or SQL keywords?**
**Direct Answer:**  
Because table names, column identifiers, and SQL keywords define the **syntactic structure and semantics** of the query, which the compiler must resolve to build the AST and generate an execution plan during the `PREPARE` phase. The database cannot choose index access paths, verify schema existence, or validate column permissions if the target table or column is an unknown parameter.

**Detailed Technical Explanation:**  
Attempting `PREPARE stmt FROM 'SELECT * FROM ? WHERE id = 1'` fails with `ERROR 1064 (42000): You have an error in your SQL syntax`. Placeholders are permitted **strictly** in positions where a literal scalar data value is expected.

---

### **Q9: When dynamic SQL construction with variable table or column names is unavoidable, how should identifiers be validated and sanitized?**
**Direct Answer:**  
1. **Whitelist Validation**: Validate the incoming identifier against a strict, hard-coded list of permitted table/column names, or verify its existence against `information_schema.tables` or `information_schema.columns`.
2. **Identifier Escaping**: Wrap the validated identifier in MySQL backticks and escape any embedded backticks via `CONCAT('`', REPLACE(identifier, '`', '``'), '`')`.

**Detailed Technical Explanation:**  
```sql
-- Safe Dynamic Identifier Pattern:
IF p_col NOT IN ('first_name', 'last_name', 'hire_date', 'salary') THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Invalid sort column specified.';
END IF;
SET @sql = CONCAT('SELECT * FROM employees ORDER BY `', REPLACE(p_col, '`', '``'), '` ASC');
```

---

### **Q10: What risk is introduced by using blacklists or naive regex replacements to strip single quotes from untrusted input?**
**Direct Answer:**  
Blacklists and custom quote-stripping regexes fail because SQL injection does not require single quotes:
- **Numeric Injection**: If input is concatenated into a numeric predicate (`WHERE id = ` + input), an attacker injects `1 OR 1=1` without using a single quote.
- **Alternative Encodings**: Attackers bypass quote filters using hex literals (`0x61646d696e`), `CHAR(97,100,109,105,110)`, or nested functions.
- **Regex Evasion**: Incomplete regexes (such as stripping `'` once) are defeated by nested payloads like `''`.

**Detailed Technical Explanation:**  
Security engineering principles mandate **positive validation (allowlisting)** and structural parameterization rather than negative validation (blacklisting).

---

### **Q11: What is the fundamental security difference between `SQL SECURITY DEFINER` and `SQL SECURITY INVOKER` in stored routines?**
**Direct Answer:**  
- **`SQL SECURITY DEFINER` (Default)**: The stored procedure or function executes with the privileges of the **user who defined it** (often `root@localhost`), regardless of who is calling it.
- **`SQL SECURITY INVOKER`**: The stored procedure executes with the privileges of the **user who invoked it**. If the caller lacks permission on underlying tables, the procedure aborts.

**Detailed Technical Explanation:**  
`DEFINER` is a powerful mechanism for controlled privilege delegation (e.g. allowing users to reset their passwords without giving them direct `UPDATE` access to the user table). However, if a `DEFINER` routine contains dynamic SQL or unvalidated logic, it creates a massive privilege escalation backdoor.

---

### **Q12: How can an attacker execute a Privilege Escalation attack against a stored procedure created by `root@localhost`?**
**Direct Answer:**  
If a stored procedure has `SQL SECURITY DEFINER` (owned by `root`) and constructs dynamic SQL using raw parameters without whitelist validation, a low-privileged user who has only `EXECUTE` permission on that procedure can pass a malicious SQL string. The procedure compiles and executes the injected command with full `root` privileges, allowing the low-privileged attacker to create new administrative accounts or drop databases.

**Detailed Technical Explanation:**  
Always default stored routines to `SQL SECURITY INVOKER`. If `DEFINER` is mandatory, strictly validate all input parameters and never execute unvalidated dynamic SQL inside the routine.

---

### **Q13: What is the danger of granting the `FILE` privilege or `SUPER` privilege to application user accounts?**
**Direct Answer:**  
- **`FILE` Privilege**: Allows the user to read any operating system file the `mysql` daemon user can access via `LOAD_FILE('/etc/shadow')` and write arbitrary files to the host filesystem via `SELECT ... INTO OUTFILE '/var/www/html/shell.php'`.
- **`SUPER` Privilege**: Allows modifying global server configuration variables, terminating other user connections (`KILL`), bypassing connection limits (`max_connections + 1`), and disabling binary logging.

**Detailed Technical Explanation:**  
Granting `FILE` to an application account turns a simple SQL injection vulnerability into remote code execution (RCE) on the database host operating system. Application accounts must **never** be granted `FILE` or `SUPER`.

---

### **Q14: Why should stored procedures avoid executing unvalidated dynamic SQL inside a `DEFINER` context?**
**Direct Answer:**  
Because it creates an unconstrained "confused deputy" vulnerability. The procedure acts as an administrative proxy for an unprivileged caller. The caller supplies the payload; the procedure executes it with `DEFINER` (root) authority, completely bypassing all database security controls.

**Detailed Technical Explanation:**  
If dynamic SQL must be used inside a `DEFINER` procedure, all input parameters must be validated against hard-coded allowlists, and all literal values must be bound using `EXECUTE ... USING`, never concatenated as raw strings.

---

### **Q15: How do you audit an existing MySQL database instance to identify all routines executing with elevated `DEFINER` privileges?**
**Direct Answer:**  
Query the `information_schema.routines` catalog view:
```sql
SELECT 
    routine_schema,
    routine_name,
    routine_type,
    definer,
    security_type
FROM information_schema.routines
WHERE security_type = 'DEFINER'
  AND definer LIKE 'root@%'
ORDER BY routine_schema, routine_name;
```

**Detailed Technical Explanation:**  
Any routine owned by `root` with `security_type = 'DEFINER'` must be inspected line-by-line to verify that it does not execute dynamic SQL or allow arbitrary caller inputs.

---

### **Q16: How do you configure MySQL to bind strictly to private network interfaces using `bind-address`?**
**Direct Answer:**  
In the MySQL configuration file (`my.cnf` or `my.ini`) under the `[mysqld]` section, set `bind-address` to the server's private network IP address or local loopback:
```ini
[mysqld]
# Bind to specific internal VPC interface:
bind-address = 10.0.1.15

# Or bind strictly to local machine:
# bind-address = 127.0.0.1
```
Restart the MySQL server to apply.

**Detailed Technical Explanation:**  
Setting `bind-address = 0.0.0.0` or `*` causes MySQL to listen on all network interfaces, including public internet interfaces. Binding to a private IP ensures the daemon is physically unreachable from the public internet, even if external firewall rules are misconfigured.

---

### **Q17: What system variable enforces encrypted client transport globally, rejecting all unencrypted TCP connections?**
**Direct Answer:**  
The global system variable **`require_secure_transport = ON`**. When enabled, the MySQL server immediately rejects any client attempting to connect over unencrypted TCP/IP with `ERROR 3159 (HY000): Connections using insecure transport are prohibited while --require_secure_transport=ON`.

**Detailed Technical Explanation:**  
```sql
-- Enable dynamically:
SET GLOBAL require_secure_transport = ON;

-- Persist across restarts in my.cnf:
-- require_secure_transport=ON
```
Local connections via UNIX domain sockets or Windows named pipes are considered secure and continue to function without TLS overhead.

---

### **Q18: How do you configure user accounts to mandate TLS encryption (`REQUIRE SSL`) or mutual certificate authentication (`REQUIRE X509`)?**
**Direct Answer:**  
```sql
-- Mandate standard TLS encryption for this user:
ALTER USER 'app_svc'@'%' REQUIRE SSL;

-- Mandate Mutual TLS (mTLS) with valid client certificate:
ALTER USER 'app_svc'@'%' REQUIRE X509;

-- Mandate specific certificate attributes (Issuer / Subject):
ALTER USER 'app_svc'@'%' REQUIRE SUBJECT '/CN=app.internal.net' 
                             AND ISSUER '/CN=CorpInternalCA';
```

**Detailed Technical Explanation:**  
`REQUIRE X509` enforces cryptographic mutual authentication: the server verifies the client's identity using a trusted client certificate before allowing the password handshake to proceed, rendering stolen passwords useless without the matching client private key.

---

### **Q19: What TLS protocol versions and cipher suites are supported in MySQL 8.4, and why should TLS 1.0 and 1.1 be disabled?**
**Direct Answer:**  
MySQL 8.4 supports **TLS 1.2** and **TLS 1.3**. Legacy protocols TLS 1.0 and TLS 1.1 are cryptographically broken (vulnerable to POODLE, BEAST, and weak CBC ciphers) and have been formally deprecated by NIST and PCI-DSS. In `my.cnf`, configure `tls_version = TLSv1.2,TLSv1.3`.

**Detailed Technical Explanation:**  
TLS 1.3 provides Perfect Forward Secrecy (PFS), reduces handshake latency from two round-trips to one round-trip (1-RTT), and eliminates obsolete cryptographic primitives (MD5, SHA-1, RC4, DES, static RSA key exchange).

---

### **Q20: What is a Man-In-The-Middle (MITM) attack against database connections, and how does `sslMode=VERIFY_IDENTITY` prevent it?**
**Direct Answer:**  
A MITM attack occurs when an attacker intercepts network traffic between the application and database, presenting a spoofed TLS certificate to decrypt queries and credentials. Setting `sslMode=VERIFY_IDENTITY` (or `VERIFY_CA`) forces the client driver to:
1. Verify that the server's TLS certificate was signed by a trusted Root CA (`sslRootCert`).
2. Verify that the server's hostname or IP matches the Common Name (CN) or Subject Alternative Name (SAN) in the certificate.

**Detailed Technical Explanation:**  
Setting `sslMode=REQUIRED` only encrypts wire traffic without verifying certificate authenticity; an attacker with network control can present a self-signed certificate, terminate the TLS tunnel, and inspect all queries. `VERIFY_IDENTITY` is mandatory for production security.

---

### **Q21: What is Transparent Data Encryption (TDE) in MySQL InnoDB, and how does its two-tier key hierarchy operate?**
**Direct Answer:**  
InnoDB TDE encrypts tablespace `.ibd` files on disk using AES-256-CBC at the page level before writing to disk, and decrypts them automatically when read into the buffer pool. It operates using a **Two-Tier Key Hierarchy**:
1. **Master Key**: Managed externally by a secure Keyring component (e.g. HashiCorp Vault, AWS KMS).
2. **Tablespace Keys**: Generated internally for each encrypted tablespace, used to encrypt page blocks, and stored encrypted in the tablespace header using the Master Key.

**Detailed Technical Explanation:**  
If an attacker physically steals the `.ibd` tablespace file or disk image, they cannot read any table data without the Master Key stored securely inside the external Keyring. When rotating encryption keys (`ALTER INSTANCE ROTATE INNODB MASTER KEY`), only the Tablespace Keys are re-encrypted, avoiding expensive re-encryption of entire multi-gigabyte data files.

---

### **Q22: What keyring components does MySQL 8.4 support for managing the Master Key outside the database instance?**
**Direct Answer:**  
In MySQL 8.4, keyring plugins have been superseded by **Keyring Components**:
- **`component_keyring_file`**: Stores keys in a local encrypted file (for development/single server).
- **`component_keyring_encrypted_file`**: Password-protected file-based keyring.
- **Enterprise Keyrings**: `component_keyring_hashicorp` (HashiCorp Vault), AWS KMS, Azure Key Vault, and Oracle Key Vault.

**Detailed Technical Explanation:**  
Keyring components are configured via a JSON manifest file (`mysqld.my`) loaded during early server startup before InnoDB initialization, ensuring encryption keys are available before opening encrypted tablespaces.

---

### **Q23: Does tablespace encryption protect Redo Logs, Undo Logs, and Binary Logs? How is transient log encryption enabled?**
**Direct Answer:**  
Standard tablespace encryption (`ENCRYPTION='Y'`) protects only the table `.ibd` files. Transient logs contain plain-text row copies and must be encrypted explicitly:
- **Redo Log Encryption**: `SET GLOBAL innodb_redo_log_encrypt = ON;`
- **Undo Log Encryption**: `SET GLOBAL innodb_undo_log_encrypt = ON;`
- **Binary Log Encryption**: `SET GLOBAL binlog_encryption = ON;`

**Detailed Technical Explanation:**  
Failing to encrypt redo and undo logs leaves sensitive modified data exposed in plain text inside the log files on disk, completely undermining tablespace encryption. Enable all three log encryption directives in production.

---

### **Q24: What is the purpose of the `secure_file_priv` system variable, and why is setting `secure_file_priv = ""` an extreme security hazard?**
**Direct Answer:**  
`secure_file_priv` limits the directories from which MySQL can import data (`LOAD DATA INFILE`) or export data (`SELECT INTO OUTFILE`). Setting `secure_file_priv = ""` completely disables this restriction, permitting reads and writes across the **entire host filesystem**. If a user with `FILE` privilege is compromised, an attacker can overwrite `/etc/passwd`, drop web shells into Apache/Nginx web roots, or inspect system configuration files.

**Detailed Technical Explanation:**  
In production, point `secure_file_priv` to an empty, isolated directory with strict OS permissions (e.g. `/var/lib/mysql-files/`). To disable file import/export entirely, set `secure_file_priv = NULL`.

---

### **Q25: Why is `local_infile` disabled by default in modern MySQL, and what vulnerability occurs if enabled?**
**Direct Answer:**  
`LOAD DATA LOCAL INFILE` instructs the client to read a file from the *client's local machine* and transmit it to the server. If `local_infile = ON`, a rogue or compromised MySQL server can send an arbitrary read request to the connecting client, forcing the client to transmit sensitive local files (e.g. `~/.ssh/id_rsa` or `/etc/passwd`) to the server without the user's consent.

**Detailed Technical Explanation:**  
This client-side file exfiltration vulnerability has led modern MySQL distributions and database drivers to disable `local_infile` globally by default on both server and client layers.

---

### **Q26: Why must application user passwords NEVER be hashed using MD5 or SHA-256? What key derivation functions should applications use?**
**Direct Answer:**  
MD5 and SHA-256 are general-purpose cryptographic digest algorithms designed for maximum speed. Modern GPU clusters can compute billions of SHA-256 hashes per second, allowing attackers to crack password databases via rainbow tables or brute-force in hours. Applications must use **memory-hard, computationally expensive key derivation functions**: **Argon2id** (OWASP recommended) or **bcrypt** with a high work factor (>= 12).

**Detailed Technical Explanation:**  
Argon2id requires substantial RAM per hash calculation (e.g. 64 MB), defeating GPU and ASIC parallel hardware attacks and making offline password cracking economically impossible.

---

### **Q27: Why should CI/CD database migration runners use separate accounts from runtime web application service accounts?**
**Direct Answer:**  
To enforce the Principle of Least Privilege and prevent catastrophic privilege escalation:
- **Migration Runner**: Requires DDL (`CREATE`, `ALTER`, `DROP`, `INDEX`). Runs only during deployment pipelines, and its account should be locked during normal operations.
- **Web Application Service**: Requires strictly DML (`SELECT`, `INSERT`, `UPDATE`, `DELETE`). It must **never** possess DDL privileges. If the web app suffers a SQL injection vulnerability, the attacker cannot execute `DROP TABLE` or `ALTER TABLE`.

**Detailed Technical Explanation:**  
Decoupling DDL from DML ensures that runtime application compromises cannot alter database schemas or drop critical business tables.

---

### **Q28: How does state leakage occur in reused connection pool connections, and how does `mysql_reset_connection()` remediate it?**
**Direct Answer:**  
Connection poolers maintain persistent TCP connections to MySQL. If Request A sets session variables (`SET @tenant_id = 101`), creates temporary tables, or leaves uncommitted transactions, Request B checking out that same connection inherits Request A's session state, leading to cross-tenant data leaks and security violations. Executing **`mysql_reset_connection()`** (or `COM_RESET_CONNECTION`) resets session variables, drops temporary tables, and rolls back open transactions without incurring the latency penalty of terminating and re-establishing the physical TCP/TLS socket.

**Detailed Technical Explanation:**  
Modern connection pools (e.g. HikariCP) can be configured to issue `COM_RESET_CONNECTION` automatically upon returning connections, providing clean session guarantees with zero socket re-handshake overhead.

---

### **Q29: What are the best practices for managing database connection strings and passwords without exposing credentials in source control?**
**Direct Answer:**  
1. **Never commit credentials**: Add `.env` and configuration files to `.gitignore`.
2. **Environment Variables**: Inject credentials into application runtime containers via environment variables at launch.
3. **Secrets Managers**: Fetch credentials dynamically at application startup from centralized secrets stores (HashiCorp Vault, AWS Secrets Manager, Google Cloud Secret Manager).
4. **Automated Credential Rotation**: Integrate application pools with short-lived dynamic credentials or IAM database authentication (e.g. AWS IAM DB Auth) that rotates credentials automatically every 15 minutes.

**Detailed Technical Explanation:**  
Hardcoding credentials in source code exposes databases to leaks via public GitHub repositories, compromised developer laptops, and shared build artifacts.

---

### **Q30: How do you design an audit logging strategy in MySQL to track sensitive data access and DDL schema modifications?**
**Direct Answer:**  
Deploy MySQL Enterprise Audit (or open-source alternatives like Percona Audit Log Plugin):
1. **Log DDL Events**: Record all `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `RENAME` statements with client IP and timestamp.
2. **Log Security Events**: Record all `CREATE USER`, `DROP USER`, `GRANT`, `REVOKE`, and failed authentication attempts.
3. **Selective DML Auditing**: Audit access to specific tables holding sensitive data (e.g. financial payments or medical records) to minimize audit log storage overhead.
4. **Log Forwarding**: Stream audit logs in JSON format directly to an immutable, centralized SIEM (Splunk, Elastic, Datadog) to prevent attackers from tampering with local log files.

**Detailed Technical Explanation:**  
Comprehensive audit logs provide the forensic timeline necessary to investigate breaches, prove regulatory compliance (HIPAA, PCI-DSS, SOC 2, GDPR), and detect ongoing brute-force attacks in real time.
