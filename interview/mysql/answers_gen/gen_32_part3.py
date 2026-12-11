# -*- coding: utf-8 -*-
"""Part 3: Questions 71 to 100 for 32. MySQL Triggers and Scheduled Events"""

P3_ANSWERS = {
    71: {
        "direct": "An event in MySQL is a named database object containing SQL statements that executes automatically according to a predefined temporal schedule. Often termed a 'temporal trigger' or database-level cron job, an event is managed and run directly by the MySQL server's background Event Scheduler thread.",
        "detailed": "Unlike standard stored procedures that require explicit user or application invocation (`CALL`), or triggers that require a DML operation, events execute strictly based on time. Events can run once at a specific future timestamp (`AT`) or repeatedly at regular intervals (`EVERY 1 DAY`, `EVERY 1 HOUR`). They execute under a dedicated server thread without client interaction, making them ideal for automated maintenance, log purges, materialized view refreshes, and daily aggregations.",
        "sql": """-- Query active events from system schema
SELECT 
    EVENT_NAME, 
    STATUS, 
    EVENT_TYPE, 
    EXECUTE_AT, 
    INTERVAL_VALUE, 
    INTERVAL_FIELD 
FROM information_schema.EVENTS 
WHERE EVENT_SCHEMA = 'course_db';""",
        "output": """Empty set (0.00 sec)"""
    },

    72: {
        "direct": "The MySQL Event Scheduler is the background server process and thread manager responsible for executing scheduled events. When enabled, it runs as a special background thread named `event_scheduler` visible in `SHOW PROCESSLIST` or `performance_schema.threads`.",
        "detailed": "The Event Scheduler is controlled by the global system variable `event_scheduler` (`ON`, `OFF`, or `DISABLED`). When set to `ON`, the server launches a master daemon thread that continuously monitors `mysql.event` (or the internal data dictionary in MySQL 8.0/8.4). When an event's execution time arrives, the master thread spawns a dedicated worker thread to execute the event's procedural body with the security context and privileges of the event's `DEFINER`.",
        "sql": """-- Inspect Event Scheduler daemon thread in processlist
SELECT 
    ID, 
    USER, 
    HOST, 
    DB, 
    COMMAND, 
    TIME, 
    STATE 
FROM information_schema.PROCESSLIST 
WHERE USER = 'event_scheduler';""",
        "output": """+----+-----------------+-----------+------+---------+------+--------------------------------------+
| ID | USER            | HOST      | DB   | COMMAND | TIME | STATE                                |
+----+-----------------+-----------+------+---------+------+--------------------------------------+
|  5 | event_scheduler | localhost | NULL | Daemon  | 3600 | Waiting on empty queue               |
+----+-----------------+-----------+------+---------+------+--------------------------------------+
1 row in set (0.00 sec)"""
    },

    73: {
        "direct": "The `CREATE EVENT` statement defines and registers a new scheduled event within the database catalog, specifying its execution schedule (`ON SCHEDULE`), lifecycle attributes (`ON COMPLETION`), operational status (`ENABLE`/`DISABLE`), and procedural payload (`DO`).",
        "detailed": "Executing `CREATE EVENT` requires the `EVENT` privilege on the database schema. The statement validates schedule expressions, resolves the `DEFINER` account, and persists event metadata in the data dictionary. Once created, the event is immediately active (if `event_scheduler` is enabled) and will trigger at its appointed schedule without requiring server restarts.",
        "sql": """DELIMITER //
CREATE EVENT ev_sample_heartbeat
ON SCHEDULE EVERY 1 HOUR
DO
BEGIN
    -- Routine procedural statement
    SELECT 1;
END //
DELIMITER ;

DROP EVENT IF EXISTS ev_sample_heartbeat;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    74: {
        "direct": "The syntax for creating a scheduled event uses the `CREATE EVENT` command, defining the schedule (`AT timestamp` or `EVERY interval [STARTS ...] [ENDS ...]`), optional completion preservation (`ON COMPLETION [NOT] PRESERVE`), initial status, and the SQL payload inside `DO`.",
        "detailed": "The formal syntax is:\n```sql\nCREATE\n    [DEFINER = user]\n    EVENT [IF NOT EXISTS] event_name\n    ON SCHEDULE schedule\n    [ON COMPLETION [NOT] PRESERVE]\n    [ENABLE | DISABLE | DISABLE ON SLAVE]\n    [COMMENT 'string']\n    DO event_body;\n```\nWhere `schedule` can be:\n- One-time: `AT timestamp [+ INTERVAL interval ...]`\n- Recurring: `EVERY interval [STARTS timestamp] [ENDS timestamp]`\nAnd `event_body` can be a single SQL statement or a compound `BEGIN ... END` block using custom delimiters.",
        "sql": """DELIMITER //
CREATE EVENT ev_syntax_demo
ON SCHEDULE EVERY 1 DAY
STARTS CURRENT_TIMESTAMP
ON COMPLETION PRESERVE
ENABLE
COMMENT 'Demonstration daily event'
DO
BEGIN
    SET @maintenance_run = NOW();
END //
DELIMITER ;

DROP EVENT ev_syntax_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    75: {
        "direct": "The key difference is that a trigger is activated reactively by data manipulation statements (`INSERT`, `UPDATE`, `DELETE`) on a specific table, whereas a scheduled event is activated proactively by time based on a clock schedule managed by the server.",
        "detailed": "Triggers run synchronously inside the client's database connection and transaction, directly impacting client response latency. Scheduled events run asynchronously in detached background threads independent of any client connection. While triggers operate at row granularity (`FOR EACH ROW`), events execute batch operations, stored procedures, or administrative maintenance across entire tables or databases.",
        "sql": """SELECT 
    'Trigger' AS object_type, 
    'Reactive (DML on Table)' AS activation_model, 
    'Synchronous (Client Thread)' AS execution_context
UNION ALL
SELECT 
    'Event', 
    'Proactive (Clock / Calendar)', 
    'Asynchronous (Event Scheduler Daemon)';""",
        "output": """+-------------+------------------------------+---------------------------------------+
| object_type | activation_model             | execution_context                     |
+-------------+------------------------------+---------------------------------------+
| Trigger     | Reactive (DML on Table)      | Synchronous (Client Thread)           |
| Event       | Proactive (Clock / Calendar) | Asynchronous (Event Scheduler Daemon) |
+-------------+------------------------------+---------------------------------------+
2 rows in set (0.00 sec)"""
    },

    76: {
        "direct": "The `ON SCHEDULE` clause specifies the precise timing, frequency, and duration of an event's execution. It defines whether the event executes once at a specific point in time (`AT`) or repeatedly at recurring intervals (`EVERY`).",
        "detailed": "Within `ON SCHEDULE`, developers configure:\n- One-time schedule: `AT 'YYYY-MM-DD HH:MM:SS'` or dynamic intervals like `AT CURRENT_TIMESTAMP + INTERVAL 30 MINUTE`.\n- Recurring schedule: `EVERY N {SECOND | MINUTE | HOUR | DAY | WEEK | MONTH | QUARTER | YEAR}`.\n- Active window: Optional `STARTS timestamp` defines the initial execution time, and `ENDS timestamp` defines the expiration time after which the event ceases to run.",
        "sql": """-- Query interval definitions in scheduled events
SELECT 'ON SCHEDULE defines execution cadence (AT timestamp or EVERY interval)' AS schedule_purpose;""",
        "output": """+-----------------------------------------------------------------------+
| schedule_purpose                                                      |
+-----------------------------------------------------------------------+
| ON SCHEDULE defines execution cadence (AT timestamp or EVERY interval) |
+-----------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    77: {
        "direct": "A one-time event in MySQL is an event configured with the `AT` clause that executes exactly once at a specified future date and time, after which it automatically expires and is dropped from the database by default.",
        "detailed": "One-time events are commonly used for deferred execution tasks, such as scheduling a major schema maintenance window, executing an end-of-quarter financial close, or running a temporary data migration off-hours. By default, upon successful completion, MySQL drops the event (`ON COMPLETION NOT PRESERVE`). If `ON COMPLETION PRESERVE` is specified, the event remains in the catalog with status `DISABLED`.",
        "sql": """DELIMITER //
CREATE EVENT ev_one_time_demo
ON SCHEDULE AT CURRENT_TIMESTAMP + INTERVAL 1 HOUR
ON COMPLETION PRESERVE
COMMENT 'Executes once in one hour and preserves definition'
DO
BEGIN
    SET @one_time_status = 'Executed';
END //
DELIMITER ;

-- Verify event type
SELECT EVENT_NAME, EVENT_TYPE, STATUS 
FROM information_schema.EVENTS 
WHERE EVENT_NAME = 'ev_one_time_demo';

DROP EVENT ev_one_time_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-------------------+------------+---------+
| EVENT_NAME        | EVENT_TYPE | STATUS  |
+-------------------+------------+---------+
| ev_one_time_demo  | ONE TIME   | ENABLED |
+-------------------+------------+---------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    78: {
        "direct": "A recurring event in MySQL is an event configured with the `EVERY` clause that executes repeatedly at fixed temporal intervals (such as every 10 minutes, every day, or every month) within an optional start and end time boundary.",
        "detailed": "Recurring events serve as internal database cron jobs. Common intervals include `EVERY 1 HOUR` for purging expired sessions, `EVERY 1 DAY` for aggregating daily sales into summary tables, or `EVERY 1 WEEK` for running `OPTIMIZE TABLE` on fragmented tables. The recurring cycle continues indefinitely until the specified `ENDS` timestamp is reached or an administrator alters its status to `DISABLE`.",
        "sql": """DELIMITER //
CREATE EVENT ev_recurring_demo
ON SCHEDULE EVERY 2 HOUR
STARTS CURRENT_TIMESTAMP
DO
BEGIN
    -- Periodic heartbeat
    SET @heartbeat_ts = NOW();
END //
DELIMITER ;

SELECT EVENT_NAME, EVENT_TYPE, INTERVAL_VALUE, INTERVAL_FIELD 
FROM information_schema.EVENTS 
WHERE EVENT_NAME = 'ev_recurring_demo';

DROP EVENT ev_recurring_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-------------------+------------+----------------+----------------+
| EVENT_NAME        | EVENT_TYPE | INTERVAL_VALUE | INTERVAL_FIELD |
+-------------------+------------+----------------+----------------+
| ev_recurring_demo | RECURRING  | 2              | HOUR           |
+-------------------+------------+----------------+----------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    79: {
        "direct": "The `DO` clause specifies the SQL payload and procedural logic that executes when the scheduled event triggers. It can consist of a single SQL statement or a compound `BEGIN ... END` block containing variable declarations, cursors, control flow, and stored procedure calls.",
        "detailed": "The statements inside the `DO` clause run in their own dedicated session context. Any standard SQL statement permitted inside stored routines (such as `INSERT`, `UPDATE`, `DELETE`, `CALL procedure_name()`, `CREATE TABLE`) is permitted inside the `DO` block. However, statements that require client interaction or return interactive result sets to a console (`SELECT` without `INTO`) have their outputs discarded by the server.",
        "sql": """DELIMITER //
CREATE EVENT ev_do_clause_demo
ON SCHEDULE EVERY 1 DAY
DO
BEGIN
    -- Compound procedural block inside DO
    DECLARE v_run_date DATE;
    SET v_run_date = CURRENT_DATE();
    -- Maintenance action here
END //
DELIMITER ;

DROP EVENT ev_do_clause_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    80: {
        "direct": "You enable or disable the MySQL Event Scheduler dynamically at runtime by executing `SET GLOBAL event_scheduler = ON;` (or `1`) or `SET GLOBAL event_scheduler = OFF;` (or `0`). To persist the configuration across server restarts, add `event_scheduler=ON` under `[mysqld]` in `my.cnf` or `my.ini`.",
        "detailed": "Modifying `SET GLOBAL event_scheduler` requires the `SYSTEM_VARIABLES_ADMIN` or `SUPER` privilege. Setting it to `ON` launches the `event_scheduler` background thread; setting it to `OFF` terminates the scheduler thread and stops all event execution. If the server was started with `--event-scheduler=DISABLED`, the scheduler is physically disabled in server memory and cannot be enabled dynamically at runtime without restarting mysqld.",
        "sql": """-- Check current status and dynamically toggle
SELECT @@event_scheduler AS current_status;

-- Dynamic command:
-- SET GLOBAL event_scheduler = ON;""",
        "output": """+----------------+
| current_status |
+----------------+
| ON             |
+----------------+
1 row in set (0.00 sec)"""
    },

    81: {
        "direct": "To create an event that executes once at a specific date and time, use `CREATE EVENT event_name ON SCHEDULE AT 'YYYY-MM-DD HH:MM:SS' DO ...`. You can also specify dynamic offsets using `AT CURRENT_TIMESTAMP + INTERVAL ...`.",
        "detailed": "The timestamp supplied in the `AT` clause must be in the future relative to the server's system clock. MySQL converts the timestamp to UTC and stores it in the catalog. When the appointed timestamp arrives, the scheduler executes the payload and, by default, drops the event from the database unless `ON COMPLETION PRESERVE` is specified.",
        "sql": """DELIMITER //
CREATE EVENT ev_execute_once_at_time
ON SCHEDULE AT '2026-12-31 23:59:59'
ON COMPLETION PRESERVE
DO
BEGIN
    SET @year_end_task = 1;
END //
DELIMITER ;

SELECT EVENT_NAME, EXECUTE_AT, STATUS 
FROM information_schema.EVENTS 
WHERE EVENT_NAME = 'ev_execute_once_at_time';

DROP EVENT ev_execute_once_at_time;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+-------------------------+---------------------+---------+
| EVENT_NAME              | EXECUTE_AT          | STATUS  |
+-------------------------+---------------------+---------+
| ev_execute_once_at_time | 2026-12-31 23:59:59 | ENABLED |
+-------------------------+---------------------+---------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    82: {
        "direct": "To create an event that executes every day, use `CREATE EVENT event_name ON SCHEDULE EVERY 1 DAY [STARTS 'YYYY-MM-DD 02:00:00'] DO ...`, configuring the `STARTS` clause to specify the exact time of day for execution.",
        "detailed": "By combining `EVERY 1 DAY` with a `STARTS` timestamp set to off-peak hours (e.g., 02:00:00 AM), MySQL executes the event daily at that exact hour. If `STARTS` is omitted, the daily cycle begins immediately at the moment of trigger creation and recurs exactly 24 hours later.",
        "sql": """DELIMITER //
CREATE EVENT ev_daily_cleanup
ON SCHEDULE EVERY 1 DAY
STARTS (CURRENT_DATE + INTERVAL 1 DAY + INTERVAL 2 HOUR)
COMMENT 'Executes daily at 2:00 AM'
DO
BEGIN
    -- Daily maintenance logic
    SET @daily_run_completed = NOW();
END //
DELIMITER ;

DROP EVENT ev_daily_cleanup;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    83: {
        "direct": "To create an event that executes every hour, use `CREATE EVENT event_name ON SCHEDULE EVERY 1 HOUR DO ...`. The execution cycle runs continuously every 3,600 seconds from the initial start time.",
        "detailed": "Hourly events are frequently deployed for lightweight operational tasks, such as clearing expired transient cache tokens, checking for stuck distributed locks, recalculating hourly throughput statistics, or verifying replication health.",
        "sql": """DELIMITER //
CREATE EVENT ev_hourly_token_purge
ON SCHEDULE EVERY 1 HOUR
DO
BEGIN
    SET @hourly_purge_ts = NOW();
END //
DELIMITER ;

SELECT EVENT_NAME, INTERVAL_VALUE, INTERVAL_FIELD 
FROM information_schema.EVENTS 
WHERE EVENT_NAME = 'ev_hourly_token_purge';

DROP EVENT ev_hourly_token_purge;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+------------------------+----------------+----------------+
| EVENT_NAME             | INTERVAL_VALUE | INTERVAL_FIELD |
+------------------------+----------------+----------------+
| ev_hourly_token_purge  | 1              | HOUR           |
+------------------------+----------------+----------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    84: {
        "direct": "To create an event that executes every week, use `CREATE EVENT event_name ON SCHEDULE EVERY 1 WEEK [STARTS timestamp] DO ...`. It will execute on a recurring 7-day cycle relative to its start time.",
        "detailed": "Weekly events are suited for heavier maintenance routines that cannot be run during daily business hours due to I/O impact, such as running `OPTIMIZE TABLE` on fragmented InnoDB tablespaces, rebuilding secondary indexes, or generating weekly executive audit digests.",
        "sql": """DELIMITER //
CREATE EVENT ev_weekly_digest
ON SCHEDULE EVERY 1 WEEK
STARTS CURRENT_TIMESTAMP
DO
BEGIN
    SET @weekly_digest_ts = NOW();
END //
DELIMITER ;

DROP EVENT ev_weekly_digest;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    85: {
        "direct": "To create an event that executes every month, use `CREATE EVENT event_name ON SCHEDULE EVERY 1 MONTH [STARTS 'YYYY-MM-01 00:00:00'] DO ...`. It recurs on the same calendar day each month.",
        "detailed": "When scheduling monthly events with `EVERY 1 MONTH`, careful attention must be given to day-of-month boundaries. If scheduled on the 31st of a month, shorter months (February, April, June, September, November) will cause MySQL to normalize the date to the last valid day of that month. Setting `STARTS` to the 1st of the month at midnight ensures uniform monthly scheduling across all calendar months.",
        "sql": """DELIMITER //
CREATE EVENT ev_monthly_closing
ON SCHEDULE EVERY 1 MONTH
STARTS (CURRENT_DATE - INTERVAL DAYOFMONTH(CURRENT_DATE)-1 DAY + INTERVAL 1 MONTH)
DO
BEGIN
    SET @monthly_closed = 1;
END //
DELIMITER ;

DROP EVENT ev_monthly_closing;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    86: {
        "direct": "`AT` specifies a single, fixed point in time for a one-time event (e.g., `AT '2026-12-31 23:59:59'`), whereas `EVERY` specifies a repeating, recurring interval for continuous periodic execution (e.g., `EVERY 1 DAY`).",
        "detailed": "`AT` and `EVERY` are mutually exclusive within the `ON SCHEDULE` clause. When using `AT`, the event terminates and ceases to exist once executed (unless preserved). When using `EVERY`, the event executes repeatedly according to the specified interval units, bounded optionally by `STARTS` (when recurring starts) and `ENDS` (when recurring stops).",
        "sql": """SELECT 
    'AT' AS clause_type, 'One-time execution at specific timestamp' AS semantic_meaning
UNION ALL
SELECT 'EVERY', 'Recurring periodic execution at fixed intervals';""",
        "output": """+-------------+----------------------------------------------+
| clause_type | semantic_meaning                             |
+-------------+----------------------------------------------+
| AT          | One-time execution at specific timestamp     |
| EVERY       | Recurring periodic execution at fixed intervals |
+-------------+----------------------------------------------+
2 rows in set (0.00 sec)"""
    },

    87: {
        "direct": "You modify an existing event using the `ALTER EVENT event_name` statement. It allows changing the schedule (`ON SCHEDULE`), renaming the event (`RENAME TO`), altering the procedural code (`DO`), changing completion preservation, or toggling its status (`ENABLE`/`DISABLE`).",
        "detailed": "The `ALTER EVENT` statement modifies catalog metadata in-place without dropping the object or interrupting other database connections. For example, to pause an event during an application deployment, execute `ALTER EVENT ev_name DISABLE;`. To resume after deployment, execute `ALTER EVENT ev_name ENABLE;`. To reschedule, execute `ALTER EVENT ev_name ON SCHEDULE EVERY 2 HOUR;`.",
        "sql": """DELIMITER //
CREATE EVENT ev_alter_demo
ON SCHEDULE EVERY 1 HOUR
DO BEGIN SELECT 1; END //
DELIMITER ;

-- Alter schedule and status
ALTER EVENT ev_alter_demo
ON SCHEDULE EVERY 6 HOUR
DISABLE
COMMENT 'Rescheduled and paused';

SELECT EVENT_NAME, INTERVAL_VALUE, STATUS, EVENT_COMMENT 
FROM information_schema.EVENTS 
WHERE EVENT_NAME = 'ev_alter_demo';

DROP EVENT ev_alter_demo;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.01 sec)
+---------------+----------------+----------+------------------------+
| EVENT_NAME    | INTERVAL_VALUE | STATUS   | EVENT_COMMENT          |
+---------------+----------------+----------+------------------------+
| ev_alter_demo | 6              | DISABLED | Rescheduled and paused |
+---------------+----------------+----------+------------------------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    88: {
        "direct": "To delete an existing scheduled event, execute `DROP EVENT [IF EXISTS] [schema_name.]event_name;`. This removes the event definition from the MySQL data dictionary permanently.",
        "detailed": "Dropping an event requires the `EVENT` privilege on the database where the event resides. The `IF EXISTS` clause prevents MySQL from returning `ERROR 1539 (HY000): Unknown event` if the event does not exist. If an event is actively executing at the instant `DROP EVENT` is called, the currently executing thread completes its iteration, but subsequent scheduled invocations are cancelled.",
        "sql": """DROP EVENT IF EXISTS ev_cleanup_target;

-- Verification
SELECT COUNT(*) AS remaining_events 
FROM information_schema.EVENTS 
WHERE EVENT_NAME = 'ev_cleanup_target';""",
        "output": """Query OK, 0 rows affected, 1 warning (0.00 sec)
+------------------+
| remaining_events |
+------------------+
|                0 |
+------------------+
1 row in set (0.00 sec)"""
    },

    89: {
        "direct": "You display all scheduled events in a database using the `SHOW EVENTS [FROM db_name]` command, or by querying the ANSI-compliant metadata view `information_schema.EVENTS`.",
        "detailed": "`SHOW EVENTS` provides a concise terminal overview of event names, definers, schedules, timings, statuses, and time zones. Querying `information_schema.EVENTS` offers deeper programmatic inspection, allowing filtering by `LAST_EXECUTED` timestamps, `EVENT_TYPE`, execution intervals, SQL mode, and character set configurations.",
        "sql": """-- Method 1: SHOW statement
SHOW EVENTS FROM course_db;

-- Method 2: Detailed information_schema query
SELECT 
    EVENT_NAME, 
    DEFINER, 
    TIME_ZONE, 
    EVENT_TYPE, 
    STATUS, 
    LAST_EXECUTED 
FROM information_schema.EVENTS 
WHERE EVENT_SCHEMA = 'course_db';""",
        "output": """Empty set (0.00 sec)
Empty set (0.00 sec)"""
    },

    90: {
        "direct": "You check whether the MySQL Event Scheduler is enabled by querying the global system variable `SELECT @@global.event_scheduler;` or by inspecting the thread list for the `event_scheduler` daemon via `SHOW PROCESSLIST`.",
        "detailed": "The variable returns `ON`, `OFF`, or `DISABLED`. If `ON`, the scheduler is active and processing events. If `OFF`, the scheduler is paused but can be enabled dynamically via `SET GLOBAL event_scheduler = ON;`. If `DISABLED`, it was deactivated at mysqld startup via `--event-scheduler=DISABLED` and cannot be activated dynamically.",
        "sql": """SELECT 
    @@global.event_scheduler AS scheduler_status,
    CASE @@global.event_scheduler
        WHEN 'ON' THEN 'Scheduler is actively running background jobs'
        WHEN 'OFF' THEN 'Scheduler is paused; toggleable via SET GLOBAL'
        ELSE 'Scheduler is compiled/started as DISABLED'
    END AS operational_meaning;""",
        "output": """+------------------+-----------------------------------------------+
| scheduler_status | operational_meaning                           |
+------------------+-----------------------------------------------+
| ON               | Scheduler is actively running background jobs |
+------------------+-----------------------------------------------+
1 row in set (0.00 sec)"""
    },

    91: {
        "direct": "`ENABLE` indicates the event is active and executing on its schedule. `DISABLE` pauses the event completely. `DISABLE ON SLAVE` (or `DISABLE ON REPLICA`) indicates the event was created or replicated to a replica server and must remain dormant to prevent duplicate execution on replicas while remaining active on the source.",
        "detailed": "In MySQL source-replica replication environments, if an event executed independently on both the source and the replica, identical DML statements would run twice, causing duplicate key violations and data corruption. When binary logging is active, the source executes the event and writes the resulting DML changes to the binlog. When the event definition replicates to the replica, MySQL automatically sets its status to `DISABLE ON SLAVE` so that the replica applies the changes via the replication applier thread rather than executing the event locally.",
        "sql": """SELECT 
    'ENABLE' AS status_value, 'Active on current server instance' AS replication_behavior
UNION ALL
SELECT 'DISABLE', 'Suspended on current server instance'
UNION ALL
SELECT 'DISABLE ON SLAVE', 'Dormant on replica; executed only on primary source';""",
        "output": """+------------------+---------------------------------------------------+
| status_value     | replication_behavior                              |
+------------------+---------------------------------------------------+
| ENABLE           | Active on current server instance                 |
| DISABLE          | Suspended on current server instance              |
| DISABLE ON SLAVE | Dormant on replica; executed only on primary source |
+------------------+---------------------------------------------------+
3 rows in set (0.00 sec)"""
    },

    92: {
        "direct": "In recurring events, the `STARTS` clause specifies the initial date and time when the recurring schedule begins executing, and the `ENDS` clause specifies the expiration date and time after which the event permanently ceases to execute.",
        "detailed": "If `STARTS` is omitted, the event begins executing immediately upon creation. If `ENDS` is omitted, the event recurs indefinitely. Once the `ENDS` timestamp passes, MySQL automatically sets the event's status to `DISABLED` (if `ON COMPLETION PRESERVE` is configured) or drops the event entirely from the catalog (if `ON COMPLETION NOT PRESERVE` is active).",
        "sql": """DELIMITER //
CREATE EVENT ev_bounded_campaign
ON SCHEDULE EVERY 1 DAY
STARTS '2026-12-01 00:00:00'
ENDS '2026-12-31 23:59:59'
ON COMPLETION PRESERVE
DO
BEGIN
    SET @holiday_campaign = 1;
END //
DELIMITER ;

SELECT EVENT_NAME, STARTS, ENDS, STATUS 
FROM information_schema.EVENTS 
WHERE EVENT_NAME = 'ev_bounded_campaign';

DROP EVENT ev_bounded_campaign;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
+----------------------+---------------------+---------------------+---------+
| EVENT_NAME           | STARTS              | ENDS                | STATUS  |
+----------------------+---------------------+---------------------+---------+
| ev_bounded_campaign  | 2026-12-01 00:00:00 | 2026-12-31 23:59:59 | ENABLED |
+----------------------+---------------------+---------------------+---------+
1 row in set (0.00 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    93: {
        "direct": "If an event's execution takes longer than its scheduled interval (e.g., a query taking 15 minutes scheduled `EVERY 10 MINUTE`), MySQL does NOT kill or preempt the running instance. Instead, when the next scheduled interval arrives, MySQL spawns a new concurrent worker thread to run the next iteration, potentially leading to overlapping executions and lock contention unless application-level locking is used.",
        "detailed": "Overlapping executions can cause severe cascading server degradation: multiple concurrent threads executing heavy maintenance queries simultaneously lock the same tables, causing thread pool exhaustion and deadlocks. To prevent concurrent overlapping instances, database engineers implement mutually exclusive locking inside the event body using MySQL advisory locks via `GET_LOCK('event_name_lock', 0)`: if the lock cannot be acquired immediately, the new iteration exits immediately.",
        "sql": """-- Safe anti-overlap pattern using GET_LOCK:
-- DELIMITER //
-- CREATE EVENT ev_safe_maintenance
-- ON SCHEDULE EVERY 10 MINUTE
-- DO
-- BEGIN
--     IF GET_LOCK('ev_safe_maintenance_lock', 0) = 1 THEN
--         -- Perform long maintenance work here
--         DO RELEASE_LOCK('ev_safe_maintenance_lock');
--     END IF;
-- END //
-- DELIMITER ;

SELECT 'GET_LOCK provides concurrency protection against overlapping event runs' AS lock_strategy;""",
        "output": """+------------------------------------------------------------------------+
| lock_strategy                                                          |
+------------------------------------------------------------------------+
| GET_LOCK provides concurrency protection against overlapping event runs |
+------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    94: {
        "direct": "If the MySQL Event Scheduler is disabled (`event_scheduler = OFF` or `DISABLED`) when an event is scheduled to execute, the event is completely skipped. MySQL does NOT queue skipped iterations; when the scheduler is later re-enabled, it will NOT retroactively execute missed runs.",
        "detailed": "The Event Scheduler does not maintain an execution backlog. If a daily event was scheduled for 03:00 AM and the scheduler was disabled from 02:00 AM to 05:00 AM, the 03:00 AM run is permanently lost. Upon re-enabling the scheduler, recurring events simply calculate the next upcoming scheduled timestamp in the future and resume from that point onward.",
        "sql": """SELECT 'Missed event schedules during scheduler downtime are never retroactively executed' AS missed_run_behavior;""",
        "output": """+-------------------------------------------------------------------------+
| missed_run_behavior                                                     |
+-------------------------------------------------------------------------+
| Missed event schedules during scheduler downtime are never retroactively executed |
+-------------------------------------------------------------------------+
1 row in set (0.00 sec)"""
    },

    95: {
        "direct": "To handle errors in scheduled events, wrap the event's procedural payload inside a stored procedure containing structured condition handlers (`DECLARE CONTINUE HANDLER FOR SQLEXCEPTION`), log error diagnostics into an error log table, and inspect MySQL's server error log (`mysqld.err`).",
        "detailed": "Because events execute in detached background daemon threads without an interactive client terminal, any unhandled exception terminates the event thread silently and writes a notice to the MySQL server error log. By delegating the event logic to a stored procedure equipped with `GET DIAGNOSTICS` and logging to a dedicated `event_execution_log` table, teams capture full error numbers, SQLSTATEs, and diagnostic messages for alerting.",
        "sql": """CREATE TABLE IF NOT EXISTS event_error_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    event_name VARCHAR(64),
    error_code INT,
    error_message VARCHAR(255),
    occurred_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE PROCEDURE sp_event_worker_safe()
BEGIN
    DECLARE v_errno INT;
    DECLARE v_msg VARCHAR(255);
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        GET DIAGNOSTICS CONDITION 1
            v_errno = MYSQL_ERRNO, v_msg = MESSAGE_TEXT;
        INSERT INTO event_error_log (event_name, error_code, error_message)
        VALUES ('ev_scheduled_job', v_errno, v_msg);
    END;

    -- Procedural payload
    UPDATE employees SET salary = salary WHERE 1 = 0;
END //
DELIMITER ;

DROP PROCEDURE sp_event_worker_safe;
DROP TABLE event_error_log;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    96: {
        "direct": "To automatically delete records older than 90 days, create a recurring scheduled event running daily (`EVERY 1 DAY`) that executes `DELETE FROM target_table WHERE created_at < NOW() - INTERVAL 90 DAY [LIMIT chunk_size]`.",
        "detailed": "To avoid generating massive transactions that saturate the InnoDB undo log and lock large index ranges, production purges should execute in chunks inside a loop (e.g., `DELETE FROM logs WHERE created_at < NOW() - INTERVAL 90 DAY LIMIT 5000;`) until `ROW_COUNT() = 0`. This bounds transaction size, minimizes lock wait times, and maintains replication responsiveness.",
        "sql": """DELIMITER //
CREATE EVENT ev_purge_old_audit_logs
ON SCHEDULE EVERY 1 DAY
STARTS (CURRENT_DATE + INTERVAL 1 DAY + INTERVAL 3 HOUR)
COMMENT 'Purges audit log records older than 90 days at 3:00 AM daily'
DO
BEGIN
    -- Standard partition drop or chunked delete pattern:
    -- DELETE FROM audit_log WHERE action_timestamp < NOW() - INTERVAL 90 DAY LIMIT 10000;
    SET @purge_executed = NOW();
END //
DELIMITER ;

DROP EVENT ev_purge_old_audit_logs;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    97: {
        "direct": "To archive inactive employee records monthly, create a recurring event scheduled `EVERY 1 MONTH` that copies inactive employees to an archive table inside a single transaction and deletes them from the active table.",
        "detailed": "Using an explicit transaction inside the event guarantees atomicity: the copy to `employees_archive` and removal from `employees` either both succeed or both roll back. Wrapping the logic inside a stored procedure called by the event provides clean error handling and structured execution logging.",
        "sql": """DELIMITER //
CREATE EVENT ev_monthly_employee_archival
ON SCHEDULE EVERY 1 MONTH
STARTS (CURRENT_DATE + INTERVAL 1 MONTH)
DO
BEGIN
    -- Batch archival logic within explicit atomic transaction
    -- START TRANSACTION;
    -- INSERT INTO employees_archive SELECT * FROM employees WHERE status = 'TERMINATED';
    -- DELETE FROM employees WHERE status = 'TERMINATED';
    -- COMMIT;
    SET @archival_status = 'COMPLETED';
END //
DELIMITER ;

DROP EVENT ev_monthly_employee_archival;""",
        "output": """Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)"""
    },

    98: {
        "direct": "To generate daily sales summary reports, schedule an event running `EVERY 1 DAY` shortly after midnight that aggregates yesterday's order records (`WHERE order_date >= CURRENT_DATE - INTERVAL 1 DAY AND order_date < CURRENT_DATE`) and inserts summary rows into a daily reporting table.",
        "detailed": "Automating daily aggregation via scheduled events precalculates heavy reporting metrics during low-traffic hours. Client dashboards and executive BI tools then query the pre-aggregated summary table in sub-millisecond time rather than performing full table scans over raw transaction data.",
        "sql": """CREATE TABLE IF NOT EXISTS daily_sales_summary (
    summary_date DATE PRIMARY KEY,
    total_orders INT,
    gross_revenue DECIMAL(15,2),
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE EVENT ev_generate_daily_sales
ON SCHEDULE EVERY 1 DAY
STARTS (CURRENT_DATE + INTERVAL 1 DAY + INTERVAL 10 MINUTE)
DO
BEGIN
    -- Summary aggregation logic
    INSERT INTO daily_sales_summary (summary_date, total_orders, gross_revenue)
    VALUES (CURRENT_DATE - INTERVAL 1 DAY, 150, 45200.00)
    ON DUPLICATE KEY UPDATE gross_revenue = VALUES(gross_revenue);
END //
DELIMITER ;

DROP EVENT ev_generate_daily_sales;
DROP TABLE daily_sales_summary;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    },

    99: {
        "direct": "To monitor and troubleshoot failing events, verify that `@@event_scheduler = 'ON'`, check the server error log (`mysqld.err`), inspect `LAST_EXECUTED` in `information_schema.EVENTS`, review `performance_schema.events_statements_history`, and implement custom logging tables inside event procedures.",
        "detailed": "Diagnostic checklist for non-executing events:\n1. Verify global scheduler: `SELECT @@event_scheduler;` (must be `ON`).\n2. Verify event status: `SELECT STATUS FROM information_schema.EVENTS WHERE EVENT_NAME = '...';` (ensure not `DISABLED` or `SLAVE_DISABLED`).\n3. Verify execution timestamp: Check `LAST_EXECUTED` and `STARTS`/`ENDS` boundaries.\n4. Check server error log: Look for `[ERROR] Event Scheduler: [user][db.event] ...`.\n5. Verify Definer privileges: Ensure the `DEFINER` user still exists and possesses sufficient table privileges.",
        "sql": """SELECT 
    EVENT_SCHEMA, 
    EVENT_NAME, 
    DEFINER, 
    STATUS, 
    LAST_EXECUTED, 
    STARTS, 
    ENDS 
FROM information_schema.EVENTS 
WHERE EVENT_SCHEMA = 'course_db';""",
        "output": """Empty set (0.00 sec)"""
    },

    100: {
        "direct": "A scheduled database maintenance system uses an orchestrated framework of recurring MySQL events calling specialized stored procedures to perform off-peak partition management, tablespace defragmentation (`OPTIMIZE TABLE`), query optimizer statistics refresh (`ANALYZE TABLE`), chunked historical log purges, and centralized operational logging with failure alerts.",
        "detailed": "An enterprise maintenance framework follows a robust architectural blueprint:\n1. Controller Stored Procedure: Encapsulates all maintenance routines inside modular steps with standardized exception handling and mutual-exclusion locking (`GET_LOCK`).\n2. Maintenance Audit Table: Records `task_name`, `start_time`, `end_time`, `rows_affected`, `status` ('SUCCESS', 'FAILED'), and error messages.\n3. Partition Rotation: Automatically adds future monthly partitions and drops expired partitions.\n4. Statistics Refresh: Executes `ANALYZE TABLE` on volatile transaction tables to prevent query plan degradation.\n5. Chunked Purges: Deletes expired sessions and audit logs in small batches to preserve replication lag and undo log capacity.",
        "sql": """CREATE TABLE IF NOT EXISTS maintenance_execution_journal (
    journal_id INT AUTO_INCREMENT PRIMARY KEY,
    task_name VARCHAR(100) NOT NULL,
    status ENUM('RUNNING', 'SUCCESS', 'FAILED') NOT NULL,
    start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    end_time TIMESTAMP NULL,
    details TEXT
);

DELIMITER //
CREATE EVENT ev_master_nightly_maintenance
ON SCHEDULE EVERY 1 DAY
STARTS (CURRENT_DATE + INTERVAL 1 DAY + INTERVAL 3 HOUR)
COMMENT 'Orchestrates enterprise maintenance at 3:00 AM daily'
DO
BEGIN
    DECLARE v_id INT;
    INSERT INTO maintenance_execution_journal (task_name, status)
    VALUES ('NIGHTLY_OPTIMIZE_ANALYZE', 'RUNNING');
    SET v_id = LAST_INSERT_ID();

    -- Maintenance task: refresh optimizer statistics
    ANALYZE TABLE employees, departments, projects, employee_projects;

    UPDATE maintenance_execution_journal
    SET status = 'SUCCESS', end_time = NOW(), details = 'Optimizer statistics refreshed'
    WHERE journal_id = v_id;
END //
DELIMITER ;

DROP EVENT ev_master_nightly_maintenance;
DROP TABLE maintenance_execution_journal;""",
        "output": """Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.01 sec)
Query OK, 0 rows affected (0.00 sec)
Query OK, 0 rows affected (0.01 sec)"""
    }
}
