# **Topic 36: User Management, Privileges, and Role-Based Access Control (RBAC) — Interview Answers & Explanations**

---

### **Q1: How does MySQL define a database user account identity, and why is the host part (`'user'@'host'`) mandatory?**
**Direct Answer:**  
MySQL defines user identity as a composite tuple consisting of a username and a client host specification: **`'user_name'@'host_name'`**. The host component is mandatory because MySQL enforces network-aware security at the connection handshake layer; the database verifies not only *who* is attempting to authenticate, but also *from where* the connection originates physically on the network.

**Detailed Technical Explanation:**  
An account `'dev'@'192.168.1.10'` and an account `'dev'@'localhost'` are treated by MySQL as two entirely independent security principals. They can have different authentication passwords, different authentication plugins, and completely different privilege sets. If the host part is omitted during `CREATE USER 'dev'`, MySQL automatically defaults to `'dev'@'%'` (allowing connections from any network host).

---

### **Q2: Explain the host matching precedence algorithm when multiple accounts match an incoming connection (e.g. `'app'@'192.168.1.50'`, `'app'@'192.168.1.%'`, and `'app'@'%'`).**
**Direct Answer:**  
When an incoming connection matches multiple account entries in `mysql.user`, MySQL sorts candidate accounts using a strict precedence rule: **most specific host matches first, and most specific user matches first**. Literal IP addresses take precedence over subnet wildcards (`192.168.1.%`), which take precedence over global wildcards (`%`).

**Detailed Technical Explanation:**  
Sort order in MySQL's internal account cache:
1. Exact IP / Hostname: `'app'@'192.168.1.50'` (Highest priority)
2. Subnet wildcard: `'app'@'192.168.1.%'`
3. Global wildcard: `'app'@'%'`
4. Anonymous user exact host: `''@'192.168.1.50'`
5. Anonymous user wildcard: `''@'%'` (Lowest priority)
If an incoming connection arrives from `192.168.1.50`, MySQL authenticates strictly against `'app'@'192.168.1.50'`, ignoring `'app'@'%'`.

---

### **Q3: What is the fundamental operational difference between connecting to MySQL via `'user'@'localhost'` versus `'user'@'127.0.0.1'`?**
**Direct Answer:**  
- **`'user'@'localhost'`**: On Unix/Linux systems, connecting to `localhost` uses a local **UNIX domain socket** file (e.g. `/tmp/mysql.sock` or `/var/run/mysqld/mysqld.sock`) or Windows Named Pipe, completely bypassing TCP/IP networking stacks.
- **`'user'@'127.0.0.1'`**: Connecting to `127.0.0.1` explicitly forces a **TCP/IP loopback network connection** through the network stack and port 3306.

**Detailed Technical Explanation:**  
An account created as `'app'@'127.0.0.1'` **cannot** log in if the client connects specifying `-h localhost` on Linux because MySQL resolves `localhost` to the UNIX socket file and searches for an account defined as `'app'@'localhost'`. If `'app'@'localhost'` does not exist, the login fails with `Access denied for user 'app'@'localhost'`.

---

### **Q4: How do you create an account that can connect from any host across the internet or private network? What are the security risks of `'%'`?**
**Direct Answer:**  
Specify the percent wildcard (`%`) in the host part: `CREATE USER 'remote_app'@'%' IDENTIFIED BY 'password';`. The primary security risk is that `'%'` exposes the account to connection attempts from any IP address globally. If the database port 3306 is reachable over the public internet, the account is subject to credential stuffing, brute-force attacks, and network interception unless restricted by firewalls, VPNs, or TLS mutual authentication.

**Detailed Technical Explanation:**  
Production best practice is to restrict service accounts to specific private VPC CIDR blocks:
```sql
CREATE USER 'svc_backend'@'10.0.%.%' IDENTIFIED WITH caching_sha2_password BY 'StrongSecret2026!';
```

---

### **Q5: How do you inspect all existing user accounts and their host restrictions in MySQL 8.4?**
**Direct Answer:**  
Query the `mysql.user` data dictionary table directly:
```sql
SELECT user, host, plugin, account_locked, password_expired 
FROM mysql.user 
ORDER BY user, host;
```

**Detailed Technical Explanation:**  
Unlike PostgreSQL or SQL Server, MySQL does not have a native `SHOW USERS` command. Querying `mysql.user` reveals all registered identities, their assigned authentication plugins, account lock states, and password expiration policies.

---

### **Q6: What is the default authentication plugin in MySQL 8.4, and how does `caching_sha2_password` work mechanically?**
**Direct Answer:**  
The default authentication plugin in MySQL 8.4 is **`caching_sha2_password`**. It utilizes salted SHA-256 password hashing. Mechanically, the server caches the SHA-256 hash in fast memory; during authentication over TLS or local connections, the client encrypts a challenge nonce with the hash. If cached, authentication completes in a single round-trip without recalculating hashes or reading disks.

**Detailed Technical Explanation:**  
If the client's hash is not in the server's cache (e.g. after server restart or first connection), and the connection is **not** encrypted with TLS, the server transmits its public RSA key to the client. The client encrypts the raw password using the server's RSA public key and transmits it securely; the server decrypts it with its private RSA key, verifies the hash, and inserts it into memory cache for subsequent fast handshakes.

---

### **Q7: How does `caching_sha2_password` handle authentication over non-TLS connections without transmitting plain-text credentials?**
**Direct Answer:**  
Over non-TLS connections when the password hash is not in the server's memory cache, `caching_sha2_password` uses **RSA asymmetric key-pair encryption**. The server sends its 2048-bit RSA public key to the client. The client encrypts the password with this public key and sends the ciphertext over the wire. Only the MySQL server possessing the matching private RSA key (`private_key.pem`) can decrypt and authenticate the password, preventing sniffing of plain-text passwords.

**Detailed Technical Explanation:**  
Clients can also cache the server's public key locally (`--server-public-key-path`) to eliminate the extra round-trip of requesting the RSA public key from the server during initial handshakes.

---

### **Q8: What happened to `mysql_native_password` in MySQL 8.4, and how should applications migrate away from it?**
**Direct Answer:**  
In MySQL 8.4 LTS, `mysql_native_password` (which used legacy double-SHA-1 hashing) is **deprecated and disabled by default**. It is no longer loaded automatically on startup. Applications attempting to connect using legacy drivers fail. Applications must upgrade their database drivers (JDBC, mysql2, PyMySQL, PHP mysqli/PDO) to modern versions that support `caching_sha2_password`, and database users must be altered using `ALTER USER 'u'@'h' IDENTIFIED WITH caching_sha2_password BY '...'`.

**Detailed Technical Explanation:**  
While MySQL 8.4 allows temporarily re-enabling the plugin via `--mysql-native-password=ON` in `my.cnf`, it is scheduled for complete physical removal in future releases. Double-SHA1 has known cryptographic collision vulnerabilities and lacks modern salt/hashing protections.

---

### **Q9: What other enterprise authentication plugins does MySQL support (such as LDAP, PAM, and Kerberos/GSSAPI)?**
**Direct Answer:**  
MySQL Enterprise Edition supports external identity provider plugins:
- **`authentication_ldap_simple` / `authentication_ldap_sasl`**: Authenticates against Active Directory / OpenLDAP.
- **`authentication_pam`**: Delegates authentication to the underlying Linux Pluggable Authentication Modules (PAM).
- **`authentication_kerberos`**: Supports single sign-on (SSO) via Kerberos / GSSAPI ticket exchanges.
- **`authentication_fido` / `authentication_webauthn`**: Supports hardware-based FIDO2 / WebAuthn MFA security keys.

**Detailed Technical Explanation:**  
These plugins allow enterprises to centralize credential management, enforce company-wide multi-factor authentication (MFA), and automatically terminate database access when employees leave the corporate directory.

---

### **Q10: Can a single user account have multiple authentication methods or fallback passwords?**
**Direct Answer:**  
Starting in MySQL 8.0.27+, MySQL introduced **Multi-Factor Authentication (MFA)** and dual-password capabilities. While an account has one primary plugin, MySQL supports up to three authentication factors (e.g. Password + FIDO token) and supports **Dual Password Rotation** where an account can hold two active passwords simultaneously (`RETAIN CURRENT PASSWORD`).

**Detailed Technical Explanation:**  
Dual password rotation solves the zero-downtime microservice migration dilemma:
```sql
ALTER USER 'app_svc'@'%' IDENTIFIED BY 'NewPassword2026!' RETAIN CURRENT PASSWORD;
-- Both old and new passwords now authenticate!
-- Update all 50 microservice instances rolling-style...
-- Then discard the old password:
ALTER USER 'app_svc'@'%' DISCARD OLD PASSWORD;
```

---

### **Q11: What is the Password Validation Component (`validate_password`), and what complexity policies does it enforce?**
**Direct Answer:**  
`validate_password` is an internal server component that inspects incoming passwords during `CREATE USER` and `ALTER USER`, rejecting weak credentials that do not satisfy configured security standards. It supports three policy levels:
- **`LOW` (0)**: Enforces minimum length only (default 8 characters).
- **`MEDIUM` (1)**: Enforces length, at least 1 digit, 1 uppercase, 1 lowercase, 1 special character, and rejects dictionary words.
- **`STRONG` (2)**: All MEDIUM requirements plus forbids passwords containing substrings of the username.

**Detailed Technical Explanation:**  
```sql
-- Inspect password validation configuration
SHOW VARIABLES LIKE 'validate_password%';
-- Variables include: validate_password.policy, validate_password.length, 
-- validate_password.mixed_case_count, validate_password.number_count, validate_password.special_char_count.
```

---

### **Q12: How do you configure automated password expiration for database accounts using `PASSWORD EXPIRE INTERVAL N DAY`?**
**Direct Answer:**  
```sql
-- Enforce 90-day password rotation on an account:
ALTER USER 'analyst'@'%' PASSWORD EXPIRE INTERVAL 90 DAY;

-- Force an account password to expire immediately (must change on next login):
ALTER USER 'analyst'@'%' PASSWORD EXPIRE;

-- Disable password expiration (for service accounts):
ALTER USER 'service_daemon'@'%' PASSWORD EXPIRE NEVER;
```

**Detailed Technical Explanation:**  
When an account password expires, the user can still connect to the MySQL instance, but the session is placed in a restricted "sandbox" mode. The user cannot execute any queries (`SELECT`, `INSERT`, etc.) and receives `ERROR 1820 (HY000): You must reset your password using ALTER USER statement before executing this statement`. Once they execute `ALTER USER USER() IDENTIFIED BY 'NewPass'`, normal privileges are restored.

---

### **Q13: What is Dual Password Rotation (`RETAIN CURRENT PASSWORD`), and how does it enable zero-downtime credential rotation for distributed microservices?**
**Direct Answer:**  
Dual Password Rotation allows an account to maintain two valid passwords concurrently. In a distributed architecture with hundreds of microservice containers, changing a password in a single instant causes connection errors for any container still using the old credential. With `RETAIN CURRENT PASSWORD`, the DBA sets the new password while keeping the old one active, rolls out new configs across the cluster without downtime, and finally issues `DISCARD OLD PASSWORD`.

**Detailed Technical Explanation:**  
1. Phase 1: Set secondary password: `ALTER USER 'svc'@'%' IDENTIFIED BY 'PassB' RETAIN CURRENT PASSWORD;`
2. Phase 2: Deploy new configuration `PassB` across all servers.
3. Phase 3: Retire old password: `ALTER USER 'svc'@'%' DISCARD OLD PASSWORD;`

---

### **Q14: How does MySQL 8.4 protect accounts against brute-force password guessing using `FAILED_LOGIN_ATTEMPTS` and `PASSWORD_LOCK_TIME`?**
**Direct Answer:**  
MySQL 8.4 tracks consecutive failed login attempts at the server level:
```sql
ALTER USER 'developer'@'%' 
FAILED_LOGIN_ATTEMPTS 3 
PASSWORD_LOCK_TIME 1;
```
If an attacker or bot supplies an incorrect password 3 consecutive times, MySQL automatically locks the account for 1 day (`PASSWORD_LOCK_TIME 1`). If `PASSWORD_LOCK_TIME UNBOUNDED` is used, the account remains permanently locked until an administrator manually issues `ALTER USER ... ACCOUNT UNLOCK`.

**Detailed Technical Explanation:**  
During the lock period, even supplying the correct password results in `ERROR 3955 (HY000): Access denied for user 'developer'@'%'. Account is blocked for N day(s) (N day(s) remaining) due to M consecutive failed logins`. This prevents automated password brute-force attacks across network boundaries.

---

### **Q15: What is the difference between locking an account (`ACCOUNT LOCK`) and dropping an account (`DROP USER`)?**
**Direct Answer:**  
- **`ACCOUNT LOCK`**: Prevents the user from authenticating, rejecting all new connection attempts, but **preserves all granted privileges, roles, and ownership metadata** intact. The account can be re-enabled instantly with `ACCOUNT UNLOCK`.
- **`DROP USER`**: **Permanently deletes** the account and automatically strips all granted privileges from the data dictionary. Recreating the user requires re-granting every permission from scratch.

**Detailed Technical Explanation:**  
When an employee takes leave, changes roles, or is investigated for security anomalies, DBAs execute `ALTER USER 'emp'@'%' ACCOUNT LOCK;` rather than dropping the account, preserving audit trails and privilege structures.

---

### **Q16: Explain the 5 levels of privilege granularity supported by MySQL (Global, Database, Table, Column, Routine).**
**Direct Answer:**  
1. **Global Level**: Applies server-wide across all databases and tables (e.g. `GRANT SUPER, PROCESS, SHUTDOWN ON *.*`).
2. **Database Level**: Applies to all tables and routines within a specific schema (e.g. `GRANT SELECT, INSERT ON course_db.*`).
3. **Table Level**: Applies to all columns within a specific table (e.g. `GRANT SELECT, UPDATE ON course_db.employees`).
4. **Column Level**: Restricts privileges strictly to named columns within a table (e.g. `GRANT SELECT (employee_id, first_name), UPDATE (salary) ON course_db.employees`).
5. **Routine Level**: Governs execution of stored procedures and stored functions (e.g. `GRANT EXECUTE ON PROCEDURE course_db.sp_process_payroll`).

**Detailed Technical Explanation:**  
During query execution, MySQL checks privileges hierarchically from broadest to most granular. If global privilege allows the operation, execution proceeds immediately. If not, MySQL evaluates database, table, and column privilege tables in sequence.

---

### **Q17: What underlying data dictionary tables in the `mysql` schema store these respective privilege levels?**
**Direct Answer:**  
- **Global**: `mysql.user` (global static and dynamic privilege columns)
- **Database**: `mysql.db` (database-level grants)
- **Table**: `mysql.tables_priv` (table-level grants)
- **Column**: `mysql.columns_priv` (column-level grants)
- **Routine**: `mysql.procs_priv` (procedure and function execution grants)

**Detailed Technical Explanation:**  
When MySQL boots or when `GRANT`/`REVOKE` statements execute, the server reads these tables into in-memory hash arrays for microsecond authorization checks on every parsed query AST.

---

### **Q18: How do you grant and revoke column-level privileges (e.g. allowing `SELECT` on `employee_id, salary` but forbidding access to `ssn`)?**
**Direct Answer:**  
List the permitted column identifiers inside parentheses following the privilege name:
```sql
-- Grant read access strictly to non-sensitive columns:
GRANT SELECT (employee_id, first_name, last_name, department_id) 
ON course_db.employees TO 'analyst'@'%';

-- Revoke specific column permissions:
REVOKE SELECT (department_id) ON course_db.employees FROM 'analyst'@'%';
```

**Detailed Technical Explanation:**  
If `'analyst'@'%'` attempts `SELECT ssn FROM course_db.employees`, the parser rejects the statement with `ERROR 1143 (42000): SELECT command denied to user 'analyst'@'%' for column 'ssn' in table 'employees'`, preventing unauthorized data exfiltration.

---

### **Q19: How do administrative dynamic privileges (introduced in MySQL 8.0, such as `SYSTEM_VARIABLES_ADMIN` and `BACKUP_ADMIN`) differ from traditional static privileges?**
**Direct Answer:**  
- **Static Privileges**: Hard-coded into the MySQL server binary (e.g. `SELECT`, `SUPER`, `RELOAD`). They cannot be added, modified, or removed without changing the server codebase.
- **Dynamic Privileges**: Modular permissions that can be registered dynamically by server components, plugins, or extensions at runtime (e.g. `INNODB_REDO_LOG_ARCHIVE`, `AUDIT_ADMIN`).

**Detailed Technical Explanation:**  
Historically, administrators granted the dangerous `SUPER` privilege for mundane tasks like setting a system variable. Dynamic privileges decompose the monolithic `SUPER` privilege into fine-grained permissions:
- `SYSTEM_VARIABLES_ADMIN`: Allows altering global configuration variables without granting full server takeover.
- `BACKUP_ADMIN`: Allows taking backups and locking instance tables for backup without full `ALL PRIVILEGES`.

---

### **Q20: How do you inspect all effective privileges granted to an active session or specific user using `SHOW GRANTS`?**
**Direct Answer:**  
```sql
-- Inspect grants for the current connected session:
SHOW GRANTS;

-- Inspect grants for a specific user account:
SHOW GRANTS FOR 'developer_dan'@'%';

-- Inspect effective grants including active role permissions:
SHOW GRANTS FOR 'developer_dan'@'%' USING 'app_developer_role';
```

**Detailed Technical Explanation:**  
The output of `SHOW GRANTS` returns the exact series of executable `GRANT` SQL statements needed to recreate the account's authorization profile from scratch, making it the standard tool for permissions auditing and disaster recovery scripting.

---

### **Q21: What is a Role in MySQL 8.4, and how does it simplify security administration compared to direct user grants?**
**Direct Answer:**  
A Role is a named collection of privileges that acts as an authorization template. Instead of granting 15 separate privileges directly to 50 individual developer accounts (creating 750 individual grant rows in data dictionary tables), the DBA grants the 15 privileges to a single Role (e.g. `developer_role`) and then assigns that Role to the 50 users. Modifying the Role immediately updates permissions for all 50 users simultaneously.

**Detailed Technical Explanation:**  
Under the hood, a Role is implemented as a specialized user account with an empty password and `account_locked = 'Y'`. Roles simplify onboarding, offboarding, compliance audits, and prevent permission creep.

---

### **Q22: How do you create a role, assign privileges to it, and grant the role to multiple users?**
**Direct Answer:**  
```sql
-- 1. Create the named role
CREATE ROLE 'read_only_analyst';

-- 2. Assign privileges to the role
GRANT SELECT ON course_db.* TO 'read_only_analyst';

-- 3. Grant the role to user accounts
GRANT 'read_only_analyst' TO 'alice'@'%', 'bob'@'%';
```

**Detailed Technical Explanation:**  
Roles can also be granted other roles, enabling multi-tier authorization structures (e.g. `senior_analyst` inherits all privileges of `read_only_analyst` plus `UPDATE` permissions).

---

### **Q23: What is the role activation model in MySQL? Why does a user granted a role not automatically possess its privileges upon login?**
**Direct Answer:**  
By default in MySQL 8.4, granted roles are **inactive upon initial connection**. A user who logs in holds zero role privileges until they explicitly execute **`SET ROLE 'role_name';`** (or `SET ROLE ALL;`). This follows the principle of least privilege, preventing users from running administrative operations unintentionally during everyday sessions.

**Detailed Technical Explanation:**  
If a user forgets to activate their role, attempting to query a table results in `ERROR 1142 (42000): SELECT command denied`. To avoid requiring users to manually run `SET ROLE`, DBAs configure `DEFAULT ROLE` or enable `activate_all_roles_on_login = ON`.

---

### **Q24: How do you configure a role as a user's `DEFAULT ROLE` so that it activates automatically upon connection?**
**Direct Answer:**  
```sql
-- Assign default role to a user:
SET DEFAULT ROLE 'read_only_analyst' TO 'alice'@'%';

-- Assign all granted roles as default roles:
SET DEFAULT ROLE ALL TO 'alice'@'%';

-- Clear default roles:
SET DEFAULT ROLE NONE TO 'alice'@'%';
```

**Detailed Technical Explanation:**  
Setting a default role records the configuration in `mysql.default_roles`. When Alice connects to MySQL, the server automatically activates `read_only_analyst` in her session without requiring an explicit `SET ROLE` command.

---

### **Q25: Can roles be granted to other roles to create hierarchical role inheritance graphs?**
**Direct Answer:**  
**Yes.** MySQL 8.4 natively supports hierarchical role graphs. You can grant Role A to Role B, meaning anyone who activates Role B automatically inherits all permissions of both Role B and Role A.

**Detailed Technical Explanation:**  
```sql
CREATE ROLE 'base_reader';
GRANT SELECT ON course_db.* TO 'base_reader';

CREATE ROLE 'data_editor';
GRANT 'base_reader' TO 'data_editor'; -- Inherits SELECT
GRANT INSERT, UPDATE ON course_db.* TO 'data_editor';

GRANT 'data_editor' TO 'carol'@'%';
```
When Carol activates `data_editor`, she can execute `SELECT`, `INSERT`, and `UPDATE`.

---

### **Q26: What system variable enforces Mandatory Roles server-wide (`mandatory_roles`), and when should it be utilized?**
**Direct Answer:**  
The global system variable **`mandatory_roles`** (configured in `my.cnf`) specifies a comma-separated list of roles that MySQL automatically grants to **all users** on the server without requiring explicit `GRANT` statements. It is used in enterprise environments to enforce global security baselines, such as granting a default monitoring role or read-only auditing privilege across all tenant accounts.

**Detailed Technical Explanation:**  
```sql
-- In my.cnf:
-- mandatory_roles='global_auditor_role,telemetry_role'
```
Mandatory roles cannot be revoked by standard DBAs using `REVOKE`, ensuring organization-wide compliance policies cannot be bypassed.

---

### **Q27: What is the Principle of Least Privilege (PoLP), and how should database accounts be architected according to this principle?**
**Direct Answer:**  
The Principle of Least Privilege dictates that every security principal (user, service, or script) must be granted **strictly the minimum set of permissions necessary** to perform its designated function, and nothing more. Accounts should be segregated by workload: web applications receive strictly DML (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) on specific schemas; migration tools receive DDL (`CREATE`, `ALTER`); and human developers never receive direct production write access.

**Detailed Technical Explanation:**  
Violating PoLP (e.g. giving an eCommerce application `ALL PRIVILEGES` or `DROP TABLE` permissions) turns a simple SQL Injection vulnerability into a total database disaster. Under PoLP, an injected query cannot drop tables, read administrative hashes, or inspect unrelated schemas.

---

### **Q28: What are the severe security hazards of granting `WITH GRANT OPTION` to application or developer accounts?**
**Direct Answer:**  
`WITH GRANT OPTION` permits the recipient to grant their own privileges to any other user on the system, including creating new super-users. If an account with `WITH GRANT OPTION` is compromised via SQL injection or stolen credentials, the attacker can grant administrative privileges to a backdoor account, escalating privileges and establishing persistent persistence even after the original account is deleted.

**Detailed Technical Explanation:**  
Never grant `WITH GRANT OPTION` to application service accounts or junior developers. It should be reserved strictly for master database administrators.

---

### **Q29: Why should application services NEVER connect to production databases as the `root` administrative user?**
**Direct Answer:**  
The `root` user possesses unrestricted global privileges (`SUPER`, `SYSTEM_USER`, `DROP`, `SHUTDOWN`, `FILE`). If an application running as `root` suffers a SQL injection vulnerability or has its configuration files exposed, the attacker gains absolute control over the database instance: they can read or destroy all data, inspect underlying operating system files (`LOAD_FILE`), overwrite disk files (`SELECT INTO OUTFILE`), and drop all databases.

**Detailed Technical Explanation:**  
Application microservices must connect using dedicated, locked-down service accounts restricted to their specific schema with minimal DML privileges.

---

### **Q30: How do you revoke privileges from an account without breaking active connections, and does `FLUSH PRIVILEGES` need to be executed after `GRANT` or `REVOKE`?**
**Direct Answer:**  
- **Revoking without breaking active connections**: Running `REVOKE` immediately updates permissions for all *subsequent* statements executed by that user, without terminating their physical TCP connection.
- **Does `FLUSH PRIVILEGES` need to be executed?**: **NO.** Standard DDL statements like `GRANT`, `REVOKE`, `CREATE USER`, and `ALTER USER` update in-memory privilege caches **immediately and atomically**. `FLUSH PRIVILEGES` is required **strictly** if a DBA manually modifies data dictionary tables using raw DML (e.g. `UPDATE mysql.user SET ...`), which is heavily discouraged and unsupported in modern MySQL.

**Detailed Technical Explanation:**  
Running `FLUSH PRIVILEGES` after normal `GRANT` or `REVOKE` statements is an obsolete legacy habit from MySQL 3.23 that causes unnecessary server cache locks. Modern MySQL executes atomic grant management.
