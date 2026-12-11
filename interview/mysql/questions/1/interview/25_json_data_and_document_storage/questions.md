# **Topic 25: MySQL JSON Data and Document Storage — Interview Questions**

## **1. JSON Data Type & Binary Storage Format**
1. What is the native `JSON` data type in MySQL 8.4, and how does it fundamentally differ from storing JSON text in `VARCHAR` or `LONGTEXT` columns?
2. What internal binary storage format does MySQL use for JSON documents, and how does it enable `O(1)` element lookup?
3. How does MySQL validate JSON document integrity on `INSERT` and `UPDATE`?
4. What is the maximum storage size of a single JSON document in MySQL 8.4?
5. How does MySQL handle whitespace, formatting, and duplicate dictionary keys in JSON documents during insertion?

## **2. JSON Extraction and Path Syntax**
6. Explain MySQL JSON path syntax (`$`, `$.key`, `$[0]`, `$.*`, `$**`).
7. What is the operational difference between the JSON extraction operator (`->`) and the unquoting extraction operator (`->>`)?
8. What is the equivalent function syntax for `doc->'$.name'` and `doc->>'$.name'`?
9. How do you handle non-existent keys or null values when querying JSON documents using path expressions?
10. How does `JSON_VALUE()` extract scalar values with explicit data type conversion?

## **3. JSON Construction and Mutation Functions**
11. Compare and contrast `JSON_SET()`, `JSON_INSERT()`, and `JSON_REPLACE()`.
12. How does `JSON_REMOVE()` delete specific keys or array indices from a document?
13. How do you construct JSON objects and arrays programmatically using `JSON_OBJECT()` and `JSON_ARRAY()`?
14. What are `JSON_ARRAYAGG()` and `JSON_OBJECTAGG()`, and how do they aggregate relational rows into nested JSON documents?
15. What is Partial In-Place JSON Updates in MySQL 8.4, and what storage engine conditions are required to avoid rewriting entire documents?

## **4. Relational Projection with `JSON_TABLE()`**
16. What is the `JSON_TABLE()` function, and how does it transform semi-structured JSON arrays into tabular relational rows?
17. Explain the syntax components of `JSON_TABLE()` (`COLUMNS`, `FOR ORDINALITY`, `PATH`, `ON EMPTY`, `ON ERROR`).
18. How do you join a relational table with its own nested JSON array using `JSON_TABLE()` and `CROSS JOIN`?
19. How does `FOR ORDINALITY` generate automatic 1-based row numbers for JSON array elements?
20. In what performance scenarios is `JSON_TABLE()` preferred over calling multiple scalar `JSON_EXTRACT()` functions?

## **5. Indexing JSON Documents: Generated Columns vs. Multi-Valued Indexes**
21. Why can a native `JSON` column NOT be indexed directly with a standard B-tree index?
22. How do you index a scalar JSON attribute using a **Generated (Virtual) Column**?
23. What is a **Multi-Valued Index** in MySQL 8.0/8.4, and how does it index JSON arrays directly?
24. Which JSON predicate operators (`MEMBER OF()`, `JSON_CONTAINS()`, `JSON_OVERLAPS()`) can utilize Multi-Valued Indexes?
25. How do you verify via `EXPLAIN` that a query on a JSON array is utilizing a Multi-Valued Index?

## **6. Performance, Document Store, and Architecture Trade-offs**
26. When should a database architect choose native JSON document columns over traditional normalized relational tables?
27. What are the write amplification and buffer pool storage overhead penalties of storing wide JSON documents?
28. What is the MySQL Document Store (X DevAPI and X Protocol), and how does it provide NoSQL document-store capabilities inside MySQL?
29. How does schema validation with JSON Schema (`JSON_SCHEMA_VALID()` and `JSON_SCHEMA_VALIDATION_REPORT()`) enforce document integrity?
30. What are the common anti-patterns when querying JSON columns in high-throughput OLTP systems?
