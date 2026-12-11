# **Topic 22: Common Table Expressions (CTEs) — Interview Questions**

## **1. Fundamentals and Syntax of CTEs**
1. What is a Common Table Expression (CTE) in MySQL, and how does it differ fundamentally from a derived table (inline subquery)?
2. In which version of MySQL was native support for Common Table Expressions introduced, and what ANSI SQL standard defines them?
3. What is the syntax of the `WITH` clause, and what are the rules regarding specifying optional explicit column aliases?
4. What is the scope and lifetime of a CTE defined within a statement? Can a CTE be queried in subsequent distinct SQL statements?
5. How can multiple CTEs be defined in a single query, and what rules govern dependencies and ordering between them?
6. Can a Common Table Expression be used with data manipulation statements (`INSERT`, `UPDATE`, `DELETE`), or is it restricted strictly to `SELECT`?
7. What happens if a column name specified in the CTE column list does not match the arity (column count) of the inner query?

## **2. Optimizer Strategies and Performance Mechanics**
8. How does the MySQL Cost-Based Optimizer (CBO) process Common Table Expressions? What is the difference between derived table merging and materialization?
9. Under what architectural conditions will the MySQL optimizer choose to materialize a CTE rather than merge it into the outer query?
10. Which storage engine and memory parameters govern the materialization of CTEs in MySQL 8.4 (e.g., `TempTable`, `temptable_max_ram`)?
11. Does MySQL 8.4 support CTE materialization hints (such as `/*+ MERGE() */` and `/*+ NO_MERGE() */`), and how do they impact execution plans?
12. How does referencing the same non-recursive CTE multiple times in a single query perform compared to repeating the identical subquery multiple times?
13. Can an index on an underlying physical base table be utilized through a Common Table Expression? Explain condition pushdown in CTEs.

## **3. Recursive Common Table Expressions**
14. What is a Recursive CTE, and what specific keyword must be added to the `WITH` clause to enable self-referencing iteration?
15. What are the two core structural query blocks of a recursive CTE, and how are they combined?
16. Explain the operational role of the "Anchor Member" in a recursive CTE. Can a recursive CTE contain multiple anchor members?
17. Explain the operational role of the "Recursive Member" in a recursive CTE. How does it reference intermediate results?
18. Detail step-by-step how the MySQL engine iteratively evaluates a recursive CTE using its internal working buffer and accumulator.
19. Why is `UNION ALL` typically preferred over `UNION` (or `UNION DISTINCT`) in recursive CTEs, and in what specific scenario would `UNION DISTINCT` be necessary?
20. What system variables guard against infinite runaway loops in recursive CTEs, and what are their default values in MySQL 8.4?
21. What error code is raised when a recursive query exceeds `@@cte_max_recursion_depth`, and how can it be mitigated dynamically?

## **4. Hierarchical, Tree, and Graph Modeling**
22. How do you traverse a classic adjacency list model (e.g., `employees` with `manager_id`) from root leadership down to front-line employees using a recursive CTE?
23. How do you generate an indented visual organizational hierarchy (e.g., using indentation spaces and `REPEAT()`) within a recursive query?
24. How do you track the full ancestral path or lineage string (e.g., `'Arthur -> Charles -> Danielle'`) during a hierarchical tree traversal?
25. Why is explicit column casting (`CAST(col AS CHAR(N))`) strictly mandatory in the anchor member when constructing dynamic path strings?
26. How do you perform a bottom-up hierarchical traversal (e.g., tracing from an individual contributor up through supervisors to the executive)?
27. How can recursive CTEs be applied to graph traversal, such as finding all transitive prerequisites or multi-hop network connections?
28. How do you implement cycle detection within a recursive CTE to prevent infinite loops when traversing graphs that contain circular references?

## **5. Engine Limitations, Syntactic Restrictions & Advanced Patterns**
29. What SQL operations and clauses are strictly prohibited inside the recursive member of a recursive CTE in MySQL 8.4?
30. How can a recursive CTE be used to generate a contiguous sequence of dates (a date dimension or calendar spine) to identify missing gaps in operational logs?
