### 1. Question

```rust
Orders!E2:E11 (amount):
[65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000]

Formula: =SUM(Orders!$E$2:$E$11)
```

What whole number does the formula above return across all 10 orders? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `333800`

#### Explanations:

Adding all 10 order amounts in `Orders!E2:E11`:

- Four `65,000` orders (`O1001`, `O1004`, `O1005`, `O1009`) = `260,000`
- Three `12,000` orders (`O1002`, `O1006`, `O1010`) = `36,000`
- Remaining orders (`800 + 15,000 + 22,000`) = `37,800`
  Total = `260,000 + 36,000 + 37,800 = 333,800`.

</details>

---

### 2. Question

```rust
Orders!E2:E11 (10 rows):
[65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000]

Formula: =AVERAGE(Orders!$E$2:$E$11)
```

What value does `=AVERAGE(Orders!$E$2:$E$11)` evaluate to?

- [ ] **A.** `30,900`
- [ ] **B.** `33,380`
- [ ] **C.** `44,142.86`
- [ ] **D.** `28,500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `30,900` divides only completed revenue (`309,000`) by `10`.
- **Option B (Correct):** Total across all 10 orders is `333,800`, and `333,800 / 10 = 33,380`.
- **Option C (Incorrect):** `44,142.86` is `AVERAGEIF` for completed orders only (`309,000 / 7`).
- **Option D (Incorrect):** `28,500` is the completed average for `SMB` orders (`114,000 / 4`).

</details>

---

### 3. Question

```rust
Range A2:A9 contains:
[65000, 0, "", "pending", 12000, 800, "cancelled", 15000]
(where "" represents a truly empty cell)
```

What exact pair of integers do `=COUNT(A2:A9)` and `=COUNTA(A2:A9)` return respectively?

- [ ] **A.** `COUNT = 4`, `COUNTA = 7`
- [ ] **B.** `COUNT = 5`, `COUNTA = 7`
- [ ] **C.** `COUNT = 5`, `COUNTA = 8`
- [ ] **D.** `COUNT = 7`, `COUNTA = 8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `0` in `A3` is numeric, so `COUNT` includes it (5 numbers, not 4).
- **Option B (Correct):** `COUNT` counts the 5 numeric cells (`65000`, `0`, `12000`, `800`, `15000`). `COUNTA` counts all non-empty cells (those 5 numbers plus `"pending"` and `"cancelled"` = `7`), skipping only the empty cell `A4`.
- **Option C (Incorrect):** Empty cell `A4` is excluded by `COUNTA`.
- **Option D (Incorrect):** Text strings `"pending"` and `"cancelled"` are excluded by `COUNT`.

</details>

---

### 4. Question

```rust
Orders!E2:E11: [65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000]

Formula: =MAX(Orders!$E$2:$E$11) - MIN(Orders!$E$2:$E$11)
```

What value does the formula above return?

- [ ] **A.** `53,000`
- [ ] **B.** `64,200`
- [ ] **C.** `65,000`
- [ ] **D.** `43,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `65,000 - 12,000 = 53,000` mistakenly uses the smallest *completed* order (`12,000`) instead of `MIN` across all rows (`800`).
- **Option B (Correct):** `MAX(E2:E11) = 65,000` and `MIN(E2:E11) = 800` (`O1003`), so `65,000 - 800 = 64,200`.
- **Option C (Incorrect):** `65,000` is `MAX` alone without subtracting `MIN`.
- **Option D (Incorrect):** `65,000 - 22,000 = 43,000` uses `O1008` instead of `MIN`.

</details>

---

### 5. Question

```rust
Orders!D2:D11 (region): ["North", "South", "North", "East", "South", "East", "West", "South", "North", "North"]
Orders!F2:F11 (status): ["completed", "completed", "cancelled", "completed", "completed", "cancelled", "completed", "completed", "completed", "pending"]
```

Select every exact `COUNTIF` evaluation on `Orders`.

- [ ] **A.** `=COUNTIF(Orders!$F$2:$F$11, "completed")` returns `7`
- [ ] **B.** `=COUNTIF(Orders!$F$2:$F$11, "cancelled")` returns `2`
- [ ] **C.** `=COUNTIF(Orders!$D$2:$D$11, "North")` returns `4`
- [ ] **D.** `=COUNTIF(Orders!$D$2:$D$11, "South")` returns `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `"completed"` appears 7 times (`O1001, O1002, O1004, O1005, O1007, O1008, O1009`).
- **Option B (Correct):** `"cancelled"` appears 2 times (`O1003, O1006`).
- **Option C (Correct):** `"North"` appears 4 times (`O1001, O1003, O1009, O1010`).
- **Option D (Incorrect):** `"South"` appears `3` times (`O1002, O1005, O1008`), not `2`.

</details>

---

### 6. Question

```rust
Dashboard!B3:
=SUMIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)
```

What exact total does `Dashboard!B3` evaluate to?

- [ ] **A.** `333,800`
- [ ] **B.** `309,000`
- [ ] **C.** `321,000`
- [ ] **D.** `294,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `333,800` includes cancelled (`12,800`) and pending (`12,000`) rows.
- **Option B (Correct):** Summing `Orders!E2:E11` where `status = "completed"`: `65,000 + 12,000 + 65,000 + 65,000 + 15,000 + 22,000 + 65,000 = 309,000`.
- **Option C (Incorrect):** `321,000` erroneously includes the `"pending"` order `O1010` (`12,000`).
- **Option D (Incorrect):** `294,000` omits `O1007` (`15,000`).

</details>

---

### 7. Question

```rust
Dashboard!B4:
=COUNTIFS(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11, ">50000")
```

What integer does `Dashboard!B4` evaluate to?

- [ ] **A.** `3`
- [ ] **B.** `4`
- [ ] **C.** `5`
- [ ] **D.** `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `3` misses `O1005` (`South`, `65,000`, `completed`).
- **Option B (Correct):** Exactly four rows satisfy both `"completed"` and `>50000`: `O1001`, `O1004`, `O1005`, and `O1009` (all `65,000`).
- **Option C (Incorrect):** `O1008` is `22,000`, which fails `>50000`.
- **Option D (Incorrect):** `7` counts all completed orders regardless of amount.

</details>

---

### 8. Question

```rust
Dashboard!B5:
=AVERAGEIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)
```

What value does `Dashboard!B5` evaluate to, rounded to 2 decimal places?

- [ ] **A.** `33,380.00`
- [ ] **B.** `44,142.86`
- [ ] **C.** `30,900.00`
- [ ] **D.** `41,560.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `33,380.00` is the unfiltered average across all 10 orders.
- **Option B (Correct):** Total completed revenue (`309,000`) divided by `7` completed orders = `44,142.85714... ≈ 44,142.86`.
- **Option C (Incorrect):** `30,900.00` divides `309,000` by `10` instead of `7`.
- **Option D (Incorrect):** `41,560.00` is the unfiltered average of the 5 `Enterprise` orders (`207,800 / 5`).

</details>

---

### 9. Question

```rust
Dashboard!B10 (where A10 = "Enterprise"):
=SUMIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, A10, Orders!$F$2:$F$11, "completed")
```

What whole number does `Dashboard!B10` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `195000`

#### Explanations:

`Enterprise` rows in `Orders` are `O1001` (`65,000`, completed), `O1003` (`800`, cancelled), `O1004` (`65,000`, completed), `O1006` (`12,000`, cancelled), and `O1009` (`65,000`, completed).
Filtering to `status = "completed"` leaves `O1001 + O1004 + O1009 = 65,000 + 65,000 + 65,000 = 195,000`.

</details>

---

### 10. Question

```rust
Dashboard!B11 (where A11 = "SMB"):
=SUMIFS(Orders!$E$2:$E$11, Orders!$H$2:$H$11, A11, Orders!$F$2:$F$11, "completed")
```

What exact value does `Dashboard!B11` evaluate to?

- [ ] **A.** `126,000`
- [ ] **B.** `114,000`
- [ ] **C.** `99,000`
- [ ] **D.** `102,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `126,000` includes the pending SMB order `O1010` (`12,000`).
- **Option B (Correct):** Completed SMB orders are `O1002` (`12,000`), `O1005` (`65,000`), `O1007` (`15,000`), and `O1008` (`22,000`), totaling `114,000`.
- **Option C (Incorrect):** `99,000` omits `O1007` (`15,000`, West).
- **Option D (Incorrect):** `102,000` omits `O1002` (`12,000`) while subtracting/adding inconsistently.

</details>

---

### 11. Question

```rust
Orders!C2:C11 (product): ["Laptop", "Chair", "Notebook", "Laptop", "Laptop", "Chair", "Monitor", "Desk", "Laptop", "Chair"]
Orders!E2:E11 (amount):  [65000, 12000, 800, 65000, 65000, 12000, 15000, 22000, 65000, 12000]
```

Select every true conditional formula result on `Orders!C2:C11` and `Orders!E2:E11`.

- [ ] **A.** `=COUNTIF(Orders!$E$2:$E$11, ">20000")` returns `5`
- [ ] **B.** `=SUMIF(Orders!$E$2:$E$11, ">20000")` returns `282,000`
- [ ] **C.** `=COUNTIF(Orders!$E$2:$E$11, "<=12000")` returns `4`
- [ ] **D.** `=SUMIF(Orders!$E$2:$E$11, "<=12000")` returns `36,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Values strictly `>20000` are the four `65,000` rows plus `22,000` (`O1008`) → `5` rows.
- **Option B (Correct):** `4 × 65,000 + 22,000 = 260,000 + 22,000 = 282,000`.
- **Option C (Correct):** Values `<=12000` are the three `12,000` rows plus `800` (`O1003`) → `4` rows.
- **Option D (Incorrect):** `3 × 12,000 + 800 = 36,800`, not `36,000`.

</details>

---

### 12. Question

```rust
Formula:
=AVERAGEIFS(Orders!$E$2:$E$11, Orders!$D$2:$D$11, "South", Orders!$F$2:$F$11, "completed")
```

What value does the `AVERAGEIFS` formula above return?

- [ ] **A.** `33,000`
- [ ] **B.** `49,500`
- [ ] **C.** `38,500`
- [ ] **D.** `99,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** South has 3 completed orders: `O1002` (`12,000`), `O1005` (`65,000`), and `O1008` (`22,000`). Their average is `(12,000 + 65,000 + 22,000) / 3 = 99,000 / 3 = 33,000`.
- **Option B (Incorrect):** `49,500` divides `99,000` by `2` instead of `3`.
- **Option C (Incorrect):** `38,500` is the all-status average for `East` (`77,000 / 2`).
- **Option D (Incorrect):** `99,000` is the sum (`SUMIFS`), not the average.

</details>

---

### 13. Question

```rust
Customers!$A$2:$D$6:
A2: C01 | B2: Alice   | C2: Mumbai    | D2: Enterprise
A3: C02 | B3: Bob     | C3: Pune      | D3: SMB
A4: C03 | B4: Charlie | C4: Mumbai    | D4: Enterprise
A5: C04 | B5: Diana   | C5: Delhi     | D5: SMB
A6: C05 | B6: Eve     | C6: Bangalore | D6: SMB

F1: =VLOOKUP("C04", Customers!$A$2:$D$6, 3, FALSE)
F2: =VLOOKUP("C04", Customers!$A$2:$D$6, 4, FALSE)
```

What do `F1` and `F2` evaluate to?

- [ ] **A.** `F1 = "Diana"`, `F2 = "Delhi"`
- [ ] **B.** `F1 = "Delhi"`, `F2 = "SMB"`
- [ ] **C.** `F1 = "Bangalore"`, `F2 = "SMB"`
- [ ] **D.** `F1 = "Pune"`, `F2 = "Enterprise"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `"Diana"` is column 2 (`B5`), not column 3.
- **Option B (Correct):** `"C04"` matches row 5 (`A5`). Column 3 (`C5`) returns `"Delhi"` and column 4 (`D5`) returns `"SMB"`.
- **Option C (Incorrect):** `"Bangalore"` belongs to `"C05"` (`Eve`).
- **Option D (Incorrect):** `"Pune"` belongs to `"C02"` and `"Enterprise"` belongs to `"C01"`/`"C03"`.

</details>

---

### 14. Question

```rust
Tiers!$A$2:$B$5 (sorted ascending by Min Amount):
A2:     0 | B2:  2%
A3: 10000 | B3:  5%
A4: 25000 | B4:  8%
A5: 50000 | B5: 12%

Formula: =VLOOKUP(amount, Tiers!$A$2:$B$5, 2, TRUE)
```

Select every accurate approximate-match (`TRUE`) evaluation for the given `amount` inputs.

- [ ] **A.** `amount = 8000` → returns `2%`
- [ ] **B.** `amount = 22000` → returns `5%`
- [ ] **C.** `amount = 25000` → returns `8%`
- [ ] **D.** `amount = 49999` → returns `12%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Largest threshold `≤ 8000` is `0` → `2%`.
- **Option B (Correct):** Largest threshold `≤ 22000` is `10000` → `5%`.
- **Option C (Correct):** Exact boundary `25000` matches row 4 → `8%`.
- **Option D (Incorrect):** Largest threshold `≤ 49999` is `25000` (`8%`), not `50000` (`12%`).

</details>

---

### 15. Question

```rust
Customers!$A$2:$D$6:
A2: C01 | B2: Alice
A3: C02 | B3: Bob
A4: C03 | B4: Charlie
A5: C04 | B5: Diana
A6: C05 | B6: Eve

Formula: =INDEX(Customers!$B$2:$B$6, MATCH("C03", Customers!$A$2:$A$6, 0))
```

What does the `INDEX`/`MATCH` formula above return?

- [ ] **A.** `3`
- [ ] **B.** `"Charlie"`
- [ ] **C.** `"Mumbai"`
- [ ] **D.** `"C03"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `3` is only the intermediate result of `MATCH("C03", Customers!$A$2:$A$6, 0)`.
- **Option B (Correct):** `MATCH` finds `"C03"` at relative index `3` in `$A$2:$A$6`, and `INDEX($B$2:$B$6, 3)` returns the 3rd name: `"Charlie"`.
- **Option C (Incorrect):** `"Mumbai"` is in column C, whereas `INDEX` operates on `$B$2:$B$6`.
- **Option D (Incorrect):** `"C03"` is the lookup key in column A, not the return column B.

</details>

---

### 16. Question

```rust
Nested IF formula for bonus calculation:
=IF(E9>50000, E9*0.10, IF(E9>=15000, E9*0.05, 0))

Orders Row 9 (O1008): E9 = 22000
```

What exact numeric bonus does the nested `IF` formula return for `E9 = 22000`?

- [ ] **A.** `2,200`
- [ ] **B.** `1,100`
- [ ] **C.** `0`
- [ ] **D.** `22,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `2,200` (`10%`) applies only when `E9 > 50,000`.
- **Option B (Correct):** `22,000 > 50,000` is `FALSE`, so execution enters the second `IF`: `22,000 >= 15,000` is `TRUE`, returning `22,000 × 0.05 = 1,100`.
- **Option C (Incorrect):** `0` applies only when `E9 < 15,000`.
- **Option D (Incorrect):** The formula multiplies by `0.05`, not `1`.

</details>

---

### 17. Question

```rust
Orders rows:
Row 2  (O1001): region="North", amount=65000, status="completed", segment="Enterprise"
Row 4  (O1003): region="North", amount=800,   status="cancelled", segment="Enterprise"
Row 8  (O1007): region="West",  amount=15000, status="completed", segment="SMB"
Row 11 (O1010): region="North", amount=12000, status="pending",   segment="SMB"
```

Select every formula below that evaluates to `TRUE`.

- [ ] **A.** `=AND(D2="North", E2>50000, F2="completed")`
- [ ] **B.** `=OR(F4="cancelled", F4="pending")`
- [ ] **C.** `=AND(H8="SMB", OR(D8="West", D8="East"))`
- [ ] **D.** `=AND(D11="North", F11="completed")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** For `O1001` (row 2), `D2="North"`, `65000>50000`, and `F2="completed"` are all `TRUE`, so `AND` returns `TRUE`.
- **Option B (Correct):** For `O1003` (row 4), `F4="cancelled"` is `TRUE`, so `OR` returns `TRUE`.
- **Option C (Correct):** For `O1007` (row 8), `H8="SMB"` is `TRUE` and `D8="West"` makes the inner `OR` `TRUE`, so `AND` returns `TRUE`.
- **Option D (Incorrect):** For `O1010` (row 11), `F11` is `"pending"`, not `"completed"`, so `AND` returns `FALSE`.

</details>

---

### 18. Question

```rust
Orders rows matching Laptop in North:
O1001 | C01 | Laptop | North | 65000 | completed
O1009 | C01 | Laptop | North | 65000 | completed

Formula: =SUMIFS(Orders!$E$2:$E$11, Orders!$C$2:$C$11, "Laptop", Orders!$D$2:$D$11, "North")
```

What whole number does the `SUMIFS` formula above return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `130000`

#### Explanations:

Two rows satisfy `product = "Laptop"` AND `region = "North"`: `O1001` (`65,000`) and `O1009` (`65,000`).
`SUMIFS` returns `65,000 + 65,000 = 130,000`.

</details>

---

### 19. Question

```rust
Enterprise rows in Orders (H2:H11 = "Enterprise"):
O1001: 65,000 | O1003: 800 | O1004: 65,000 | O1006: 12,000 | O1009: 65,000

Formula: =AVERAGEIF(Orders!$H$2:$H$11, "Enterprise", Orders!$E$2:$E$11)
```

What exact value does `=AVERAGEIF(Orders!$H$2:$H$11, "Enterprise", Orders!$E$2:$E$11)` return?

- [ ] **A.** `65,000`
- [ ] **B.** `41,560`
- [ ] **C.** `39,000`
- [ ] **D.** `207,800`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `65,000` is the average of only the 3 *completed* Enterprise orders (`195,000 / 3`).
- **Option B (Correct):** Without a `status` filter, all 5 Enterprise orders sum to `65,000 + 800 + 65,000 + 12,000 + 65,000 = 207,800`; dividing by `5` gives `41,560`.
- **Option C (Incorrect):** `39,000` divides `195,000` by `5` (mixing completed numerator with all-status denominator).
- **Option D (Incorrect):** `207,800` is the sum, not the average.

</details>

---

### 20. Question

```rust
Orders Mumbai rows (G2:G11 = "Mumbai"):
O1001: completed | O1003: cancelled | O1004: completed | O1006: cancelled | O1009: completed

Formula: =COUNTIFS(Orders!$G$2:$G$11, "Mumbai", Orders!$F$2:$F$11, "<>completed")
```

What integer does `COUNTIFS` return when using the `"<>completed"` (not equal to `"completed"`) criterion?

- [ ] **A.** `3`
- [ ] **B.** `2`
- [ ] **C.** `5`
- [ ] **D.** `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `3` is the count of *completed* Mumbai orders.
- **Option B (Correct):** Out of the 5 Mumbai orders, `O1003` and `O1006` have `status = "cancelled"` (`<> "completed"`), giving `2`.
- **Option C (Incorrect):** `5` is the total count of all Mumbai orders.
- **Option D (Incorrect):** `"<>completed"` is valid criteria syntax for "not equal to completed".

</details>

---

### 21. Question

```rust
Correct Completed Average: =AVERAGEIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)
Buggy Average:             =SUMIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11) / COUNTA(Orders!$E$2:$E$11)
```

By how much does the Correct Completed Average exceed the Buggy Average, rounded to 2 decimal places?

- [ ] **A.** `10,762.86`
- [ ] **B.** `13,242.86`
- [ ] **C.** `30,900.00`
- [ ] **D.** `2,480.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `10,762.86` is the difference between completed average (`44,142.86`) and *overall* average (`33,380.00`).
- **Option B (Correct):** Correct Completed Average = `309,000 / 7 = 44,142.8571...`. Buggy Average = `309,000 / 10 = 30,900.00`. Difference = `44,142.8571... - 30,900 = 13,242.8571... ≈ 13,242.86`.
- **Option C (Incorrect):** `30,900.00` is the Buggy Average itself.
- **Option D (Incorrect):** `2,480.00` divides `24,800` by `10`.

</details>

---

### 22. Question

```rust
Dashboard Completed Segment Metrics:
Enterprise: revenue = 195,000 (3 completed orders)
SMB:        revenue = 114,000 (4 completed orders)
Total Completed Revenue = 309,000
```

Select every accurate multi-step comparison between `Enterprise` and `SMB` completed orders.

- [ ] **A.** `Enterprise` accounts for `63.11%` of Total Completed Revenue, while `SMB` accounts for `36.89%`
- [ ] **B.** `Enterprise` completed Average Order Value (`65,000`) exceeds `SMB` completed Average Order Value (`28,500`) by `36,500`
- [ ] **C.** `Enterprise` completed revenue exceeds `SMB` completed revenue by `81,000`
- [ ] **D.** `Enterprise` has more completed orders (`5`) than `SMB` (`4`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `195,000 / 309,000 = 63.11%`; `114,000 / 309,000 = 36.89%` (`63.11% + 36.89% = 100.00%`).
- **Option B (Correct):** Enterprise completed AOV = `195,000 / 3 = 65,000`; SMB completed AOV = `114,000 / 4 = 28,500`; difference = `65,000 - 28,500 = 36,500`.
- **Option C (Correct):** `195,000 - 114,000 = 81,000`.
- **Option D (Incorrect):** Enterprise has `3` completed orders (`5` total across all statuses), fewer than SMB's `4` completed orders.

</details>

---

### 23. Question

```rust
CommissionTable!$A$2:$B$4 (sorted ascending):
A2:     0 | B2:  2%
A3: 15000 | B3:  5%
A4: 50000 | B4: 10%

For each completed order in Orders (rows 2..11), commission is computed as:
=IF(F2="completed", E2 * VLOOKUP(E2, CommissionTable!$A$2:$B$4, 2, TRUE), 0)

Completed order amounts: [65000, 12000, 65000, 65000, 15000, 22000, 65000]
```

What is the total commission (`=SUM(...)`) across all 7 completed orders?

- [ ] **A.** `26,000`
- [ ] **B.** `28,090`
- [ ] **C.** `30,900`
- [ ] **D.** `27,340`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `26,000` counts only the four `65,000` orders (`4 × 6,500`) and forgets the `12,000`, `15,000`, and `22,000` orders.
- **Option B (Correct):** Evaluating `VLOOKUP(E, ..., 2, TRUE)` per completed order:
  - `12,000` (`O1002`) → tier `0` (`2%`) → `12,000 × 0.02 = 240`
  - `15,000` (`O1007`) → exact boundary `15,000` (`5%`) → `15,000 × 0.05 = 750`
  - `22,000` (`O1008`) → tier `15,000` (`5%`) → `22,000 × 0.05 = 1,100`
  - Four `65,000` orders (`O1001, O1004, O1005, O1009`) → tier `50,000` (`10%`) → `4 × 6,500 = 26,000`
    Total = `240 + 750 + 1,100 + 26,000 = 28,090`.
- **Option C (Incorrect):** `30,900` applies a flat `10%` to all `309,000`.
- **Option D (Incorrect):** `27,340` undercounts `O1007` (`15,000`) at `0%` instead of `5%`.

</details>

---

### 24. Question

```rust
Pivot_Region (completed only):
North: 130,000 (2) | South: 99,000 (3) | East: 65,000 (1) | West: 15,000 (1)

Orders all-status amounts by region:
North: 65000 + 800 + 65000 + 12000 | South: 12000 + 65000 + 22000
East:  65000 + 12000               | West:  15000
```

Select every accurate difference (`All-Status Regional Sum - Completed Regional Sum`) across the four regions.

- [ ] **A.** `North`: `142,800 - 130,000 = 12,800`
- [ ] **B.** `South`: `99,000 - 99,000 = 0`
- [ ] **C.** `East`: `77,000 - 65,000 = 12,000`
- [ ] **D.** `West`: `27,000 - 15,000 = 12,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** North has `O1003` (`800`, cancelled) + `O1010` (`12,000`, pending), so all-status is `142,800`, exceeding completed (`130,000`) by `12,800`.
- **Option B (Correct):** All 3 South orders are completed (`99,000 - 99,000 = 0`).
- **Option C (Correct):** East has `O1006` (`12,000`, cancelled), so `77,000 - 65,000 = 12,000`.
- **Option D (Incorrect):** West has only `O1007` (`15,000`, completed), so the difference is `0`, not `12,000`.

</details>

---

### 25. Question

```rust
Formula:
=SUMIFS(Orders!$E$2:$E$11, Orders!$D$2:$D$11, INDEX(Pivot_Region!A4:A7, MATCH(MAX(Pivot_Region!B4:B7), Pivot_Region!B4:B7, 0)))
```

Evaluate the multi-step formula above from inside out. What exact number does it return?

- [ ] **A.** `130,000`
- [ ] **B.** `142,800`
- [ ] **C.** `99,000`
- [ ] **D.** `309,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `130,000` is *completed* North revenue, whereas the outer `SUMIFS` has only one condition (`region = "North"`) and no `status = "completed"` filter.
- **Option B (Correct):** First, `INDEX(Pivot_Region!A4:A7, MATCH(MAX(Pivot_Region!B4:B7), Pivot_Region!B4:B7, 0))` evaluates to `"North"`. Then `SUMIFS(Orders!$E$2:$E$11, Orders!$D$2:$D$11, "North")` sums all 4 North orders (`65,000 + 800 + 65,000 + 12,000 = 142,800`).
- **Option C (Incorrect):** `99,000` is South's revenue, not the top region.
- **Option D (Incorrect):** `309,000` is Grand Total completed revenue across all regions.

</details>

---

### 26. Question

```rust
Session16_Dashboard_Answer_Key.xlsx references:
Dashboard!B3  = 309,000  (Total Completed Revenue)
Dashboard!B10 = 195,000  (Enterprise Completed Revenue)
Pivot_Region!B5 = 99,000 (South Completed Revenue)

Formula: =Dashboard!B3 - Dashboard!B10 - Pivot_Region!B5
```

What exact value does the formula above evaluate to, and which single completed order in `Orders` equals that amount?

- [ ] **A.** `15,000` (equals `O1007`, West, Monitor)
- [ ] **B.** `12,000` (equals `O1002`, South, Chair)
- [ ] **C.** `114,000` (equals total SMB completed revenue)
- [ ] **D.** `22,000` (equals `O1008`, South, Desk)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `309,000 - 195,000 = 114,000` (SMB completed revenue). Subtracting South (`99,000`, all SMB) leaves `114,000 - 99,000 = 15,000`, which is the sole remaining SMB completed order `O1007` (`West`, `Monitor`, `15,000`).
- **Option B (Incorrect):** `O1002` (`12,000`) is already inside `Pivot_Region!B5` (`99,000`).
- **Option C (Incorrect):** `114,000` is before subtracting `Pivot_Region!B5`.
- **Option D (Incorrect):** `O1008` (`22,000`) is already inside `Pivot_Region!B5`.

</details>

---

### 27. Question

```rust
Non-completed orders in Orders:
O1003:   800 (cancelled)
O1006: 12000 (cancelled)
O1010: 12000 (pending)

Formula: =AVERAGEIF(Orders!$F$2:$F$11, "<>completed", Orders!$E$2:$E$11)
```

What does `=AVERAGEIF(Orders!$F$2:$F$11, "<>completed", Orders!$E$2:$E$11)` return? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8266.67`

#### Explanations:

Three rows satisfy `status <> "completed"`:

- `O1003` (`800`, cancelled)
- `O1006` (`12,000`, cancelled)
- `O1010` (`12,000`, pending)
  Sum = `800 + 12,000 + 12,000 = 24,800`.
  Average = `24,800 / 3 = 8,266.6666...`, which rounds to `8266.67`.

</details>

---

### 28. Question

```rust
Completed orders by product in Orders:
Laptop:  4 orders × 65,000 = 260,000
Chair:   1 order  × 12,000 =  12,000
Monitor: 1 order  × 15,000 =  15,000
Desk:    1 order  × 22,000 =  22,000
```

Suppose a `10%` discount is applied to all completed `Laptop` orders while all other completed products keep `0%` discount. What is the new Total Completed Revenue?

- [ ] **A.** `278,100`
- [ ] **B.** `283,000`
- [ ] **C.** `260,000`
- [ ] **D.** `285,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `278,100` discounts all `309,000` by `10%` instead of only `Laptop` orders.
- **Option B (Correct):** Discounted Laptop completed revenue = `260,000 × 0.90 = 234,000`. Non-Laptop completed revenue = `12,000 + 15,000 + 22,000 = 49,000`. New total = `234,000 + 49,000 = 283,000`.
- **Option C (Incorrect):** `260,000` is the pre-discount Laptop revenue.
- **Option D (Incorrect):** `285,000` subtracts `24,000` instead of `26,000` (`10%` of `260,000`).

</details>

---

### 29. Question

```rust
Pivot Table configuration on Orders!A1:H11:
- Rows: city (Mumbai, Pune, Delhi, Bangalore)
- Columns: status (completed, cancelled, pending)
- Values: Sum of amount
```

Select every exact interior cell value in this `City × Status` Pivot Table.

- [ ] **A.** `(Mumbai, completed)` = `195,000`
- [ ] **B.** `(Mumbai, cancelled)` = `12,800`
- [ ] **C.** `(Pune, completed)` = `99,000`
- [ ] **D.** `(Bangalore, completed)` = `12,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Completed Mumbai orders are `O1001`, `O1004`, and `O1009` (`3 × 65,000 = 195,000`).
- **Option B (Correct):** Cancelled Mumbai orders are `O1003` (`800`) and `O1006` (`12,000`), totaling `12,800`.
- **Option C (Correct):** Completed Pune orders are `O1002` (`12,000`), `O1005` (`65,000`), and `O1008` (`22,000`), totaling `99,000`.
- **Option D (Incorrect):** `O1010` (`Bangalore`, `12,000`) has `status = "pending"`, so `(Bangalore, pending) = 12,000` and `(Bangalore, completed) = 0` (blank).

</details>

---

### 30. Question

```rust
Formula:
=SUMIFS(Orders!$E$2:$E$11, Orders!$C$2:$C$11, "<>Laptop", Orders!$F$2:$F$11, "completed")
```

What exact value does the formula above return?

- [ ] **A.** `73,800`
- [ ] **B.** `49,000`
- [ ] **C.** `37,000`
- [ ] **D.** `260,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `73,800` includes non-completed non-Laptop orders (`O1003` `800`, `O1006` `12,000`, `O1010` `12,000`).
- **Option B (Correct):** Completed orders where `product <> "Laptop"` are `O1002` (`Chair`, `12,000`), `O1007` (`Monitor`, `15,000`), and `O1008` (`Desk`, `22,000`), totaling `12,000 + 15,000 + 22,000 = 49,000`.
- **Option C (Incorrect):** `37,000` omits `O1002` (`12,000`).
- **Option D (Incorrect):** `260,000` is the sum for `"Laptop"`, not `"<>Laptop"`.

</details>

---

### 31. Question

```rust
Orders rows with cust_id = "C01":
O1001 | C01 | Laptop   | North | 65000 | completed
O1003 | C01 | Notebook | North |   800 | cancelled
O1009 | C01 | Laptop   | North | 65000 | completed

F1: =COUNTIF(Orders!$B$2:$B$11, "C01")
F2: =COUNTIFS(Orders!$B$2:$B$11, "C01", Orders!$E$2:$E$11, ">=1000")
```

What pair of values do `F1` and `F2` return?

- [ ] **A.** `F1 = 3`, `F2 = 2`
- [ ] **B.** `F1 = 2`, `F2 = 2`
- [ ] **C.** `F1 = 3`, `F2 = 3`
- [ ] **D.** `F1 = 3`, `F2 = 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `C01` placed 3 orders total (`F1 = 3`), and only `O1001` (`65,000`) and `O1009` (`65,000`) satisfy `>=1000` while `O1003` (`800`) fails (`F2 = 2`).
- **Option B (Incorrect):** `F1` counts all `C01` rows regardless of amount or status (`3`).
- **Option C (Incorrect):** `O1003` (`800`) is `< 1000`, so `F2` is `2`, not `3`.
- **Option D (Incorrect):** Both `O1001` and `O1009` exceed `1000`.

</details>

---

### 32. Question

```rust
Cancelled orders in Orders:
O1003 | C01 | Notebook | North |   800 | cancelled | Mumbai | Enterprise
O1006 | C03 | Chair    | East  | 12000 | cancelled | Mumbai | Enterprise
```

If BOTH `O1003` and `O1006` are changed from `"cancelled"` to `"completed"`, select every accurate updated Dashboard and Pivot_Region value.

- [ ] **A.** `Dashboard!B3` (`Total Completed Revenue`) becomes `321,800`
- [ ] **B.** `Dashboard!B10` (`Enterprise completed revenue`) becomes `207,800`
- [ ] **C.** `Pivot_Region!B4` (`North`) becomes `130,800` and `Pivot_Region!B6` (`East`) becomes `77,000`
- [ ] **D.** `Dashboard!B4` (`High-Value Orders >₹50K`) increases from `4` to `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `309,000 + 800 + 12,000 = 321,800`.
- **Option B (Correct):** Both `O1003` and `O1006` are `Enterprise`, so `195,000 + 800 + 12,000 = 207,800`.
- **Option C (Correct):** `North` gains `800` (`130,000 -> 130,800`) and `East` gains `12,000` (`65,000 -> 77,000`).
- **Option D (Incorrect):** Neither `800` nor `12,000` is `> 50,000`, so `Dashboard!B4` stays `4`.

</details>

---

### 33. Question

```rust
Continuing from Question 32:
Both O1003 (800) and O1006 (12,000) are changed to "completed", resulting in 9 completed orders totaling 321,800.
```

What does `Dashboard!B5` (`=AVERAGEIF(Orders!$F$2:$F$11, "completed", Orders!$E$2:$E$11)`) now evaluate to? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `35755.56`

#### Explanations:

With `O1003` and `O1006` now `"completed"`, there are `7 + 2 = 9` completed orders totaling `309,000 + 800 + 12,000 = 321,800`.
`Average = 321,800 / 9 = 35,755.5555...`, which rounds to `35755.56`.

</details>

---

### 34. Question

```rust
Orders!C2:E11 (C=product, D=region, E=amount):
4 rows have product = "Laptop", each with amount = 65,000.

Formula 1: =VLOOKUP("Laptop", Orders!$C$2:$E$11, 3, FALSE)
Formula 2: =SUMIF(Orders!$C$2:$C$11, "Laptop", Orders!$E$2:$E$11)
```

What is the exact difference (`Formula 2 - Formula 1`) between these two formulas?

- [ ] **A.** `0`
- [ ] **B.** `195,000`
- [ ] **C.** `260,000`
- [ ] **D.** `130,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `VLOOKUP` returns only the *first* match (`65,000`), whereas `SUMIF` totals all 4 Laptop rows (`260,000`).
- **Option B (Correct):** `260,000 - 65,000 = 195,000`.
- **Option C (Incorrect):** `260,000` is Formula 2 alone without subtracting Formula 1.
- **Option D (Incorrect):** `130,000` leaves out one Laptop order.

</details>

---

### 35. Question

```rust
Orders Segment & Status breakdown:
Enterprise (5 total): 3 completed, 2 cancelled, 0 pending
SMB        (5 total): 4 completed, 0 cancelled, 1 pending
Overall   (10 total): 7 completed, 2 cancelled, 1 pending
```

Select every accurate completion-rate calculation (`completed count / total segment count`).

- [ ] **A.** `Enterprise` completion rate = `=COUNTIFS(H2:H11,"Enterprise",F2:F11,"completed") / Dashboard!C10` = `60.0%`
- [ ] **B.** `SMB` completion rate = `=COUNTIFS(H2:H11,"SMB",F2:F11,"completed") / Dashboard!C11` = `80.0%`
- [ ] **C.** Overall completion rate = `=Pivot_Region!C8 / COUNTA(Orders!$A$2:$A$11)` = `70.0%`
- [ ] **D.** `Enterprise` cancellation rate (`2 / 5`) equals `20.0%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `3 / 5 = 60.0%`.
- **Option B (Correct):** `4 / 5 = 80.0%`.
- **Option C (Correct):** `7 / 10 = 70.0%`.
- **Option D (Incorrect):** `2 / 5 = 40.0%`, not `20.0%` (`20.0%` is the overall cancellation rate `2 / 10`).

</details>

---

### 36. Question

```rust
Worksheet values:
Row 2: B2 = 10 | D2 = 2 | E2 = 5
Row 3: B3 = 20 | D3 = 3 | E3 = 10
Row 4: B4 = 30 | D4 = 4 | E4 = 15
Row 5: B5 = 40 | D5 = 5 | E5 = 20

Formula typed in C2 and copied down to C5:
=B2 * $D$2 + $E$2
```

What exact formula text and numeric value sit in cell `C5` after copying down from `C2`?

- [ ] **A.** Formula `=B5 * $D$2 + $E$2`, value `85`
- [ ] **B.** Formula `=B5 * D5 + E5`, value `220`
- [ ] **C.** Formula `=B2 * $D$5 + $E$5`, value `70`
- [ ] **D.** Formula `=B5 * $D$2 + E5`, value `100`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `B2` is relative so it shifts down 3 rows to `B5` (`40`), while `$D$2` (`2`) and `$E$2` (`5`) are fully locked. Thus `C5` holds `=B5 * $D$2 + $E$2` = `40 × 2 + 5 = 85`.
- **Option B (Incorrect):** `$D$2` and `$E$2` have `$` on both column and row, so they never shift to `D5` or `E5`.
- **Option C (Incorrect):** `B2` has no `$` so it shifts to `B5`, whereas `$D$2` and `$E$2` stay locked at row 2.
- **Option D (Incorrect):** `$E$2` is locked, so it does not become `E5`.

</details>

---

### 37. Question

```rust
Grid setup:
    A    B    C    D
1        2    3    4
2  10
3  20
4  30

Formula entered in B2 and copied across the entire 3×3 block B2:D4:
=$A2 * B$1
```

What exact formula and numeric value end up in the bottom-right cell `D4`?

- [ ] **A.** Formula `=$A4 * D$1`, value `120`
- [ ] **B.** Formula `=$A2 * B$1`, value `20`
- [ ] **C.** Formula `=$C4 * D$3`, value `0`
- [ ] **D.** Formula `=$A4 * B$1`, value `60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** In `$A2`, column `A` is locked (`$A`) while row `2` is relative, so moving down 2 rows to row 4 yields `$A4` (`30`). In `B$1`, column `B` is relative while row `1` is locked (`$1`), so moving right 2 columns to column D yields `D$1` (`4`). Result: `=$A4 * D$1 = 30 × 4 = 120`.
- **Option B (Incorrect):** Relative row `2` and relative column `B` both update when copied to `D4`.
- **Option C (Incorrect):** `$A` keeps column `A` locked and `$1` keeps row `1` locked.
- **Option D (Incorrect):** Column `B` in `B$1` is unlocked, so it shifts right to `D`.

</details>

---

### 38. Question

```rust
Using the exact same mixed-reference grid from Question 37:
A2:A4 = [10, 20, 30] | B1:D1 = [2, 3, 4]
B2 contains =$A2 * B$1, copied across B2:D4.
```

Select every true statement about the resulting `3×3` block `B2:D4`.

- [ ] **A.** Cell `B3` evaluates to `40` (`=$A3 * B$1 = 20 × 2`)
- [ ] **B.** Cell `C2` evaluates to `30` (`=$A2 * C$1 = 10 × 3`)
- [ ] **C.** `=SUM(B2:D4)` evaluates to `540`
- [ ] **D.** Cell `C4` evaluates to `60` (`=$A4 * C$1`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `B3` multiplies row 3's `$A3` (`20`) by column B's `B$1` (`2`) = `40`.
- **Option B (Correct):** `C2` multiplies row 2's `$A2` (`10`) by column C's `C$1` (`3`) = `30`.
- **Option C (Correct):** The sum of all products in `B2:D4` equals `(10 + 20 + 30) × (2 + 3 + 4) = 60 × 9 = 540`.
- **Option D (Incorrect):** `C4` is `=$A4 * C$1 = 30 × 3 = 90`, not `60`.

</details>

---

### 39. Question

```rust
Orders!B2:B11: [C01, C02, C01, C03, C02, C03, C04, C02, C01, C05]
Customers!A2:D6 holds C01..C05 in rows 2..6.

Unlocked formula entered in Orders!G2 and copied down to G11:
=VLOOKUP(B2, Customers!A2:D6, 3, FALSE)
```

After copying down to `Orders!G7` (`O1006`, where `B7 = "C03"`), what exact formula string is in `G7` and what does it evaluate to?

- [ ] **A.** `=VLOOKUP(B7, Customers!A7:D11, 3, FALSE)` → `#N/A`
- [ ] **B.** `=VLOOKUP(B7, Customers!A2:D6, 3, FALSE)` → `"Mumbai"`
- [ ] **C.** `=VLOOKUP(B7, Customers!A7:D11, 8, FALSE)` → `#REF!`
- [ ] **D.** `=VLOOKUP(B2, Customers!A7:D11, 3, FALSE)` → `#N/A`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `G7` is 5 rows below `G2`, so every relative row reference increments by `5`: `B2 -> B7` and `A2:D6 -> A7:D11`. Since `Customers!A7:D11` is empty below row 6, `VLOOKUP` cannot find `"C03"` and returns `#N/A`.
- **Option B (Incorrect):** Without `$`, `A2:D6` does not remain fixed.
- **Option C (Incorrect):** Literal integer `3` does not increment when copied down.
- **Option D (Incorrect):** `B2` is unlocked, so it shifts to `B7`.

</details>

---

### 40. Question

```rust
Suppose Dashboard!A10:A11 was flipped so:
A10 = "SMB"        | B10 = =SUMIFS(Orders!E2:E11, Orders!H2:H11, A10, Orders!F2:F11, "completed")
A11 = "Enterprise" | (B10 copied down to B11 WITHOUT $ signs!)

Orders!Row 2 (O1001): Enterprise | 65,000 | completed
Orders!Row 5 (O1004): Enterprise | 65,000 | completed
Orders!Row 10(O1009): Enterprise | 65,000 | completed
```

When the unlocked formula in `B10` is dragged down one row to `B11` (`Enterprise`), what exact formula sits in `B11` and what erroneous revenue does it return?

- [ ] **A.** `=SUMIFS(Orders!E3:E12, Orders!H3:H12, A11, Orders!F3:F12, "completed")` → `130,000` (silently misses `O1001` in row 2!)
- [ ] **B.** `=SUMIFS(Orders!E3:E12, Orders!H3:H12, A11, Orders!F3:F12, "completed")` → `195,000`
- [ ] **C.** `=SUMIFS(Orders!E2:E11, Orders!H2:H11, A11, Orders!F2:F11, "completed")` → `195,000`
- [ ] **D.** `=SUMIFS(Orders!E3:E12, Orders!H3:H12, A11, Orders!F3:F12, "completed")` → `#VALUE!`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Dragging `B10` down 1 row shifts every unlocked range from `2:11` to `3:12`. Row 2 (`O1001`, Enterprise, completed, `65,000`) drops out of the range, leaving only `O1004` (`65,000`) and `O1009` (`65,000`) = `130,000`.
- **Option B (Incorrect):** `O1001` (`65,000`) is in row 2, outside `3:12`, so `195,000` cannot be returned.
- **Option C (Incorrect):** Without `$`, the ranges shift to `3:12`.
- **Option D (Incorrect):** All three shifted ranges remain 10 rows tall (`3:12`), so no `#VALUE!` dimension error occurs—it fails *silently*!

</details>

---

### 41. Question

```rust
Dashboard!B15:B18 (from Pivot_Region!B4:B7):
B15 = 130000 (North)
B16 =  99000 (South)
B17 =  65000 (East)
B18 =  15000 (West)

Formula: =Dashboard!B15 + Dashboard!B16 - Dashboard!B17 + Dashboard!B18
```

What exact whole number does the formula above evaluate to? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `179000`

#### Explanations:

Substituting the `Dashboard` region cells:
`= 130,000 + 99,000 - 65,000 + 15,000`
`= 229,000 - 65,000 + 15,000`
`= 164,000 + 15,000 = 179,000`.

</details>

---

### 42. Question

```rust
Customers!$A$1:$D$6:
Row 1: cust_id | name    | city      | segment
Row 2: C01     | Alice   | Mumbai    | Enterprise
Row 3: C02     | Bob     | Pune      | SMB
Row 4: C03     | Charlie | Mumbai    | Enterprise
Row 5: C04     | Diana   | Delhi     | SMB
Row 6: C05     | Eve     | Bangalore | SMB

Formula: =INDEX(Customers!$A$1:$D$6, MATCH("C02", Customers!$A$1:$A$6, 0), MATCH("city", Customers!$A$1:$D$1, 0))
```

Trace the two `MATCH` calls and the outer 2D `INDEX` call. What intermediate indices and final result are produced?

- [ ] **A.** `row_num = 3`, `col_num = 3` → `"Pune"`
- [ ] **B.** `row_num = 2`, `col_num = 3` → `"Mumbai"`
- [ ] **C.** `row_num = 3`, `col_num = 2` → `"Bob"`
- [ ] **D.** `row_num = 3`, `col_num = 4` → `"SMB"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Inside `$A$1:$A$6` (including header row 1), `"C02"` is at row position `3`. Inside `$A$1:$D$1`, `"city"` is at column position `3`. `INDEX($A$1:$D$6, 3, 3)` returns cell `C3`: `"Pune"`.
- **Option B (Incorrect):** `"C02"` is row `3`, not row `2` (row 1 is the header `"cust_id"`).
- **Option C (Incorrect):** `"city"` is column `3`, not column `2` (`"name"`).
- **Option D (Incorrect):** Column `4` is `"segment"`, not `"city"`.

</details>

---

### 43. Question

```rust
Session16_Dashboard_Answer_Key.xlsx -> Orders!G2:H11:
G_r: =VLOOKUP(B_r, Customers!$A$2:$D$6, 3, FALSE())
H_r: =VLOOKUP(B_r, Customers!$A$2:$D$6, 4, FALSE())
```

Select every exact `(G, H)` output pair in `Orders` from `Session16_Dashboard_Answer_Key.xlsx`.

- [ ] **A.** Row 2 (`O1001`, `B2 = "C01"`): `G2 = "Mumbai"`, `H2 = "Enterprise"`
- [ ] **B.** Row 6 (`O1005`, `B6 = "C02"`): `G6 = "Pune"`, `H6 = "SMB"`
- [ ] **C.** Row 8 (`O1007`, `B8 = "C04"`): `G8 = "Delhi"`, `H8 = "SMB"`
- [ ] **D.** Row 11 (`O1010`, `B11 = "C05"`): `G11 = "Delhi"`, `H11 = "Enterprise"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `C01` (`Alice`) → `"Mumbai"`, `"Enterprise"`.
- **Option B (Correct):** `C02` (`Bob`) → `"Pune"`, `"SMB"`.
- **Option C (Correct):** `C04` (`Diana`) → `"Delhi"`, `"SMB"`.
- **Option D (Incorrect):** `C05` (`Eve`) → `G11 = "Bangalore"`, `H11 = "SMB"`.

</details>

---

### 44. Question

```rust
Orders Row 5 (O1004) currently:
B5 = "C03" | D5 = "East" | E5 = 65000 | F5 = "completed" | G5 = "Mumbai" | H5 = "Enterprise"

Customers: C05 | Eve | Bangalore | SMB
```

Suppose `Orders!B5` is edited from `"C03"` to `"C05"`. Trace the downstream recalculation: what are the new values of `Orders!G5`, `Orders!H5`, `Dashboard!B10`, `Dashboard!B11`, and `Pivot_Region!B6`?

- [ ] **A.** `G5 = "Bangalore"`, `H5 = "SMB"`, `B10 = 130,000`, `B11 = 179,000`, `Pivot_Region!B6 = 65,000`
- [ ] **B.** `G5 = "Bangalore"`, `H5 = "SMB"`, `B10 = 130,000`, `B11 = 179,000`, `Pivot_Region!B6 = 0`
- [ ] **C.** `G5 = "Mumbai"`, `H5 = "Enterprise"`, `B10 = 195,000`, `B11 = 114,000`, `Pivot_Region!B6 = 65,000`
- [ ] **D.** `G5 = "Bangalore"`, `H5 = "SMB"`, `B10 = 195,000`, `B11 = 179,000`, `Pivot_Region!B6 = 65,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Changing `B5` to `"C05"` updates `VLOOKUP` outputs `G5 -> "Bangalore"` and `H5 -> "SMB"`. That shifts `O1004` (`65,000`, completed) from `Enterprise` (`195,000 - 65,000 = 130,000`) to `SMB` (`114,000 + 65,000 = 179,000`). Meanwhile `D5` (`"East"`) did not change, so `Pivot_Region!B6` stays `65,000`.
- **Option B (Incorrect):** `Pivot_Region!B6` aggregates by `Orders!$D$2:$D$11` (`region`), which is still `"East"`.
- **Option C (Incorrect):** `VLOOKUP` in `G5:H5` recalculates immediately when `B5` changes.
- **Option D (Incorrect):** `B10` loses `65,000` when `H5` switches from `"Enterprise"` to `"SMB"`.

</details>

---

### 45. Question

```rust
Formula in I2 copied down across rows 2..11:
=IF(F2="completed", IF(H2="Enterprise", E2*0.15, E2*0.10), 0)

Rows traced:
Row 2 (O1001): E2 = 65000 | F2 = "completed" | H2 = "Enterprise"
Row 6 (O1005): E6 = 65000 | F6 = "completed" | H6 = "SMB"
Row 7 (O1006): E7 = 12000 | F7 = "cancelled" | H7 = "Enterprise"
```

What is the sum `=I2 + I6 + I7` across these three traced rows?

- [ ] **A.** `18,050`
- [ ] **B.** `16,250`
- [ ] **C.** `13,000`
- [ ] **D.** `19,500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `18,050` includes `1,800` (`12,000 × 0.15`) for `O1006`, which is `"cancelled"` (`0`).
- **Option B (Correct):**
  - `I2` (`O1001`, completed, Enterprise): `65,000 × 0.15 = 9,750`
  - `I6` (`O1005`, completed, SMB): `65,000 × 0.10 = 6,500`
  - `I7` (`O1006`, cancelled): `0`
    Sum = `9,750 + 6,500 + 0 = 16,250`.
- **Option C (Incorrect):** `13,000` applies `0.10` to `O1001` instead of `0.15`.
- **Option D (Incorrect):** `19,500` applies `0.15` to both `O1001` and `O1005`.

</details>

---

### 46. Question

```rust
Pivot Table on Orders!A1:H11:
- Rows: region
- Columns: segment
- Values: Sum of amount
- Filters: status = completed
```

Select every exact `(Region, Segment)` cell total inside this Pivot Table grid.

- [ ] **A.** `(North, Enterprise)` = `130,000`
- [ ] **B.** `(East, Enterprise)` = `65,000`
- [ ] **C.** `(West, SMB)` = `15,000`
- [ ] **D.** `(North, SMB)` = `12,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `O1001` (`65,000`) and `O1009` (`65,000`) are both `North`, `Enterprise`, `completed` → `130,000`.
- **Option B (Correct):** `O1004` (`65,000`) is `East`, `Enterprise`, `completed` → `65,000`.
- **Option C (Correct):** `O1007` (`15,000`) is `West`, `SMB`, `completed` → `15,000`.
- **Option D (Incorrect):** The only `(North, SMB)` order is `O1010` (`12,000`), whose status is `"pending"`, so under `Filter: status = completed` that cell is `0` (blank).

</details>

---

### 47. Question

```rust
Formula:
=SUM(Pivot_Region!B4:B7) - SUMIF(Orders!$H$2:$H$11, "Enterprise", Orders!$E$2:$E$11)
```

Trace both terms and compute the exact result of the formula above.

- [ ] **A.** `114,000`
- [ ] **B.** `101,200`
- [ ] **C.** `126,800`
- [ ] **D.** `99,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `114,000` subtracts *completed* Enterprise (`195,000`) instead of *all-status* Enterprise (`207,800`).
- **Option B (Correct):** `SUM(Pivot_Region!B4:B7) = 309,000`. Meanwhile `SUMIF(Orders!$H$2:$H$11, "Enterprise", Orders!$E$2:$E$11)` has no `status` filter, so it sums all 5 Enterprise orders (`195,000 + 800 + 12,000 = 207,800`). Difference = `309,000 - 207,800 = 101,200`.
- **Option C (Incorrect):** `126,800` adds `12,800` to `114,000` instead of subtracting it.
- **Option D (Incorrect):** `99,000` is South's completed revenue.

</details>

---

### 48. Question

```rust
Suppose Pivot_Region!A4:B7 is re-sorted alphabetically by Region (A -> Z):
Row 4: East  |  65000
Row 5: North | 130000
Row 6: South |  99000
Row 7: West  |  15000

Meanwhile, Dashboard!A15:A18 was typed as plain text ("North", "South", "East", "West")
while Dashboard!B15:B18 still holds =Pivot_Region!B4 through =Pivot_Region!B7.
```

What incorrect value now appears next to the label `"North"` in `Dashboard!B15`, and what appears next to `"East"` in `Dashboard!B17`?

- [ ] **A.** `B15` (`North`) shows `65,000`; `B17` (`East`) shows `99,000`
- [ ] **B.** `B15` (`North`) shows `130,000`; `B17` (`East`) shows `65,000`
- [ ] **C.** `B15` (`North`) shows `99,000`; `B17` (`East`) shows `15,000`
- [ ] **D.** `B15` (`North`) shows `#REF!`; `B17` (`East`) shows `#REF!`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Because `Dashboard!B15:B18` uses fixed cell coordinates (`=Pivot_Region!B4`, `B5`, `B6`, `B7`) while `A15:A18` was hardcoded text, `B15` (`=Pivot_Region!B4`) pulls row 4 (`East` = `65,000`) under `"North"`, and `B17` (`=Pivot_Region!B6`) pulls row 6 (`South` = `99,000`) under `"East"`.
- **Option B (Incorrect):** Fixed cell references do not track moved Pivot labels.
- **Option C (Incorrect):** `99,000` is row 6 (`B17`), and `15,000` is row 7 (`B18`).
- **Option D (Incorrect):** Re-sorting existing rows does not delete cells or produce `#REF!`.

</details>

---

### 49. Question

```rust
Suppose cell Orders!E4 (O1003, amount = 800, status = "cancelled") is cleared to truly empty (""), while F4 stays "cancelled".
```

Select every accurate recalculated result across `Orders!E2:E11` and `Dashboard`.

- [ ] **A.** `=COUNT(Orders!$E$2:$E$11)` drops from `10` to `9`
- [ ] **B.** `=AVERAGE(Orders!$E$2:$E$11)` changes from `33,380` to `37,000` (`333,000 / 9`)
- [ ] **C.** `Dashboard!B3` (`Total Completed Revenue`) stays `309,000` and `Dashboard!B5` (`Avg Completed Order Value`) stays `44,142.86`
- [ ] **D.** `=COUNTA(Orders!$E$2:$E$11)` stays `10` because `F4` is still non-empty

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Clearing `E4` removes 1 numeric cell, so `COUNT(E2:E11)` becomes `9`.
- **Option B (Correct):** `SUM(E2:E11)` drops from `333,800` to `333,000`, and `AVERAGE` ignores truly empty cells, giving `333,000 / 9 = 37,000`.
- **Option C (Correct):** `O1003` has `status = "cancelled"`, so neither `Dashboard!B3` nor `Dashboard!B5` (`"completed"`) is affected.
- **Option D (Incorrect):** `COUNTA(Orders!$E$2:$E$11)` inspects only column `E`, where `E4` is now empty, so `COUNTA` also drops to `9`.

</details>

---

### 50. Question

```rust
End-to-end workbook reconciliation formula:
=(Dashboard!B3 + SUMIF(Orders!$F$2:$F$11, "cancelled", Orders!$E$2:$E$11) + SUMIF(Orders!$F$2:$F$11, "pending", Orders!$E$2:$E$11)) / (Dashboard!C10 + Dashboard!C11)
```

Trace every sub-expression using `Session16_Dashboard_Answer_Key.xlsx`. What whole number does this formula return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `33380`

#### Explanations:

Evaluating each component from the workbook:

- `Dashboard!B3` (completed sum) = `309,000`
- `SUMIF(..., "cancelled", ...)` = `800 + 12,000 = 12,800`
- `SUMIF(..., "pending", ...)` = `12,000`
- Numerator = `309,000 + 12,800 + 12,000 = 333,800` (all 10 orders)
- `Dashboard!C10` (all Enterprise orders) = `5`
- `Dashboard!C11` (all SMB orders) = `5`
- Denominator = `5 + 5 = 10`
  Result = `333,800 / 10 = 33,380`.

</details>

---
