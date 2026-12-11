# MySQL Technical Interview Preparation: Questions Suite (Questions Only)

> **Target Engineering Level**: Junior (L3) and Mid-Level (L4) Database Engineers, Backend Developers, and Data Engineers  
> **Structure & Purpose**: Modeled directly on the curated `DBMS/*.txt` question catalogs. Contains clean, numbered question prompts organized by subtopic without answers (ideal for self-testing, flashcard quizzes, and technical interviews).  
> **Answers Companion**: Complete direct answers, explanations, and `course_db` verified queries are available in [d:\Data\Github\course\mysql\interview_answers/](file:///d:/Data/Github/course/mysql/interview_answers/README.md).

---

## 1. Dual Folder Directory Architecture

```rust
d:\Data\Github\course\mysql\
├── interview/                        # QUESTIONS ONLY (Clean numbered lists by subtopic)
│   ├── README.md                     # Master Questions Index
│   ├── 01_intro_and_relational_foundations/
│   │   └── questions.md              # Numbered questions grouped by subtopics
│   └── ... (39 topic folders)
│
└── interview_answers/                # ANSWERS & EXPLANATIONS (Direct answer + context)
    ├── README.md                     # Master Answers Index
    ├── 01_intro_and_relational_foundations/
    │   └── answers.md                # Direct spoken answer + in-depth explanation per question
    └── ... (39 topic folders)
```

---

## 2. Topic Architecture & Roadmap (39 Topics across Phases 1–6)

This repository contains an end-to-end technical interview preparation system covering 39 relational database topics across Phases 1 through 6. Each topic is organized into its own dedicated subfolder under `d:\Data\Github\course\mysql\interview/`:

| Topic # | Topic Name | Source Phase & Folder | Target Directory | Status |
| :--- | :--- | :--- | :--- | :--- |
| **01** | **Introduction to MySQL & Relational Foundations** | Phase 1, Folder 1 | [01_intro_and_relational_foundations/](file:///d:/Data/Github/course/mysql/interview/01_intro_and_relational_foundations/questions.md) | Complete (Verified 100%) |
| **02** | **Installing and Configuring MySQL** | Phase 1, Folder 2 | [02_installation_and_configuration/](file:///d:/Data/Github/course/mysql/interview/02_installation_and_configuration/questions.md) | Complete (Verified 100%) |
| **03** | **MySQL Architecture & Query Processing** | Phase 1, Folder 3 | [03_architecture_and_query_processing/](file:///d:/Data/Github/course/mysql/interview/03_architecture_and_query_processing/questions.md) | Complete (Verified 100%) |
| **04** | **Database Management and Collations** | Phase 1, Folder 4 | [04_database_management_and_collations/](file:///d:/Data/Github/course/mysql/interview/04_database_management_and_collations/questions.md) | Complete (Verified 100%) |
| **05** | **MySQL Data Types (Numeric, String, Temporal)** | Phase 1, Folder 5 | [05_mysql_data_types/](file:///d:/Data/Github/course/mysql/interview/05_mysql_data_types/questions.md) | Complete (Verified 100%) |
| **06** | **Table Creation and DDL Management** | Phase 1, Folder 6 | [06_table_creation_and_ddl/](file:///d:/Data/Github/course/mysql/interview/06_table_creation_and_ddl/questions.md) | Complete (Verified 100%) |
| **07** | **Relational Database Design and ER Modeling** | Phase 2, Folder 7 | [07_relational_database_design/](file:///d:/Data/Github/course/mysql/interview/07_relational_database_design/questions.md) | Complete (Verified 100%) |
| **08** | **Database Normalization (1NF to BCNF) & Integrity** | Phase 2, Folder 8 | [08_normalization_and_integrity/](file:///d:/Data/Github/course/mysql/interview/08_normalization_and_integrity/questions.md) | Complete (Verified 100%) |
| **09** | **Inserting Data and Upsert Operations (ON DUPLICATE KEY)** | Phase 2, Folder 9 | [09_insert_and_upsert_operations/](file:///d:/Data/Github/course/mysql/interview/09_insert_and_upsert_operations/questions.md) | Complete (Verified 100%) |
| **10** | **Querying Data with SELECT** | Phase 2, Folder 10 | [10_select_querying_mechanics/](file:///d:/Data/Github/course/mysql/interview/10_select_querying_mechanics/questions.md) | Complete (Verified 100%) |
| **11** | **Modifying and Deleting Data (UPDATE, DELETE, TRUNCATE)** | Phase 2, Folder 11 | [11_modifying_and_deleting_data/](file:///d:/Data/Github/course/mysql/interview/11_modifying_and_deleting_data/questions.md) | Complete (Verified 100%) |
| **12** | **Sorting, Limiting, and Pagination (ORDER BY, OFFSET)** | Phase 2, Folder 12 | [12_sorting_limiting_pagination/](file:///d:/Data/Github/course/mysql/interview/12_sorting_limiting_pagination/questions.md) | Complete (Verified 100%) |
| **13** | **String Functions and Text Processing** | Phase 3, Folder 13 | [13_string_functions_text_processing/](file:///d:/Data/Github/course/mysql/interview/13_string_functions_text_processing/questions.md) | Complete (Verified 100%) |
| **14** | **Mathematical and Numeric Functions** | Phase 3, Folder 14 | [14_mathematical_numeric_functions/](file:///d:/Data/Github/course/mysql/interview/14_mathematical_numeric_functions/questions.md) | Complete (Verified 100%) |
| **15** | **Date and Time Functions** | Phase 3, Folder 15 | [15_date_time_functions/](file:///d:/Data/Github/course/mysql/interview/15_date_time_functions/questions.md) | Complete (Verified 100%) |
| **16** | **NULL Handling and Three-Valued Logic** | Phase 3, Folder 16 | [16_null_handling_three_valued_logic/](file:///d:/Data/Github/course/mysql/interview/16_null_handling_three_valued_logic/questions.md) | Complete (Verified 100%) |
| **17** | **Conditional Logic and CASE Expressions** | Phase 3, Folder 17 | [17_conditional_logic_case_expressions/](file:///d:/Data/Github/course/mysql/interview/17_conditional_logic_case_expressions/questions.md) | Complete (Verified 100%) |
| **18** | **Data Aggregation and Grouping (GROUP BY, HAVING)** | Phase 3, Folder 18 | [18_data_aggregation_and_grouping/](file:///d:/Data/Github/course/mysql/interview/18_data_aggregation_and_grouping/questions.md) | Complete (Verified 100%) |
| **19** | **MySQL JOIN Operations (INNER, LEFT, RIGHT, FULL, Cross)** | Phase 4, Folder 19 | [19_mysql_join_operations/](file:///d:/Data/Github/course/mysql/interview/19_mysql_join_operations/questions.md) | Complete (Verified 100%) |
| **20** | **Set Operations (UNION, UNION ALL, INTERSECT, EXCEPT)** | Phase 4, Folder 20 | [20_set_operations/](file:///d:/Data/Github/course/mysql/interview/20_set_operations/questions.md) | Complete (Verified 100%) |
| **21** | **Subqueries (Scalar, Multi-Row, Correlated, EXISTS)** | Phase 4, Folder 21 | [21_subqueries_scalar_and_multi_row/](file:///d:/Data/Github/course/mysql/interview/21_subqueries_scalar_and_multi_row/questions.md) | Complete (Verified 100%) |
| **22** | **Common Table Expressions (CTEs) & Recursive CTEs** | Phase 4, Folder 22 | [22_common_table_expressions_ctes/](file:///d:/Data/Github/course/mysql/interview/22_common_table_expressions_ctes/questions.md) | Complete (Verified 100%) |
| **23** | **MySQL Views and Security Viewports** | Phase 4, Folder 23 | [23_mysql_views_and_materialization/](file:///d:/Data/Github/course/mysql/interview/23_mysql_views_and_materialization/questions.md) | Complete (Verified 100%) |
| **24** | **Window Functions and Analytics (OVER, PARTITION, Window Frames)** | Phase 4, Folder 24 | [24_window_functions_and_analytics/](file:///d:/Data/Github/course/mysql/interview/24_window_functions_and_analytics/questions.md) | Complete (Verified 100%) |
| **25** | **Working with JSON Data & Document Functions** | Phase 4, Folder 25 | [25_json_data_and_document_storage/](file:///d:/Data/Github/course/mysql/interview/25_json_data_and_document_storage/questions.md) | Complete (Verified 100%) |
| **26** | **Full-Text Search and Advanced Table Features** | Phase 4, Folder 26 | [26_fulltext_search_and_features/](file:///d:/Data/Github/course/mysql/interview/26_fulltext_search_and_features/questions.md) | Complete (Verified 100%) |
| **27** | **MySQL Transactions and ACID Properties** | Phase 5, Folder 27 | [27_transactions_and_acid_properties/](file:///d:/Data/Github/course/mysql/interview/27_transactions_and_acid_properties/questions.md) | Complete (Verified 100%) |
| **28** | **Concurrency, Locking, and Deadlocks (Row, Table, Metadata Locks)** | Phase 5, Folder 28 | [28_concurrency_locking_and_deadlocks/](file:///d:/Data/Github/course/mysql/interview/28_concurrency_locking_and_deadlocks/questions.md) | Complete (Verified 100%) |
| **29** | **Transaction Isolation Levels and MVCC Internals** | Phase 5, Folder 29 | [29_isolation_levels_and_mvcc/](file:///d:/Data/Github/course/mysql/interview/29_isolation_levels_and_mvcc/questions.md) | Complete (Verified 100%) |
| **30** | **MySQL Stored Procedures (IN, OUT, INOUT, Cursors)** | Phase 5, Folder 30 | [30_mysql_stored_procedures/](file:///d:/Data/Github/course/mysql/interview/30_mysql_stored_procedures/questions.md) | Complete (Verified 100%) |
| **31** | **MySQL Stored Functions (Deterministic, Scalar Routines)** | Phase 5, Folder 31 | [31_mysql_stored_functions/](file:///d:/Data/Github/course/mysql/interview/31_mysql_stored_functions/questions.md) | Complete (Verified 100%) |
| **32** | **Triggers and Scheduled Events** | Phase 5, Folder 32 | [32_triggers_and_scheduled_events/](file:///d:/Data/Github/course/mysql/interview/32_triggers_and_scheduled_events/questions.md) | Complete (Verified 100%) |
| **33** | **Prepared Statements, Dynamic SQL, and Error Handling** | Phase 5, Folder 33 | [33_prepared_statements_dynamic_sql/](file:///d:/Data/Github/course/mysql/interview/33_prepared_statements_dynamic_sql/questions.md) | Complete (Verified 100%) |
| **34** | **MySQL Indexes (B-Tree, Clustered, Composite, Covering)** | Phase 6, Folder 34 | [34_mysql_indexes_and_b_trees/](file:///d:/Data/Github/course/mysql/interview/34_mysql_indexes_and_b_trees/questions.md) | Complete (Verified 100%) |
| **35** | **Query Analysis & Optimization (EXPLAIN, Tree, Buffers)** | Phase 6, Folder 35 | [35_query_analysis_explain_optimize/](file:///d:/Data/Github/course/mysql/interview/35_query_analysis_explain_optimize/questions.md) | Complete (Verified 100%) |
| **36** | **User Management, Privileges, and RBAC** | Phase 6, Folder 36 | [36_user_management_and_rbac/](file:///d:/Data/Github/course/mysql/interview/36_user_management_and_rbac/questions.md) | Complete (Verified 100%) |
| **37** | **Database Security and Hardening (Injection, Auditing)** | Phase 6, Folder 37 | [37_database_security_hardening/](file:///d:/Data/Github/course/mysql/interview/37_database_security_hardening/questions.md) | Complete (Verified 100%) |
| **38** | **Database Migrations and Schema Versioning** | Phase 6, Folder 38 | [38_database_migrations_versioning/](file:///d:/Data/Github/course/mysql/interview/38_database_migrations_versioning/questions.md) | Complete (Verified 100%) |
| **39** | **Data Import, Export, and Utilities (mysqldump, mysqlimport)** | Phase 6, Folder 39 | [39_data_import_export_utilities/](file:///d:/Data/Github/course/mysql/interview/39_data_import_export_utilities/questions.md) | Complete (Verified 100%) |

---

## 3. Question File Structure Per Topic

Each topic folder implements a standalone `questions.md` file designed for clean self-assessment and technical screening:

```rust
<topic_folder>/
└── questions.md                           # 25–40 Curated Technical Questions grouped by Subtopic
```
