# **Topic 26: MySQL Full-Text Search and Features — Interview Answers & Explanations**

---

### **Q1: What is an Inverted Index, and how does its physical data structure differ from a standard B+ Tree index?**
**Direct Answer:**  
A standard B+ Tree index maps whole column values to row pointers, ordering keys linearly. An **Inverted Index** breaks text columns into individual words (tokens) and maps each distinct word to a list of document IDs and character positions where that word appears (called a **Posting List**). When a user searches for words, MySQL queries the inverted index token dictionary directly, instantly finding all matching row IDs in `O(1)` or `O(log T)` time without scanning text columns.

**Detailed Technical Explanation:**  
Instead of scanning 1,000,000 text articles character-by-character, MySQL looks up the word `'database'` in the inverted index, which immediately yields the exact list of document IDs: `[12, 45, 108, 592]`.

---

### **Q2: Which storage engines in MySQL 8.4 support Full-Text (`FULLTEXT`) indexing?**
**Direct Answer:**  
In MySQL 8.4, Full-Text indexing is supported by **InnoDB** (the default storage engine) and **MyISAM**. InnoDB's implementation is fully transactional, crash-safe, and supports multi-version concurrency control (MVCC).

**Detailed Technical Explanation:**  
Prior to MySQL 5.6, full-text indexes were restricted strictly to MyISAM. Today, InnoDB's full-text search engine provides superior caching, transaction isolation, and crash recovery, rendering MyISAM obsolete.

---

### **Q3: Which SQL data types (`CHAR`, `VARCHAR`, `TEXT`) can be indexed using `FULLTEXT`?**
**Direct Answer:**  
`FULLTEXT` indexes can be created on character-based string columns: **`CHAR`**, **`VARCHAR`**, and all variations of **`TEXT`** (`TINYTEXT`, `TEXT`, `MEDIUMTEXT`, `LONGTEXT`). A single `FULLTEXT` index can span a single column or multiple text columns simultaneously.

**Detailed Technical Explanation:**  
```sql
-- Multi-column Full-Text Index:
CREATE FULLTEXT INDEX ft_project_search ON course_db.projects (project_name, description);
```
Multi-column full-text indexes allow queries to search across both title and description in a single operation.

---

### **Q4: How does InnoDB physically organize full-text auxiliary index tables inside the tablespace?**
**Direct Answer:**  
InnoDB organizes each full-text index into **6 pairs of auxiliary internal index tables** partitioned alphabetically by token prefix (e.g. `FTS_..._INDEX_1` through `INDEX_6`), plus auxiliary tables for deleted documents (`FTS_..._DELETED`), document IDs (`FTS_..._DOC_ID`), and config metadata. When rows are inserted, tokens are routed to the matching auxiliary table based on the token's initial character.

**Detailed Technical Explanation:**  
To inspect these auxiliary tables, query `information_schema.innodb_ft_index_table` after enabling `SET GLOBAL innodb_ft_aux_table = 'course_db/projects'`.

---

### **Q5: What is the fundamental operational difference between `LIKE '%keyword%'` and `MATCH(...) AGAINST(...)`?**
**Direct Answer:**  
- **`LIKE '%keyword%'`**: Forces a **Full Table Scan (`type: ALL`)**. The engine reads every single record, scans every byte of text sequentially, and cannot use indexes due to the leading wildcard (`O(N)` linear cost).
- **`MATCH(...) AGAINST(...)`**: Uses the **Inverted Index (`type: fulltext`)**. The engine looks up `'keyword'` in the token dictionary and retrieves matching row IDs in logarithmic time (`O(log T)`), completely bypassing non-matching records.

**Detailed Technical Explanation:**  
On a table with 1,000,000 rows, `LIKE '%database%'` can take 15 to 30 seconds; `MATCH(...) AGAINST('database')` takes less than 2 milliseconds.

---

### **Q6: What is the default search mode in MySQL Full-Text Search, and how does Natural Language Mode evaluate queries?**
**Direct Answer:**  
The default search mode is **Natural Language Mode (`IN NATURAL LANGUAGE MODE`)**. It treats the search string as a human language phrase, strips punctuation, tokenizes words, filters out common stopwords, and evaluates matching rows based on a statistical **Relevance Score**.

**Detailed Technical Explanation:**  
```sql
SELECT project_id, project_name, 
       MATCH(description) AGAINST('relational database' IN NATURAL LANGUAGE MODE) AS score
FROM course_db.projects
WHERE MATCH(description) AGAINST('relational database' IN NATURAL LANGUAGE MODE);
```

---

### **Q7: Explain the relevance score calculation in Natural Language Search. What factors influence relevance?**
**Direct Answer:**  
MySQL calculates relevance using an algorithm based on **TF-IDF (Term Frequency - Inverse Document Frequency)**:
1. **Term Frequency (TF)**: How many times the search term appears in the specific document (more appearances = higher score).
2. **Inverse Document Frequency (IDF)**: How rare the term is across the entire table (rarer words in the collection = higher score).
3. **Document Length**: Shorter documents containing the term score higher than longer documents containing the term.

**Detailed Technical Explanation:**  
A document containing a rare technical word 3 times in a 50-word abstract receives a vastly higher relevance score than a 5,000-word article mentioning the word once.

---

### **Q8: Why does a search term that appears in more than 50% of rows in a MyISAM table return zero results (50% threshold rule)? Does this apply to InnoDB?**
**Direct Answer:**  
In MyISAM natural language search, the 50% threshold rule states that if a word appears in more than 50% of all rows in the table, it is treated as a stopword and returns **zero results** (the rationale being that ubiquitous words carry no discriminative value). **This rule does NOT apply to InnoDB.** In InnoDB, words appearing in >50% of rows still match and return results (though with lower relevance scores).

**Detailed Technical Explanation:**  
The 50% rule is also completely bypassed in **Boolean Mode** across both engines.

---

### **Q9: How do you sort query results by full-text relevance score in descending order?**
**Direct Answer:**  
Include the identical `MATCH(...) AGAINST(...)` expression in the `SELECT` list as an alias, and place that alias in the `ORDER BY ... DESC` clause:
```sql
SELECT project_id, project_name,
       MATCH(description) AGAINST('cloud database' IN NATURAL LANGUAGE MODE) AS relevance
FROM course_db.projects
WHERE MATCH(description) AGAINST('cloud database' IN NATURAL LANGUAGE MODE)
ORDER BY relevance DESC;
```

**Detailed Technical Explanation:**  
The MySQL optimizer recognizes that the `MATCH` expression in `SELECT` matches the `MATCH` expression in `WHERE` verbatim and calculates the relevance score in a single evaluation pass.

---

### **Q10: What happens if a search query contains words shorter than `innodb_ft_min_token_size` in Natural Language Mode?**
**Direct Answer:**  
Words shorter than the minimum token size are **silently ignored by the tokenizer**. If the entire search query consists only of words shorter than `innodb_ft_min_token_size` (default is 3 characters for InnoDB), the search returns **zero results**.

**Detailed Technical Explanation:**  
For example, searching for `'AI'` or `'DB'` with a default token size of 3 will return 0 rows. To index 2-character words, DBAs must set `innodb_ft_min_token_size = 2` in `my.cnf` and rebuild the full-text index.

---

### **Q11: How do you enable Boolean Mode in Full-Text Search (`IN BOOLEAN MODE`)?**
**Direct Answer:**  
Append **`IN BOOLEAN MODE`** inside the `AGAINST()` clause:
```sql
SELECT * FROM course_db.projects 
WHERE MATCH(description) AGAINST('+database -cloud' IN BOOLEAN MODE);
```

**Detailed Technical Explanation:**  
Boolean Mode allows complex query operators (`+`, `-`, `*`, `""`, `>`, `<`), does not enforce the 50% threshold rule, and allows searching without strictly requiring a `FULLTEXT` index (though having an index makes it orders of magnitude faster).

---

### **Q12: Explain the meaning of the leading plus operator (`+`) and minus operator (`-`) in Boolean Mode search strings.**
**Direct Answer:**  
- **`+word` (Mandatory)**: The word **MUST be present** in every matching row.
- **`-word` (Forbidden)**: The word **MUST NOT be present** in any matching row.
If a word has neither operator, it is optional; rows containing it receive higher relevance, but rows lacking it are still returned if other mandatory terms match.

**Detailed Technical Explanation:**  
`AGAINST('+mysql +security -legacy' IN BOOLEAN MODE)` matches rows that contain both `mysql` and `security`, while strictly excluding any row that mentions `legacy`.

---

### **Q13: How does the wildcard asterisk operator (`*`) function in Boolean Mode (e.g. `'comput*'`)?**
**Direct Answer:**  
The asterisk (`*`) acts as a **truncation (prefix) wildcard operator**. When appended to a word root (`'comput*'`), it matches any token that begins with that prefix (e.g. `compute`, `computer`, `computing`, `computation`).

**Detailed Technical Explanation:**  
Crucially, in MySQL full-text search, the asterisk can be placed **strictly at the end of a word**, never at the beginning (`*term` is invalid).

---

### **Q14: What are the weight adjustment operators (`>` and `<`) in Boolean Mode search expressions?**
**Direct Answer:**  
- **`>word`**: Increases the word's contribution to the row's relevance score.
- **`<word`**: Decreases the word's contribution to the row's relevance score without excluding the row entirely.

**Detailed Technical Explanation:**  
`AGAINST('+database >oracle <mysql' IN BOOLEAN MODE)` finds rows containing `database`. If the row also mentions `oracle`, its score is boosted; if it mentions `mysql`, its score is penalized, but not excluded.

---

### **Q15: How do you perform exact phrase searches using double quotation marks (`""`) in Boolean Mode?**
**Direct Answer:**  
Enclose the phrase in double quotation marks:
```sql
SELECT * FROM course_db.projects 
WHERE MATCH(description) AGAINST('"machine learning pipeline"' IN BOOLEAN MODE);
```
MySQL searches the inverted index for rows where those exact words appear in that **exact sequential order and adjacency**.

**Detailed Technical Explanation:**  
Phrase searching checks the internal position offsets recorded in the inverted index posting lists to verify that word N is followed immediately by word N+1.

---

### **Q16: Does the 50% threshold rule apply when searching in Boolean Mode?**
**Direct Answer:**  
**No.** The 50% threshold rule is **completely disabled** in Boolean Mode across all storage engines. If a word appears in 99% of rows, searching for `+word` in Boolean Mode will successfully return all 99% of matching rows.

**Detailed Technical Explanation:**  
This makes Boolean Mode the standard choice for technical and domain-specific search engines where common keywords must still be queryable.

---

### **Q17: What is Query Expansion Mode (`WITH QUERY EXPANSION`), and how does its two-phase search mechanism work?**
**Direct Answer:**  
Query Expansion (blind relevance feedback) performs a two-pass search:
1. **Pass 1**: Executes a standard natural language search for the query terms.
2. **Pass 2**: Analyzes the top most relevant documents returned in Pass 1, extracts the most prominent auxiliary words from those documents, appends them to the search query, and executes a second comprehensive search.

**Detailed Technical Explanation:**  
If a user searches for `'database'`, Pass 1 finds documents containing `'relational'`, `'SQL'`, and `'storage'`. Pass 2 searches for `'database relational SQL storage'`, discovering relevant documents that never explicitly used the word `'database'`.

---

### **Q18: When is Query Expansion beneficial, and what are its risks regarding search result relevance?**
**Direct Answer:**  
- **Beneficial**: When users search with short, ambiguous queries or when documents use varied domain synonyms.
- **Risks**: High risk of **query drift (semantic noise)**: if the first pass matches an irrelevant document containing unrelated words, the second pass expands on those unrelated words, returning irrelevant results.

**Detailed Technical Explanation:**  
Query Expansion should be used selectively for broad exploratory research, not precise technical lookups.

---

### **Q19: What is a Stopword, and how does MySQL filter common words during full-text index tokenization?**
**Direct Answer:**  
A Stopword is a ubiquitous language word (such as `'the'`, `'is'`, `'and'`, `'about'`) that carries negligible semantic information. During full-text indexing, MySQL checks every extracted token against an internal stopword dictionary; if the word matches a stopword, it is discarded and **never written to the inverted index**, saving storage space and reducing index noise.

**Detailed Technical Explanation:**  
InnoDB includes an internal default list of 36 English stopwords (e.g. `a`, `about`, `an`, `are`, `as`, `at`, `be`, `by`, `for`, `from`, `how`, `i`, `in`, `is`, `it`, `of`, `on`, `or`, `that`, `the`, `this`, `to`, `was`, `what`, `when`, `where`, `who`, `will`, `with`).

---

### **Q20: How do you inspect or customize the active InnoDB full-text stopword list using `innodb_ft_server_stopword_table`?**
**Direct Answer:**  
1. Create a table containing custom stopword strings:
```sql
CREATE TABLE course_db.my_stopwords (value VARCHAR(30)) ENGINE=InnoDB;
INSERT INTO course_db.my_stopwords VALUES ('internal'), ('confidential'), ('draft');
```
2. Configure the server to use this custom table:
```sql
SET GLOBAL innodb_ft_server_stopword_table = 'course_db/my_stopwords';
```
3. Rebuild the full-text index to apply. To disable stopwords entirely, set `innodb_ft_enable_stopword = OFF`.

**Detailed Technical Explanation:**  
Disabling stopwords is common in medical or legal databases where short words or common terms carry critical clinical meaning.

---

### **Q21: What system variables control minimum and maximum indexed token lengths (`innodb_ft_min_token_size` and `innodb_ft_max_token_size`)?**
**Direct Answer:**  
- **`innodb_ft_min_token_size`**: The minimum character length of words indexed in an InnoDB full-text index (default is 3; range is 0 to 16). Words with fewer characters are ignored.
- **`innodb_ft_max_token_size`**: The maximum character length of indexed words (default is 84; range is 10 to 84).

**Detailed Technical Explanation:**  
Both variables are read-only at runtime and must be configured in `my.cnf`. Modifying them requires restarting the MySQL server and executing `OPTIMIZE TABLE` or dropping and recreating the full-text index.

---

### **Q22: Why do standard whitespace tokenizers fail on East Asian languages (Chinese, Japanese, Korean - CJK)?**
**Direct Answer:**  
Standard Western full-text tokenizers delimit words based on whitespace and punctuation (spaces, commas, periods). East Asian languages (CJK) do not use whitespace to separate words; characters form contiguous strings of glyphs where word boundaries depend on semantic context. A standard whitespace tokenizer treats an entire 20-character Chinese sentence as a single gigantic token, making word searches completely impossible.

**Detailed Technical Explanation:**  
To index CJK text, MySQL must use specialized linguistic segmentation parsers (MeCab) or sliding-window character parsers (N-gram).

---

### **Q23: What is the N-gram full-text parser in MySQL 8.4, and how does it segment contiguous CJK character streams?**
**Direct Answer:**  
The N-gram parser segments continuous text streams into overlapping token sequences of `N` contiguous characters (where `N` is governed by `ngram_token_size`, default 2, bi-gram). For example, the 4-character Chinese word `北京大学` (Peking University) is segmented into three 2-character tokens: `北京`, `京大`, `大学`.

**Detailed Technical Explanation:**  
When a user searches for `大学`, the N-gram parser searches for the matching 2-character token in the inverted index, discovering all documents containing that sequence without requiring dictionary word segmentation.

---

### **Q24: How do you create a full-text index specifying the N-gram parser (`WITH PARSER ngram`)?**
**Direct Answer:**  
Append **`WITH PARSER ngram`** to the index definition:
```sql
CREATE FULLTEXT INDEX ft_cjk_title ON course_db.international_articles (title) WITH PARSER ngram;
```

**Detailed Technical Explanation:**  
Once created with `WITH PARSER ngram`, all subsequent `MATCH(...) AGAINST(...)` queries referencing that index automatically use the N-gram parser for query tokenization.

---

### **Q25: What system variable controls the segment length of the N-gram parser (`ngram_token_size`)?**
**Direct Answer:**  
The global variable **`ngram_token_size`** (default 2; range 1 to 10). It dictates the character length of each token chunk generated during indexing and searching. Setting it to 1 creates unigram tokens; setting it to 2 creates standard bigram tokens.

**Detailed Technical Explanation:**  
Like `innodb_ft_min_token_size`, `ngram_token_size` is read-only and must be configured in `my.cnf` before server startup.

---

### **Q26: What is the InnoDB Full-Text Index Cache (`innodb_ft_cache_size`), and how are token insertions committed to disk?**
**Direct Answer:**  
The Full-Text Cache is an in-memory buffer (governed by `innodb_ft_cache_size`, default 32 MB) that accumulates token insertions and postings in RAM during DML operations. Instead of synchronously writing token updates to disk auxiliary tables on every single `INSERT`, InnoDB buffers them in memory and flushes them to disk auxiliary tables in bulk when the cache fills or when transactions commit.

**Detailed Technical Explanation:**  
This buffering prevents disk I/O thrashing during batch data ingestion. Increasing `innodb_ft_cache_size` to 64 MB or 128 MB accelerates bulk loading of text-heavy tables.

---

### **Q27: What command optimizes and defragments an InnoDB full-text index (`OPTIMIZE TABLE` / `innodb_optimize_fulltext_only`)?**
**Direct Answer:**  
1. Enable full-text only optimization mode:
```sql
SET GLOBAL innodb_optimize_fulltext_only = 1;
```
2. Execute the table optimization command:
```sql
OPTIMIZE TABLE course_db.projects;
```
3. Disable the mode when finished:
```sql
SET GLOBAL innodb_optimize_fulltext_only = 0;
```

**Detailed Technical Explanation:**  
When rows are deleted from a full-text table, InnoDB records them in `FTS_..._DELETED` rather than deleting them immediately from index pages. `OPTIMIZE TABLE` with `innodb_optimize_fulltext_only = 1` purges deleted entries, consolidates inverted index pages, and reclaims disk space.

---

### **Q28: How does full-text indexing impact DML (`INSERT`, `UPDATE`, `DELETE`) write performance?**
**Direct Answer:**  
Full-text indexing imposes a **heavy write performance penalty**. On every `INSERT` or text `UPDATE`, MySQL must parse the entire text block, tokenize words, check stopwords, calculate word frequencies and offsets, and update 6 auxiliary inverted index tables. Benchmarks show that inserting into a table with a `FULLTEXT` index is **3x to 8x slower** than inserting into a table with standard B-tree indexes.

**Detailed Technical Explanation:**  
For high-speed bulk ingestion, always drop the `FULLTEXT` index before loading millions of records, and recreate the `FULLTEXT` index after the bulk load finishes.

---

### **Q29: When should a database architect use MySQL Full-Text Search versus an external dedicated search engine (Elasticsearch, OpenSearch, Meilisearch)?**
**Direct Answer:**  
- **Use MySQL Full-Text Search**: When text search is a secondary feature within an existing relational database (< 10 million rows), ACID transactional consistency is required, infrastructure simplicity is prioritized, and basic keyword/boolean matching suffices.
- **Use Dedicated Search Engines (Elasticsearch/OpenSearch)**: When advanced search features are required: fuzzy typo-tolerance (`fuzziness: 2`), facet filtering, real-time autocomplete/typeahead, multi-lingual stemming, geospatial search, or horizontal clustering across billions of documents.

**Detailed Technical Explanation:**  
Maintaining an external Elasticsearch cluster introduces synchronization lag, Change Data Capture (CDC) pipelines, and infrastructure complexity. If MySQL full-text satisfies business requirements, keeping search inside MySQL eliminates architecture bloat.

---

### **Q30: How do you combine a `MATCH(...) AGAINST(...)` full-text search with traditional relational filtering and joins efficiently?**
**Direct Answer:**  
Ensure that relational filter columns (e.g. `status`, `department_id`) are indexed with standard B-tree secondary indexes. The MySQL Cost-Based Optimizer will evaluate whether to use the `FULLTEXT` index first to narrow candidate rows, and then filter by relational criteria, or vice versa.

**Detailed Technical Explanation:**  
```sql
SELECT p.project_id, p.project_name, d.department_name
FROM course_db.projects p
JOIN course_db.departments d ON p.department_id = d.department_id
WHERE MATCH(p.description) AGAINST('+database +cloud' IN BOOLEAN MODE)
  AND p.status = 'ACTIVE'
ORDER BY p.created_at DESC;
```
If the full-text search returns 50 candidate rows out of 1,000,000, MySQL uses the full-text index to locate the 50 rows and performs index seeks on `departments` in milliseconds.
