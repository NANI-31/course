# **Topic 36: User Management, Privileges, and Role-Based Access Control (RBAC) — Interview Questions**

## **1. User Identity & Host Resolution Architecture**
1. How does MySQL define a database user account identity, and why is the host part (`'user'@'host'`) mandatory?
2. Explain the host matching precedence algorithm when multiple accounts match an incoming connection (e.g. `'app'@'192.168.1.50'`, `'app'@'192.168.1.%'`, and `'app'@'%'`).
3. What is the fundamental operational difference between connecting to MySQL via `'user'@'localhost'` versus `'user'@'127.0.0.1'`?
4. How do you create an account that can connect from any host across the internet or private network? What are the security risks of `'%'`?
5. How do you inspect all existing user accounts and their host restrictions in MySQL 8.4?

## **2. Authentication Plugins & Handshake Protocols**
6. What is the default authentication plugin in MySQL 8.4, and how does `caching_sha2_password` work mechanically?
7. How does `caching_sha2_password` handle authentication over non-TLS connections without transmitting plain-text credentials?
8. What happened to `mysql_native_password` in MySQL 8.4, and how should applications migrate away from it?
9. What other enterprise authentication plugins does MySQL support (such as LDAP, PAM, and Kerberos/GSSAPI)?
10. Can a single user account have multiple authentication methods or fallback passwords?

## **3. Password Policies & Account Lifecycle Controls**
11. What is the Password Validation Component (`validate_password`), and what complexity policies does it enforce?
12. How do you configure automated password expiration for database accounts using `PASSWORD EXPIRE INTERVAL N DAY`?
13. What is Dual Password Rotation (`RETAIN CURRENT PASSWORD`), and how does it enable zero-downtime credential rotation for distributed microservices?
14. How does MySQL 8.4 protect accounts against brute-force password guessing using `FAILED_LOGIN_ATTEMPTS` and `PASSWORD_LOCK_TIME`?
15. What is the difference between locking an account (`ACCOUNT LOCK`) and dropping an account (`DROP USER`)?

## **4. Privilege Hierarchy & Granularity**
16. Explain the 5 levels of privilege granularity supported by MySQL (Global, Database, Table, Column, Routine).
17. What underlying data dictionary tables in the `mysql` schema store these respective privilege levels?
18. How do you grant and revoke column-level privileges (e.g. allowing `SELECT` on `employee_id, salary` but forbidding access to `ssn`)?
19. How do administrative dynamic privileges (introduced in MySQL 8.0, such as `SYSTEM_VARIABLES_ADMIN` and `BACKUP_ADMIN`) differ from traditional static privileges?
20. How do you inspect all effective privileges granted to an active session or specific user using `SHOW GRANTS`?

## **5. Role-Based Access Control (RBAC)**
21. What is a Role in MySQL 8.4, and how does it simplify security administration compared to direct user grants?
22. How do you create a role, assign privileges to it, and grant the role to multiple users?
23. What is the role activation model in MySQL? Why does a user granted a role not automatically possess its privileges upon login?
24. How do you configure a role as a user's `DEFAULT ROLE` so that it activates automatically upon connection?
25. Can roles be granted to other roles to create hierarchical role inheritance graphs?
26. What system variable enforces Mandatory Roles server-wide (`mandatory_roles`), and when should it be utilized?

## **6. Least Privilege & Security Hardening**
27. What is the Principle of Least Privilege (PoLP), and how should database accounts be architected according to this principle?
28. What are the severe security hazards of granting `WITH GRANT OPTION` to application or developer accounts?
29. Why should application services NEVER connect to production databases as the `root` administrative user?
30. How do you revoke privileges from an account without breaking active connections, and does `FLUSH PRIVILEGES` need to be executed after `GRANT` or `REVOKE`?
