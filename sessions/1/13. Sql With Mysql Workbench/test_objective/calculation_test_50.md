# Topic 8 — SQL with MySQL Workbench: Calculation & Execution Trace Test (50 Questions)

### 1. Question

Consider two tables `A` and `B` with the following rows:

| Table `A` (`id`, `val`) | Table `B` (`id`, `tag`) |
| --- | --- |
| `(1, 'a1')` | `(1, 'b1')` |
| `(1, 'a2')` | `(1, 'b2')` |
| `(2, 'a3')` | `(1, 'b3')` |
| `(3, 'a4')` | `(2, 'b4')` |
| `(NULL, 'a5')` | `(4, 'b5')` |
| | `(NULL, 'b6')` |

```sql
SELECT COUNT(*)
FROM A
INNER JOIN B ON A.id = B.id;
```

How many rows are returned by this `INNER JOIN` query?

- [ ] **A.** `3`
- [ ] **B.** `7`
- [ ] **C.** `8`
- [ ] **D.** `9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3` counts only distinct matching key values (`id = 1` and `id = 2`) or ignores duplicate pairings, whereas `INNER JOIN` produces the Cartesian product for each matching key.
- **Option B (Correct):** For `id = 1`, `2` rows in `A` × `3` rows in `B` = `6` rows. For `id = 2`, `1` row in `A` × `1` row in `B` = `1` row. Keys `3` (only in `A`) and `4` (only in `B`) have no match, and `NULL = NULL` evaluates to UNKNOWN (never matches in `INNER JOIN`). Total = `6 + 1 = 7`.
- **Option C (Incorrect):** `8` mistakenly assumes the two `NULL` rows (`(NULL, 'a5')` and `(NULL, 'b6')`) match each other (`NULL = NULL` is false/unknown in SQL).
- **Option D (Incorrect):** `9` adds the unmatched rows `id = 3` and `id = 4` as if it were an outer join.

</details>

---

### 2. Question

Using the exact same tables `A` (`5` rows: `id` values `1, 1, 2, 3, NULL`) and `B` (`6` rows: `id` values `1, 1, 1, 2, 4, NULL`) from Question 1:

```sql
SELECT COUNT(*)
FROM A
LEFT JOIN B ON A.id = B.id;
```

How many rows are returned by this `LEFT JOIN` query?

- [ ] **A.** `7`
- [ ] **B.** `8`
- [ ] **C.** `9`
- [ ] **D.** `11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `7` is the `INNER JOIN` count; it drops the unmatched rows from the left table `A`.
- **Option B (Incorrect):** `8` omits one of the two unmatched rows in `A` (usually assuming `NULL` in `A` is discarded, when in fact `LEFT JOIN` preserves every row from `A` including rows with `NULL` join keys).
- **Option C (Correct):** The matched rows contribute `2 × 3 + 1 × 1 = 7` rows. Additionally, `LEFT JOIN` preserves the `2` unmatched rows from `A` (`id = 3` and `id IS NULL`) padded with `NULL`s on the `B` side. Total = `7 + 2 = 9`.
- **Option D (Incorrect):** `11` is the `FULL OUTER JOIN` count, which also preserves the `2` unmatched rows from `B`.

</details>

---

### 3. Question

Using the same tables `A` (`id` values `1, 1, 2, 3, NULL`) and `B` (`id` values `1, 1, 1, 2, 4, NULL`), consider reversing the outer join direction:

```sql
SELECT COUNT(*)
FROM A
RIGHT JOIN B ON A.id = B.id;
```

How many rows are returned by this `RIGHT JOIN` query?

- [ ] **A.** `6`
- [ ] **B.** `7`
- [ ] **C.** `9`
- [ ] **D.** `10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `6` is the number of rows in table `B` alone; duplicate matches on `id = 1` (`2` rows in `A` for each of the `3` rows in `B`) multiply the row count.
- **Option B (Incorrect):** `7` only counts matched pairs (`6 + 1`) and omits the unmatched rows in `B`.
- **Option C (Correct):** Matched pairs produce `2 × 3 + 1 × 1 = 7` rows. `RIGHT JOIN` preserves every unmatched row from the right table `B`: `(4, 'b5')` and `(NULL, 'b6')` (`2` rows), padded with `NULL`s on the `A` side. Total = `7 + 2 = 9`.
- **Option D (Incorrect):** `10` mistakenly includes `(3, 'a4')` from the left table `A`.

</details>

---

### 4. Question

Using the same tables `A` (`id` values `1, 1, 2, 3, NULL`) and `B` (`id` values `1, 1, 1, 2, 4, NULL`), a developer executes a `FULL OUTER JOIN` (or simulates it in MySQL using `LEFT JOIN ... UNION ALL` unmatched `RIGHT JOIN` rows):

```sql
SELECT A.id, B.id
FROM A
FULL OUTER JOIN B ON A.id = B.id;
```

Which statements accurately describe the result set of this `FULL OUTER JOIN`? (Select every correct statement.)

- [ ] **A.** The total number of returned rows is `11`.
- [ ] **B.** Exactly `4` rows in the output have `NULL` in either `A.id` (from unmatched `B` rows) or `B.id` (from unmatched `A` rows), or both.
- [ ] **C.** The `NULL` row from `A` and the `NULL` row from `B` combine into a single matched row, yielding `10` total rows.
- [ ] **D.** Key `id = 1` contributes `6` rows to the final output.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Matched pairs = `2 × 3 + 1 × 1 = 7`. Unmatched rows in `A` (`id = 3`, `id = NULL`) = `2`. Unmatched rows in `B` (`id = 4`, `id = NULL`) = `2`. Total = `7 + 2 + 2 = 11` rows.
- **Option B (Correct):** Each of the `2` unmatched `A` rows gets `NULL` for `B.id`, and each of the `2` unmatched `B` rows gets `NULL` for `A.id`, making `4` rows with unmatched `NULL` padding (`(3, NULL)`, `(NULL, NULL)` from `A`, `(NULL, 4)`, `(NULL, NULL)` from `B`).
- **Option C (Incorrect):** `NULL` never equals `NULL` in an equijoin condition (`A.id = B.id`), so `(NULL, 'a5')` and `(NULL, 'b6')` remain separate unmatched rows.
- **Option D (Correct):** `2` rows with `id = 1` in `A` paired with `3` rows with `id = 1` in `B` yield `2 × 3 = 6` rows.

</details>

---

### 5. Question

Three lookup tables store product variants:
- `sizes`: `4` rows (`'S'`, `'M'`, `'L'`, `'XL'`)
- `colors`: `3` rows (`'Red'`, `'Blue'`, `'Green'`)
- `fabrics`: `2` rows (`'Cotton'`, `'Linen'`)

```sql
SELECT COUNT(*)
FROM sizes
CROSS JOIN colors
CROSS JOIN fabrics
WHERE sizes.s != 'XL';
```

How many rows are returned by the `CROSS JOIN` query above? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `18`

#### Explanations:
1. The unconstrained 3-way `CROSS JOIN` produces `4 × 3 × 2 = 24` combinations.
2. The `WHERE sizes.s != 'XL'` filter removes the `'XL'` size, leaving `3` valid sizes (`'S'`, `'M'`, `'L'`).
3. Remaining combinations = `3 × 3 × 2 = 18` rows.

</details>

---

### 6. Question

Given the `payments` table below:

| `pid` | `cid` | `amount` |
| --- | --- | --- |
| `1` | `10` | `200` |
| `2` | `10` | `NULL` |
| `3` | `20` | `400` |
| `4` | `NULL` | `600` |
| `5` | `30` | `NULL` |
| `6` | `20` | `0` |

```sql
SELECT
    COUNT(*) AS total_rows,
    COUNT(amount) AS non_null_amounts,
    COUNT(cid) AS non_null_cids,
    COUNT(DISTINCT cid) AS unique_cids
FROM payments;
```

What is the exact tuple `(total_rows, non_null_amounts, non_null_cids, unique_cids)` returned?

- [ ] **A.** `(6, 3, 5, 3)`
- [ ] **B.** `(6, 4, 5, 3)`
- [ ] **C.** `(6, 4, 5, 4)`
- [ ] **D.** `(4, 4, 5, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `COUNT(amount)` counts `0` as a valid non-NULL numeric value (`200, 400, 600, 0` → `4`), not `3`.
- **Option B (Correct):** `COUNT(*)` counts all `6` rows; `COUNT(amount)` ignores the `2` `NULL`s and counts `4` values (`200, 400, 600, 0`); `COUNT(cid)` ignores `1` `NULL` and counts `5` values (`10, 10, 20, 30, 20`); `COUNT(DISTINCT cid)` ignores `NULL` and counts `3` distinct non-NULL IDs (`10, 20, 30`).
- **Option C (Incorrect):** `COUNT(DISTINCT cid)` excludes `NULL`, so it returns `3`, not `4`.
- **Option D (Incorrect):** `COUNT(*)` counts every row in the table (`6`), regardless of `NULL`s in individual columns.

</details>

---

### 7. Question

Using the same `payments` table (`amount` values: `200, NULL, 400, 600, NULL, 0`), compare the two expressions:

```sql
SELECT
    AVG(amount) AS sql_avg,
    SUM(amount) / COUNT(*) AS sum_over_all_rows,
    AVG(COALESCE(amount, 0)) AS coalesced_avg
FROM payments;
```

Which values are returned for `(sql_avg, sum_over_all_rows, coalesced_avg)`?

- [ ] **A.** `(300.0, 200.0, 200.0)`
- [ ] **B.** `(400.0, 300.0, 200.0)`
- [ ] **C.** `(300.0, 300.0, 240.0)`
- [ ] **D.** `(200.0, 200.0, 200.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SUM(amount) = 200 + 400 + 600 + 0 = 1200`. `AVG(amount)` divides by `COUNT(amount) = 4` (ignoring `NULL`s, keeping `0`), giving `1200 / 4 = 300.0`. Dividing by `COUNT(*) = 6` gives `1200 / 6 = 200.0`. Replacing `NULL` with `0` via `COALESCE(amount, 0)` keeps `SUM = 1200` across `6` non-NULL values, giving `1200 / 6 = 200.0`.
- **Option B (Incorrect):** `400.0` wrongly ignores the `0` payment (`1200 / 3 = 400`); SQL `AVG()` only skips `NULL`, never `0`.
- **Option C (Incorrect):** Neither `1200 / 6` nor `AVG(COALESCE(amount, 0))` equals `300.0` or `240.0`.
- **Option D (Incorrect):** `AVG(amount)` does not treat `NULL` as `0`; it excludes `NULL` rows from both numerator and denominator.

</details>

---

### 8. Question

On the same `payments` table (`amount` values: `200, NULL, 400, 600, NULL, 0`), an analyst runs:

```sql
SELECT
    SUM(amount) AS raw_sum,
    SUM(COALESCE(amount, 100)) AS adjusted_sum
FROM payments;
```

What are the exact values of `raw_sum` and `adjusted_sum`?

- [ ] **A.** `raw_sum = 1200`, `adjusted_sum = 1200`
- [ ] **B.** `raw_sum = NULL`, `adjusted_sum = 1400`
- [ ] **C.** `raw_sum = 1200`, `adjusted_sum = 1400`
- [ ] **D.** `raw_sum = 1200`, `adjusted_sum = 1500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `COALESCE(amount, 100)` replaces each of the `2` `NULL`s with `100`, adding `200` to the total.
- **Option B (Incorrect):** Unlike scalar `+` arithmetic (`600 + NULL = NULL`), the aggregate function `SUM()` ignores `NULL` values and sums the non-NULL entries (`1200`).
- **Option C (Correct):** `raw_sum = 200 + 400 + 600 + 0 = 1200`. With `COALESCE(amount, 100)`, the `2` `NULL` rows become `100` each, so `adjusted_sum = 1200 + 100 + 100 = 1400`.
- **Option D (Incorrect):** Only `2` rows have `NULL` in `amount`, not `3` (`0` is not `NULL`, so `COALESCE(0, 100)` evaluates to `0`).

</details>

---

### 9. Question

Given an `emp` table of `8` employees:

| `eid` | `dept` | `city` |
| --- | --- | --- |
| `1` | `'Eng'` | `'Mumbai'` |
| `2` | `'Eng'` | `'Mumbai'` |
| `3` | `'Eng'` | `'Delhi'` |
| `4` | `'Sales'` | `'Mumbai'` |
| `5` | `'Sales'` | `NULL` |
| `6` | `'Sales'` | `NULL` |
| `7` | `NULL` | `'Delhi'` |
| `8` | `NULL` | `NULL` |

```sql
SELECT dept, city, COUNT(*) AS headcount
FROM emp
GROUP BY dept, city;
```

How many group rows (buckets) does this `GROUP BY` query return?

- [ ] **A.** `4`
- [ ] **B.** `5`
- [ ] **C.** `6`
- [ ] **D.** `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4` ignores any group containing a `NULL`; however, unlike `WHERE` or `JOIN`, `GROUP BY` treats `NULL` values as equal for grouping purposes and places them into buckets.
- **Option B (Incorrect):** `5` merges `(NULL, 'Delhi')` and `(NULL, NULL)` or drops `(NULL, NULL)`.
- **Option C (Correct):** The distinct `(dept, city)` combinations are: (1) `('Eng', 'Mumbai')` [count 2], (2) `('Eng', 'Delhi')` [count 1], (3) `('Sales', 'Mumbai')` [count 1], (4) `('Sales', NULL)` [count 2], (5) `(NULL, 'Delhi')` [count 1], and (6) `(NULL, NULL)` [count 1]. Total = `6` groups.
- **Option D (Incorrect):** `8` is the ungrouped row count; rows `(1, 2)` and `(5, 6)` collapse into shared buckets.

</details>

---

### 10. Question

Using the `orders` table from `sql.ipynb`:

| `order_id` | `customer_id` | `product_id` | `amount` | `status` | `order_date` |
| --- | --- | --- | --- | --- | --- |
| `O1` | `C1` | `P1` | `65000` | `completed` | `2025-03-01` |
| `O2` | `C2` | `P2` | `12000` | `completed` | `2025-03-05` |
| `O3` | `C1` | `P3` | `800` | `completed` | `2025-03-10` |
| `O4` | `C3` | `P1` | `65000` | `completed` | `2025-03-12` |
| `O5` | `C2` | `P1` | `65000` | `cancelled` | `2025-03-15` |
| `O6` | `C1` | `P2` | `12000` | `completed` | `2025-03-18` |
| `O7` | `C4` | `P3` | `800` | `completed` | `2025-03-20` |
| `O8` | `C3` | `P2` | `12000` | `completed` | `2025-03-22` |

```sql
SELECT order_id, amount
FROM orders
ORDER BY amount DESC, order_id ASC
LIMIT 3 OFFSET 2;
```

Which `order_id`s are returned in exact order?

- [ ] **A.** `O1, O4, O5`
- [ ] **B.** `O5, O2, O6`
- [ ] **C.** `O4, O5, O2`
- [ ] **D.** `O2, O6, O8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `O1, O4, O5` are the first 3 rows (`OFFSET 0`), not `OFFSET 2`.
- **Option B (Correct):** Sorting all `8` rows by `amount DESC, order_id ASC` produces: `[O1 (65000), O4 (65000), O5 (65000), O2 (12000), O6 (12000), O8 (12000), O3 (800), O7 (800)]`. Skipping the first `2` rows (`O1, O4`) and taking the next `3` gives `O5, O2, O6`.
- **Option C (Incorrect):** `O4, O5, O2` corresponds to `OFFSET 1`, skipping only `1` row instead of `2`.
- **Option D (Incorrect):** `O2, O6, O8` corresponds to `OFFSET 3`, skipping all three `65000` rows.

</details>

---

### 11. Question

Using the `orders` table from `sql.ipynb` (three completed `12000` orders, two completed `65000` orders, two completed `800` orders, and one cancelled `65000` order):

```sql
SELECT SUM(
    CASE
        WHEN status = 'completed' AND amount >= 12000 THEN amount * 0.9
        WHEN status = 'completed' THEN amount
        ELSE 0
    END
) AS discounted_revenue
FROM orders;
```

What is the exact value of `discounted_revenue`?

- [ ] **A.** `150840`
- [ ] **B.** `151000`
- [ ] **C.** `167600`
- [ ] **D.** `209500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `150840` applies the 10% discount (`× 0.9`) to the two `800` orders as well (`167600 × 0.9 = 150840`), ignoring that the first `WHEN` requires `amount >= 12000`.
- **Option B (Correct):** Completed orders with `amount >= 12000` are `O1 (65000)`, `O4 (65000)`, `O2 (12000)`, `O6 (12000)`, `O8 (12000)` → sum = `166000`. Discounted by `0.9`: `166000 × 0.9 = 149400`. Completed orders `< 12000` are `O3 (800)` and `O7 (800)` → `1600` (undiscounted). Cancelled `O5` evaluates to `0`. Total = `149400 + 1600 = 151000`.
- **Option C (Incorrect):** `167600` is the undiscounted sum of all `7` completed orders.
- **Option D (Incorrect):** `209500` wrongly includes the cancelled order `O5 (65000 × 0.9 = 58500)` in the sum (`151000 + 58500`).

</details>

---

### 12. Question

In `sql.ipynb`, the `orders` table has `8` rows (`7` with `status = 'completed'` and `1` with `status = 'cancelled'`):
- Completed amounts: `65000, 12000, 800, 65000, 12000, 800, 12000`
- Cancelled amount: `65000`

```sql
SELECT AVG(amount)
FROM orders
WHERE status = 'completed';
```

What is the exact value returned by this scalar subquery in `sql.ipynb`? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `23942.86`

#### Explanations:
1. The `WHERE status = 'completed'` filter excludes `O5` (`65000`, `'cancelled'`), leaving `7` completed orders.
2. Sum of completed orders = `65000 + 12000 + 800 + 65000 + 12000 + 800 + 12000 = 167600`.
3. `AVG(amount) = 167600 / 7 = 23942.85714...`, which rounds to `23942.86`.

</details>

---

### 13. Question

Using the `customers` and `orders` tables from `sql.ipynb`:
- `Gold` customers: `C1` (`O1: 65000 completed`, `O3: 800 completed`, `O6: 12000 completed`) and `C3` (`O4: 65000 completed`, `O8: 12000 completed`)
- `Silver` customer: `C2` (`O2: 12000 completed`, `O5: 65000 cancelled`)
- `Bronze` customer: `C4` (`O7: 800 completed`)

```sql
SELECT c.tier, SUM(o.amount) AS total_revenue, AVG(o.amount) AS avg_order_value
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.tier;
```

Which values are returned for the `Gold` tier row? (Select every correct statement.)

- [ ] **A.** `total_revenue` for `Gold` equals `154800.0`.
- [ ] **B.** `avg_order_value` for `Gold` equals `30960.0`.
- [ ] **C.** If `WHERE o.status = 'completed'` is removed from this query, `Silver`'s `total_revenue` changes from `12000.0` to `77000.0` while `Gold`'s `total_revenue` remains `154800.0`.
- [ ] **D.** `avg_order_value` for `Gold` equals `77400.0` because there are `2` Gold customers (`C1` and `C3`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `C1` (`65000 + 800 + 12000 = 77800`) + `C3` (`65000 + 12000 = 77000`) = `154800.0`.
- **Option B (Correct):** There are `5` completed orders in the `Gold` group (`O1, O3, O6, O4, O8`), so `AVG(o.amount) = 154800 / 5 = 30960.0` (verified in `sql.ipynb`).
- **Option C (Correct):** The only cancelled order (`O5 = 65000`) belongs to `C2` (`Silver`), so removing `WHERE o.status = 'completed'` adds `65000` to `Silver` (`12000 + 65000 = 77000.0`) and leaves `Gold` unchanged (`154800.0`).
- **Option D (Incorrect):** `AVG(o.amount)` averages per order row (`5` rows), not per distinct customer (`2` customers).

</details>

---

### 14. Question

On the `orders` table from `sql.ipynb`, compare filtering before vs. after grouping:

```sql
SELECT customer_id, SUM(amount) AS total_spent
FROM orders
WHERE status = 'completed'
GROUP BY customer_id
HAVING SUM(amount) > 15000;
```

How many rows are processed by `GROUP BY` (after `WHERE`), and how many groups survive `HAVING`?

- [ ] **A.** `7` rows enter `GROUP BY`; `2` groups survive `HAVING` (`C1` and `C3`).
- [ ] **B.** `7` rows enter `GROUP BY`; `3` groups survive `HAVING` (`C1`, `C2`, and `C3`).
- [ ] **C.** `8` rows enter `GROUP BY`; `3` groups survive `HAVING` (`C1`, `C2`, and `C3`).
- [ ] **D.** `7` rows enter `GROUP BY`; `1` group survives `HAVING` (`C1` only).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `WHERE status = 'completed'` filters out `O5` (`C2`, cancelled), leaving `7` rows for `GROUP BY customer_id`. The `4` customer totals are `C1 = 77800`, `C2 = 12000`, `C3 = 77000`, `C4 = 800`. Only `C1` and `C3` exceed `15000`, so `2` groups survive `HAVING`.
- **Option B (Incorrect):** `C2` only has `12000` in completed orders after `O5` was discarded by `WHERE`, so `C2` fails `HAVING SUM(amount) > 15000`.
- **Option C (Incorrect):** `WHERE` runs before `GROUP BY`, so only `7` rows (not `8`) reach grouping.
- **Option D (Incorrect):** Both `C1` (`77800`) and `C3` (`77000`) exceed `15000`.

</details>

---

### 15. Question

Using the `orders` table from `sql.ipynb`:

| `order_id` | `amount` | `status` | `order_date` |
| --- | --- | --- | --- |
| `O1` | `65000` | `completed` | `2025-03-01` |
| `O2` | `12000` | `completed` | `2025-03-05` |
| `O3` | `800` | `completed` | `2025-03-10` |
| `O4` | `65000` | `completed` | `2025-03-12` |
| `O5` | `65000` | `cancelled` | `2025-03-15` |
| `O6` | `12000` | `completed` | `2025-03-18` |
| `O7` | `800` | `completed` | `2025-03-20` |
| `O8` | `12000` | `completed` | `2025-03-22` |

```sql
SELECT COUNT(*) AS order_cnt, SUM(amount) AS total_amt
FROM orders
WHERE order_date BETWEEN '2025-03-05' AND '2025-03-18';
```

What `(order_cnt, total_amt)` tuple is returned?

- [ ] **A.** `(3, 77800)`
- [ ] **B.** `(4, 89800)`
- [ ] **C.** `(5, 154800)`
- [ ] **D.** `(4, 142800)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `3` treats `BETWEEN` as strictly exclusive on both endpoints (`O3, O4, O5`), whereas SQL `BETWEEN` is inclusive of both `'2025-03-05'` and `'2025-03-18'`.
- **Option B (Incorrect):** `4` with `89800` omits `O5` (`cancelled`), even though no `status` filter was written in the `WHERE` clause.
- **Option C (Correct):** `BETWEEN` includes both boundaries, matching `O2` (`2025-03-05`, `12000`), `O3` (`2025-03-10`, `800`), `O4` (`2025-03-12`, `65000`), `O5` (`2025-03-15`, `65000`), and `O6` (`2025-03-18`, `12000`). That is `5` rows summing to `12000 + 800 + 65000 + 65000 + 12000 = 154800`.
- **Option D (Incorrect):** `4` with `142800` skips one of the inclusive boundary rows (`O2` or `O6`).

</details>

---

### 16. Question

In `sql.ipynb`, two consecutive cells compare `COUNT(c.customer_id)` and `COUNT(DISTINCT c.customer_id)` for completed orders grouped by `c.tier`:

```sql
SELECT c.tier,
       COUNT(c.customer_id) AS raw_count,
       COUNT(DISTINCT c.customer_id) AS unique_customers
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.tier;
```

What is the sum of `raw_count` across all tiers minus the sum of `unique_customers` across all tiers?

- [ ] **A.** `2`
- [ ] **B.** `3`
- [ ] **C.** `4`
- [ ] **D.** `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2` forgets that `C3` also has `2` completed orders (`O4` and `O8`), inflating `Gold`'s `raw_count` by `1` extra row beyond `C1`'s duplicates.
- **Option B (Correct):** Per `sql.ipynb`: `Bronze` has `(raw=1, unique=1)`, `Silver` has `(raw=1, unique=1)`, and `Gold` has `(raw=5, unique=2)`. Sum of `raw_count = 1 + 1 + 5 = 7`. Sum of `unique_customers = 1 + 1 + 2 = 4`. Difference = `7 - 4 = 3`.
- **Option C (Incorrect):** `4` is the total number of `unique_customers`, not the difference between `raw_count` and `unique_customers`.
- **Option D (Incorrect):** `5` is `Gold`'s `raw_count` alone, not the difference across all tiers.

</details>

---

### 17. Question

Suppose table `t1` contains one column `k` with values `(1, 1, NULL, NULL)` and table `t2` contains one column `k` with values `(1, NULL, NULL, 2)`:

```sql
SELECT COUNT(*)
FROM t1
INNER JOIN t2 ON t1.k = t2.k;
```

How many rows does this `INNER JOIN` return?

- [ ] **A.** `2`
- [ ] **B.** `4`
- [ ] **C.** `6`
- [ ] **D.** `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Only `k = 1` matches across both tables (`2` rows in `t1` × `1` row in `t2` = `2` rows). In SQL three-valued logic, `NULL = NULL` evaluates to `UNKNOWN`, so none of the `NULL` values in `t1` match any `NULL` values in `t2`.
- **Option B (Incorrect):** `4` is the total row count of `t1` (or `t2`), not the `INNER JOIN` count.
- **Option C (Incorrect):** `6` mistakenly pairs `NULL`s (`2 × 2 = 4`) in addition to the `2` matches for `k = 1` (`2 + 4 = 6`).
- **Option D (Incorrect):** `7` adds `k = 2` from `t2` on top of `6`.

</details>

---

### 18. Question

Table `cust` has `5` customers (`cid = 1, 2, 3, 4, 5`). Table `ord` has `5` orders: `(10, cid=1), (11, cid=1), (12, cid=3), (13, cid=3), (14, cid=3)`.

```sql
SELECT COUNT(*)
FROM cust c
LEFT JOIN ord o ON c.cid = o.cid
WHERE o.oid IS NULL;
```

Which statements accurately describe the intermediate `LEFT JOIN` table and final filtered count? (Select every correct statement.)

- [ ] **A.** Before `WHERE o.oid IS NULL` is applied, the `LEFT JOIN` produces `8` rows.
- [ ] **B.** After `WHERE o.oid IS NULL` is applied, the final query returns `3` rows (`cid = 2, 4, 5`).
- [ ] **C.** Before `WHERE o.oid IS NULL` is applied, the `LEFT JOIN` produces `5` rows (one per customer).
- [ ] **D.** Changing `LEFT JOIN` to `INNER JOIN` in this exact query would return `0` rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `cid = 1` matches `2` orders (`2` rows), `cid = 3` matches `3` orders (`3` rows), and unmatched customers `cid = 2, 4, 5` contribute `3` `NULL`-padded rows. Total intermediate rows = `2 + 3 + 3 = 8`.
- **Option B (Correct):** Only the `3` unmatched customers (`2, 4, 5`) have `o.oid IS NULL`.
- **Option C (Incorrect):** `LEFT JOIN` expands rows when a left key matches multiple right rows (`cid = 1` has 2 rows, `cid = 3` has 3 rows), producing `8` rows, not `5`.
- **Option D (Correct):** An `INNER JOIN` drops all unmatched customers, so `o.oid` is never `NULL` (since `oid` is non-NULL in `ord`), leaving `0` rows after `WHERE o.oid IS NULL`.

</details>

---

### 19. Question

Given a transactions table `tx` with `6` rows:

| `id` | `status` | `amt` |
| --- | --- | --- |
| `1` | `'completed'` | `1000` |
| `2` | `'completed'` | `2500` |
| `3` | `'cancelled'` | `800` |
| `4` | `'completed'` | `1500` |
| `5` | `'cancelled'` | `400` |
| `6` | `'pending'` | `900` |

```sql
SELECT
    SUM(CASE WHEN status = 'completed' THEN amt ELSE 0 END)
    - SUM(CASE WHEN status = 'cancelled' THEN amt ELSE 0 END) AS net_amt
FROM tx;
```

What is the exact value of `net_amt`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3800`

#### Explanations:
1. Completed sum (`id = 1, 2, 4`) = `1000 + 2500 + 1500 = 5000`.
2. Cancelled sum (`id = 3, 5`) = `800 + 400 = 1200`.
3. Row `id = 6` (`'pending'`, `900`) evaluates to `0` in both `CASE` expressions.
4. `net_amt = 5000 - 1200 = 3800`.

</details>

---

### 20. Question

Consider a `scores` table with `9` rows:
- Group `'A'`: `(10), (20)`
- Group `'B'`: `(15), (NULL)`
- Group `'C'`: `(NULL), (NULL)`
- Group `'D'`: `(30), (40), (NULL)`

Compare Query 1 (`HAVING COUNT(*) >= 2`) and Query 2 (`HAVING COUNT(val) >= 2`):

```sql
-- Query 1
SELECT grp FROM scores GROUP BY grp HAVING COUNT(*) >= 2;

-- Query 2
SELECT grp FROM scores GROUP BY grp HAVING COUNT(val) >= 2;
```

Which groups are returned by Query 1 vs. Query 2?

- [ ] **A.** Query 1 returns `A, B, C, D` (`4` groups); Query 2 returns `A, D` (`2` groups).
- [ ] **B.** Query 1 returns `A, B, D` (`3` groups); Query 2 returns `A, D` (`2` groups).
- [ ] **C.** Query 1 returns `A, D` (`2` groups); Query 2 returns `A, D` (`2` groups).
- [ ] **D.** Query 1 returns `A, B, C, D` (`4` groups); Query 2 returns `A, B, D` (`3` groups).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `COUNT(*)` counts all rows in each group regardless of `NULL`s (`A: 2, B: 2, C: 2, D: 3`), so all `4` groups pass `>= 2`. `COUNT(val)` counts only non-NULL values (`A: 2, B: 1, C: 0, D: 2`), so only `A` and `D` pass `>= 2`.
- **Option B (Incorrect):** Group `C` has `2` rows (`(NULL), (NULL)`), so `COUNT(*) = 2` for `C` and it passes Query 1.
- **Option C (Incorrect):** `COUNT(*)` does not exclude rows where `val IS NULL`.
- **Option D (Incorrect):** Group `B` has only `1` non-NULL `val` (`15`), so `COUNT(val) = 1`, which fails `>= 2`.

</details>

---

### 21. Question

On the `orders` table from `sql.ipynb`, consider how `WHERE` interacts with `GROUP BY` and `HAVING`:

```sql
SELECT customer_id, SUM(amount) AS high_value_total
FROM orders
WHERE amount > 10000 AND status = 'completed'
GROUP BY customer_id
HAVING SUM(amount) > 70000;
```

What is the exact output of this query?

- [ ] **A.** `('C1', 77800.0)` and `('C3', 77000.0)`
- [ ] **B.** `('C1', 77000.0)` and `('C3', 77000.0)`
- [ ] **C.** `('C1', 77000.0)`, `('C2', 77000.0)`, and `('C3', 77000.0)`
- [ ] **D.** `('C1', 77000.0)` only

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `C1`'s order `O3` has `amount = 800`, which is eliminated by `WHERE amount > 10000` *before* `SUM(amount)` is calculated! Thus `C1` sums `65000 + 12000 = 77000`, not `77800`.
- **Option B (Correct):** `WHERE amount > 10000 AND status = 'completed'` keeps `O1 (C1, 65000)`, `O2 (C2, 12000)`, `O4 (C3, 65000)`, `O6 (C1, 12000)`, and `O8 (C3, 12000)`. Grouping yields `C1: 77000.0`, `C2: 12000.0`, `C3: 77000.0`. `HAVING SUM(amount) > 70000` retains `('C1', 77000.0)` and `('C3', 77000.0)`.
- **Option C (Incorrect):** `C2`'s `65000` order (`O5`) is `'cancelled'`, so it is excluded by `WHERE status = 'completed'`, leaving `C2` at `12000`.
- **Option D (Incorrect):** `C3` also has `65000 + 12000 = 77000.0 > 70000`.

</details>

---

### 22. Question

On the `7` completed orders in `sql.ipynb` (`65000, 65000, 12000, 12000, 12000, 800, 800`), an analyst runs:

```sql
SELECT order_id, amount,
       RANK() OVER (ORDER BY amount DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY amount DESC) AS drnk,
       ROW_NUMBER() OVER (ORDER BY amount DESC, order_id ASC) AS rn
FROM orders
WHERE status = 'completed';
```

Which statements about the assigned ranking values are true? (Select every correct statement.)

- [ ] **A.** Both `O1` (`65000`) and `O4` (`65000`) receive `rnk = 1` and `drnk = 1`.
- [ ] **B.** Order `O2` (`12000`) receives `rnk = 3`, `drnk = 2`, and `rn = 3`.
- [ ] **C.** Order `O3` (`800`) receives `rnk = 6` and `drnk = 3`.
- [ ] **D.** Order `O8` (`12000`) receives `rnk = 5` and `drnk = 3`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `O1` and `O4` share the highest completed amount (`65000`), so both `RANK()` and `DENSE_RANK()` assign `1` to both rows.
- **Option B (Correct):** After `2` tied rows at rank `1`, `RANK()` skips `2` and assigns `3` to the `12000` tier (`O2, O6, O8`), whereas `DENSE_RANK()` assigns `2` without gaps. By `(amount DESC, order_id ASC)`, `O2` is the 3rd row (`rn = 3`).
- **Option C (Correct):** After `5` rows (`2` at `65000` + `3` at `12000`), the `800` tier (`O3, O7`) receives `RANK() = 6` and `DENSE_RANK() = 3`.
- **Option D (Incorrect):** `O8` (`12000`) is tied with `O2` and `O6`, so it receives `rnk = 3` and `drnk = 2` (with `rn = 5`).

</details>

---

### 23. Question

Given an `emp_sal` table of `7` employees:
- `IT` department: `A (90000)`, `B (90000)`, `C (75000)`, `D (60000)`
- `HR` department: `E (80000)`, `F (70000)`, `G (70000)`

```sql
SELECT name, dept, sal,
       RANK() OVER (PARTITION BY dept ORDER BY sal DESC) AS rnk,
       DENSE_RANK() OVER (PARTITION BY dept ORDER BY sal DESC) AS drnk,
       ROW_NUMBER() OVER (PARTITION BY dept ORDER BY sal DESC, name ASC) AS rn
FROM emp_sal;
```

What are `(rnk, drnk, rn)` for employee `C` (`IT, 75000`) and employee `G` (`HR, 70000`)?

- [ ] **A.** `C: (3, 2, 3)` and `G: (2, 2, 3)`
- [ ] **B.** `C: (2, 2, 3)` and `G: (2, 2, 3)`
- [ ] **C.** `C: (3, 2, 3)` and `G: (3, 2, 3)`
- [ ] **D.** `C: (5, 3, 5)` and `G: (6, 4, 7)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PARTITION BY dept` resets rankings per department. In `IT`: `A (90k) → (1,1,1)`, `B (90k) → (1,1,2)`, `C (75k) → (3,2,3)` (`RANK` skips `2`, `DENSE_RANK` gives `2`, `ROW_NUMBER` is `3`). In `HR`: `E (80k) → (1,1,1)`, `F (70k) → (2,2,2)`, `G (70k) → (2,2,3)`.
- **Option B (Incorrect):** `C` has `RANK() = 3` (not `2`) because `A` and `B` tie for 1st place in `IT`.
- **Option C (Incorrect):** `G` is tied with `F` at `70000` (the 2nd highest salary in `HR`), so `RANK()` for both `F` and `G` is `2`, not `3`.
- **Option D (Incorrect):** `5, 3, 5` and `6, 4, 7` ignore `PARTITION BY dept` and rank all `7` employees in a single global partition.

</details>

---

### 24. Question

Consider a `ledger` table (modeled on the running-total example in `Pre-Notes.md`, extended with a same-date tie for `'Priya'`):

| `cust` | `dt` | `amt` |
| --- | --- | --- |
| `'Aman'` | `'2025-01-01'` | `500` |
| `'Aman'` | `'2025-01-05'` | `700` |
| `'Aman'` | `'2025-01-09'` | `300` |
| `'Priya'` | `'2025-01-02'` | `800` |
| `'Priya'` | `'2025-01-08'` | `400` |
| `'Priya'` | `'2025-01-08'` | `200` |

```sql
SELECT cust, dt, amt,
       SUM(amt) OVER (PARTITION BY cust ORDER BY dt) AS running_total,
       SUM(amt) OVER (PARTITION BY cust) AS cust_total
FROM ledger;
```

What is `running_total` on the `('Priya', '2025-01-08', 400)` row and on the `('Aman', '2025-01-05', 700)` row?

- [ ] **A.** `1200` for Priya (`400` row), `1200` for Aman (`700` row)
- [ ] **B.** `1400` for Priya (`400` row), `1200` for Aman (`700` row)
- [ ] **C.** `1400` for Priya (`400` row), `1500` for Aman (`700` row)
- [ ] **D.** `1000` for Priya (`400` row), `1200` for Aman (`700` row)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By SQL default (`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`), peers sharing the same `ORDER BY dt` value (`'2025-01-08'`) are included together in `SUM(amt) OVER (PARTITION BY cust ORDER BY dt)`, so Priya's `'2025-01-08'` rows both see `800 + 400 + 200 = 1400`, not `1200`.
- **Option B (Correct):** For Aman, dates are distinct, so `'2025-01-05'` yields `500 + 700 = 1200`. For Priya, both `400` and `200` occur on `'2025-01-08'`, so the default `RANGE` frame sums all peers up to `'2025-01-08'`: `800 + 400 + 200 = 1400`.
- **Option C (Incorrect):** `1500` is Aman's `cust_total` across all dates (`500 + 700 + 300`), not the running total at `'2025-01-05'`.
- **Option D (Incorrect):** `1000` sums `800 + 200` and omits `400`.

</details>

---

### 25. Question

Compare these two queries run on the `orders` table in `sql.ipynb`:

```sql
-- Query A
SELECT customer_id, SUM(amount) AS customer_total
FROM orders
WHERE status = 'completed'
GROUP BY customer_id;

-- Query B
SELECT order_id, customer_id, SUM(amount) OVER (PARTITION BY customer_id) AS customer_total
FROM orders
WHERE status = 'completed';
```

Which quantitative statements comparing Query A and Query B are correct? (Select every correct statement.)

- [ ] **A.** Query A returns `4` rows, whereas Query B returns `7` rows.
- [ ] **B.** In both Query A and Query B, the value of `customer_total` for `C1` is `77800.0`.
- [ ] **C.** Summing the `customer_total` column across all rows returned by Query A equals `167600.0`, whereas summing `customer_total` across all rows returned by Query B equals `400200.0`.
- [ ] **D.** Query B returns `8` rows because window functions ignore the `WHERE status = 'completed'` clause.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `GROUP BY customer_id` collapses the `7` completed orders into `4` customer rows (`C1, C2, C3, C4`), whereas `OVER (PARTITION BY customer_id)` preserves all `7` completed order rows.
- **Option B (Correct):** Both compute `C1`'s completed total (`65000 + 800 + 12000 = 77800.0`).
- **Option C (Correct):** Query A's 4 rows sum to `77800 + 12000 + 77000 + 800 = 167600.0`. In Query B, `C1` appears `3` times (`3 × 77800 = 233400`), `C2` once (`12000`), `C3` twice (`2 × 77000 = 154000`), and `C4` once (`800`), summing to `233400 + 12000 + 154000 + 800 = 400200.0`.
- **Option D (Incorrect):** `WHERE` executes *before* window functions, so `O5` (`cancelled`) is excluded from Query B, leaving `7` rows.

</details>

---
### 26. Question

Using the `orders`, `customers`, and `products` tables from `sql.ipynb`:

- `customers`: `C1 (Alice, Mumbai, Gold)`, `C2 (Bob, Delhi, Silver)`, `C3 (Charlie, Bangalore, Gold)`, `C4 (Dave, Mumbai, Bronze)`
- `products`: `P1 (Laptop Pro, Tech, 65000)`, `P2 (Office Chair, Furniture, 12000)`, `P3 (Notebook Bundle, Office, 800)`
- `orders`: `O1 (C1, P1, 65000, completed)`, `O2 (C2, P2, 12000, completed)`, `O3 (C1, P3, 800, completed)`, `O4 (C3, P1, 65000, completed)`, `O5 (C2, P1, 65000, cancelled)`, `O6 (C1, P2, 12000, completed)`, `O7 (C4, P3, 800, completed)`, `O8 (C3, P2, 12000, completed)`

```sql
SELECT COUNT(*) AS row_cnt, SUM(o.amount) AS total_rev
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'completed'
  AND c.city = 'Mumbai'
  AND p.category != 'Office';
```

What `(row_cnt, total_rev)` tuple is returned by this 3-table join query?

- [ ] **A.** `(2, 77000.0)`
- [ ] **B.** `(4, 78600.0)`
- [ ] **C.** `(3, 77800.0)`
- [ ] **D.** `(2, 130000.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mumbai customers are `C1` (`O1, O3, O6`) and `C4` (`O7`), all completed (`4` orders). However, `O3` (`P3`) and `O7` (`P3`) belong to `category = 'Office'` and are excluded by `p.category != 'Office'`. Only `O1 (65000, Tech)` and `O6 (12000, Furniture)` remain, yielding `2` rows and `65000 + 12000 = 77000.0`.
- **Option B (Incorrect):** `4` rows and `78600.0` forget to apply `p.category != 'Office'`, including `O3 (800)` and `O7 (800)`.
- **Option C (Incorrect):** `3` rows and `77800.0` include `O3 (800)` for `C1` (`Alice`).
- **Option D (Incorrect):** `130000.0` sums `O1` and `O4` (`Charlie`), even though `Charlie` lives in `Bangalore`, not `Mumbai`.

</details>

---

### 27. Question

Suppose a 5th customer `('C5', 'Eva', 'Pune', 'Silver')` with **zero orders** is inserted into the `customers` table of `sql.ipynb`, and an analyst runs:

```sql
SELECT c.customer_id,
       COUNT(*) AS star_cnt,
       COUNT(o.order_id) AS order_cnt,
       COALESCE(SUM(o.amount), 0) AS total_spent
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY c.customer_id;
```

What exact row is returned for `'C5'`?

- [ ] **A.** `('C5', 0, 0, 0)`
- [ ] **B.** `('C5', 1, 0, 0)`
- [ ] **C.** `('C5', 1, 1, 0)`
- [ ] **D.** `('C5', 1, 0, NULL)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `LEFT JOIN` retains `1` row for `C5` (with `NULL`s in all `o.*` columns), so `COUNT(*)` counts that `1` row and does not return `0`.
- **Option B (Correct):** `C5` appears as `1` `NULL`-padded row after `LEFT JOIN`. `COUNT(*)` counts rows (`1`), `COUNT(o.order_id)` ignores `NULL` (`0`), and `COALESCE(SUM(o.amount), 0)` converts the `NULL` sum to `0`.
- **Option C (Incorrect):** `o.order_id` is `NULL` for `C5`, so `COUNT(o.order_id)` returns `0`, not `1`.
- **Option D (Incorrect):** `SUM(o.amount)` alone returns `NULL` for `C5`, which `COALESCE(..., 0)` turns into `0`.

</details>

---

### 28. Question

Using the `orders` and `customers` tables from `sql.ipynb`:
- `Bangalore` (`C3`): `O4 (65000 completed)`, `O8 (12000 completed)`
- `Delhi` (`C2`): `O2 (12000 completed)`, `O5 (65000 cancelled)`
- `Mumbai` (`C1, C4`): `O1 (65000 completed)`, `O3 (800 completed)`, `O6 (12000 completed)`, `O7 (800 completed)`

```sql
SELECT SUM(o.amount)
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE c.city = 'Mumbai' AND o.status = 'completed';
```

What is the exact total completed revenue for `Mumbai`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `78600`

#### Explanations:
1. Mumbai customers are `C1` (`Alice`) and `C4` (`Dave`).
2. `C1`'s completed orders: `O1 (65000) + O3 (800) + O6 (12000) = 77800`.
3. `C4`'s completed order: `O7 (800)`.
4. Combined Mumbai completed revenue = `77800 + 800 = 78600`.

</details>

---

### 29. Question

On the `7` completed orders in `sql.ipynb` (`C1: 77800`, `C2: 12000`, `C3: 77000`, `C4: 800`), compare the two average calculations:

```sql
-- Query 1: Average of per-customer completed totals
SELECT AVG(cust_tot) AS avg_per_customer
FROM (
    SELECT customer_id, SUM(amount) AS cust_tot
    FROM orders
    WHERE status = 'completed'
    GROUP BY customer_id
) t;

-- Query 2: Average per completed order
SELECT AVG(amount) AS avg_per_order
FROM orders
WHERE status = 'completed';
```

How do `avg_per_customer` and `avg_per_order` compare numerically?

- [ ] **A.** Both equal `23942.86` because the total completed revenue (`167600`) is identical.
- [ ] **B.** `avg_per_customer = 41900.0` (`167600 / 4`), whereas `avg_per_order ≈ 23942.86` (`167600 / 7`).
- [ ] **C.** `avg_per_customer = 41900.0`, whereas `avg_per_order = 29075.0`.
- [ ] **D.** `avg_per_customer = 58150.0` (`232600 / 4`), whereas `avg_per_order ≈ 23942.86`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The numerator (`167600`) is the same, but the denominators differ (`4` distinct customers vs. `7` individual orders).
- **Option B (Correct):** The subquery collapses `7` completed orders into `4` customer totals (`77800, 12000, 77000, 800`), whose average is `167600 / 4 = 41900.0`. Query 2 averages across all `7` completed order rows: `167600 / 7 = 23942.8571... ≈ 23942.86`.
- **Option C (Incorrect):** `29075.0` is the average across all `8` orders including cancelled `O5` (`232600 / 8`), not completed orders.
- **Option D (Incorrect):** `232600` includes cancelled order `O5 (65000)`, which is filtered out by `WHERE status = 'completed'`.

</details>

---

### 30. Question

Using all `8` rows in `orders` from `sql.ipynb` (sum = `232600`):

```sql
SELECT COUNT(*) AS below_avg_cnt, SUM(amount) AS below_avg_sum
FROM orders
WHERE amount < (SELECT AVG(amount) FROM orders);
```

What `(below_avg_cnt, below_avg_sum)` tuple is returned?

- [ ] **A.** `(4, 37600.0)`
- [ ] **B.** `(5, 37600.0)`
- [ ] **C.** `(5, 36800.0)`
- [ ] **D.** `(2, 1600.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4` misses one of the `12000` or `800` orders (`O2, O3, O6, O7, O8` are `5` orders).
- **Option B (Correct):** The inner scalar subquery computes `AVG(amount)` across all `8` orders (notice there is no `WHERE status = 'completed'` inside the subquery): `(65000×3 + 12000×3 + 800×2) / 8 = 232600 / 8 = 29075.0`. Orders strictly below `29075.0` are `O2 (12000)`, `O3 (800)`, `O6 (12000)`, `O7 (800)`, and `O8 (12000)` → `5` rows summing to `12000×3 + 800×2 = 37600.0`.
- **Option C (Incorrect):** `36800.0` drops one `800` order.
- **Option D (Incorrect):** `2` and `1600.0` only count the `800` orders, forgetting that `12000 < 29075.0`.

</details>

---

### 31. Question

Table `c_tbl` contains `cid` values `(1, 2, 3, 4)`. Table `blk` contains `cid` values `(2, NULL)`.

```sql
-- Query 1
SELECT COUNT(*) FROM c_tbl WHERE cid IN (SELECT cid FROM blk);

-- Query 2
SELECT COUNT(*) FROM c_tbl WHERE cid NOT IN (SELECT cid FROM blk);
```

What row counts are returned by Query 1 and Query 2?

- [ ] **A.** Query 1 returns `1`; Query 2 returns `3`.
- [ ] **B.** Query 1 returns `1`; Query 2 returns `0`.
- [ ] **C.** Query 1 returns `2`; Query 2 returns `2`.
- [ ] **D.** Query 1 returns `0`; Query 2 returns `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `NOT IN (2, NULL)` expands to `cid != 2 AND cid != NULL`. Because `cid != NULL` is always `UNKNOWN`, the `AND` expression for `1, 3, 4` becomes `TRUE AND UNKNOWN = UNKNOWN`, so no row passes `WHERE`.
- **Option B (Correct):** `IN (2, NULL)` expands to `cid = 2 OR cid = NULL`. For `cid = 2`, `TRUE OR UNKNOWN = TRUE`, so Query 1 returns `1` row. For `NOT IN (2, NULL)`, `cid != 2 AND cid != NULL` never evaluates to `TRUE`, so Query 2 returns `0` rows.
- **Option C (Incorrect):** `NULL` in `blk` does not match any row in `c_tbl` for `IN`, nor does it yield `2` rows for `NOT IN`.
- **Option D (Incorrect):** Query 1 still matches `cid = 2` because `TRUE OR UNKNOWN` evaluates to `TRUE` in SQL three-valued logic.

</details>

---

### 32. Question

On `sql.ipynb` tables `orders` and `customers`, a query combines `GROUP BY` with a window ranking function:

```sql
SELECT c.city, c.name, SUM(o.amount) AS tot,
       DENSE_RANK() OVER (PARTITION BY c.city ORDER BY SUM(o.amount) DESC) AS city_rnk
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.city, c.name;
```

Which statements accurately describe the output of this query? (Select every correct statement.)

- [ ] **A.** The query returns `4` rows total (one per `(city, name)` pair).
- [ ] **B.** Both `'Charlie'` (`Bangalore`, `77000.0`) and `'Bob'` (`Delhi`, `12000.0`) receive `city_rnk = 1`.
- [ ] **C.** `'Dave'` (`Mumbai`, `800.0`) receives `city_rnk = 2`.
- [ ] **D.** `'Bob'` (`Delhi`, `12000.0`) receives `city_rnk = 3` because his total is the 3rd highest overall.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `GROUP BY c.city, c.name` produces `4` groups: `(Bangalore, Charlie, 77000)`, `(Delhi, Bob, 12000)`, `(Mumbai, Alice, 77800)`, and `(Mumbai, Dave, 800)`.
- **Option B (Correct):** `PARTITION BY c.city` creates separate ranking windows for `Bangalore`, `Delhi`, and `Mumbai`. Because `Charlie` is the sole customer in `Bangalore` and `Bob` is the sole customer in `Delhi`, both get `city_rnk = 1`.
- **Option C (Correct):** Inside `Mumbai`, `Alice (77800)` gets `city_rnk = 1` and `Dave (800)` gets `city_rnk = 2`.
- **Option D (Incorrect):** `PARTITION BY c.city` resets the rank to `1` within `Delhi`, rather than ranking globally across cities.

</details>

---

### 33. Question

On the `7` completed orders in `sql.ipynb` (each with a distinct `order_date`), an analyst computes a cumulative grand total:

```sql
SELECT order_id, order_date, amount,
       SUM(amount) OVER (ORDER BY order_date) AS cum_rev
FROM orders
WHERE status = 'completed'
ORDER BY order_date;
```

What is the value of `cum_rev` on row `O4` (`2025-03-12`, `65000`) and on row `O6` (`2025-03-18`, `12000`)?

- [ ] **A.** `O4: 142800.0`, `O6: 154800.0`
- [ ] **B.** `O4: 142800.0`, `O6: 219800.0`
- [ ] **C.** `O4: 77800.0`, `O6: 154800.0`
- [ ] **D.** `O4: 167600.0`, `O6: 167600.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Ordered chronologically, the completed orders are: `O1 (03-01, 65000 → 65000)`, `O2 (03-05, 12000 → 77000)`, `O3 (03-10, 800 → 77800)`, `O4 (03-12, 65000 → 142800)`, `O6 (03-18, 12000 → 154800)`, `O7 (03-20, 800 → 155600)`, `O8 (03-22, 12000 → 167600)`.
- **Option B (Incorrect):** `219800.0` wrongly includes the cancelled `O5 (03-15, 65000)`, which was removed by `WHERE status = 'completed'`.
- **Option C (Incorrect):** `77800.0` is `cum_rev` at `O3`, before adding `O4`'s `65000`.
- **Option D (Incorrect):** `167600.0` would appear on every row only if `ORDER BY order_date` were omitted (`OVER ()`), not when `ORDER BY order_date` specifies a cumulative running window.

</details>

---

### 34. Question

On the `orders` and `products` tables from `sql.ipynb`:

```sql
SELECT p.category, SUM(o.amount) AS rev
FROM orders o
INNER JOIN products p ON o.product_id = p.product_id
WHERE o.status = 'completed'
GROUP BY p.category
ORDER BY rev DESC
LIMIT 2 OFFSET 1;
```

Which categories and revenue totals are returned?

- [ ] **A.** `('Tech', 130000.0)` and `('Furniture', 36000.0)`
- [ ] **B.** `('Furniture', 36000.0)` and `('Office', 1600.0)`
- [ ] **C.** `('Tech', 195000.0)` and `('Furniture', 36000.0)`
- [ ] **D.** `('Furniture', 36000.0)` only

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is `LIMIT 2 OFFSET 0`; `OFFSET 1` skips the top row (`Tech`).
- **Option B (Correct):** Completed revenue by category is `Tech` (`O1 + O4 = 130000.0`), `Furniture` (`O2 + O6 + O8 = 36000.0`), and `Office` (`O3 + O7 = 1600.0`). Sorted by `rev DESC`, `OFFSET 1` skips `Tech` and `LIMIT 2` returns `('Furniture', 36000.0)` and `('Office', 1600.0)`.
- **Option C (Incorrect):** `195000.0` includes cancelled order `O5 (P1, 65000)` and ignores `OFFSET 1`.
- **Option D (Incorrect):** `LIMIT 2` requests up to `2` rows, and `2` rows remain after skipping `Tech`.

</details>

---

### 35. Question

On the `7` completed orders in `sql.ipynb` (whose total completed revenue is `167600.0`):

```sql
SELECT order_id,
       ROUND(amount * 100.0 / SUM(amount) OVER (), 2) AS revenue_pct
FROM orders
WHERE status = 'completed'
ORDER BY order_id;
```

What is the exact `revenue_pct` for order `O1` (`amount = 65000`)? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `38.78`

#### Explanations:
1. `SUM(amount) OVER ()` computes the grand total across all `7` completed orders: `167600.0`.
2. For `O1` (`amount = 65000`): `65000 × 100.0 / 167600 = 38.782816...`.
3. Rounded to 2 decimal places, `revenue_pct = 38.78`.

</details>

---

### 36. Question

In `sql.ipynb`, the cell below executes directly against the `4`-row `customers` table (`4` columns) and `8`-row `orders` table (`6` columns):

```python
print(sql("""SELECT * FROM customers c
LEFT JOIN orders o ON c.customer_id=o.customer_id"""))
```

What is the exact DataFrame shape `(rows, columns)` returned by this notebook cell?

- [ ] **A.** `(4, 10)`
- [ ] **B.** `(8, 9)`
- [ ] **C.** `(8, 10)`
- [ ] **D.** `(8, 6)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Every customer has at least `1` order (`C1: 3`, `C2: 2`, `C3: 2`, `C4: 1`), so `LEFT JOIN` returns `3 + 2 + 2 + 1 = 8` rows, not `4`.
- **Option B (Incorrect):** Unlike `USING (customer_id)`, `SELECT * ... ON c.customer_id = o.customer_id` does **not** merge the duplicate join column; `customer_id` appears twice (`4 + 6 = 10` columns).
- **Option C (Correct):** As printed in `sql.ipynb`, the output has `8` rows (indices `0` to `7`) and `10` columns (`customer_id, name, city, tier, order_id, customer_id, product_id, amount, status, order_date`).
- **Option D (Incorrect):** `6` is only the column count of `orders` alone.

</details>

---

### 37. Question

In `sql.ipynb`, the analyst runs the `LEFT JOIN` anti-pattern cell on the initial dataset (`C1..C4` and `O1..O8`):

```python
print(sql("""SELECT * FROM customers c
LEFT JOIN orders o ON c.customer_id=o.customer_id
Where o.order_id IS NULL"""))
```

Which statements accurately trace this notebook cell's behavior? (Select every correct statement.)

- [ ] **A.** On the initial `sql.ipynb` data, it prints `Empty DataFrame` with `0` rows and `10` columns.
- [ ] **B.** Every one of the `4` customers (`C1, C2, C3, C4`) has at least one matching row in `orders`, so `o.order_id` is never `NULL` after the join.
- [ ] **C.** If a 5th customer `C5` with no orders is added to `customers`, this query returns `1` row with `NULL` (`None`/`NaN`) in all `6` columns from `orders`.
- [ ] **D.** On the initial `sql.ipynb` data, it returns `1` row for `C2` because `O5` was `cancelled`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sql.ipynb` explicitly displays `Empty DataFrame`, `Columns: [customer_id, name, city, tier, order_id, customer_id, product_id, amount, status, order_date]`, `Index: []` (`0` rows, `10` columns).
- **Option B (Correct):** `C1` has `O1, O3, O6`; `C2` has `O2, O5`; `C3` has `O4, O8`; `C4` has `O7`. No customer is unmatched.
- **Option C (Correct):** An unmatched customer `C5` gets `NULL` in `o.order_id` (and all other `orders` columns), satisfying `WHERE o.order_id IS NULL`.
- **Option D (Incorrect):** `C2` has `O2` and `O5` in `orders` regardless of `status`, and `WHERE` does not filter on `status`.

</details>

---

### 38. Question

Trace this exact cell from `sql.ipynb`:

```python
print(sql("""SELECT order_id,amount FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders WHERE status='completed')"""))
```

Which exact `(order_id, amount)` rows are printed in the notebook output?

- [ ] **A.** `O1 (65000.0)` and `O4 (65000.0)` only
- [ ] **B.** `O1 (65000.0)`, `O4 (65000.0)`, and `O5 (65000.0)`
- [ ] **C.** `O1 (65000.0)`, `O4 (65000.0)`, `O5 (65000.0)`, `O2 (12000.0)`, `O6 (12000.0)`, and `O8 (12000.0)`
- [ ] **D.** An empty DataFrame because `AVG(amount)` returns `NULL` inside `WHERE`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** While the *inner* subquery filters `WHERE status='completed'`, the *outer* query has no `status='completed'` filter, so cancelled order `O5 (65000.0)` is also checked against `23942.86` and included!
- **Option B (Correct):** The inner subquery returns `167600 / 7 ≈ 23942.86`. The outer query scans all `8` rows of `orders` and keeps every row with `amount > 23942.86`, which matches `O1 (65000.0)`, `O4 (65000.0)`, and `O5 (65000.0)` — matching the exact output printed in `sql.ipynb`.
- **Option C (Incorrect):** `12000.0` is less than `23942.86`.
- **Option D (Incorrect):** Scalar subqueries returning a single numeric aggregate are completely valid in `WHERE` comparisons.

</details>

---

### 39. Question

Trace this exact subquery cell from `sql.ipynb` (`Top customer per city`):

```python
print(sql("""SELECT city, name, city_total
    FROM (
    SELECT c.city, c.name, SUM(o.amount) AS city_total
    FROM orders o JOIN customers c ON o.customer_id=c.customer_id
    GROUP BY c.city, c.name
) ranked
ORDER BY city, city_total DESC"""))
```

Which statements accurately match the printed DataFrame output in `sql.ipynb`? (Select every correct statement.)

- [ ] **A.** The output contains `4` rows ordered as `Bangalore (Charlie)`, `Delhi (Bob)`, `Mumbai (Alice)`, `Mumbai (Dave)`.
- [ ] **B.** `Bob` in `Delhi` shows `city_total = 77000.0` because `WHERE o.status = 'completed'` was omitted, so cancelled `O5 (65000)` is summed with `O2 (12000)`.
- [ ] **C.** `Alice` in `Mumbai` shows `city_total = 77800.0` and `Dave` in `Mumbai` shows `city_total = 800.0`.
- [ ] **D.** The outer `ORDER BY city, city_total DESC` reduces `Mumbai` to `1` row (`Alice` only).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Alphabetical `city` ordering puts `Bangalore`, then `Delhi`, then `Mumbai` (`Alice` before `Dave` due to `city_total DESC`).
- **Option B (Correct):** Because there is no `WHERE` clause filtering out `'cancelled'`, `Bob`'s `city_total` sums `O2 (12000) + O5 (65000) = 77000.0`, as printed in `sql.ipynb`.
- **Option C (Correct):** `Alice` sums `65000 + 800 + 12000 = 77800.0`, and `Dave` sums `800.0`.
- **Option D (Incorrect):** `ORDER BY` only sorts rows; it does not filter or pick the top-1 per city (hence both `Alice` and `Dave` appear for `Mumbai`).

</details>

---

### 40. Question

Trace the final Window Function cell in `sql.ipynb`:

```python
print(sql("""SELECT order_id, customer_id, amount,
       SUM(amount) OVER () AS grand_total,
       SUM(amount) OVER(PARTITION BY customer_id) AS customer_total,
       RANK() OVER(ORDER BY amount DESC) AS overall_rank,
       ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY amount DESC) AS cust_rank
  FROM ORDERS
  WHERE STATUS='completed'"""))
```

For row `order_id = 'O6'` (`C1`, `amount = 12000.0`), what are the exact values `(grand_total, customer_total, overall_rank, cust_rank)`?

- [ ] **A.** `(167600.0, 77800.0, 3, 2)`
- [ ] **B.** `(167600.0, 77800.0, 2, 2)`
- [ ] **C.** `(232600.0, 77800.0, 4, 2)`
- [ ] **D.** `(167600.0, 12000.0, 3, 1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `WHERE STATUS='completed'` keeps `7` orders summing to `grand_total = 167600.0`. `C1` has `O1 (65000)`, `O6 (12000)`, and `O3 (800)`, so `customer_total = 77800.0`. Overall, `O1` and `O4` (`65000`) tie at `overall_rank = 1`, so `12000` (`O2, O6, O8`) gets `RANK() = 3`. Within `C1` ordered by `amount DESC`, `O1 (65000)` is `1` and `O6 (12000)` is `2` (`cust_rank = 2`).
- **Option B (Incorrect):** `RANK()` skips `2` after the two `65000` orders tie at rank `1`, giving `overall_rank = 3` (not `2`, which would be `DENSE_RANK()`).
- **Option C (Incorrect):** `232600.0` and `overall_rank = 4` wrongly include cancelled `O5 (65000)`.
- **Option D (Incorrect):** `PARTITION BY customer_id` groups all of `C1`'s completed orders together (`77800.0`), not `O6` alone (`12000.0`).

</details>

---

### 41. Question

Trace this two-step CTE query on the `sql.ipynb` tables:

```sql
WITH CustomerTotals AS (
    SELECT customer_id, SUM(amount) AS total_spent
    FROM orders
    WHERE status = 'completed'
    GROUP BY customer_id
),
HighSpenders AS (
    SELECT c.tier, ct.total_spent
    FROM CustomerTotals ct
    INNER JOIN customers c ON ct.customer_id = c.customer_id
    WHERE ct.total_spent > 10000
)
SELECT COUNT(*) AS spender_cnt, SUM(total_spent) AS combined_spend
FROM HighSpenders;
```

What `(spender_cnt, combined_spend)` tuple is returned?

- [ ] **A.** `(2, 154800.0)`
- [ ] **B.** `(3, 166800.0)`
- [ ] **C.** `(3, 231800.0)`
- [ ] **D.** `(4, 167600.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2` and `154800.0` exclude `C2` (`12000.0`), even though `12000 > 10000` satisfies `WHERE ct.total_spent > 10000`.
- **Option B (Correct):** `CustomerTotals` produces `C1: 77800`, `C2: 12000`, `C3: 77000`, `C4: 800`. Filtering `> 10000` in `HighSpenders` keeps `C1, C2, C3` (`3` rows), summing to `77800 + 12000 + 77000 = 166800.0`.
- **Option C (Incorrect):** `231800.0` wrongly includes `C2`'s cancelled order `O5 (65000)`, which was already excluded in `CustomerTotals`.
- **Option D (Incorrect):** `C4` (`800`) fails `total_spent > 10000`, so `4` rows cannot survive.

</details>

---

### 42. Question

Trace this CTE + `ROW_NUMBER()` top-1-per-city pipeline on `sql.ipynb`:

```sql
WITH CitySpend AS (
    SELECT c.city, c.name, SUM(o.amount) AS tot,
           ROW_NUMBER() OVER (PARTITION BY c.city ORDER BY SUM(o.amount) DESC) AS rn
    FROM orders o
    INNER JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.status = 'completed'
    GROUP BY c.city, c.customer_id
)
SELECT city, name, tot
FROM CitySpend
WHERE rn = 1
ORDER BY city;
```

Which rows are returned by the final `SELECT`?

- [ ] **A.** `('Bangalore', 'Charlie', 77000.0)`, `('Delhi', 'Bob', 12000.0)`, `('Mumbai', 'Alice', 77800.0)`
- [ ] **B.** `('Bangalore', 'Charlie', 77000.0)`, `('Delhi', 'Bob', 77000.0)`, `('Mumbai', 'Alice', 77800.0)`
- [ ] **C.** `('Mumbai', 'Alice', 77800.0)` only
- [ ] **D.** All `4` customers, because `ROW_NUMBER()` does not filter rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `CitySpend` computes completed totals per `(city, customer_id)`: `Bangalore: Charlie (77000, rn=1)`, `Delhi: Bob (12000, rn=1)`, `Mumbai: Alice (77800, rn=1)` and `Dave (800, rn=2)`. Filtering `WHERE rn = 1` in the outer query drops `Dave` and returns the top customer in each of the `3` cities.
- **Option B (Incorrect):** `Bob` has `12000.0` completed spend (`O5` is cancelled and excluded by `WHERE o.status = 'completed'`), not `77000.0`.
- **Option C (Incorrect):** `PARTITION BY c.city` assigns `rn = 1` independently for each city, not globally.
- **Option D (Incorrect):** While `ROW_NUMBER()` itself preserves rows inside `CitySpend`, the outer `WHERE rn = 1` filters out `Dave (rn = 2)`.

</details>

---

### 43. Question

Trace the following aggregation pipeline on `orders` and `products` from `sql.ipynb`:

```sql
SELECT SUM(cat_rev)
FROM (
    SELECT p.category, SUM(o.amount) AS cat_rev
    FROM orders o
    INNER JOIN products p ON o.product_id = p.product_id
    WHERE o.status = 'completed'
    GROUP BY p.category
    HAVING SUM(o.amount) > 20000
) sub;
```

What exact scalar total is returned by the outer `SUM(cat_rev)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `166000`

#### Explanations:
1. After `WHERE o.status = 'completed'`, joining with `products` and grouping by `p.category` yields:
   - `Tech` (`O1 + O4`): `65000 + 65000 = 130000`
   - `Furniture` (`O2 + O6 + O8`): `12000 + 12000 + 12000 = 36000`
   - `Office` (`O3 + O7`): `800 + 800 = 1600`
2. `HAVING SUM(o.amount) > 20000` eliminates `Office (1600)`, keeping `Tech (130000)` and `Furniture (36000)`.
3. Outer `SUM(cat_rev) = 130000 + 36000 = 166000`.

</details>

---

### 44. Question

Trace this correlated subquery against all `8` rows of `orders` in `sql.ipynb`:

```sql
SELECT o1.order_id, o1.customer_id, o1.amount
FROM orders o1
WHERE o1.amount > (
    SELECT AVG(o2.amount)
    FROM orders o2
    WHERE o2.customer_id = o1.customer_id
)
ORDER BY o1.order_id;
```

Which `order_id`s are returned by this correlated subquery?

- [ ] **A.** `O1, O4, O5`
- [ ] **B.** `O1, O4, O5, O7`
- [ ] **C.** `O1, O4`
- [ ] **D.** `O1, O2, O4, O5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Compute each customer's average across all their orders in `orders`:
  - `C1` (`65000, 800, 12000`): avg = `77800 / 3 ≈ 25933.33` → only `O1 (65000)` exceeds it.
  - `C2` (`12000, 65000`): avg = `77000 / 2 = 38500` → only `O5 (65000)` exceeds it.
  - `C3` (`65000, 12000`): avg = `77000 / 2 = 38500` → only `O4 (65000)` exceeds it.
  - `C4` (`800`): avg = `800` → `800 > 800` is false (`O7` is excluded).
  Returned rows: `O1, O4, O5`.
- **Option B (Incorrect):** `O7` (`800`) equals `C4`'s average (`800`), so strict `>` excludes it.
- **Option C (Incorrect):** There is no `status = 'completed'` filter in either the outer or inner query, so `O5 (65000)` is evaluated and included.
- **Option D (Incorrect):** `O2` (`12000`) is below `C2`'s average (`38500`).

</details>

---

### 45. Question

Trace this `CASE WHEN` bucketing query on `orders` from `sql.ipynb`:

```sql
SELECT CASE
           WHEN amount >= 50000 THEN 'High'
           WHEN amount >= 10000 THEN 'Medium'
           ELSE 'Low'
       END AS bucket,
       COUNT(*) AS cnt,
       SUM(amount) AS bucket_sum
FROM orders
WHERE status = 'completed'
GROUP BY bucket
ORDER BY bucket;
```

Which `(bucket, cnt, bucket_sum)` result set is returned?

- [ ] **A.** `('High', 2, 130000.0)`, `('Low', 2, 1600.0)`, `('Medium', 3, 36000.0)`
- [ ] **B.** `('High', 3, 195000.0)`, `('Low', 2, 1600.0)`, `('Medium', 3, 36000.0)`
- [ ] **C.** `('High', 2, 130000.0)`, `('Low', 5, 37600.0)`
- [ ] **D.** `('High', 2, 130000.0)`, `('Medium', 3, 36000.0)`, `('Low', 2, 1600.0)` (sorted `High → Medium → Low`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Among the `7` completed orders: `'High'` (`>= 50000`) matches `O1, O4` (`cnt=2, sum=130000.0`); `'Medium'` (`10000..49999`) matches `O2, O6, O8` (`cnt=3, sum=36000.0`); `'Low'` (`< 10000`) matches `O3, O7` (`cnt=2, sum=1600.0`). `ORDER BY bucket` sorts alphabetically: `'High'`, `'Low'`, `'Medium'`.
- **Option B (Incorrect):** Cancelled `O5 (65000)` is filtered out by `WHERE status = 'completed'`, so `'High'` has `cnt = 2`, not `3`.
- **Option C (Incorrect):** `12000 >= 10000` matches the second `WHEN` (`'Medium'`), not `ELSE` (`'Low'`).
- **Option D (Incorrect):** Alphabetical ascending sort (`ORDER BY bucket`) puts `'Low'` before `'Medium'`, not `'Medium'` before `'Low'`.

</details>

---

### 46. Question

Compare placing `o.status = 'cancelled'` inside the `ON` clause versus the `WHERE` clause of a `LEFT JOIN` on `sql.ipynb` tables (`4` customers, `8` orders where only `O5` belonging to `C2` is `'cancelled'`):

```sql
-- Query 1 (condition in ON)
SELECT COUNT(*) AS row_cnt, COUNT(o.order_id) AS matched_orders
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id AND o.status = 'cancelled';

-- Query 2 (condition in WHERE)
SELECT COUNT(*) AS row_cnt, COUNT(o.order_id) AS matched_orders
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'cancelled';
```

What `(row_cnt, matched_orders)` pairs are returned by Query 1 and Query 2?

- [ ] **A.** Query 1 returns `(4, 1)`; Query 2 returns `(1, 1)`.
- [ ] **B.** Query 1 returns `(1, 1)`; Query 2 returns `(1, 1)`.
- [ ] **C.** Query 1 returns `(4, 4)`; Query 2 returns `(4, 1)`.
- [ ] **D.** Query 1 returns `(8, 1)`; Query 2 returns `(1, 1)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Query 1, `o.status = 'cancelled'` is evaluated *during* the `LEFT JOIN`. `C2` matches `O5`, while `C1, C3, C4` still remain in the result with `NULL`s on the `orders` side → `4` rows total (`row_cnt = 4`), with `1` non-NULL `o.order_id` (`matched_orders = 1`). In Query 2, `LEFT JOIN` first produces `8` rows (none with `NULL` `o.status`), and `WHERE o.status = 'cancelled'` then discards all non-cancelled rows, leaving only `(C2, O5)` → `(1, 1)`.
- **Option B (Incorrect):** Query 1 preserves all `4` customers from the left table (`customers`), so `row_cnt` is `4`, not `1`.
- **Option C (Incorrect):** In Query 1, `o.order_id` is `NULL` for `C1, C3, C4`, so `COUNT(o.order_id)` is `1`, not `4`.
- **Option D (Incorrect):** In Query 1, `C1, C3, C4` do not match any cancelled orders, so each appears once (`NULL`-padded), giving `4` rows instead of `8`.

</details>

---

### 47. Question

On the `sql.ipynb` database (`customers`: `C1, C3` are `Gold`; `orders`: `O1 (C1, 65000)`, `O4 (C3, 65000)`, `O5 (C2, 65000)`):

```sql
-- Query 1 (UNION)
SELECT customer_id FROM customers WHERE tier = 'Gold'
UNION
SELECT customer_id FROM orders WHERE amount = 65000;

-- Query 2 (UNION ALL)
SELECT customer_id FROM customers WHERE tier = 'Gold'
UNION ALL
SELECT customer_id FROM orders WHERE amount = 65000;
```

How many rows are returned by Query 1 (`UNION`) vs. Query 2 (`UNION ALL`)?

- [ ] **A.** Query 1 returns `3` rows; Query 2 returns `5` rows.
- [ ] **B.** Query 1 returns `2` rows; Query 2 returns `4` rows.
- [ ] **C.** Query 1 returns `3` rows; Query 2 returns `4` rows.
- [ ] **D.** Query 1 returns `5` rows; Query 2 returns `5` rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The first `SELECT` produces `('C1'), ('C3')` (`2` rows). The second `SELECT` produces `('C1'), ('C3'), ('C2')` (`3` rows). `UNION ALL` stacks them without deduplication: `2 + 3 = 5` rows. `UNION` removes duplicates, leaving `('C1'), ('C2'), ('C3')` (`3` rows).
- **Option B (Incorrect):** `C2` placed `O5 (65000)`, so `C2` appears in the second query even though `C2` is `Silver`.
- **Option C (Incorrect):** Both `C1` and `C3` appear in both queries, so `UNION ALL` keeps `2 + 3 = 5` rows, not `4`.
- **Option D (Incorrect):** `UNION` performs duplicate elimination (`3` rows), unlike `UNION ALL`.

</details>

---

### 48. Question

Suppose the `customers` table from `sql.ipynb` (`C1 Mumbai Gold`, `C2 Delhi Silver`, `C3 Bangalore Gold`, `C4 Mumbai Bronze`) has a 5th row `('C5', 'Eva', 'Mumbai', 'Gold')` inserted, and then a 6th row `('C6', 'Farah', 'Pune', 'Silver')` inserted.

```sql
SELECT COUNT(*)
FROM (
    SELECT DISTINCT city, tier
    FROM customers
) d;
```

How many rows are returned by `SELECT DISTINCT city, tier FROM customers`?

- [ ] **A.** `4`
- [ ] **B.** `5`
- [ ] **C.** `6`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding `('Pune', 'Silver')` introduces a new distinct pair beyond the original `4` rows.
- **Option B (Correct):** `C5 ('Mumbai', 'Gold')` duplicates `C1 ('Mumbai', 'Gold')`, so `DISTINCT` collapses `C1` and `C5` into one pair. The `5` distinct `(city, tier)` pairs are: `('Mumbai', 'Gold')`, `('Delhi', 'Silver')`, `('Bangalore', 'Gold')`, `('Mumbai', 'Bronze')`, and `('Pune', 'Silver')`.
- **Option C (Incorrect):** `6` fails to deduplicate `C1` and `C5` which share `('Mumbai', 'Gold')`.
- **Option D (Incorrect):** `3` counts only distinct `tier` values (`Gold, Silver, Bronze`) instead of `(city, tier)` pairs.

</details>

---

### 49. Question

Trace this CTE + `JOIN` pipeline on `orders` and `products` from `sql.ipynb` (`P1: unit_price = 65000`, `P2: unit_price = 12000`, `P3: unit_price = 800`):

```sql
WITH ProdRev AS (
    SELECT product_id, SUM(amount) AS rev
    FROM orders
    WHERE status = 'completed'
    GROUP BY product_id
)
SELECT CAST(SUM(pr.rev / p.unit_price) AS INTEGER) AS total_units_sold
FROM ProdRev pr
INNER JOIN products p ON pr.product_id = p.product_id;
```

What is the exact integer value of `total_units_sold`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
1. `ProdRev` sums completed revenue per product:
   - `P1`: `O1 (65000) + O4 (65000) = 130000` → `130000 / 65000 = 2` units.
   - `P2`: `O2 (12000) + O6 (12000) + O8 (12000) = 36000` → `36000 / 12000 = 3` units.
   - `P3`: `O3 (800) + O7 (800) = 1600` → `1600 / 800 = 2` units.
2. Total units sold across all completed orders = `2 + 3 + 2 = 7`.

</details>

---

### 50. Question

Suppose customer `('C5', 'Eva', 'Pune', 'Silver')` (with zero orders) is present in `customers`, alongside the `8` orders in `sql.ipynb` (`7` `'completed'`, `1` `'cancelled'`). An analyst wants to keep **all customers** while showing only their `'completed'` orders, and writes two versions:

```sql
-- Version 1 (Buggy)
SELECT COUNT(*) FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.status = 'completed';

-- Version 2 (Fixed)
SELECT COUNT(*) FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id AND o.status = 'completed';
```

Which statements accurately explain the quantitative difference between Version 1 and Version 2? (Select every correct statement.)

- [ ] **A.** Version 1 returns `7` rows because `WHERE o.status = 'completed'` drops both cancelled `O5` and the `NULL`-padded row for `C5` (`NULL = 'completed'` is UNKNOWN), silently turning the `LEFT JOIN` into an `INNER JOIN`.
- [ ] **B.** Version 2 returns `8` rows (`7` completed orders for `C1..C4` plus `1` `NULL`-padded row for `C5`).
- [ ] **C.** Version 1 returns `8` rows because `LEFT JOIN` overrides the `WHERE` clause to preserve `C5`.
- [ ] **D.** In Version 2, if `C2` had *only* cancelled order `O5` and no completed orders, `C2` would still appear as `1` `NULL`-padded row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Filtering a column from the right table (`o.status = 'completed'`) in `WHERE` eliminates any row where `o.status IS NULL` (such as `C5`), negating the outer join and returning only the `7` completed order rows.
- **Option B (Correct):** Moving `o.status = 'completed'` into the `ON` clause filters `orders` *before* outer-join padding, so all `7` completed matches remain and `C5` is preserved as the 8th row with `NULL`s.
- **Option C (Incorrect):** `WHERE` executes *after* `LEFT JOIN`, so `LEFT JOIN` never overrides `WHERE`.
- **Option D (Correct):** With `o.status = 'completed'` in `ON`, any customer with zero completed orders (even if they placed cancelled orders) finds no match in `ON` and is preserved with `NULL`s on the `orders` side.

</details>
