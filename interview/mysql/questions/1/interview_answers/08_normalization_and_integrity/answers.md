# Topic 08: Normalization & Referential Integrity — Interview Answers & Explanations

> **Category**: Relational Modeling & Core DML (Phase 2, Section 8)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Questions Companion**: [Topic 08 Questions](file:///d:/Data/Github/course/mysql/interview/08_normalization_and_integrity/questions.md)  
> **Database Environment**: MySQL 8.4 LTS / 8.0 (`course_db`)

---

## 1. Normalization Foundations & Functional Dependencies

### Question 1: What is database normalization, and what three fundamental anomalies does it eliminate?
- **Direct Answer**: Database normalization is a formal mathematical process that decomposes redundant relational tables into smaller, well-structured relations. It eliminates:
  1. *Insertion Anomalies*: Inability to record an entity attribute without also inserting unrelated data.
  2. *Update Anomalies*: Redundant data copies that require updating multiple rows, leading to data drift if one is missed.
  3. *Deletion Anomalies*: Deleting one piece of information unintentionally wipes out unrelated data.
- **Detailed Explanation**: In an unnormalized table `(emp_id, emp_name, dept_id, dept_name)`, we cannot add a new department without hiring an employee (Insertion Anomaly). If a department name changes, updating it requires modifying every employee row (Update Anomaly). If the last employee in a department resigns, deleting that employee deletes the entire department record (Deletion Anomaly). Normalization decomposes this into `employees` and `departments`.

---

### Question 2: What is a functional dependency, and what is the difference between a determinant and a dependent attribute?
- **Direct Answer**: A functional dependency `X → Y` is a constraint between two sets of attributes stating that the value of `X` uniquely determines the value of `Y`. In `X → Y`, `X` is called the **determinant**, and `Y` is called the **dependent attribute**.
- **Detailed Explanation**: If two tuples in relation `R` agree on their values for attribute set `X`, they must also agree on their values for attribute set `Y` (`t1[X] = t2[X] ⇒ t1[Y] = t2[Y]`). For example, in an enterprise employee table, `employee_id → email, hire_date`. Here, `employee_id` is the determinant.

---

### Question 3: What is the formal distinction between a Superkey, a Candidate Key, and a Primary Key?
- **Direct Answer**:
  - *Superkey*: Any set of attributes that uniquely identifies a row in a table.
  - *Candidate Key*: A minimal superkey (no proper subset can uniquely identify a row).
  - *Primary Key*: The specific candidate key chosen by the database architect to physically identify rows and cluster data.
- **Detailed Explanation**: If a table has attributes `(user_id, email, first_name, last_name)` where both `user_id` and `email` are unique:
  - Superkeys: `{user_id}`, `{email}`, `{user_id, first_name}`, `{user_id, email}`.
  - Candidate Keys: `{user_id}` and `{email}` (both minimal).
  - Primary Key: `{user_id}` (chosen for integer auto-increment clustering).

---

### Question 4: What is a prime attribute versus a non-prime attribute in relational dependency theory?
- **Direct Answer**: A **prime attribute** is any attribute that belongs to at least one candidate key of the relation. A **non-prime attribute** is any attribute that does not belong to any candidate key.
- **Detailed Explanation**: In a student enrollment table `(student_id, course_id, grade)` with candidate key `(student_id, course_id)`:
  - `student_id` and `course_id` are prime attributes.
  - `grade` is a non-prime attribute.
Identifying non-prime attributes is essential for checking 2NF (which forbids partial dependencies of non-prime attributes) and 3NF (which forbids transitive dependencies of non-prime attributes).

---

### Question 5: What is a partial functional dependency, and how does it differ from a transitive functional dependency?
- **Direct Answer**: A **partial functional dependency** occurs when a non-prime attribute depends on only a proper subset of a composite candidate key (`(A, B) → C` where `A → C`). A **transitive functional dependency** occurs when a non-prime attribute depends on another non-prime attribute (`A → B` and `B → C` where `A` is the key and `B` is not).
- **Detailed Explanation**:
  - Partial Dependency violates **2NF**: In `(order_id, product_id) → product_name`, `product_name` depends only on `product_id`.
  - Transitive Dependency violates **3NF**: In `emp_id → dept_id` and `dept_id → dept_name`, `dept_name` transitively depends on `emp_id` through `dept_id`.

---

### Question 6: Can a database relation suffer from information loss when decomposed during normalization, and what guarantees lossless-join decomposition?
- **Direct Answer**: Yes, improper decomposition can cause information loss or generate spurious tuples upon joining. A decomposition of relation `R` into `R1` and `R2` is guaranteed to be a **lossless-join decomposition** if and only if the intersection `(R1 ∩ R2)` is a superkey of either `R1` or `R2`.
- **Detailed Explanation**: If `(R1 ∩ R2) → R1` or `(R1 ∩ R2) → R2`, joining `R1 ⨝ R2` reproduces the original relation `R` without spurious rows. Dependency preservation ensures that all functional dependencies of `R` can be checked by querying individual sub-relations without performing joins.

---

## 2. The Normal Forms (1NF, 2NF, 3NF, BCNF, 4NF)

### Question 7: What are the strict conditions required for a table to satisfy First Normal Form (1NF)?
- **Direct Answer**: A table is in 1NF if and only if:
  1. Every column contains strictly atomic (scalar), indivisible values.
  2. There are no repeating groups or multi-valued arrays.
  3. Every row is unique, enforced by an explicit Primary Key.
  4. Column order and row order have no semantic significance.
- **Detailed Explanation**: Storing comma-separated tags `skills = 'Java,SQL,Docker'` or repeating columns `phone_1, phone_2, phone_3` directly violates 1NF. 1NF requires extracting repeating attributes into independent rows or child tables.

---

### Question 8: Why does a table with a single-column primary key automatically satisfy Second Normal Form (2NF) if it is already in 1NF?
- **Direct Answer**: Second Normal Form (2NF) only forbids **partial dependencies**, which by definition require a composite primary key. If a table has a single-column candidate key, no proper non-empty subset of the key can exist; therefore, partial dependencies are mathematically impossible, and the table automatically satisfies 2NF.
- **Detailed Explanation**: A partial dependency requires a candidate key with two or more attributes (e.g., `(student_id, course_id)`). When the candidate key consists of a single attribute (e.g., `employee_id`), all non-prime attributes must depend on that entire single attribute, satisfying 2NF.

---

### Question 9: Explain Third Normal Form (3NF) using the informal rule: "the key, the whole key, and nothing but the key".
- **Direct Answer**:
  - *"The key"*: Enforces 1NF (every row must have a unique primary key).
  - *"The whole key"*: Enforces 2NF (no non-prime attribute depends on part of a composite key).
  - *"Nothing but the key"*: Enforces 3NF (no non-prime attribute depends on another non-prime attribute; eliminates transitive dependencies).
- **Detailed Explanation**: Formally, a relation in 2NF is in 3NF if for every non-trivial functional dependency `X → Y`, either `X` is a superkey, or `Y` is a prime attribute. This guarantees that non-key attributes convey information strictly about the primary key entity.

---

### Question 10: In what scenario can a table be in 3NF but fail Boyce-Codd Normal Form (BCNF)?
- **Direct Answer**: A table can satisfy 3NF but fail BCNF if it possesses **multiple overlapping composite candidate keys**, and a determinant in a functional dependency is a prime attribute but not a superkey.
- **Detailed Explanation**: Consider a student tutoring system:
  - Dependencies: `(student_id, subject) → tutor` and `tutor → subject`.
  - Candidate keys: `(student_id, subject)` and `(student_id, tutor)`.
  - In `tutor → subject`, `subject` is a prime attribute (part of candidate key `(student_id, subject)`). Thus, it satisfies 3NF!
  - However, `tutor` is **not a superkey**. This violates BCNF and allows redundant tutor-subject records. BCNF resolves this by decomposing into `(tutor_id, subject)` and `(student_id, tutor_id)`.

---

### Question 11: What is a Multi-Valued Dependency (MVD), and how does Fourth Normal Form (4NF) prevent combinatorial Cartesian explosion?
- **Direct Answer**: A Multi-Valued Dependency `X ↠ Y` occurs when attribute `X` determines a set of values for `Y` independently of all other attributes. 4NF mandates that no non-trivial multi-valued dependencies exist unless `X` is a superkey. It eliminates combinatorial Cartesian explosions where independent 1:N attributes are forced into the same table.
- **Detailed Explanation**: If an employee has 3 skills and 2 spoken languages, forcing both sets into `(emp_id, skill, language)` creates `3 × 2 = 6` rows. 4NF decomposes this into two separate tables: `(emp_id, skill)` and `(emp_id, language)`, requiring only `3 + 2 = 5` rows and eliminating spurious Cartesian combinations.

---

### Question 12: Why do production enterprise relational systems rarely normalize beyond BCNF or 4NF (such as 5NF or 6NF)?
- **Direct Answer**: Higher normal forms (5NF / Project-Join Normal Form and 6NF) address rare join dependencies that occur infrequently in business applications. The operational cost of excessive table fragmentation—massive join overhead, query complexity, and transaction lock contention—far outweighs the negligible storage savings.
- **Detailed Explanation**: BCNF and 4NF eliminate nearly 100% of practical data modification anomalies encountered in enterprise software. Decomposing further into 5NF or 6NF fragments entities into dozens of 2-column tables, which causes severe query latency in relational databases like MySQL.

---

## 3. Foreign Key Internals & Engine Locking

### Question 13: How does InnoDB physically enforce a `FOREIGN KEY` constraint when an `INSERT` occurs on the child table?
- **Direct Answer**: When an `INSERT` modifies a child table, InnoDB parses the foreign key definition, locates the parent table's clustered index (or unique index), and executes an internal point lookup for the referencing value while acquiring a shared row lock (`LOCK_S`) on the parent record.
- **Detailed Explanation**: If the parent record exists, the shared lock is held until the child insert transaction finishes (preventing concurrent transactions from deleting the parent row mid-flight). If the parent record does not exist, InnoDB aborts the statement immediately with `ERROR 1452 (23000)`.

---

### Question 14: What type of lock does InnoDB acquire on the parent table when validating a child foreign key insert, and how does this affect concurrent writes?
- **Direct Answer**: InnoDB acquires a **Shared Lock (S-lock)** on the referenced parent row. This allows other transactions to read or validate foreign keys against the same parent, but blocks any concurrent transaction attempting an exclusive lock (`LOCK_X`, e.g., `UPDATE` or `DELETE`) on that parent row.
- **Detailed Explanation**: In high-throughput architectures (e.g., thousands of workers inserting orders for the same `customer_id`), concurrent child inserts acquire shared locks on that single parent customer record. If another worker attempts to update that customer's address, it must wait for all child insert transactions to commit, potentially causing lock wait timeouts.

---

### Question 15: Why does InnoDB require an index on child foreign key columns, and what happens if the index is missing?
- **Direct Answer**: InnoDB requires an index on child foreign key columns so that when a parent row is deleted or updated, InnoDB can instantly locate referencing child rows via B+tree index seeks rather than performing a full table scan. If no index exists when creating the constraint, MySQL automatically creates one.
- **Detailed Explanation**: Without an index on `employees(dept_id)`, deleting a single department from `departments` would force InnoDB to scan millions of rows in `employees` while holding exclusive table locks, causing massive concurrency bottlenecks.

---

### Question 16: What causes MySQL `ERROR 1215 (HY000): Cannot add foreign key constraint` or `ERROR 3780 (HY000)`?
- **Direct Answer**: Common causes include:
  1. Data type mismatch between child FK and parent PK (e.g., `INT SIGNED` vs `INT UNSIGNED`).
  2. Different character sets or collations on string keys (e.g., `utf8mb4_general_ci` vs `utf8mb4_0900_ai_ci`).
  3. The referenced parent column is not indexed with a `PRIMARY KEY` or `UNIQUE` constraint.
  4. Different storage engines (e.g., attempting a foreign key between MyISAM and InnoDB).
- **Detailed Explanation**: In MySQL 8.0+, error messaging was improved with `ERROR 3780`, which explicitly states: `Referencing column '...' and referenced column '...' in foreign key constraint are incompatible`.

---

### Question 17: How does the session variable `foreign_key_checks` work, and what are the operational risks of setting it to 0 in production?
- **Direct Answer**: Setting `SET foreign_key_checks = 0;` temporarily disables foreign key validation for the current session, allowing table re-creation, circular seed loading, and fast bulk imports. The operational risk is that MySQL **does not validate existing data** when `foreign_key_checks` is toggled back to 1, leaving orphan records permanently unnoticed.
- **Detailed Explanation**: If rows with invalid foreign keys are inserted while `foreign_key_checks = 0`, re-enabling checks does not clean them up or throw errors. Any subsequent `ALTER TABLE` or parent update on those tables may fail unexpectedly.

---

### Question 18: Can you establish a foreign key constraint between two tables residing in different MySQL schemas (databases) on the same instance?
- **Direct Answer**: Yes, InnoDB fully supports cross-database foreign key constraints on the same MySQL server instance (e.g., `REFERENCES auth_db.users (id)`).
- **Detailed Explanation**:
```sql
CREATE TABLE billing_db.invoices (
    invoice_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT UNSIGNED NOT NULL,
    CONSTRAINT fk_inv_user FOREIGN KEY (user_id)
        REFERENCES auth_db.users (user_id)
        ON DELETE RESTRICT
);
```
Both schemas must reside on the same physical MySQL instance and share the same InnoDB buffer pool and system tablespace.

---

## 4. Cascading Rules & Referential Constraint Enforcement

### Question 19: What is the operational difference between `ON DELETE RESTRICT` and `ON DELETE NO ACTION` in MySQL InnoDB?
- **Direct Answer**: In MySQL InnoDB, `RESTRICT` and `NO ACTION` are completely identical in both behavior and timing; both reject parent deletions immediately if child records exist.
- **Detailed Explanation**: Standard SQL allows `NO ACTION` to be deferred until transaction commit (`DEFERRABLE INITIALLY DEFERRED`), whereas `RESTRICT` evaluates immediately. Because MySQL does not implement deferred constraint checking, both behave as an immediate restriction.

---

### Question 20: How does `ON DELETE CASCADE` handle parent deletions across multiple hierarchical tiers (Grandparent -> Parent -> Child)?
- **Direct Answer**: `ON DELETE CASCADE` executes recursively down the entire dependency tree. Deleting a grandparent row triggers cascading deletions of all matching parent rows, which in turn triggers cascading deletions of all child rows in a single atomic transaction.
- **Detailed Explanation**: If `Customer ──> Orders ──> OrderItems` are all configured with `CASCADE`, running `DELETE FROM customers WHERE id = 1` deletes the customer, all of that customer's orders, and all line items for those orders within one transaction.

---

### Question 21: What prerequisite must the child foreign key column satisfy for `ON DELETE SET NULL` to function without throwing an error?
- **Direct Answer**: The child foreign key column **must be defined as nullable (`NULL`)**. If the column is defined as `NOT NULL`, deleting a parent row will cause InnoDB to throw `ERROR 1048 (23000): Column '...' cannot be null` and abort the transaction.
- **Detailed Explanation**: It is a critical schema design anti-pattern to combine `NOT NULL` on a child column with `ON DELETE SET NULL`. If the parent reference is mandatory for the child to exist, use `CASCADE` or `RESTRICT`.

---

### Question 22: What happens if a transaction executes an `UPDATE` that modifies a parent table's primary key value when `ON UPDATE CASCADE` is configured?
- **Direct Answer**: InnoDB automatically updates the foreign key column in all matching child rows to match the new parent primary key value within the same transaction.
- **Detailed Explanation**: If `dept_id = 10` is updated to `dept_id = 15`, every child employee record where `dept_id = 10` is automatically updated to `dept_id = 15`. This maintains referential integrity without requiring manual child updates.

---

### Question 23: Why is `ON DELETE CASCADE` dangerous in high-volume production tables containing millions of rows?
- **Direct Answer**: Deleting a parent row that has thousands or millions of cascaded child rows causes InnoDB to acquire locks across thousands of database pages, exhausts undo log space, generates massive transaction logs, spikes replication lag on replica nodes, and can cause deadlocks with concurrent transactions.
- **Detailed Explanation**: In high-scale architectures, bulk child deletions should be performed explicitly in small indexed batches (e.g., `LIMIT 1000` inside a loop) during low-traffic windows rather than relying on automatic engine cascades.

---

### Question 24: How can you handle MySQL foreign key error codes `1451` and `1452` gracefully inside a stored procedure?
- **Direct Answer**: By declaring explicit exception handlers (`DECLARE ... HANDLER FOR 1451`) inside the stored procedure to trap the foreign key violation, roll back the transaction, and return a clean error code or message to the client application.
- **Detailed Explanation**:
```sql
DECLARE has_fk_violation BOOLEAN DEFAULT FALSE;
DECLARE CONTINUE HANDLER FOR 1451 SET has_fk_violation = TRUE;

START TRANSACTION;
DELETE FROM departments WHERE dept_id = p_id;
IF has_fk_violation THEN
    ROLLBACK;
    -- Return descriptive business error
END IF;
```

---

## 5. Denormalization, Anomalies & High-Concurrency Pitfalls

### Question 25: What is denormalization, and what are the legitimate architectural justifications for introducing redundancy?
- **Direct Answer**: Denormalization is the deliberate, strategic introduction of redundancy into a normalized schema to improve read performance by reducing or eliminating expensive multi-table joins. Legitimate justifications include OLAP reporting dashboards, high-throughput read-heavy APIs, and latency-critical microservices.
- **Detailed Explanation**: In an OLTP system processing millions of reads per second, joining 5 normalized tables on every page load consumes excessive CPU and buffer pool memory. Denormalizing a pre-calculated column (like `order_count` on a user table) avoids repeated multi-million row aggregations.

---

### Question 26: What is the fundamental trade-off between write throughput in 3NF and read throughput in denormalized OLAP schemas?
- **Direct Answer**:
  - *Normalized 3NF*: Maximizes write throughput and data consistency (each data element is written to exactly one location, zero update anomalies, compact row sizes), but incurs join latency on complex reads.
  - *Denormalized*: Maximizes read throughput (fewer joins, pre-aggregated values), but slows write throughput (writes must update multiple duplicate columns across tables) and risks data inconsistency.
- **Detailed Explanation**: Relational architecture balances this trade-off by keeping OLTP transactional databases in 3NF/BCNF while replicating data via Change Data Capture (CDC) into denormalized OLAP data warehouses (like ClickHouse, Snowflake, or MySQL HeatWave).

---

### Question 27: How does uncontrolled denormalization lead to data drift and inconsistent reporting?
- **Direct Answer**: If an attribute (such as `customer_name` or `department_name`) is duplicated across multiple child tables, any update that modifies the master record without simultaneously updating all duplicate copies creates data drift, where different reports display conflicting data for the same entity.
- **Detailed Explanation**: Without atomic multi-table updates or database triggers, network glitches or incomplete application updates leave some rows with old values and others with new values, destroying report accuracy.

---

### Question 28: What pattern allows maintaining high-performance denormalized rollups without sacrificing 3NF transactional integrity?
- **Direct Answer**: Use **asynchronous event-driven rollups** or **summary rollup tables** populated via scheduled batch queries, transactional triggers, or Change Data Capture (CDC) logs, keeping the core transactional tables strictly normalized.
- **Detailed Explanation**:
```sql
-- Maintaining aggregate rollups without denormalizing raw transactions
INSERT INTO daily_merchant_revenue (merchant_id, report_date, total_revenue)
SELECT merchant_id, DATE(placed_at), SUM(total_amount)
FROM orders
WHERE placed_at >= CURDATE() - INTERVAL 1 DAY
GROUP BY merchant_id, DATE(placed_at)
ON DUPLICATE KEY UPDATE total_revenue = VALUES(total_revenue);
```

---

### Question 29: How does foreign key validation impact the throughput of bulk insertion pipelines, and what is the recommended optimization strategy?
- **Direct Answer**: Foreign key validation introduces random shared-lock reads on parent tables for every inserted child row, significantly reducing bulk insert throughput. The recommended strategy for trusted bulk ETL data is to temporarily disable foreign key checks (`SET foreign_key_checks = 0;`), perform bulk loading, re-enable checks, and execute an automated orphan audit query.
- **Detailed Explanation**: For trusted offline migrations (such as loading 50M records from CSV), foreign key checks multiply total load time by 3x to 5x. Disabling checks during the load and executing an anti-join validation query afterward guarantees both performance and integrity.

---

### Question 30: In distributed microservice architectures, why are physical database foreign keys across service boundaries replaced by eventual consistency and domain events?
- **Direct Answer**: Physical database foreign keys require shared database tables, tight transactional coupling, and distributed 2-Phase Commit (2PC) locks that cripple system availability and independent service deployability. Microservices replace database foreign keys with asynchronous domain events (e.g., Kafka) and eventual consistency patterns (e.g., Sagas).
- **Detailed Explanation**: In a microservice architecture, the `Order Service` and `Customer Service` own independent databases. Enforcing a physical foreign key between `orders.customer_id` and `customers.customer_id` is physically impossible across database boundaries. Instead, the Order Service validates customer existence via internal caches or RPC and relies on compensation sagas if business validation fails.
