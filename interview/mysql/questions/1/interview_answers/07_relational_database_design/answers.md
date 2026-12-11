# Topic 07: Relational Database Design — Interview Answers & Explanations

> **Category**: Relational Modeling & Core DML (Phase 2, Section 7)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Questions Companion**: [Topic 07 Questions](file:///d:/Data/Github/course/mysql/interview/07_relational_database_design/questions.md)  
> **Database Environment**: MySQL 8.4 LTS / 8.0 (`course_db`)

---

## 1. Conceptual Modeling & Entity-Relationship Architecture

### Question 1: What are the three core design phases in relational database engineering (Conceptual, Logical, Physical), and what is the artifact produced at each phase?
- **Direct Answer**: The three design phases are Conceptual Design (producing ER diagrams), Logical Design (producing normalized relational table schemas with keys and domains), and Physical Design (producing DDL statements, storage engine configurations, B+tree indexes, and physical disk layouts).
- **Detailed Explanation**: 
  - *Conceptual Design*: Captures enterprise business entities, cardinality rules, and relationships independent of any database software or hardware constraints.
  - *Logical Design*: Maps entities to mathematical relations (tables), attributes to columns, and relationships to primary/foreign keys while performing normalization (1NF through BCNF) to eliminate anomalies.
  - *Physical Design*: Translates logical relations into executable MySQL DDL specifying `ENGINE=InnoDB`, exact data types (`INT UNSIGNED`, `DECIMAL`), primary/secondary indexes, partitioning, and collation (`utf8mb4_0900_ai_ci`).

---

### Question 2: What defines a strong entity versus a weak entity in Entity-Relationship (ER) modeling?
- **Direct Answer**: A strong entity has an independent existence and possesses a primary key that uniquely identifies its instances (e.g., `Employee`). A weak entity cannot exist without its parent entity and cannot be uniquely identified by its own attributes alone (e.g., `Dependent` or `OrderItem`).
- **Detailed Explanation**: In relational schema mapping, a strong entity maps directly to a standalone table with a primary key. A weak entity maps to a table whose primary key must include the foreign key of its parent entity (forming a composite identifying key). For example, `order_items` depends on `orders`, having composite key `(order_id, item_sequence_no)` or a child foreign key with `ON DELETE CASCADE`.

---

### Question 3: How do simple, composite, multi-valued, and derived attributes differ, and how is each mapped into a physical relational schema?
- **Direct Answer**:
  - *Simple*: Atomic value (e.g., `salary`) mapped directly to a single column.
  - *Composite*: Multi-part attribute (e.g., `name`) decomposed into atomic columns (`first_name`, `last_name`).
  - *Multi-valued*: Multiple values per entity (e.g., `phone_numbers`) extracted into a separate child table.
  - *Derived*: Calculated value (e.g., `age`) computed at query time or stored via a Generated Column (`AS (...) STORED`).
- **Detailed Explanation**: Storing composite attributes as a single string violates atomicity if components need independent querying. Storing multi-valued attributes as delimited text violates First Normal Form (1NF). In MySQL 8.0+, derived attributes can be defined using virtual or stored generated columns:
```sql
CREATE TABLE products (
    product_id INT UNSIGNED PRIMARY KEY,
    unit_cost DECIMAL(10,2) NOT NULL,
    markup_pct DECIMAL(5,2) NOT NULL,
    retail_price DECIMAL(10,2) AS (unit_cost * (1 + markup_pct / 100)) STORED
);
```

---

### Question 4: What is the difference between Cardinality and Modality (Participation) in an ER diagram?
- **Direct Answer**: Cardinality specifies the maximum number of entity instances that can participate in a relationship (1:1, 1:N, M:N). Modality (or Participation) specifies the minimum number of entity instances required (0 for optional/partial participation, 1 for mandatory/total participation).
- **Detailed Explanation**: In an ER diagram, an employee might belong to 0 or 1 department (optional cardinality 1, minimum modality 0). A department might contain 1 to many employees (mandatory modality 1, maximum cardinality N). In MySQL DDL, modality 1 is enforced via `NOT NULL` on the foreign key column, while modality 0 allows `NULL`.

---

### Question 5: How does Crow's Foot notation represent optional one, mandatory one, optional many, and mandatory many relationships?
- **Direct Answer**:
  - *Optional One*: Ring (circle) and perpendicular line: `─○─|─`
  - *Mandatory One*: Two perpendicular lines: `──||─`
  - *Optional Many*: Ring (circle) and crow's foot (three-pronged fork): `─○─<`
  - *Mandatory Many*: Perpendicular line and crow's foot: `──|<`
- **Detailed Explanation**: The symbol closest to the entity rectangle represents the maximum cardinality (one bar for 1, three branches for Many). The symbol further inside represents modality/participation (circle for optional 0, bar for mandatory 1).

---

### Question 6: Why does conceptual ER modeling remain technology-agnostic while physical schema design depends heavily on MySQL InnoDB internals?
- **Direct Answer**: Conceptual ER modeling represents abstract enterprise domain rules and requirements independent of hardware, memory, or software quirks. Physical schema design directly targets the MySQL execution engine, optimizing for InnoDB clustered B+trees, 16KB page splits, buffer pool caching, and lock contention.
- **Detailed Explanation**: Business rules like "a customer places orders" never change whether implemented in MySQL, PostgreSQL, or Cassandra. However, physical schema design in MySQL must consider that the Primary Key serves as the physical clustered index (ordering table data on disk), secondary indexes append the PK to leaf nodes, and `ON DELETE` rules acquire InnoDB row locks.

---

## 2. Relational Cardinality & Mapping Patterns

### Question 7: How is a One-to-One (1:1) relationship physically implemented in MySQL, and what constraint prevents it from degrading into a 1:N relationship?
- **Direct Answer**: A 1:1 relationship is implemented by placing a foreign key in the child table and adding a `UNIQUE` constraint to that foreign key column (or making the foreign key also serve as the child table's `PRIMARY KEY`). Without the `UNIQUE` constraint, multiple child rows could reference the same parent, degrading the schema into a 1:N relationship.
- **Detailed Explanation**:
```sql
CREATE TABLE user_profiles (
    user_id INT UNSIGNED NOT NULL PRIMARY KEY,
    bio TEXT,
    avatar_url VARCHAR(255),
    CONSTRAINT fk_profile_user FOREIGN KEY (user_id) 
        REFERENCES users (user_id) ON DELETE CASCADE
);
```
Using the shared primary key pattern (`user_id` as both PK and FK) guarantees that each parent user has at most one profile and avoids allocating a separate surrogate `profile_id` index.

---

### Question 8: In a One-to-Many (1:N) relationship, which table must contain the foreign key column (parent or child)?
- **Direct Answer**: The foreign key must always reside in the **child** ("Many" side) table, referencing the primary key of the **parent** ("One" side) table.
- **Detailed Explanation**: In a 1:N relationship (e.g., Department to Employees), one department has multiple employees, but each employee has only one department. Placing the foreign key `department_id` in `employees` allows each employee row to store a single atomic reference. Placing an `employee_id` in `departments` would require storing multi-valued arrays or repeating columns, violating relational algebra.

---

### Question 9: Why can a Many-to-Many (M:N) relationship never be implemented directly between two tables in relational algebra without an associative junction table?
- **Direct Answer**: In relational theory, each table cell must contain a single atomic value (First Normal Form). Storing multiple foreign keys in either table would require array/delimited values, violating 1NF. An associative junction table decomposes one M:N relationship into two clean 1:N relationships.
- **Detailed Explanation**: In a Students-to-Courses relationship, a student takes many courses, and a course has many students. The junction table `enrollments(student_id, course_id)` creates two parent-child relationships: `students 1 ──< N enrollments` and `courses 1 ──< N enrollments`. Furthermore, the junction table provides a natural storage location for relationship-specific attributes (such as `enrollment_date` or `grade`).

---

### Question 10: What columns should comprise the Primary Key of an associative junction table?
- **Direct Answer**: In most scenarios, the composite pair of foreign keys `(parent1_id, parent2_id)` should serve as the composite Primary Key.
- **Detailed Explanation**:
```sql
CREATE TABLE employee_projects (
    employee_id INT UNSIGNED NOT NULL,
    project_id INT UNSIGNED NOT NULL,
    assigned_date DATE NOT NULL,
    PRIMARY KEY (employee_id, project_id),
    KEY idx_proj_emp (project_id, employee_id),
    CONSTRAINT fk_ep_emp FOREIGN KEY (employee_id) REFERENCES employees (id),
    CONSTRAINT fk_ep_proj FOREIGN KEY (project_id) REFERENCES projects (id)
);
```
Making `(employee_id, project_id)` the clustered primary key guarantees that duplicate assignments are physically prevented, clustered index lookups for an employee's projects are instant, and creating a secondary index on `(project_id, employee_id)` provides fast bidirectional lookups.

---

### Question 11: How do you model a Self-Referencing (recursive) relationship in MySQL, and give two production enterprise use cases?
- **Direct Answer**: A self-referencing relationship is modeled by adding a foreign key column to a table that points back to the table's own primary key.
- **Detailed Explanation**: Two common enterprise use cases:
  1. *Organizational Hierarchy*: An `employees` table where `manager_id` references `employees.employee_id`.
  2. *Hierarchical Categories / Threaded Comments*: An `ecom_categories` table where `parent_category_id` references `ecom_categories.category_id`. The root node has `parent_category_id IS NULL`.

---

### Question 12: When modeling a self-referencing hierarchy (such as an organizational tree), what query construct is required in MySQL 8.0+ to retrieve all ancestors or descendants?
- **Direct Answer**: A **Recursive Common Table Expression (CTE)** (`WITH RECURSIVE ...`) is required to traverse hierarchical and graph structures without needing external stored procedures or multiple round-trip queries.
- **Detailed Explanation**:
```sql
WITH RECURSIVE org_tree AS (
    -- Anchor member: Start at top-level CEO
    SELECT employee_id, first_name, manager_id, 1 AS depth
    FROM employees WHERE manager_id IS NULL
    UNION ALL
    -- Recursive member: Join subordinates
    SELECT e.employee_id, e.first_name, e.manager_id, ot.depth + 1
    FROM employees e
    INNER JOIN org_tree ot ON e.manager_id = ot.employee_id
)
SELECT * FROM org_tree ORDER BY depth, employee_id;
```

---

## 3. Foreign Key Constraints, Cascades & Referential Integrity

### Question 13: What is referential integrity, and how does the InnoDB storage engine enforce it?
- **Direct Answer**: Referential integrity is a relational database property ensuring that all foreign key references are valid and point to existing parent rows. InnoDB enforces it by acquiring row-level locks on parent rows during child inserts/updates and validating candidate key existence in real-time.
- **Detailed Explanation**: If a transaction inserts a child row referencing `department_id = 99`, InnoDB verifies whether `department_id = 99` exists in the parent table. If not, the statement fails with `ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails`. If a parent row is deleted while child rows reference it, InnoDB checks the cascading rule (`RESTRICT`, `CASCADE`, `SET NULL`).

---

### Question 14: What are the differences between `ON DELETE CASCADE`, `ON DELETE SET NULL`, and `ON DELETE RESTRICT`?
- **Direct Answer**:
  - `ON DELETE CASCADE`: Deleting the parent row automatically and recursively deletes all associated child rows.
  - `ON DELETE SET NULL`: Deleting the parent row updates the foreign key column in all child rows to `NULL` (requires the column to be nullable).
  - `ON DELETE RESTRICT`: Forbids the deletion of the parent row as long as any child row references it, throwing an error immediately.
- **Detailed Explanation**: In e-commerce:
  - Deleting an `Order` should cascade to delete `OrderItems` (`ON DELETE CASCADE`).
  - Deleting a `User` may set `orders.user_id = NULL` or retain the order under an anonymous user profile (`ON DELETE SET NULL`).
  - Deleting a `Product` referenced by active order line items must be prevented (`ON DELETE RESTRICT`).

---

### Question 15: What is the difference between `RESTRICT` and `NO ACTION` in MySQL InnoDB?
- **Direct Answer**: In MySQL InnoDB, `RESTRICT` and `NO ACTION` are completely identical; both reject parent delete or update operations immediately if child records exist.
- **Detailed Explanation**: In standard SQL, `NO ACTION` permits deferred constraint checks (evaluating constraints at transaction commit time), whereas `RESTRICT` checks immediately. Because MySQL does not implement deferred constraint checking, both keywords trigger an immediate error.

---

### Question 16: Does MySQL require an index on a foreign key column in the child table, and what happens if one does not exist when the constraint is added?
- **Direct Answer**: Yes, InnoDB strictly requires an index on all foreign key columns in child tables. If an index does not exist when creating the constraint, MySQL automatically creates a secondary index on the foreign key column.
- **Detailed Explanation**: Without an index on the foreign key column, checking referential integrity when a parent row is deleted or updated would require a full table scan of the child table, causing catastrophic lock escalation and crippling performance.

---

### Question 17: Why is `ON DELETE CASCADE` dangerous when applied to a self-referencing management hierarchy?
- **Direct Answer**: Because `ON DELETE CASCADE` operates recursively, deleting a single top-level manager or CEO will trigger cascading deletions down the entire tree, wiping out all subordinate employees across the whole organization.
- **Detailed Explanation**: In self-referencing schemas, `ON DELETE SET NULL` or `ON DELETE RESTRICT` should always be used. This ensures that deleting an executive either leaves subordinates unassigned (`manager_id = NULL`) or forces HR to reassign subordinates to a new manager before the record can be deleted.

---

### Question 18: Can a foreign key reference a column in another table that is not a `PRIMARY KEY`?
- **Direct Answer**: Yes, a foreign key can reference any column in another table, provided that the referenced column is backed by a `UNIQUE` index and is defined as `NOT NULL`.
- **Detailed Explanation**: The foreign key target must guarantee uniqueness; otherwise, a child row could not resolve to an unambiguous parent tuple. Referencing a non-unique column fails during table creation with `ERROR 1822 (HY000): Failed to add the foreign key constraint. Missing index for constraint...`.

---

## 4. Enterprise Schema Design & Data Type Choices

### Question 19: What factors influence whether a table should use a surrogate key (`BIGINT AUTO_INCREMENT`) versus a natural composite primary key?
- **Direct Answer**: Surrogate keys (`BIGINT AUTO_INCREMENT`) provide compact, fixed-size, monotonically increasing values that optimize InnoDB clustered index insertion and minimize secondary index footprint. Natural keys should be used only when a single immutable business identifier (like an ISO country code) exists and eliminates join overhead.
- **Detailed Explanation**: Because every secondary index in InnoDB stores the primary key value in its leaf nodes, wide or composite natural primary keys inflate the memory consumption of all secondary indexes. Furthermore, natural keys (like emails or usernames) occasionally change; updating a clustered primary key forces InnoDB to physically move the row and rewrite every secondary index entry.

---

### Question 20: Why should financial amounts in transaction tables never be stored as `FLOAT` or `DOUBLE`?
- **Direct Answer**: `FLOAT` and `DOUBLE` use IEEE 754 binary floating-point representation, which cannot precisely represent base-10 decimal fractions (e.g., 0.1 or 0.05), leading to catastrophic rounding and balance discrepancies. Financial amounts must strictly use `DECIMAL(M, D)`.
- **Detailed Explanation**: Adding `0.1 + 0.2` in floating-point yields `0.30000000000000004`. In banking, accounting, or billing, this discrepancy causes audit failures. `DECIMAL(12, 2)` stores exact fixed-point numerical values as packed binary bytes, guaranteeing 100% mathematical precision.

---

### Question 21: When designing an order processing schema, why must `order_items` record a historical price rather than dynamically joining to `products.price`?
- **Direct Answer**: Product prices change over time due to inflation, sales, or vendor adjustments. If order items dynamically joined to the product catalog, past orders and historical invoices would retroactively change their billing totals, corrupting accounting and tax audits.
- **Detailed Explanation**: Storing `historical_unit_price DECIMAL(10,2)` in `order_items` captures an immutable point-in-time financial snapshot of the price agreed upon at checkout. The product catalog's price represents the current listing price for future orders only.

---

### Question 22: What are the trade-offs of storing user authentication passwords using `CHAR(60)` versus `VARCHAR(255)`?
- **Direct Answer**: Modern password hashing algorithms like bcrypt produce fixed-length 60-character strings. Using `CHAR(60)` eliminates the 1-byte length prefix overhead required by `VARCHAR` and signals to engineers that raw plaintext passwords must never be stored.
- **Detailed Explanation**: `CHAR(N)` allocates fixed memory, avoiding varchar length byte inspection. If upgrading to Argon2id (which produces variable-length encoded strings around 96-128 characters), `VARCHAR(128)` or `VARCHAR(255)` should be chosen instead.

---

### Question 23: What are the database schema naming conventions for tables, primary keys, foreign keys, and indexes?
- **Direct Answer**:
  - Tables: Lowercase `snake_case`, plural nouns (`users`, `orders`, `order_items`).
  - Primary Key: `<singular_table>_id` or `id` (`user_id`, `order_id`).
  - Foreign Key: `<referenced_singular_table>_id` (`customer_id`, `product_id`).
  - Constraints: Explicit prefixes: `pk_table` (Primary Key), `fk_child_parent` (Foreign Key), `uq_table_col` (Unique), `chk_table_rule` (Check), `idx_table_cols` (Secondary Index).
- **Detailed Explanation**: Consistent naming conventions make query construction intuitive across large codebases, allow automated ORM mappings, and ensure error messages immediately pinpoint the broken constraint.

---

### Question 24: How should soft deletes be implemented in enterprise user schemas, and what index considerations arise with soft-delete flags?
- **Direct Answer**: Soft deletes are implemented by adding a nullable timestamp column `deleted_at TIMESTAMP NULL DEFAULT NULL`. When a row is "deleted", `deleted_at` is set to `CURRENT_TIMESTAMP`.
- **Detailed Explanation**: If a table has a `UNIQUE` constraint on `email`, soft-deleted users will prevent a new user from registering with that same email unless handled carefully. In MySQL 8.0+, this is resolved using functional indexes or composite unique keys `UNIQUE (email, deleted_at)` (leveraging that `NULL <> NULL` allows multiple active nulls while preventing duplicate active users).

---

## 5. Anti-Patterns, Performance & High-Scale Relational Pitfalls

### Question 25: Explain the "Comma-Separated Values in a Single Column" anti-pattern and why it destroys relational database performance.
- **Direct Answer**: Storing delimited lists (e.g., `skills = 'Java,Python,SQL'`) violates First Normal Form (1NF). It prevents B+tree index lookups, forces full table scans using `LIKE '%Python%'`, prevents foreign key referential integrity, and complicates updating or deleting individual values.
- **Detailed Explanation**: Searching for a skill requires string parsing:
```sql
-- SLOW: Full table scan with pattern matching
SELECT * FROM users WHERE skills LIKE '%Python%';
```
Instead, an associative junction table `user_skills(user_id, skill_id)` allows instant index seeks, unique skill enforcement, and aggregate operations (`COUNT(*)`, `JOIN`).

---

### Question 26: What performance problem arises when using random UUIDv4 strings as InnoDB clustered primary keys compared to auto-incrementing integers?
- **Direct Answer**: Random UUIDv4 keys insert data at random positions across the primary B+tree index. This forces frequent B+tree leaf page splits, fills pages to only ~50% capacity, causes severe memory fragmentation, and exhausts the InnoDB Buffer Pool with constant disk I/O.
- **Detailed Explanation**: Auto-incrementing integers insert monotonically at the right edge of the B+tree, filling 16KB pages to ~93% density before cleanly allocating the next page. If client-side UUID generation is required, use ordered **UUIDv7** (which embeds a timestamp prefix for monotonic sorting) or store UUIDv7 as `BINARY(16)` with sequential clustering.

---

### Question 27: How does an "idempotency key" in a payment transactions table prevent duplicate billing during network timeouts?
- **Direct Answer**: An idempotency key is a client-generated unique token (e.g., UUIDv4) passed with a payment request. The database enforces a `UNIQUE` constraint on the idempotency key; if a network timeout causes the client to retry the request, MySQL rejects the duplicate insert with error `1062`, preventing the customer from being charged twice.
- **Detailed Explanation**:
```sql
CREATE TABLE payment_transactions (
    transaction_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    idempotency_key VARCHAR(64) NOT NULL,
    order_id BIGINT UNSIGNED NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    status ENUM('PENDING', 'SUCCESS', 'FAILED') NOT NULL,
    CONSTRAINT uq_tx_idempotency UNIQUE (idempotency_key)
);
```

---

### Question 28: What is an orphan record, how does it occur in unconstrained schemas, and how do you identify orphan records with SQL?
- **Direct Answer**: An orphan record is a child table row whose foreign key references a non-existent parent row. It occurs when tables lack physical foreign key constraints and parent records are deleted without cleaning up child records.
- **Detailed Explanation**: Orphan records can be identified using an outer join:
```sql
-- Finding orphan orders where customer no longer exists
SELECT o.order_id, o.customer_id
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;
```
Orphan records distort financial reports, break application code expecting non-null joins, and must be eliminated before applying physical foreign key constraints.

---

### Question 29: Why should you avoid having too many nullable columns in high-throughput transactional tables?
- **Direct Answer**: Nullable columns complicate application code with three-valued logic (`TRUE`, `FALSE`, `UNKNOWN`), require an internal NULL bitmap byte in every InnoDB row header, can prevent certain index optimizations, and often signal that optional attributes belong in a separate 1:1 or 1:N normalized table.
- **Detailed Explanation**: When many columns are NULL (e.g., 30 out of 40 columns), table rows waste space and queries must constantly check `IS NULL` or `COALESCE()`. Extracting optional attribute groups into satellite extension tables (e.g., `user_social_profiles`, `user_kyc_data`) keeps the core entity lean and cache-efficient.

---

### Question 30: When is an Entity-Attribute-Value (EAV) pattern considered an anti-pattern in relational databases, and what modern MySQL feature replaces it?
- **Direct Answer**: EAV stores entity attributes across three columns `(entity_id, attribute_name, attribute_value)` as text strings. It destroys relational data integrity, prevents column-level data typing (`CHECK`, `DATE`, `DECIMAL`), forces multiple expensive self-joins to assemble a single entity, and loses foreign key validation. In MySQL 5.7+ and 8.0+, EAV is effectively replaced by the **native `JSON` data type** with JSON schema validation and multi-valued indexes.
- **Detailed Explanation**:
```sql
-- Modern Replacement: Native JSON with Generated Virtual Columns and Indexing
CREATE TABLE product_attributes (
    product_id BIGINT UNSIGNED PRIMARY KEY,
    attributes JSON NOT NULL,
    screen_size DECIMAL(4,1) AS (attributes->>'$.specs.screen_size'),
    KEY idx_screen_size (screen_size)
);
```
Native JSON preserves flexibility for dynamic, sparse attributes without the severe performance and integrity degradation of classical EAV schemas.
