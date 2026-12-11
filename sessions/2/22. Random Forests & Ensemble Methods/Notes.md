# Random Forests & Ensemble Methods

## [](https://students.masaischool.com/resources/169385?tab=notes#1-what-youll-learn-in-this-section)1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Explain why decision trees are greedy learners and how that greediness leads to overfitting
- Apply hyperparameters such as max_depth, min_samples_split, and min_samples_leaf to keep a tree from overfitting
- Describe how bagging and variable sampling combine into the ensemble method behind a random forest
- Compare a single decision tree's accuracy against a random forest and tune a forest's key hyperparameters

## [](https://students.masaischool.com/resources/169385?tab=notes#2-detailed-explanation)2. Detailed Explanation

### [](https://students.masaischool.com/resources/169385?tab=notes#why-decision-trees-are-greedy--and-why-that-causes-overfitting)Why decision trees are greedy — and why that causes overfitting

A decision tree is a **greedy** algorithm: it always takes the split that looks best right now, with no ability to plan ahead. As a data scientist, you don't get to choose which variable or split point the tree uses — the tree decides on its own, purely by chasing the biggest drop in **Gini impurity**, a measure of how mixed up the classes are in a node (smaller Gini means purer, and purer is better).

The problem is that the tree will keep splitting as long as Gini decreases even a tiny bit — say, from 0.03 down to 0.02. That is barely a meaningful improvement, but a greedy tree does not care; it takes the split anyway.

Here's a concrete example. Imagine a node with 20 observations: 18 benign and 2 malignant. A tree finds that splitting on "gender is equal to female" produces one branch with 18 benign and 0 malignant, and another branch with 0 benign and 2 malignant. Gini drops all the way to zero on both branches — mathematically, that looks like a perfect split. But logically, gender being the deciding factor for malignancy is not a generally applicable rule; the tree just got lucky on this particular batch of data.

This is exactly how overfitting happens: a tree that is allowed to keep splitting reaches 100% accuracy on training data but only around 90% on test data. Trees that grow very deep are especially prone to this. Tree depth is measured by the longest path from the root to a leaf, and that depth keeps growing as long as any tiny Gini improvement is available.

**Watch out for:** a split with zero impurity, like the gender example above, can look perfect on paper while it's really just memorizing one quirky pattern in the training data instead of learning something that generalizes to new patients.

### [](https://students.masaischool.com/resources/169385?tab=notes#controlling-overfitting-pruning-vs-the-max_depth-hyperparameter)Controlling overfitting: pruning vs. the max_depth hyperparameter

Once a tree has overfit, one classic fix is **pruning** — cutting back branches of an already-grown tree, the same way you'd prune an overgrown plant. In practice, though, pruning is difficult: it is hard to decide which branches are actually the unhelpful ones, especially once the tree has grown large and complex.

A more practical approach is to stop the tree from growing that deep in the first place, using a **hyperparameter** — a setting you, the data scientist, control, rather than something the algorithm decides on its own. The most direct one here is **max_depth**: if you set max_depth equal to 4, the tree is not allowed to grow past a depth of 4, no matter how much Gini it could still shave off by splitting further. Hyperparameter tuning — finding the right values for settings like this — is a core part of a data scientist's day-to-day work, because every pre-built algorithm still needs to be steered through its hyperparameters.

### [](https://students.masaischool.com/resources/169385?tab=notes#hyperparameter-tuning-with-traintest-curves)Hyperparameter tuning with train/test curves

To find a good max_depth, you can loop over a range of depth values, train a fresh tree at each depth, and record both training and test accuracy:

```python
train_scores = []
test_scores = []

for d in depths:  # depths = 1 through 10
    tree = DecisionTreeClassifier(max_depth=d)
    tree.fit(X_train, y_train)
    train_scores.append(tree.score(X_train, y_train))
    test_scores.append(tree.score(X_test, y_test))
```

Plotting these two lists against depth reveals the pattern: training accuracy keeps climbing toward 100% as depth increases, eventually saturating. Test accuracy climbs too — but only up to a point, after which it flattens or drops while training accuracy keeps rising. That gap is the overfitting region. In one worked example, accuracy for both curves improved together up through depth 3, then training accuracy kept improving while test accuracy stalled — so depth 3 was the "sweet spot" for that tree.

Thinking about train versus test this way can help: training data is like a textbook, and the model is like a student's brain learning from it. Test data is like an unseen exam question. If a "student" (model) just memorizes the textbook examples as-is instead of learning the underlying concept, it aces the textbook but struggles with new problems — that's overfitting in a nutshell.

A single leaf node illustrates why this balance matters for predictions, too. In one leaf with 265 observations where malignant is the dominant class, the model doesn't claim 100% certainty — it reports a probability, such as 0.997, reflecting that mistakes are still possible even though they're rare.

Beyond max_depth, two more hyperparameters shape how a tree grows: **minimum samples split** (the smallest number of observations a node must have before it's allowed to split at all) and **minimum samples leaf** (the smallest number of observations a leaf is allowed to end up with). Both give you extra control over how aggressively the tree keeps dividing the data.

### [](https://students.masaischool.com/resources/169385?tab=notes#ensembles-the-wisdom-of-the-crowd)Ensembles: the wisdom of the crowd

Random forest belongs to a broader family called **ensemble methods** — techniques that combine several models instead of relying on one. An **ensemble**, in everyday English, means a collection or a collective opinion. Think about visiting a doctor: if the diagnosis is serious, it's natural to want a second or even a third opinion before deciding on something drastic, like surgery. If doctor 1 says "no surgery" but doctors 2 and 3 both say "surgery," the majority opinion wins — that's democracy in action, and it's the core idea behind ensemble learning.

Instead of trusting one single decision tree, an ensemble trains several models and combines their decisions. The same idea shows up in a classroom: if everyone answers a multiple-choice question by a show of hands, you count how many people picked A, B, or C. The majority answer is usually a better bet than any one individual's answer. This principle — that combining many opinions tends to beat a single opinion — is the foundation for one of the most popular ensemble algorithms: the **random forest**.

### [](https://students.masaischool.com/resources/169385?tab=notes#bagging-building-diverse-trees-through-observation-sampling)Bagging: building diverse trees through observation sampling

The ensemble method behind a random forest starts with **bagging**, short for **bootstrap aggregation**. Say you have a dataset of 1,000 observations. Bagging creates multiple smaller "bags" by repeated sampling — for example, several bags of 800 observations each, drawn from the same 1,000-observation superset. Each bag is slightly different from the others because of this repeated sampling.

Each bag trains its own tree, so with, say, six bags, you get six trees, each learning from a slightly different slice of the data. This matters because if every tree saw the exact same data and used the exact same greedy logic, every tree would learn the exact same splits. There would be no diversity, and combining their votes would add nothing. Bagging (also called **observation sampling**) is what introduces that first layer of diversity between trees. Each tree in the ensemble is sometimes called a **base model**.

### [](https://students.masaischool.com/resources/169385?tab=notes#variable-sampling-the-missing-piece-of-a-random-forest)Variable sampling: the missing piece of a random forest

Observation sampling alone isn't quite enough diversity, because a very greedy tree will still tend to pick the single variable that gives the biggest Gini decrease every time, even across different bags. Random forest adds a second trick called **variable sampling**. Every time a tree needs to make a split, it randomly selects a subset of the variables — say 10 out of 30 total features — and calculates Gini only for those 10. It picks the best split from that sampled subset and ignores every other variable for that particular split.

The variables sampled are chosen fresh at every single split, not just once per tree. So one split in a tree might sample variables X1, X3, X7, X12, X16, X19, X24, and X29. It might find that X3 gives the best Gini decrease among them and split on X3 — even if some unsampled variable might have given an even bigger decrease. The next split in the same tree samples a brand-new random subset of 10 variables. This is what makes each tree in the forest genuinely different from the others:

```mermaid
flowchart TD
    Data[Original dataset] --> Bag1[Bag 1: resampled observations]
    Data --> Bag2[Bag 2: resampled observations]
    Data --> Bag3[Bag 3: resampled observations]
    Bag1 --> Tree1[Tree 1 with variable sampling]
    Bag2 --> Tree2[Tree 2 with variable sampling]
    Bag3 --> Tree3[Tree 3 with variable sampling]
    Tree1 --> Vote[Majority vote aggregation]
    Tree2 --> Vote
    Tree3 --> Vote
    Vote --> Prediction[Final prediction]

```

Put simply: **random forest = bagging (observation sampling) + variable sampling**. Once all the trees have made their individual predictions, the forest combines them through **aggregation** — majority voting for classification, the same "count the hands" idea from the doctor and classroom examples.

### [](https://students.masaischool.com/resources/169385?tab=notes#random-forest-in-code-from-data-to-prediction)Random forest in code: from data to prediction

Building a random forest — this ensemble method — in scikit-learn looks almost identical to building a single decision tree, just with a different class:

```python
from sklearn.datasets import load_breast_cancer
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

forest = RandomForestClassifier()  # n_estimators = 100 by default
forest.fit(X_train, y_train)
y_predict = forest.predict(X_test)
```

The `stratify=y` argument matters: it keeps the proportion of benign and malignant cases roughly equal in both the training set and the test set. This way, you don't accidentally end up with almost all malignant cases stuck in one side of the split purely by chance.

By default, `RandomForestClassifier` builds 100 trees — meaning it creates 100 bags, one tree per bag. Once trained, `forest.predict()` runs every one of those 100 trees on a new observation and combines their individual predictions through majority voting, exactly as described above: no single tree decides the outcome by itself.

### [](https://students.masaischool.com/resources/169385?tab=notes#tuning-a-random-forest-n_estimators-max_depth-max_features-and-random_state)Tuning a random forest: n_estimators, max_depth, max_features, and random_state

A random forest has several hyperparameters worth tuning. Trying different values and comparing test accuracy revealed the following patterns:

|Hyperparameter|What it controls|What the tuning found|
|---|---|---|
|n_estimators|Number of trees (bags) built; default is 100|Accuracy plateaued beyond around 50 trees — more trees stopped adding real value|
|max_depth|How deep each tree in the forest is allowed to grow|Test accuracy stopped improving once depth went beyond 4|
|max_features|How many variables are sampled at each split; default is the square root of the total feature count|With 30 total features, the square root of 30 is roughly 5.5, so max_features works out to about 5|

`random_state` is a separate but essential setting: it fixes the random seed used for both observation sampling and variable sampling. Without fixing it, every run of the code creates different bags and samples different variables, so you'd get a slightly different accuracy number each time you retrain — even with identical code. Fixing `random_state=42` makes the sampling, and therefore the results, reproducible.

**Watch out for:** skipping `random_state` doesn't break anything, but it does mean your reported accuracy will shift slightly every time you rerun training. That makes it hard to trust that a change in accuracy came from your code change rather than from new randomness.

### [](https://students.masaischool.com/resources/169385?tab=notes#random-forest-vs-a-single-decision-tree--and-when-it-shines)Random forest vs. a single decision tree — and when it shines

Comparing a single decision tree (max_depth=4, random_state=42) against a random forest (n_estimators=100, max_depth=4) on the same dataset showed the random forest winning clearly. The single tree reached 93.8% test accuracy, while the random forest reached 95.6% — without any extra tuning effort. With a test set of around 114 observations, a difference of just one or two misclassified observations can shift the accuracy percentage noticeably. Not every gap is necessarily a meaningful one.

Random forests tend to shine most on larger datasets with many variables. Models have been built successfully with as many as 4,000 features, a scale where single decision trees and logistic regression tend to struggle much more.

One related concept, **feature importance** (also called variable importance), measures how much each variable contributes to a model's predictions. It matters most when you need full control over which variables enter a model — for example, with logistic regression, where you decide the variables yourself. Decision trees and random forests don't require you to hand-pick variables, so variable importance plays a smaller role in how you'd prune or restrict those particular models.

## [](https://students.masaischool.com/resources/169385?tab=notes#3-key-takeaways)3. Key Takeaways

- Decision trees are greedy: they keep splitting whenever Gini impurity drops even slightly, which can produce 100% training accuracy that doesn't hold up on test data.
- Hyperparameters like max_depth, minimum samples split, and minimum samples leaf let you control tree growth directly, which is often more practical than pruning an already-overgrown tree.
- Plotting train and test accuracy across different hyperparameter values (like max_depth) helps you spot the point where a model starts overfitting and pick a better setting.
- Ensembles combine multiple models' opinions through majority voting — like a group of doctors reaching a decision together — instead of relying on one model alone.
- This is what makes ensemble methods more reliable than a single greedy learner.
- A random forest, one of the most widely used ensemble methods, combines bagging (each tree trains on a resampled bag of observations) with variable sampling (each split considers only a random subset of features).
- This gives every tree its own diversity, making the combined vote more reliable than any single tree.

**Mental model:** Think of a random forest as a panel of independently trained doctors, each shown a slightly different set of patient records and asked to weigh only some of the symptoms before voting — their combined majority opinion beats any single doctor's guess.