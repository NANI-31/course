# Topic 02: Installation and Configuration — Interview Questions

> **Category**: Foundations & Architecture (Phase 1, Section 2)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers / DBAs  
> **Answers Companion**: [Topic 02 Answers & Explanations](file:///d:/Data/Github/course/mysql/interview_answers/02_installation_and_configuration/answers.md)

---

## 1. Installation Methods & Platforms
1. What are the primary methods for installing MySQL Server on Linux distributions (e.g., Ubuntu/Debian vs. RHEL/Rocky Linux)?
2. How does installing MySQL via native package managers (APT/YUM) differ from using a standalone ZIP/tarball archive?
3. What is the difference between running MySQL as an operating system service versus running the `mysqld` binary directly in foreground/console mode?
4. What is the role of the `datadir` during the initial MySQL initialization step (`mysqld --initialize`)?
5. How does `mysqld --initialize` differ from `mysqld --initialize-insecure`?
6. Which system dependencies and library requirements are essential before compiling or installing MySQL on Linux?

---

## 2. Configuration Files & Networking (my.cnf / my.ini)
7. What are the default file locations and search hierarchy for MySQL configuration files on Linux and Windows?
8. What is the fundamental structural difference between `my.cnf` on Linux and `my.ini` on Windows?
9. Explain the purpose of configuration option groups like `[mysqld]`, `[mysql]`, and `[client]`.
10. What is the default networking port for MySQL, and which configuration directive modifies it?
11. How do you configure MySQL to listen exclusively on the local loopback interface versus all network interfaces?
12. What is the function of the `socket` directive on Unix systems, and how does it compare to TCP/IP loopback (`127.0.0.1`)?

---

## 3. User Authentication, Root Setup & Security
13. What is the default authentication plugin introduced in MySQL 8.0, and why did it replace `mysql_native_password`?
14. How do you set or reset the initial root password immediately following MySQL installation?
15. What security hardening steps are executed by the `mysql_secure_installation` utility?
16. How does MySQL distinguish between `'root'@'localhost'` and `'root'@'%'`?
17. How do you configure password validation policies (`validate_password` component) to enforce password complexity?
18. What causes the `ERROR 1045 (28000): Access denied for user` error, and what diagnostic steps resolve it?

---

## 4. Service Management & Troubleshooting
19. Which CLI commands are used to start, stop, restart, and inspect the status of MySQL on `systemd`-managed Linux systems?
20. How do you manage the MySQL service on Windows using the Command Prompt or PowerShell (`sc.exe` or `net start`)?
21. What is the MySQL Error Log, where is it located by default, and why is it the first diagnostic artifact during crash troubleshooting?
22. How do you verify whether the MySQL server daemon is actively accepting client connections from the terminal?
23. What does `ERROR 2002 (HY000): Can't connect to local MySQL server through socket` indicate, and how is it resolved?
24. How do you perform a clean, graceful shutdown of the MySQL server to ensure zero InnoDB data corruption?

---

## 5. MySQL Tools, CLI Usage & Shell Modes
25. What is the difference between the legacy MySQL CLI (`mysql`) and the modern MySQL Shell (`mysqlsh`)?
26. Which three interactive language modes does MySQL Shell natively support?
27. How do you execute an external SQL script file against a remote MySQL server non-interactively in batch mode?
28. What is the purpose of MySQL Workbench and DBeaver in relational database management?
29. How does interactive mode differ from batch mode in the standard MySQL command-line client?
30. How do you inspect and clear the MySQL command-line client history (`.mysql_history`) for security compliance?
