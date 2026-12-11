# Topic 05: MySQL Data Types — Interview Answers & Explanations

> **Category**: Foundations & Architecture (Phase 1, Section 5)  
> **Target Level**: Junior (L3) & Mid-Level (L4) Database Engineers  
> **Questions Companion**: [Topic 05 Questions](file:///d:/Data/Github/course/mysql/interview/05_mysql_data_types/questions.md)  
> **Database Environment**: MySQL 8.4 LTS / 8.0 (`course_db`)

---

## 1. Numeric Data Types & Precision

### Question 1: What are the storage requirements and range boundaries for `TINYINT`, `SMALLINT`, `MEDIUMINT`, `INT`, and `BIGINT`?
- **Direct Answer**:
  - `TINYINT`: 1 byte, Signed -128 to 127; Unsigned 0 to 255.
  - `SMALLINT`: 2 bytes, Signed -32,768 to 32,767; Unsigned 0 to 65,535.
  - `MEDIUMINT`: 3 bytes, Signed -8,388,608 to 8,388,607; Unsigned 0 to 16,777,215.
  - `INT` / `INTEGER`: 4 bytes, Signed -2,147,483,648 to 2,147,483,647; Unsigned 0 to 4,294,967,295.
  - `BIGINT`: 8 bytes, Signed -9.22 × 10¹⁸ to 9.22 × 10¹⁸; Unsigned 0 to 1.84 × 10¹⁹.
- **Detailed Explanation**: Selecting the minimum sufficient integer width directly increases the number of rows packed into each 16KB InnoDB Buffer Pool page, maximizing cache hit ratios and reducing disk I/O.

---

### Question 2: What is the difference between `SIGNED` and `UNSIGNED` integers in MySQL?
- **Direct Answer**: `SIGNED` integers allocate one bit for positive/negative signs, allowing both positive and negative values. `UNSIGNED` integers prohibit negative numbers, shifting the entire bit range into the positive space, effectively doubling the maximum positive value.
- **Detailed Explanation**: For example, an unsigned `TINYINT` ranges from 0 to 255, while a signed `TINYINT` ranges from -128 to 127. Unsigned integers are ideal for strictly positive metrics (such as auto-increment IDs, product quantities, or foreign keys). Note: Subtraction between unsigned values that yields a negative number causes an underflow error unless cast to `SIGNED`.

---

### Question 3: What is the fundamental difference between fixed-point `DECIMAL(M, D)` and floating-point `FLOAT` / `DOUBLE`?
- **Direct Answer**: `DECIMAL(M, D)` is an exact numeric fixed-point type stored internally as packed binary decimal digits, guaranteeing zero rounding error. `FLOAT` (4 bytes) and `DOUBLE` (8 bytes) are approximate numeric types implementing IEEE 754 binary floating-point representation, which introduces rounding inaccuracies for non-power-of-two fractions.
- **Detailed Explanation**: Binary floating-point cannot accurately represent values like `0.1` in base-2, accumulating rounding drift over repeated summations. In contrast, `DECIMAL(10, 2)` packs groups of 9 decimal digits into 4 bytes, maintaining exact decimal accuracy regardless of mathematical operation.

---

### Question 4: Why is `DECIMAL` mandatory for financial currency calculations rather than `FLOAT` or `DOUBLE`?
- **Direct Answer**: `DECIMAL` is mandatory because financial systems require strict, auditable decimal precision where fractions of cents must never vanish or appear due to binary floating-point rounding artifacts.
- **Detailed Explanation**: Evaluating `SELECT (0.1 + 0.2) = 0.3;` using `DOUBLE` can return `0` (FALSE) because binary floating-point evaluates `0.1 + 0.2` as `0.30000000000000004`. Using `DECIMAL(12, 4)` guarantees that `0.1000 + 0.2000` equals exactly `0.3000`.

---

### Question 5: What does the display width in legacy integer definitions like `INT(11)` signify, and did it alter storage bounds?
- **Direct Answer**: Display width (the `11` in `INT(11)`) was purely visual metadata used to specify padding characters when combined with the legacy `ZEROFILL` attribute. It never altered physical storage size (always 4 bytes) or range boundaries (-2.14B to +2.14B).
- **Detailed Explanation**: Because display width caused widespread developer confusion (many assumed `INT(4)` meant a 4-digit number), MySQL 8.0.17+ deprecated integer display width entirely; `INT` is now declared without parentheses.

---

### Question 6: How does the `BIT(M)` data type work, and what is its maximum bit length?
- **Direct Answer**: `BIT(M)` stores bit-field values from `M = 1` to `M = 64` bits. Physical storage consumes `ceil(M / 8)` bytes.
- **Detailed Explanation**: `BIT(1)` is frequently used to store boolean boolean flags (`b'0'` or `b'1'`). Bit values are retrieved using bitwise operators (`&`, `|`) or formatted using `BIN()` and `HEX()`.

---

## 2. String Data Types (CHAR, VARCHAR, BINARY, VARBINARY)

### Question 7: What is the architectural difference between `CHAR(M)` and `VARCHAR(M)` in terms of physical storage and space padding?
- **Direct Answer**: `CHAR(M)` is fixed-length, always consuming a fixed byte width and right-padding shorter values with spaces (`0x20`) on disk, which are stripped upon retrieval. `VARCHAR(M)` is variable-length, storing only the provided characters plus a 1- or 2-byte length prefix without padding.
- **Detailed Explanation**:
  - In `CHAR(10)` with `utf8mb4`, MySQL reserves space for up to 10 characters based on collation. If `'Cat'` is stored, it is padded with 7 spaces on disk.
  - In `VARCHAR(10)` with `utf8mb4`, storing `'Cat'` consumes 1 byte (length prefix = 3) + 3 bytes (payload) = 4 bytes total on disk.

---

### Question 8: When should an engineer prefer `CHAR` over `VARCHAR`? Provide three concrete examples.
- **Direct Answer**: Prefer `CHAR` when stored values have an invariable, fixed character length across all rows.
- **Detailed Explanation**: Examples:
  1. **ISO Country Codes**: `CHAR(2)` for alpha-2 (e.g., `'US'`, `'GB'`, `'IN'`).
  2. **Cryptographic Hash Strings**: `CHAR(64)` for hex-encoded SHA-256 digests.
  3. **State / Currency Codes**: `CHAR(3)` for ISO 4217 currencies (`'USD'`, `'EUR'`).
  - Using `CHAR` eliminates the 1-byte length prefix overhead and avoids row fragmentation when values are updated in-place.

---

### Question 9: How does `VARCHAR` store length information, and how many bytes of overhead does it require for lengths over 255?
- **Direct Answer**: `VARCHAR` prepends an internal length prefix byte before the payload: it uses **1 byte** of overhead if the declared column length is 255 bytes or fewer, and **2 bytes** of overhead if the declared length exceeds 255 bytes.
- **Detailed Explanation**: For `VARCHAR(100)` in `utf8mb4`, the maximum byte length is `100 * 4 = 400` bytes. Because 400 exceeds 255, MySQL allocates a 2-byte length prefix.

---

### Question 10: What is the maximum row size limit in MySQL, and how does it restrict the maximum size of a `VARCHAR` column?
- **Direct Answer**: The maximum row size in MySQL is **65,535 bytes** (shared across all columns in a table, excluding `TEXT`/`BLOB` pointers). Therefore, a single `VARCHAR` column cannot exceed approximately 65,532 bytes in `latin1`, or approximately 16,383 characters in `utf8mb4` (since each character reserves up to 4 bytes).
- **Detailed Explanation**: If a table already has several columns, attempting to add `VARCHAR(30000)` triggers `ERROR 1118 (42000): Row size too large. The maximum row size for the used table type, not counting BLOBs, is 65535`.

---

### Question 11: How do `BINARY(M)` and `VARBINARY(M)` differ from `CHAR(M)` and `VARCHAR(M)`?
- **Direct Answer**: `CHAR` and `VARCHAR` store character text governed by character sets and linguistic collations. `BINARY` and `VARBINARY` store raw byte streams without character sets, evaluating comparisons strictly byte-by-byte (`0x00` to `0xFF`).
- **Detailed Explanation**: When `BINARY(M)` pads short values, it right-pads with zero bytes (`0x00`), not spaces. This makes `BINARY` and `VARBINARY` ideal for cryptographic digests, network packets, IP addresses, and serialized binary payloads.

---

### Question 12: Why is storing UUIDs as `BINARY(16)` vastly superior to storing them as `VARCHAR(36)`?
- **Direct Answer**: Storing UUIDs as `BINARY(16)` cuts physical storage and index memory from 36 bytes (or 144 bytes under `utf8mb4`) down to exactly 16 bytes per row, doubling B+tree index page density and speeding up join lookups.
- **Detailed Explanation**: MySQL provides helper functions `UUID_TO_BIN(uuid, 1)` and `BIN_TO_UUID(bin, 1)`. The optional `1` flag swaps the time-high and time-low components, generating sequentially ordered binary UUIDs that eliminate B+tree page splits during high-volume inserts.

---

## 3. Enumerations, Sets & Large Text Objects

### Question 13: How does MySQL physically store `ENUM` columns, and what is the maximum number of distinct elements it supports?
- **Direct Answer**: `ENUM` columns physically store compact integer index values (1 byte for up to 255 elements; 2 bytes for up to 65,535 elements). The string values themselves are stored once in table metadata.
- **Detailed Explanation**: If declared as `ENUM('Small', 'Medium', 'Large')`, MySQL stores the integer `1` for `'Small'`, `2` for `'Medium'`, and `3` for `'Large'`. This provides the validation and readability of strings with the storage efficiency of integers.

---

### Question 14: Why can ordering by an `ENUM` column produce unexpected sort results in query output?
- **Direct Answer**: MySQL sorts `ENUM` values by their **internal integer index values** (the order they were defined in the `CREATE TABLE` statement), not alphabetically.
- **Detailed Explanation**: If declared `ENUM('Pending', 'Approved', 'Cancelled')`, sorting by the column yields `'Pending'` (1), `'Approved'` (2), `'Cancelled'` (3). To sort alphabetically, explicitly cast to string: `ORDER BY CAST(status AS CHAR)`.

---

### Question 15: What is the `SET` data type, and how does its internal binary bitmask representation work?
- **Direct Answer**: `SET` is a string object that can hold zero or more values chosen from a list of up to 64 members. It is stored internally as a compact integer bitmask (1 to 8 bytes), where each declared member corresponds to a single binary bit (1, 2, 4, 8, etc.).
- **Detailed Explanation**: If declared `SET('Read', 'Write', 'Execute')`, `'Read'` is bit 1 (1), `'Write'` is bit 2 (2), and `'Execute'` is bit 3 (4). Storing `'Read,Execute'` stores the integer `5` (`1 | 4`). Membership tests can be performed using bitwise operators (`permissions & 1`) or `FIND_IN_SET()`.

---

### Question 16: What are the four variants of the `TEXT` family, and what are their maximum capacities?
- **Direct Answer**:
  - `TINYTEXT`: Up to 255 bytes (2⁸ - 1).
  - `TEXT`: Up to 65,535 bytes (64KB, 2¹⁶ - 1).
  - `MEDIUMTEXT`: Up to 16,777,215 bytes (16MB, 2²⁴ - 1).
  - `LONGTEXT`: Up to 4,294,967,295 bytes (4GB, 2³² - 1).
- **Detailed Explanation**: Each variant requires length prefix bytes equal to its exponent divided by 8 (1 byte for `TINYTEXT`, 2 for `TEXT`, 3 for `MEDIUMTEXT`, 4 for `LONGTEXT`).

---

### Question 17: What performance penalty occurs when queries sort or aggregate tables containing `TEXT` or `BLOB` columns?
- **Direct Answer**: In-memory temporary table engines (such as `MEMORY`) cannot store `TEXT` or `BLOB` columns; queries executing `GROUP BY` or `ORDER BY` on tables with large text columns are forced to spill temporary tables to on-disk storage, severely degrading query performance.
- **Detailed Explanation**: While MySQL 8.0’s `TempTable` engine improves handling of LOBs, wide `TEXT` columns still consume massive memory allocations and break memory locality in the InnoDB Buffer Pool. Best practice is to isolate large `TEXT` columns in separate auxiliary 1:1 tables.

---

### Question 18: Can `TEXT` or `BLOB` columns be assigned default values in MySQL 8.0?
- **Direct Answer**: Yes. Starting in MySQL 8.0.13, `TEXT` and `BLOB` columns can have default values, provided the default is written as an expression enclosed in parentheses (e.g., `DEFAULT ('No description provided')`).
- **Detailed Explanation**: In older MySQL versions (5.7 and earlier), `BLOB` and `TEXT` columns were strictly prohibited from having default values, throwing syntax errors.

---

## 4. Temporal Data Types (DATETIME vs. TIMESTAMP)

### Question 19: What is the defining architectural difference between `DATETIME` and `TIMESTAMP` in MySQL?
- **Direct Answer**: `DATETIME` stores an absolute calendar date and wall-clock time that is completely independent of session timezones. `TIMESTAMP` converts incoming times from the client's session timezone to UTC upon storage, and converts from UTC back to the client's session timezone upon retrieval.
- **Detailed Explanation**:
  - `DATETIME`: 5 bytes storage, range `1000-01-01` to `9999-12-31`. Perfect for calendar bookings, flight schedules, and future events.
  - `TIMESTAMP`: 4 bytes storage, range `1970-01-01` to `2038-01-19`. Perfect for row creation and audit logs.

---

### Question 20: What is the "Year 2038 Problem", and how does it specifically affect MySQL `TIMESTAMP` columns?
- **Direct Answer**: `TIMESTAMP` is stored as a 32-bit signed integer representing seconds since the Unix Epoch (`1970-01-01 00:00:00 UTC`). On **January 19, 2038 at 03:14:07 UTC**, the 32-bit integer overflows into negative values, causing inserts of dates beyond that instant to fail.
- **Detailed Explanation**: Any enterprise application storing future dates (such as 30-year mortgages, loan expiries, or future subscriptions) must use `DATETIME` rather than `TIMESTAMP`.

---

### Question 21: What is the storage size in bytes for `DATE`, `TIME`, `DATETIME`, and `TIMESTAMP` in modern MySQL?
- **Direct Answer**:
  - `DATE`: 3 bytes.
  - `TIME`: 3 bytes (+ 0 to 3 bytes for fractional precision).
  - `DATETIME`: 5 bytes (+ 0 to 3 bytes for fractional precision).
  - `TIMESTAMP`: 4 bytes (+ 0 to 3 bytes for fractional precision).
  - `YEAR`: 1 byte.
- **Detailed Explanation**: Prior to MySQL 5.6.4, `DATETIME` consumed 8 bytes. The modern packed binary format reduced base `DATETIME` storage to 5 bytes.

---

### Question 22: How do you configure microsecond or millisecond fractional seconds precision on temporal columns?
- **Direct Answer**: Append the fractional seconds precision `(fsp)` parameter from 0 to 6 to the type declaration: `DATETIME(3)` for milliseconds, `DATETIME(6)` for microseconds, or `TIMESTAMP(3)`.
- **Detailed Explanation**:
  ```sql
  CREATE TABLE telemetry (
      reading_id BIGINT AUTO_INCREMENT PRIMARY KEY,
      recorded_at DATETIME(6) NOT NULL -- Stores microseconds
  );
  ```

---

### Question 23: How do `DEFAULT CURRENT_TIMESTAMP` and `ON UPDATE CURRENT_TIMESTAMP` automate row audit logging?
- **Direct Answer**: `DEFAULT CURRENT_TIMESTAMP` automatically populates the column with the current timestamp when a row is inserted. `ON UPDATE CURRENT_TIMESTAMP` automatically updates the column with the current timestamp whenever any column in that row is modified.
- **Detailed Explanation**:
  ```sql
  CREATE TABLE audit_demo (
      id INT PRIMARY KEY,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
      updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
  );
  ```

---

### Question 24: Why is wrapping an indexed date column in a function like `YEAR(created_at) = 2026` an anti-pattern?
- **Direct Answer**: Wrapping an indexed column in a function prevents the Cost-Based Optimizer from using a B+tree index seek (it is non-sargable). The engine must execute the `YEAR()` function for every row in the table via an expensive Full Table Scan.
- **Detailed Explanation**:
  ```sql
  -- Anti-pattern (Full Table Scan):
  SELECT * FROM orders WHERE YEAR(created_at) = 2026;

  -- Optimized (Index Range Scan):
  SELECT * FROM orders WHERE created_at >= '2026-01-01' AND created_at < '2027-01-01';
  ```

---

## 5. Specialized Types (JSON, BLOB, Spatial) & Type Conversion

### Question 25: What are the key differences between the `TEXT` and `BLOB` data type families?
- **Direct Answer**: `TEXT` stores character strings with character sets and linguistic collations (sorting is case-sensitive or insensitive based on collation). `BLOB` stores raw binary byte strings with zero character set or collation (sorting evaluates byte values numerically).
- **Detailed Explanation**: Storing raw encrypted ciphertexts or compiled binaries in `TEXT` risks silent data corruption if byte sequences do not map to valid characters in the active character set. Always use `BLOB` for binary data.

---

### Question 26: How does MySQL physically store native `JSON` documents to achieve high-performance key lookups?
- **Direct Answer**: MySQL stores `JSON` in an optimized internal binary format with an offset dictionary header. Instead of parsing the raw text on every query, the engine reads the binary key offset table to jump directly to specific elements in O(1) time.
- **Detailed Explanation**: This internal format also validates document syntax at insert time, preventing malformed JSON from entering the database.

---

### Question 27: What are OpenGIS spatial data types, and what is the purpose of `SRID 4326`?
- **Direct Answer**: OpenGIS spatial data types store geometric and geographic spatial features. `SRID 4326` designates the **World Geodetic System 1984 (WGS 84)** spatial reference system used globally by GPS navigation (representing coordinates as longitude and latitude on the earth's ellipsoid).
- **Detailed Explanation**: Spatial columns declared with `/*!80003 SRID 4326 */` enable spatial calculations using `ST_Distance_Sphere()` to calculate true physical distances across the curved surface of the earth in meters.

---

### Question 28: What is the difference between `POINT`, `LINESTRING`, and `POLYGON` in MySQL GIS?
- **Direct Answer**:
  - `POINT`: A single 2D location (e.g., GPS coordinate `POINT(-122.4194 37.7749)`).
  - `LINESTRING`: An ordered sequence of points connected by straight line segments (e.g., roads, transit tracks).
  - `POLYGON`: A multisided planar surface bounded by a closed exterior linear ring (e.g., city borders, geofences).
- **Detailed Explanation**: Spatial columns can be indexed using **Spatial R-Tree indexes** (`SPATIAL INDEX`), accelerating geometric bounding-box containment queries (`ST_Contains`) and proximity searches.

---

### Question 29: How does implicit type coercion in a `WHERE` clause suppress B+tree index usage when comparing strings to numbers?
- **Direct Answer**: If an indexed string column is compared to a numeric literal (e.g., `WHERE phone_varchar = 12345`), MySQL's coercion rules convert the string column to a `DOUBLE` float for every row, completely suppressing the B+tree index and forcing a Full Table Scan.
- **Detailed Explanation**:
  ```sql
  -- phone is VARCHAR(20) indexed:
  -- Suppresses index (Table scan):
  SELECT * FROM users WHERE phone = 5551234;

  -- Uses index seek:
  SELECT * FROM users WHERE phone = '5551234';
  ```

---

### Question 30: Explain Three-Valued Logic (3VL) and why `NULL = NULL` evaluates to `NULL` rather than `TRUE`.
- **Direct Answer**: Relational SQL operates on Three-Valued Logic: `TRUE`, `FALSE`, and `UNKNOWN` (represented by `NULL`). Because `NULL` signifies missing or unknown information, comparing two unknown values (`NULL = NULL`) yields `UNKNOWN` (`NULL`), because two unknown values may or may not be equal.
- **Detailed Explanation**: In `WHERE` clauses, only predicates that evaluate to `TRUE` (1) are included in the result set; expressions evaluating to `FALSE` or `NULL` are excluded. To test whether two values match including nulls, use the NULL-safe equality operator `<=>` (where `NULL <=> NULL` evaluates to `TRUE`).
