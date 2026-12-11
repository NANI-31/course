# **Topic 26: MySQL Full-Text Search and Features — Interview Questions**

## **1. Inverted Index Architecture & Fundamentals**
1. What is an Inverted Index, and how does its physical data structure differ from a standard B+ Tree index?
2. Which storage engines in MySQL 8.4 support Full-Text (`FULLTEXT`) indexing?
3. Which SQL data types (`CHAR`, `VARCHAR`, `TEXT`) can be indexed using `FULLTEXT`?
4. How does InnoDB physically organize full-text auxiliary index tables inside the tablespace?
5. What is the fundamental operational difference between `LIKE '%keyword%'` and `MATCH(...) AGAINST(...)`?

## **2. Natural Language Search Mode**
6. What is the default search mode in MySQL Full-Text Search, and how does Natural Language Mode evaluate queries?
7. Explain the relevance score calculation in Natural Language Search. What factors influence relevance?
8. Why does a search term that appears in more than 50% of rows in a MyISAM table return zero results (50% threshold rule)? Does this apply to InnoDB?
9. How do you sort query results by full-text relevance score in descending order?
10. What happens if a search query contains words shorter than `innodb_ft_min_token_size` in Natural Language Mode?

## **3. Boolean Mode Search & Operators**
11. How do you enable Boolean Mode in Full-Text Search (`IN BOOLEAN MODE`)?
12. Explain the meaning of the leading plus operator (`+`) and minus operator (`-`) in Boolean Mode search strings.
13. How does the wildcard asterisk operator (`*`) function in Boolean Mode (e.g. `'comput*'`)?
14. What are the weight adjustment operators (`>` and `<`) in Boolean Mode search expressions?
15. How do you perform exact phrase searches using double quotation marks (`""`) in Boolean Mode?
16. Does the 50% threshold rule apply when searching in Boolean Mode?

## **4. Query Expansion & Linguistic Features**
17. What is Query Expansion Mode (`WITH QUERY EXPANSION`), and how does its two-phase search mechanism work?
18. When is Query Expansion beneficial, and what are its risks regarding search result relevance?
19. What is a Stopword, and how does MySQL filter common words during full-text index tokenization?
20. How do you inspect or customize the active InnoDB full-text stopword list using `innodb_ft_server_stopword_table`?
21. What system variables control minimum and maximum indexed token lengths (`innodb_ft_min_token_size` and `innodb_ft_max_token_size`)?

## **5. CJK Full-Text Search & N-gram Parsers**
22. Why do standard whitespace tokenizers fail on East Asian languages (Chinese, Japanese, Korean - CJK)?
23. What is the N-gram full-text parser in MySQL 8.4, and how does it segment contiguous CJK character streams?
24. How do you create a full-text index specifying the N-gram parser (`WITH PARSER ngram`)?
25. What system variable controls the segment length of the N-gram parser (`ngram_token_size`)?

## **6. Performance, Tuning, and Architectural Trade-offs**
26. What is the InnoDB Full-Text Index Cache (`innodb_ft_cache_size`), and how are token insertions committed to disk?
27. What command optimizes and defragments an InnoDB full-text index (`OPTIMIZE TABLE` / `innodb_optimize_fulltext_only`)?
28. How does full-text indexing impact DML (`INSERT`, `UPDATE`, `DELETE`) write performance?
29. When should a database architect use MySQL Full-Text Search versus an external dedicated search engine (Elasticsearch, OpenSearch, Meilisearch)?
30. How do you combine a `MATCH(...) AGAINST(...)` full-text search with traditional relational filtering and joins efficiently?
