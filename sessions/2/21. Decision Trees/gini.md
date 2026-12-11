Let's understand Gini Impurity and Weighted Gini Impurity step by step, using simple examples and then implementing them in Scikit-learn.

These concepts are very important when learning Decision Trees, especially the `DecisionTreeClassifier` algorithm.

# 1. What is Gini Impurity?

Gini Impurity measures how mixed the classes are in a particular group or node.

In simple words:

Gini Impurity tells us how impure or mixed the data is at a Decision Tree node.

Imagine you have 10 students:

- 5 students passed.
- 5 students failed.

The group contains two equally represented classes, so it is highly impure.

Now imagine:

- 10 students passed.
- 0 students failed.

This group is completely pure because it contains only one class.

## 2. Gini Impurity formula

$$
Gini = 1-\sum_{i=1}^{n}p_i^2
$$

Where:

- $n$ = Number of classes.
- $p_i$ = Proportion of samples belonging to class $i$.

Let's understand this with examples.

### Example 1: Completely pure node

Suppose we have 10 students:

- 10 Passed
- 0 Failed

$$
Gini = 1-(1^2+0^2)
$$

$$
=1-1
$$

Gini = 0This means the node is completely pure.

### Example 2: Equally distributed classes

Suppose we have 10 students:

- 5 Passed
- 5 Failed

The probability of each class is:

$$
P(Passed)=\frac{5}{10}=0.5
$$

$$
P(Failed)=\frac{5}{10}=0.5
$$

Now:

$$
Gini=1-(0.5^2+0.5^2)
$$

$$
=1-(0.25+0.25)
$$

$$
=1-0.5
$$

Gini = 0.5This is the maximum impurity for a binary classification problem.

### Example 3: Unequally distributed classes

Suppose we have:

- 8 Passed
- 2 Failed

$$
Gini=1-(0.8^2+0.2^2)
$$

$$
=1-(0.64+0.04)
$$

$$
=1-0.68
$$

Gini = 0.32The node is less impure than the 50-50 distribution.

## 3. Visual understanding of Gini Impurity

```text
Different class distributions
⢧
██ = Passed | ░░ = Failed
10 Passed, 0 Failed                         0.00
[██████████████████████████████████████████]

8 Passed, 2 Failed                          0.32
[████████████████████████████████████░░░░░]

5 Passed, 5 Failed                          0.50
[█████████████████████░░░░░░░░░░░░░░░░░░░░░]

------------------------------------------------

Remember:

• Gini = 0 → Completely pure.
• Higher Gini → More mixed classes.
• For binary classification, maximum Gini = 0.5.
```


Remember:

- Gini = 0 → Completely pure.
- Higher Gini → More mixed classes.
- For binary classification, maximum Gini = 0.5.

# 4. What is Weighted Gini Impurity?

Now let's move to the important part.

In a Decision Tree, the algorithm tries different splits to divide the data into child nodes.

After splitting, we calculate the Gini Impurity of each child node.

But there is one important question:

Should we give equal importance to both child nodes?

**No\!**

Because the child nodes might contain different numbers of samples.

That's why we use Weighted Gini Impurity.

**Weighted Gini measures the average impurity of child nodes, taking their sample sizes into account.**

Formula:

$$
Gini_{weighted} =
\frac{N_L}{N}Gini_L+
\frac{N_R}{N}Gini_R
$$

Where:

- $N_L$ = Number of samples in the left child.
- $N_R$ = Number of samples in the right child.
- $N$ = Total number of samples.
- $Gini_L$ = Gini impurity of left child.
- $Gini_R$ = Gini impurity of right child.

## 5. Weighted Gini: Step-by-step example

Suppose we have 10 students, and we split them into two groups.

```text
Before splitting
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                              │
│                                  10                                          │
│                               Students                                       │
│                          6 Passed, 4 Failed                                  │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘

                         ↓ Split into two groups

┌──────────────────────────────────────┐  ┌──────────────────────────────────────┐
│ Left child                           │  │ Right child                          │
│                                      │  │                                      │
│ 6                                    │  │ 4                                    │
│                                      │  │                                      │
│ 4 Passed                             │  │ 2 Passed                             │
│ 2 Failed                             │  │ 2 Failed                             │
│                                      │  │                                      │
│ ──────────────────────────────────── │  │ ──────────────────────────────────── │
│                                      │  │                                      │
│ Gini = 0.4444                        │  │ Gini = 0.5                           │
└──────────────────────────────────────┘  └──────────────────────────────────────┘
```

Step 1: Calculate Gini of the left child.

Left child:

- Passed = 4
- Failed = 2
- Total = 6

$$
Gini_L=1-\left(\frac{4}{6}\right)^2
-\left(\frac{2}{6}\right)^2
$$

$$
=1-(0.4444+0.1111)
$$

$$
Gini_L=0.4444
$$

Step 2: Calculate Gini of the right child.

Right child:

- Passed = 2
- Failed = 2
- Total = 4

$$
Gini_R=1-(0.5^2+0.5^2)
$$

$$
Gini_R=0.5
$$

Step 3: Calculate Weighted Gini.

Total students = 10.

$$
Gini_{weighted} =
\frac{6}{10}(0.4444)+
\frac{4}{10}(0.5)
$$

$$
=0.26664+0.2
$$

Weighted Gini = 0.4667
This is the impurity of the two child nodes combined, weighted by their sizes.

# 6. How does a Decision Tree use Weighted Gini?

This is where both concepts come together.

A Decision Tree tries multiple possible splits and calculates the Weighted Gini for each split.

**The best split is the one with the lowest Weighted Gini.**

For example, imagine the algorithm tries three splits:

| Split   | Weighted Gini |
| ------- | ------------- |
| Split A | 0.46          |
| Split B | 0.32          |
| Split C | 0.40          |

Best split: B

Why?

Because Split B produces the lowest impurity among the three options.

The algorithm prefers child nodes that contain more homogeneous classes.

# 7. Implementing Gini in Scikit-learn

Scikit-learn provides Gini as the default criterion for a Decision Tree Classifier.

```python
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(
    criterion="gini",
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)
```

You can also use:

```python
criterion="entropy"
```

This uses Information Gain based on entropy instead of Gini Impurity.

# 8. Calculate Gini manually using Python

Let's calculate Gini Impurity ourselves.

```python
def gini_impurity(y):

    classes, counts = np.unique(
        y, return_counts=True
    )

    probabilities = counts / len(y)

    gini = 1 - np.sum(probabilities ** 2)

    return gini
```

Calculate Weighted Gini:

```python
def weighted_gini(left, right):

    total = len(left) + len(right)

    gini_left = gini_impurity(left)
    gini_right = gini_impurity(right)

    weighted = (
        (len(left) / total) * gini_left
        +
        (len(right) / total) * gini_right
    )

    return weighted
```

# 9. Test your understanding

**Question:**

A node contains 10 samples:

- 10 Positive
- 0 Negative

What is its Gini Impurity?

1. 0.5
2. b 0
3. 0.25
4. 1

 Submit answer

## 10. Final summary

| Concept       | Meaning                                                  |
| ------------- | -------------------------------------------------------- |
| Gini Impurity | Measures class mixing in one node                        |
| Weighted Gini | Average impurity of child nodes, weighted by their sizes |
| Pure node     | Gini = 0                                                 |
| Best split    | Lowest Weighted Gini                                     |
| Scikit-learn  | `criterion="gini"`                                     |

One important additional concept: Decision Trees also calculate something called Gini Gain (or impurity reduction).

$$
Gini\ Gain =
Gini_{parent}-Gini_{weighted\ children}
$$

It measures how much impurity was reduced by a split.

Understanding Gini Impurity → Weighted Gini → Gini Gain will give you a strong foundation for understanding how Decision Trees choose their splits.
