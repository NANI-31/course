# EDA & Business Thinking

> **Pre-Read — Academic Session 6.3** | Module 1: Foundations of Data

---

## Mental Map

## What You'll Learn

In this pre-read, you'll discover:

- How to run a repeatable **EDA checklist** on any new dataset
- How to read a **distribution** and spot **outliers** and **skewness** in it
- How **correlation** tells you whether two columns move together
- How **funnel analysis** and **conversion rate** reveal where users drop off
- How **retention** and **cohort thinking** show whether customers come back
- How to connect all of this to real **performance metrics** a business cares about

---

## A. The EDA Checklist — A Repeatable First Look at Any Dataset

> 💡 **Analogy:** A doctor doesn't start treatment before checking vitals — temperature, pulse, blood pressure. **EDA (Exploratory Data Analysis)** is the same routine check-up, run on a dataset before you trust or model it.

**One-line definition:** **EDA** is a repeatable set of checks — shape, types, summary statistics, missing values, and visuals — run on every new dataset before drawing conclusions from it.

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "order_id": range(1, 21),
    "amount": [450, 520, 480, 510, 495, 505, 470, 530, 500, 490,
               515, 460, 525, 485, 505, 495, 510, 480, 5000, 500],
    "city": ["Pune"]*10 + ["Mumbai"]*10
})

print(df.shape)          # (20, 3)
print(df["amount"].describe())
```

**The checklist, in order:**

| Step               | Question it answers                                    |
| ------------------ | ------------------------------------------------------ |
| Shape and types    | How big is this, and what kind of data is each column? |
| Summary statistics | What are the typical values and ranges?                |
| Missing values     | What's absent, and does it matter?                     |
| Distribution shape | Is the data even, skewed, or lumpy?                    |
| Outliers           | Are there values that don't belong?                    |
| Relationships      | Do any columns move together?                          |

> ⚠️ **Common trap:** Skipping straight to a chart without first checking `shape` and `describe()` — a chart can look fine while hiding a data type error or an entire missing column.

---

## B. Distributions — What Shape Does Your Data Take?

> 💡 **Analogy:** Two classrooms might have the same average attendance, but one has everyone showing up regularly while the other swings between packed and empty. The **shape of the data**, not just its average, tells you which.

**One-line definition:** A **distribution** describes how values in a column are spread out — clustered together, evenly spaced, or piled up at one end.

_(Session 6.2 link)_ You already computed mean and median by hand in the Master Class on descriptive statistics — this is where that skill gets put to work. As a quick recap: the **mean** is the sum divided by count, and the **median** is the middle value when sorted. When they're close together, the data is roughly even. When they're far apart, something is pulling the mean away from what's typical.

```python
print("mean:", df["amount"].mean())     # 721.25
print("median:", df["amount"].median()) # 500.0
```

Here, the mean (₹721.25) is much higher than the median (₹500) — a strong hint that something unusual is dragging the average up. That's exactly what Sections C and D investigate.

---

## C. Outliers — Spotting the Unusual

> 💡 **Analogy:** In a group photo of people roughly the same height, one person on stilts stands out immediately. An **outlier** is that one value that clearly doesn't belong with the rest.

**One-line definition:** An **outlier** is a value unusually far from the rest of the data — far enough that it may distort averages or signal a data error.

**The IQR (interquartile range) method** is a standard way to catch outliers automatically:

```python
Q1 = df["amount"].quantile(0.25)
Q3 = df["amount"].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df["amount"] < lower_bound) | (df["amount"] > upper_bound)]
print(outliers)
#     order_id  amount    city
# 18        19    5000  Mumbai
```

One order of ₹5,000 — far above the rest, which cluster around ₹450–530 — is correctly flagged. This single value was exactly what pulled the mean up in Section B.

| Outlier could mean                   | What to do                      |
| ------------------------------------ | ------------------------------- |
| A genuine data-entry error           | Fix or remove it                |
| A rare but real event (a bulk order) | Keep it, but note it separately |
| A sign of a broken process           | Investigate before deciding     |

> ⚠️ **Common trap:** Deleting every outlier automatically can quietly delete real, important events (like your biggest sale of the month). Always look at _why_ a value is unusual before removing it.

---

## D. Skewness — When the Shape Leans

> 💡 **Analogy:** A seesaw with one heavy person on one end tips sharply that way. A distribution with a few extreme values "tips" the same way — that tilt is **skewness**.

**One-line definition:** **Skewness** measures whether a distribution leans to one side — a long tail of high values (right-skew) or low values (left-skew) — rather than being evenly balanced.

```python
print(round(df["amount"].skew(), 2))   # 4.47
```

A skew value near 0 means roughly balanced data. A large positive number, like `4.47` here, confirms what Section B's mean-vs-median gap already hinted at: this data has a long tail of high values (that ₹5,000 order) pulling it to the right.

_(Session 6.2 link)_ This is the same pattern as the masterclass's salary example — nine employees earning ₹30,000 and one earning ₹10,00,000 pulled that mean far from what was typical. A skewed distribution and "the mean lies" are the same idea, just met here in a real dataset instead of a hand-worked example.

| Skew direction          | Mean vs median | Example                                       |
| ----------------------- | -------------- | --------------------------------------------- |
| Right-skewed (positive) | Mean > Median  | Order values, income, house prices            |
| Left-skewed (negative)  | Mean < Median  | Age at retirement, exam scores near a ceiling |
| Roughly symmetric       | Mean ≈ Median  | Heights, evenly-distributed measurements      |

---

## E. Correlation — Do Two Columns Move Together?

> 💡 **Analogy:** As tea sales go up in winter, sweater sales usually go up too — not because one causes the other, but because both move with the season. **Correlation** measures how consistently two columns rise or fall together.

**One-line definition:** **Correlation** is a number between −1 and 1 that measures how strongly two numeric columns move together — close to 1 means they rise together, close to −1 means one rises as the other falls, and close to 0 means no clear link.

```python
ad_spend = [10, 20, 30, 40, 50, 60, 70, 80]
sales = [15, 28, 45, 52, 68, 75, 92, 98]

df_corr = pd.DataFrame({"ad_spend": ad_spend, "sales": sales})
print(round(df_corr["ad_spend"].corr(df_corr["sales"]), 3))   # 0.996
```

A correlation of `0.996` is very close to 1 — ad spend and sales rise together almost perfectly in this data.

> ⚠️ **Common trap:** Correlation does not mean causation. Higher ad spend and higher sales moving together doesn't prove the ads _caused_ the sales — a busy festival season could be driving both. Always ask whether a third factor could explain the pattern.

---

## F. Funnel Analysis and Conversion Rate — From Business Steps to Numbers

> 💡 **Analogy:** A cricket team's path to winning a tournament narrows at every stage — group stage, quarterfinal, semifinal, final. A **funnel** tracks the same kind of narrowing, but for users moving through a product.

**One-line definition:** A **funnel** tracks how many users make it through each step of a process; the **conversion rate** is the percentage who move from one step to the next.

```python
funnel = pd.DataFrame({
    "stage": ["Visited site", "Added to cart", "Started checkout", "Completed purchase"],
    "users": [10000, 3500, 2000, 1200]
})

funnel["conversion_from_prev"] = (funnel["users"] / funnel["users"].shift(1) * 100).round(1)
funnel["conversion_from_top"] = (funnel["users"] / funnel["users"].iloc[0] * 100).round(1)
print(funnel)
#                 stage  users  conversion_from_prev  conversion_from_top
# 0        Visited site  10000                   NaN                100.0
# 1       Added to cart   3500                  35.0                 35.0
# 2   Started checkout    2000                  57.1                 20.0
# 3  Completed purchase   1200                  60.0                 12.0
```

Only **12%** of visitors who land on the site end up completing a purchase. The biggest drop-off (65%) happens between visiting the site and adding something to the cart — that's the stage a business should investigate first.

| Funnel signal                  | Business question it raises           |
| ------------------------------ | ------------------------------------- |
| Large drop right after landing | Is the page confusing or slow?        |
| Large drop at checkout         | Is the payment process too long?      |
| Steady, small drops throughout | Is this simply a normal funnel shape? |

---

## G. Retention and Cohort Thinking — Do Customers Come Back?

> 💡 **Analogy:** A gym can sign up 100 new members every month, but if none of them return after week two, the business isn't actually growing. **Retention** asks the question a simple signup count hides: who actually stayed?

**One-line definition:** **Retention** measures what percentage of users are still active after a period of time; **cohort thinking** groups users by when they joined, so different starting groups can be compared fairly.

```python
cohort = pd.DataFrame({
    "cohort_month": ["Jan", "Jan", "Jan", "Feb", "Feb", "Feb"],
    "month_number": [0, 1, 2, 0, 1, 2],
    "active_users": [1000, 600, 450, 1200, 780, 600]
})

cohort["retention_pct"] = cohort.groupby("cohort_month")["active_users"] \
    .transform(lambda x: (x / x.iloc[0] * 100).round(1))

pivot = cohort.pivot(index="cohort_month", columns="month_number", values="retention_pct")
print(pivot)
# month_number      0     1     2
# cohort_month
# Feb           100.0  65.0  50.0
# Jan           100.0  60.0  45.0
```

Grouping by **cohort** (the month a user joined) makes it possible to compare "how well did January's users stick around" against "how well did February's users stick around" — a single overall retention number would blur this comparison.

> ⚠️ **Common trap:** Reporting one company-wide retention number hides whether retention is improving or worsening over time. Cohort tables reveal the trend a single number cannot.

---

## H. Performance Metrics — Connecting EDA to Business Decisions

> 💡 **Analogy:** A car's dashboard doesn't show the engine's raw sensor data — it shows speed, fuel level, and temperature: numbers a driver can actually act on. **Performance metrics** turn raw EDA findings into numbers a business can act on the same way.

**One-line definition:** A **performance metric** is a specific, agreed number (like conversion rate or 30-day retention) that a business tracks over time to judge whether something is working.

**How the pieces of this session connect into metrics a business tracks:**

| EDA finding                                    | Becomes this metric                             |
| ---------------------------------------------- | ----------------------------------------------- |
| Funnel drop-off between two stages (Section F) | Conversion rate                                 |
| Cohort comparison over time (Section G)        | Retention rate                                  |
| An unusually high or low value (Section C)     | Flagged for investigation, not just averaged in |
| A skewed distribution (Section D)              | Reporting median instead of a misleading mean   |
| Two columns moving together (Section E)        | A hypothesis worth testing, not a proven cause  |

> ⚠️ **Common trap:** A metric without context is just a number. "12% conversion rate" means little on its own — it matters compared to last month's rate, or to a competitor's, or to a target the business set.

---

## Quick Reference — Which EDA Tool Answers Which Question?

| Your situation                                     | Use this                            | Because                                          |
| -------------------------------------------------- | ----------------------------------- | ------------------------------------------------ |
| You just received a new dataset                    | EDA checklist                       | Catches problems before you trust the data       |
| The average looks suspiciously high or low         | Check mean vs median, then skewness | Reveals whether extreme values are distorting it |
| One value looks completely different from the rest | IQR outlier check                   | Flags it systematically, not by eyeballing       |
| You want to know if two columns are related        | Correlation                         | Quantifies how strongly they move together       |
| Users are dropping off somewhere in a process      | Funnel analysis                     | Shows exactly which step loses the most people   |
| You want to know if customers stick around         | Retention / cohort table            | Compares groups fairly by join date              |

---

## Practice Exercises

**1. Pattern Recognition** In Section C's example, the mean was ₹721.25 but the median was ₹500. After removing the one outlier, would you expect the mean to move closer to or further from the median? Why?

**2. Concept Detective** A dashboard shows "correlation between ice cream sales and sunburn cases: 0.91." Explain in a sentence or two why this strong correlation does not prove ice cream causes sunburn.

**3. Real-Life Application** Think of an app or website you use often. Describe a three-step funnel it likely tracks (for example: open app → search → book), and guess which step probably has the biggest drop-off.

**4. Spot the Error** A report says "Our average customer stays for 8 months," based on a mean calculated across all customers ever signed up. What might this single number be hiding, and what would a cohort retention table reveal instead?

**5. Planning Ahead** You're given a raw sales dataset with columns `order_date`, `amount`, `city`, `customer_id`. Using the steps from Sections A through E, describe your plan: what would you check first, how would you decide if `amount` needs the median instead of the mean, and what would make you suspect an outlier?

---

> ✅ **You're done!** You now have a repeatable EDA checklist, know how to read a distribution for skew and outliers, can check whether two columns are related, and can turn funnel and retention data into metrics a business can actually act on. Next up: **SQL with MySQL Workbench**, where you'll query the tables you've been exploring directly from a real database.
