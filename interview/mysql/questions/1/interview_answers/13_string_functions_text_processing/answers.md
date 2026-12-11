# Technical Interview Answers: String Functions and Text Processing

---

### Question 1: What is the fundamental operational difference between `LENGTH()` and `CHAR_LENGTH()` in MySQL?

#### Direct Answer
`LENGTH()` measures string length in physical bytes (octets), whereas `CHAR_LENGTH()` (or `CHARACTER_LENGTH()`) measures string length in logical human-readable characters. In multi-byte character sets such as `utf8mb4`, characters can consume between 1 and 4 bytes each, meaning `LENGTH()` is often strictly greater than `CHAR_LENGTH()`.

#### Detailed Technical Explanation
Under MySQL's default `utf8mb4` encoding, ASCII characters (0–127) consume 1 byte, European accented letters consume 2 bytes, East Asian characters consume 3 bytes, and emojis and supplementary symbols consume 4 bytes. 
- `LENGTH(str)` inspects the byte buffer directly and returns the total memory footprint of the string, which is an `O(1)` pointer calculation on fixed buffers or direct length-header readout in VARCHAR storage.
- `CHAR_LENGTH(str)` scans the byte stream sequentially, decoding variable-length UTF-8 headers to calculate logical code points (`O(N)` character-decoding scan).

```sql
SELECT 
    'Database' AS txt,
    LENGTH('Database') AS byte_len,
    CHAR_LENGTH('Database') AS char_len
UNION ALL
SELECT 
    '🚀 Data',
    LENGTH('🚀 Data'),
    CHAR_LENGTH('🚀 Data');
```

```rust
+----------+----------+----------+
| txt      | byte_len | char_len |
+----------+----------+----------+
| Database |        8 |        8 |
| 🚀 Data  |        9 |        6 |
+----------+----------+----------+
```
`'🚀 Data'` consists of 1 emoji (4 bytes) + 1 space (1 byte) + 4 ASCII letters (4 bytes) = 9 bytes total, but only 6 logical characters.

---

### Question 2: How does MySQL's `OCTET_LENGTH()` relate to `LENGTH()` and storage memory?

#### Direct Answer
`OCTET_LENGTH()` is an exact standard SQL synonym for `LENGTH()`. Both return the physical number of 8-bit octets (bytes) contained in a string.

#### Detailed Technical Explanation
In POSIX and ISO SQL specifications, `OCTET_LENGTH()` is defined to provide vendor-neutral byte measurement. In MySQL, `Item_func_length` implements both functions identically. For storage calculations on InnoDB pages, the byte length determines whether an off-page overflow occurs (when row size exceeds ~8,126 bytes on default 16KB pages).

```sql
SELECT 
    OCTET_LENGTH('InnoDB') AS octet_len,
    LENGTH('InnoDB') AS length_len;
```

```rust
+-----------+------------+
| octet_len | length_len |
+-----------+------------+
|         6 |          6 |
+-----------+------------+
```

---

### Question 3: What happens when you run `LENGTH()` versus `CHAR_LENGTH()` on a column storing 4-byte UTF-8 emojis under `utf8mb4`?

#### Direct Answer
For each 4-byte emoji, `LENGTH()` increments by 4, whereas `CHAR_LENGTH()` increments by 1.

#### Detailed Technical Explanation
MySQL 8.4's default character set `utf8mb4` fully supports 4-byte supplementary UTF-8 planes (Unicode U+010000 to U+10FFFF). The legacy `utf32` or older `utf8mb3` (aliased as `utf8` in MySQL 5.7) truncated or threw errors on 4-byte sequences.

```sql
SELECT 
    '🚀🛸✨' AS glyphs,
    LENGTH('🚀🛸✨') AS byte_count,
    CHAR_LENGTH('🚀🛸✨') AS glyph_count;
```

```rust
+-----------+------------+-------------+
| glyphs    | byte_count | glyph_count |
+-----------+------------+-------------+
| 🚀🛸✨     |         12 |           3 |
+-----------+------------+-------------+
```

---

### Question 4: How does character set encoding affect the performance of string length calculations on large tables?

#### Direct Answer
For single-byte character sets like `latin1` or `ascii`, `CHAR_LENGTH()` and `LENGTH()` are identical and run at instantaneous `O(1)` speed. For variable-length encodings like `utf8mb4`, calculating `CHAR_LENGTH()` requires iterating and decoding the byte stream in `O(N)` time per row.

#### Detailed Technical Explanation
When MySQL executes `CHAR_LENGTH()` over millions of rows in a sequential scan, CPU cache efficiency drops because the engine must inspect the leading bits of every byte to determine if it is a 1-byte, 2-byte, 3-byte, or 4-byte code unit. In high-throughput analytical workloads, filtering on `CHAR_LENGTH(col) > 50` requires intensive CPU decoding unless indexed via a stored generated column.

---

### Question 5: Under what circumstances can slicing a string by byte offset corrupt textual data?

#### Direct Answer
Slicing a multibyte string using raw byte-oriented operations (such as in client code or C UDFs) across multi-byte boundaries slices through a multi-byte sequence, yielding invalid UTF-8 codepoints that result in replacement characters (``) or storage truncation errors.

#### Detailed Technical Explanation
In UTF-8, a 3-byte character has byte sequence `1110xxxx 10xxxxxx 10xxxxxx`. If sliced at byte 2, the remaining prefix becomes an incomplete header, violating RFC 3629. MySQL's built-in `SUBSTRING()` operates on **logical characters**, inherently protecting against mid-byte truncation.

---

### Question 6: How does `CONCAT()` behave when one of the concatenated arguments is `NULL`? Explain the SQL three-valued logic rationale.

#### Direct Answer
`CONCAT()` returns `NULL` if any of its arguments is `NULL`. This follows relational three-valued logic (3VL), where `NULL` represents an "unknown" value, and concatenating an unknown value with a known string yields an unknown result.

#### Detailed Technical Explanation
In SQL algebra:
`'Hello' + UNKNOWN = UNKNOWN`
Because the database engine cannot predict what the missing data should be, returning a partial string would violate semantic correctness.

```sql
SELECT 
    CONCAT('John', ' ', 'Doe') AS valid_concat,
    CONCAT('John', ' ', NULL, ' ', 'Doe') AS poisoned_concat;
```

```rust
+--------------+-----------------+
| valid_concat | poisoned_concat |
+--------------+-----------------+
| John Doe     | NULL            |
+--------------+-----------------+
```

---

### Question 7: What is the syntax and advantage of `CONCAT_WS()` over standard `CONCAT()`?

#### Direct Answer
`CONCAT_WS(separator, str1, str2, ...)` stands for "Concatenate With Separator". Its advantage is twofold: it automatically injects a uniform delimiter between elements, and it **ignores `NULL` values** following the separator, preventing NULL poisoning.

#### Detailed Technical Explanation
`CONCAT_WS()` inspects each value argument sequentially. If an argument is `NULL`, it simply bypasses that argument without adding the separator. If the separator itself is `NULL`, `CONCAT_WS()` returns `NULL`.

```sql
SELECT 
    CONCAT_WS(', ', '100 Main St', NULL, 'Suite 400', 'New York', 'NY') AS clean_address;
```

```rust
+------------------------------------+
| clean_address                      |
+------------------------------------+
| 100 Main St, Suite 400, New York, NY |
+------------------------------------+
```

---

### Question 8: How does `CONCAT_WS()` handle a `NULL` separator versus a `NULL` value argument?

#### Direct Answer
If the separator argument (the first parameter) is `NULL`, the entire function returns `NULL`. However, if any subsequent value argument is `NULL`, it is quietly skipped.

#### Detailed Technical Explanation
The separator establishes the structural syntax for joining elements. Without a valid separator, the serialization format is indeterminate, so MySQL returns `NULL`:

```sql
SELECT 
    CONCAT_WS(NULL, 'A', 'B', 'C') AS null_sep_result,
    CONCAT_WS('-', 'A', NULL, 'C') AS null_val_result;
```

```rust
+-----------------+-----------------+
| null_sep_result | null_val_result |
+-----------------+-----------------+
| NULL            | A-C             |
+-----------------+-----------------+
```

---

### Question 9: How can you concatenate an arbitrary number of rows into a single delimited string in MySQL?

#### Direct Answer
Use the aggregate function `GROUP_CONCAT([DISTINCT] expr [ORDER BY ...] [SEPARATOR str])`.

#### Detailed Technical Explanation
`GROUP_CONCAT()` is a relational aggregate function that collapses row groups into a single concatenated string. Its maximum output size is constrained by the system variable `group_concat_max_len` (default 1,024 bytes in MySQL 5.7/8.0, and 1,048,576 in 8.4).

```sql
SELECT 
    department_id,
    GROUP_CONCAT(last_name ORDER BY salary DESC SEPARATOR '; ') AS dept_roster
FROM employees
GROUP BY department_id
LIMIT 2;
```

---

### Question 10: What MySQL system variable limits the maximum allowable length of a concatenated string result, and what happens when that limit is exceeded?

#### Direct Answer
The `max_allowed_packet` variable limits the maximum communication buffer size for query results, and `group_concat_max_len` specifically truncates aggregate concatenations. Exceeding `group_concat_max_len` results in silent truncation with a warning (`1260: Row N was cut by GROUP_CONCAT()`).

#### Detailed Technical Explanation
To handle massive string processing safely, administrators configure:
```sql
SET SESSION group_concat_max_len = 10485760; -- 10 MB
SET GLOBAL max_allowed_packet = 67108864;    -- 64 MB
```

---

### Question 11: Are string indices in MySQL 0-based or 1-based? What does an index of 0 return in `SUBSTRING()`?

#### Direct Answer
MySQL string functions are **1-based**. An index of `0` in `SUBSTRING()` returns an empty string `''`.

#### Detailed Technical Explanation
In SQL standard ISO/IEC 9075, string positions start at 1. In MySQL:
- `SUBSTRING('Database', 1, 4)` returns `'Data'`.
- `SUBSTRING('Database', 0, 4)` returns `''` (empty string).

```sql
SELECT 
    SUBSTRING('MySQL', 1, 2) AS pos_1,
    SUBSTRING('MySQL', 0, 2) AS pos_0;
```

```rust
+-------+-------+
| pos_1 | pos_0 |
+-------+-------+
| My    |       |
+-------+-------+
```

---

### Question 12: How does `SUBSTRING()` behave when supplied with a negative starting position?

#### Direct Answer
A negative starting position causes MySQL to count character positions backward from the end of the string, where `-1` represents the final character.

#### Detailed Technical Explanation
`SUBSTRING(str, -n)` evaluates to the last `n` characters of `str`. `SUBSTRING(str, -n, len)` starts `n` characters from the end and extracts up to `len` characters moving forward.

```sql
SELECT 
    SUBSTRING('Production-Cluster-01', -2) AS suffix,
    SUBSTRING('Production-Cluster-01', -10, 7) AS middle_neg;
```

```rust
+--------+------------+
| suffix | middle_neg |
+--------+------------+
| 01     | Cluster    |
+--------+------------+
```

---

### Question 13: What is the difference between `LEFT()`, `RIGHT()`, and `SUBSTRING()`?

#### Direct Answer
`LEFT(str, len)` extracts `len` characters from the beginning; `RIGHT(str, len)` extracts `len` characters from the end; `SUBSTRING(str, pos, len)` is generalized, extracting `len` characters from any arbitrary starting position `pos`.

#### Detailed Technical Explanation
Internally, `LEFT(str, n)` is syntactic sugar for `SUBSTRING(str, 1, n)`, and `RIGHT(str, n)` is syntactic sugar for `SUBSTRING(str, -n)`. All three are multi-byte character safe.

---

### Question 14: How does `SUBSTRING_INDEX()` work, and how can it be used to parse delimited text such as email domains or IP addresses?

#### Direct Answer
`SUBSTRING_INDEX(str, delim, count)` returns the substring preceding `count` occurrences of `delim`. A positive `count` extracts from the left; a negative `count` extracts from the right.

#### Detailed Technical Explanation
For an IP address `'192.168.1.100'`:
- `SUBSTRING_INDEX('192.168.1.100', '.', 2)` -> `'192.168'`
- `SUBSTRING_INDEX('192.168.1.100', '.', -1)` -> `'100'`
- `SUBSTRING_INDEX(SUBSTRING_INDEX('192.168.1.100', '.', 3), '.', -1)` -> `'1'` (the 3rd octet).

```sql
SELECT 
    SUBSTRING_INDEX('user.name@sub.domain.com', '@', -1) AS domain_part,
    SUBSTRING_INDEX('192.168.10.50', '.', 3) AS subnet_mask_part;
```

```rust
+----------------+------------------+
| domain_part    | subnet_mask_part |
+----------------+------------------+
| sub.domain.com | 192.168.10       |
+----------------+------------------+
```

---

### Question 15: What are the performance implications of applying `SUBSTRING()` in a `WHERE` filter on an indexed column?

#### Direct Answer
Applying `SUBSTRING()` on an indexed column in a `WHERE` clause makes the predicate non-sargable (non-Search Argument Able). The query optimizer cannot perform an index range scan and is forced to perform a full table scan or full index scan.

#### Detailed Technical Explanation
B+tree indexes store sorted lexicographical keys. When wrapped in a function `WHERE SUBSTRING(code, 1, 3) = 'NYC'`, the engine must compute the function for every single record in the table. 
- Solution 1: Rewrite as a range condition: `WHERE code LIKE 'NYC%'` or `WHERE code >= 'NYC' AND code < 'NYD'`.
- Solution 2: Use a stored or virtual generated column with a secondary index:
```sql
ALTER TABLE accounts ADD COLUMN code_prefix VARCHAR(3) 
    GENERATED ALWAYS AS (SUBSTRING(code, 1, 3)) STORED;
CREATE INDEX idx_code_prefix ON accounts(code_prefix);
```

---

### Question 16: What is the difference between `INSTR()` and `LOCATE()` in MySQL?

#### Direct Answer
`INSTR(haystack, needle)` takes the target string first and search substring second, without an optional start offset. `LOCATE(needle, haystack[, pos])` takes the search substring first, the target string second, and supports an optional 1-based start offset `pos`.

#### Detailed Technical Explanation
Both functions return the 1-based index of the first occurrence of the substring, or `0` if the substring does not exist within the target string.

| Function | Argument Order | Supports Offset? | Standard SQL |
| :--- | :--- | :--- | :--- |
| `INSTR()` | `(haystack, needle)` | No | Common in Oracle / MySQL |
| `LOCATE()` | `(needle, haystack, [pos])` | Yes | ODBC / ANSI Standard |

---

### Question 17: What does `LOCATE()` return when the searched substring is not found?

#### Direct Answer
`LOCATE()` returns integer `0`. It does NOT return `-1` or `NULL`.

#### Detailed Technical Explanation
In MySQL, 1-based indexing means valid positions range from `1` to `CHAR_LENGTH(str)`. Returning `0` explicitly denotes "Not Found". Note that if either argument is `NULL`, `LOCATE()` returns `NULL`.

```sql
SELECT 
    LOCATE('target', 'search haystack') AS not_found_pos,
    LOCATE('hay', 'search haystack') AS found_pos;
```

```rust
+---------------+-----------+
| not_found_pos | found_pos |
+---------------+-----------+
|             0 |         8 |
+---------------+-----------+
```

---

### Question 18: How does `LOCATE()` support offset-based searching, and how does it compare to `INSTR()`?

#### Direct Answer
`LOCATE(needle, haystack, pos)` begins scanning `haystack` starting at position `pos`. This allows finding secondary or tertiary occurrences of a character (such as the second slash in a URL), which `INSTR()` cannot do directly without substringing.

#### Detailed Technical Explanation
```sql
SET @url = 'https://example.com/api/v1/users';
-- Find position of first '/' after 'https://'
SELECT LOCATE('/', @url, 9) AS first_path_slash;
```

```rust
+------------------+
| first_path_slash |
+------------------+
|               20 |
+------------------+
```

---

### Question 19: How does `REPLACE()` handle substring replacement, and is it case-sensitive or case-insensitive by default?

#### Direct Answer
`REPLACE(str, from_str, to_str)` replaces all occurrences of `from_str` with `to_str`. Matching follows the collation of the input string; under default `utf8mb4_0900_ai_ci`, replacement is case-insensitive.

#### Detailed Technical Explanation
If the input string has a case-insensitive collation, `REPLACE('Cat cat CAT', 'cat', 'dog')` replaces all three variants with `'dog'`. If exact case sensitivity is required, cast the expression to a binary collation:
```sql
SELECT REPLACE('Cat cat CAT' COLLATE utf8mb4_bin, 'cat', 'dog') AS case_sensitive_replace;
```

```rust
+------------------------+
| case_sensitive_replace |
+------------------------+
| Cat dog CAT            |
+------------------------+
```

---

### Question 20: When should you use `REPLACE()` versus `REGEXP_REPLACE()` in MySQL 8.4?

#### Direct Answer
Use `REPLACE()` for static, literal substring substitutions because it has negligible CPU overhead (`O(N)` string scan). Use `REGEXP_REPLACE()` when the search pattern requires regular expressions, character classes (`[:digit:]`), or variable whitespace matching.

#### Detailed Technical Explanation
`REGEXP_REPLACE()` uses the ICU (International Components for Unicode) regex engine. Parsing and executing the regex nondeterministic finite automaton (NFA) incurs significant CPU overhead compared to the Boyer-Moore or simple substring matching used in `REPLACE()`.

---

### Question 21: What is the difference between `TRIM()`, `LTRIM()`, and `RTRIM()`?

#### Direct Answer
`LTRIM()` removes only leading spaces, `RTRIM()` removes only trailing spaces, and `TRIM()` removes both leading and trailing spaces (or optionally specified characters).

#### Detailed Technical Explanation
`LTRIM()` and `RTRIM()` only strip ASCII space characters (`0x20`). `TRIM()` supports custom removal strings:
```sql
SELECT 
    LTRIM('   data   ') AS l_trimmed,
    RTRIM('   data   ') AS r_trimmed,
    TRIM('   data   ') AS b_trimmed;
```

```rust
+-----------+-----------+-----------+
| l_trimmed | r_trimmed | b_trimmed |
+-----------+-----------+-----------+
| data      |    data   | data      |
+-----------+-----------+-----------+
```

---

### Question 22: How do you remove arbitrary leading or trailing non-whitespace characters using `TRIM()`?

#### Direct Answer
Use the syntax: `TRIM({BOTH | LEADING | TRAILING} 'char_to_strip' FROM column_name)`.

#### Detailed Technical Explanation
```sql
SELECT 
    TRIM(BOTH '/' FROM '/api/v1/endpoints/') AS clean_route,
    TRIM(LEADING '0' FROM '000049201') AS unpadded_id;
```

```rust
+------------------+-------------+
| clean_route      | unpadded_id |
+------------------+-------------+
| api/v1/endpoints | 49201       |
+------------------+-------------+
```

---

### Question 23: What are `LPAD()` and `RPAD()`, and what happens if the target padding length is smaller than the original string length?

#### Direct Answer
`LPAD(str, len, pad)` and `RPAD(str, len, pad)` pad strings to the left or right until they reach `len` characters. If the original string is longer than `len`, the string is silently truncated to fit `len`.

#### Detailed Technical Explanation
```sql
SELECT 
    LPAD('7', 4, '0') AS padded_small,
    LPAD('123456', 4, '0') AS truncated_large;
```

```rust
+--------------+-----------------+
| padded_small | truncated_large |
+--------------+-----------------+
| 0007         | 1234            |
+--------------+-----------------+
```
Because truncation silently discards data, always validate that `len >= CHAR_LENGTH(str)` before padding critical business identifiers.

---

### Question 24: How do `UPPER()` and `LOWER()` interact with language-specific character sets (e.g., German sharp S `ß` or Turkish dotted `i`)?

#### Direct Answer
`UPPER()` and `LOWER()` rely on the active Unicode collation rules. In standard `utf8mb4_0900_ai_ci`, case mappings follow Unicode 9.0 casing algorithms (e.g., German `ß` becomes `SS` in uppercase).

#### Detailed Technical Explanation
In Turkish, uppercase of `'i'` is `'İ'` (dotted capital I) and lowercase of `'I'` is `'ı'` (dotless small i). MySQL provides specific collations (e.g., `utf8mb4_tr_0900_ai_ci`) to enforce regional linguistic rules accurately.

---

### Question 25: How do you construct fixed-width reports or padded numeric IDs in pure SQL?

#### Direct Answer
Combine `LPAD()` for right-aligned numbers or zero-padded codes, `RPAD()` for left-aligned text strings, and `FORMAT()` for formatted currency amounts.

#### Detailed Technical Explanation
```sql
SELECT 
    CONCAT(
        RPAD(last_name, 12, ' '),
        ' | ',
        LPAD(FORMAT(salary, 2), 12, ' ')
    ) AS formatted_line
FROM employees
LIMIT 3;
```

```rust
+-------------------------------+
| formatted_line                |
+-------------------------------+
| Doe          |     95,000.00  |
| Smith        |     82,000.00  |
| Taylor       |    105,000.00  |
+-------------------------------+
```

---

### Question 26: How does MySQL evaluate the equality `'admin' = 'Admin'` by default under `utf8mb4_0900_ai_ci`?

#### Direct Answer
It evaluates to `TRUE` (`1`). The `_ai_ci` suffix indicates "Accent-Insensitive" and "Case-Insensitive".

#### Detailed Technical Explanation
During evaluation, the collation weight engine maps `'a'` and `'A'` to the exact same sort key weight. Therefore, equality checks evaluate to true, and unique indexes on `VARCHAR` columns with this collation prevent inserting `'Admin'` if `'admin'` already exists.

---

### Question 27: How can you force a strictly binary, case-sensitive string comparison in a query without altering the table schema?

#### Direct Answer
Append `COLLATE utf8mb4_bin` (or `COLLATE utf8mb4_0900_as_cs`) to one of the comparison operands in the `WHERE` clause.

#### Detailed Technical Explanation
```sql
SELECT * FROM employees 
WHERE last_name COLLATE utf8mb4_bin = 'smith';
-- Returns 0 rows if stored value is 'Smith'.
```
Under `utf8mb4_bin`, comparison evaluates the raw code point byte values directly without case folding.

---

### Question 28: What is `STRCMP()`, and what do its return values `0`, `1`, and `-1` represent?

#### Direct Answer
`STRCMP(str1, str2)` compares two strings according to the active collation:
- Returns `0` if `str1` and `str2` are identical.
- Returns `-1` if `str1` sorts before `str2`.
- Returns `1` if `str1` sorts after `str2`.
- Returns `NULL` if either argument is `NULL`.

#### Detailed Technical Explanation
```sql
SELECT 
    STRCMP('apple', 'banana') AS cmp_less,
    STRCMP('banana', 'apple') AS cmp_greater,
    STRCMP('apple', 'apple') AS cmp_equal;
```

```rust
+----------+-------------+-----------+
| cmp_less | cmp_greater | cmp_equal |
+----------+-------------+-----------+
|       -1 |           1 |         0 |
+----------+-------------+-----------+
```

---

### Question 29: How does MySQL distinguish between an empty string `''` and `NULL` in storage, indexing, and aggregations like `COUNT(col)`?

#### Direct Answer
An empty string `''` is an actual, instantiated string value of length 0. It is indexed in B+trees and counted by `COUNT(col)`. `NULL` denotes the absence of any value, requires a bit in the record's null-byte header, and is skipped by `COUNT(col)`.

#### Detailed Technical Explanation
| Metric | Empty String `''` | `NULL` |
| :--- | :--- | :--- |
| `LENGTH()` | `0` | `NULL` |
| `IS NULL` | `FALSE` | `TRUE` |
| `COUNT(col)` | Included in count | Excluded from count |
| Comparison (`= ''`) | Evaluates to `TRUE` | Evaluates to `UNKNOWN` |
| B+Tree Key Storage | Key exists at lowest range | Tracked in record header null bitmap |

---

### Question 30: How do you handle and clean user input that contains only whitespace, converting it safely to `NULL`?

#### Direct Answer
Use `NULLIF(TRIM(input_column), '')`. `TRIM()` strips all leading and trailing whitespace; if the resulting string is empty, `NULLIF()` converts it to `NULL`.

#### Detailed Technical Explanation
```sql
SELECT 
    raw_text,
    NULLIF(TRIM(raw_text), '') AS sanitized_null
FROM (
    SELECT '   ' AS raw_text UNION ALL 
    SELECT '  Valid Value  ' UNION ALL 
    SELECT ''
) AS data;
```

```rust
+-----------------+----------------+
| raw_text        | sanitized_null |
+-----------------+----------------+
|                 | NULL           |
|   Valid Value   | Valid Value    |
|                 | NULL           |
+-----------------+----------------+
```
This pattern is critical in ETL pipelines and ingestion triggers to prevent empty whitespace strings from cluttering database indexes.
