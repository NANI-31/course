### Overview of Decision Trees, Hyperparameter Tuning, and Ensemble Techniques

## [](https://students.masaischool.com/lectures/165432?tab=summary#decision-trees-key-limitations-and-problems)Decision Trees: Key Limitations and Problems

Decision trees suffer from critical issues that affect model performance:

**Greedy Algorithm Nature**

- Trees operate as greedy algorithms with no control over variable selection during the learning process
- The algorithm automatically selects variables and split points without data scientist intervention
- Trees continue splitting as long as there is any reduction in Gini impurity, even if the decrease is minimal (e.g., 0.01)
- This greedy behavior leads to overfitting on training data

**Overfitting and Deep Trees**

- Decision trees create very deep, lengthy trees prone to overfitting
- Tree depth is measured from the root node to the furthest leaf node
- Deeper trees achieve high training accuracy (sometimes 100%) but poor test accuracy
- Example: A model might achieve 100% training accuracy but only 90% test accuracy due to overfitting

## [](https://students.masaischool.com/lectures/165432?tab=summary#addressing-overfitting-pruning-and-hyperparameter-tuning)Addressing Overfitting: Pruning and Hyperparameter Tuning

**Tree Pruning Concept**

- Pruning removes unnecessary branches from overgrown trees, similar to pruning plants
- However, determining which branches to prune is difficult
- A better approach is to prevent trees from growing too deep initially

**Hyperparameter Control: max_depth**

- The `max_depth` parameter restricts maximum tree growth
- Example: Setting `max_depth=4` prevents the tree from making more than 4 levels of splits
- This prevents overfitting by controlling tree complexity

**Hyperparameter Tuning Process**

- Test different `max_depth` values (1, 2, 3, 4, 5, etc.)
- For each value, calculate both training and test accuracy
- Identify the "sweet spot" where test accuracy peaks without overfitting
- Example results:
  - Depth 1: Training 60%, Test 50%
  - Depth 3: Training 90%, Test 85%
  - Depth 4: Training 95%, Test 87%
  - Depth 6+: Training increases, but Test accuracy decreases (overfitting)
- Select the depth value that balances training and test performance

**Key Trade-off**

- Reducing max_depth may eliminate some necessary splits but prevents overfitting
- Goal is to find optimal balance, not maximum accuracy on training data

**Additional Hyperparameters**

- `min_samples_split`: Minimum observations required to split a node
- `min_samples_leaf`: Minimum observations required at a leaf node
- These parameters also control tree growth and prevent overfitting

## [](https://students.masaischool.com/lectures/165432?tab=summary#ensemble-techniques-random-forest)Ensemble Techniques: Random Forest

**Why Ensembles?**

- Single decision trees are prone to overfitting
- Ensemble methods combine multiple models to improve predictions
- Analogy: Seeking multiple doctor opinions rather than relying on one diagnosis
- Final decision is made by majority voting across all models

**Random Forest Overview**

- Combines observation sampling (bagging) with variable sampling
- Creates multiple decision trees from different data subsets
- Each tree makes independent predictions; final output is the majority vote

**Bagging (Bootstrap Aggregation)**

_Observation Sampling Process_

- Original dataset: 1,000 observations
- Create multiple bags/samples by randomly selecting observations with replacement
- Each bag contains approximately 800 observations
- Multiple bags created: Bag 1, Bag 2, Bag 3, etc.
- Some observations appear in multiple bags; some not at all
- Each bag is slightly different from others

**Variable Sampling (Feature Sampling)**

_Process During Tree Building_

- Total features available: 30 variables (X1, X2, ... X30)
- At each split decision, randomly select subset of variables (e.g., 10 variables)
- Calculate Gini impurity only for selected variables
- Ignore remaining variables in that split
- Next split again randomly selects different variable subset
- Hyperparameter `max_features` controls number of variables to sample

_Benefits of Variable Sampling_

- Introduces diversity among trees
- Prevents same variable from being selected at every split
- Each tree learns different patterns from data
- Different trees may use different splitting variables (e.g., Tree 1 uses X3, Tree 2 uses X7)

**Building the Random Forest**

_Creating Multiple Models_

- Number of trees: Controlled by `n_estimators` parameter (default: 100)
- Each tree built from different data bag with variable sampling
- Default hyperparameter: `max_features = sqrt(total_features)`
  - Example: For 30 features, sqrt(30) ≈ 5-6 variables per split
- Process automatically handles bagging and variable sampling during model training

**Prediction and Aggregation**

_Voting Mechanism_

- New data point passed through all trees simultaneously
- Each tree makes individual prediction (benign or malignant)
- Final prediction determined by majority vote
- Example: 6 trees predict benign, 4 predict malignant → Final prediction: benign

_Probability Outputs_

- Model provides probability scores (e.g., 0.997 probability of benign)
- Predictions are never 100% certain; always involve probability
- Example: Prediction confidence of 99.7% means 0.3% chance of error

## [](https://students.masaischool.com/lectures/165432?tab=summary#hyperparameter-tuning-for-random-forest)Hyperparameter Tuning for Random Forest

**Key Hyperparameters**

1. **n_estimators** (Number of Trees)
   - Default: 100 trees
   - Test values: 1, 5, 10, 50, 100, 200
   - Results: Performance stabilizes after ~50 trees; increasing beyond this shows minimal improvement
   - Recommendation: Balance between performance and computational cost

2. **max_depth** (Maximum Tree Depth)
   - Test values: 3, 4, 5, 6, 7
   - Results: Usually optimal around depth 4; deeper trees show diminishing returns
   - Purpose: Controls overfitting by preventing excessively deep trees

3. **max_features** (Variables to Sample per Split)
   - Test values: 3, 4, 5, 6, 7
   - Results: Minimal performance difference across reasonable values
   - Default strategy: Square root of total features

**Tuning Process**

- Create loops testing different hyperparameter values
- Train separate model for each configuration
- Measure training and test accuracy for each
- Select configuration with best test performance
- Example: After testing, find max_depth=4 and n_estimators=50 provide optimal balance

## [](https://students.masaischool.com/lectures/165432?tab=summary#performance-comparison-single-tree-vs-random-forest)Performance Comparison: Single Tree vs. Random Forest

**Single Decision Tree**

- Training accuracy: ~100% (overfitting)
- Test accuracy: ~93.8%

**Random Forest (100 trees, max_depth=4)**

- Training accuracy: ~96% (better controlled)
- Test accuracy: ~95.6%

**Key Insights**

- Random Forest achieves nearly equivalent or better test performance with less overfitting
- Simpler implementation than individual hyperparameter tuning for single trees
- Powerful technique requiring only basic code: `RandomForestClassifier` import and `fit()` method

## [](https://students.masaischool.com/lectures/165432?tab=summary#important-concepts)Important Concepts

**Stratified Train-Test Split**

- `stratify=y` parameter maintains class distribution in both training and test sets
- Example: If dataset is 60% benign, 40% malignant, both splits maintain this ratio
- Prevents accidental biased splits where all of one class might end up in test set

**Random State Parameter**

- `random_state=42` ensures reproducibility
- Controls random sampling seed for observation and variable sampling
- Same seed produces identical bags and variable selections every run
- Different random_state values produce different samples but similar overall performance

**Understanding Accuracy Differences**

- Small fluctuations in accuracy (e.g., 95.6% vs 93.8%) are sometimes due to random sampling
- Not every performance difference is significant
- Focus on overall patterns rather than individual decimal point differences

## [](https://students.masaischool.com/lectures/165432?tab=summary#real-world-applications)Real-World Applications

**When Random Forest Excels**

- Large datasets with hundreds of variables
- Complex feature interactions
- When variable importance is not critical
- Practical scenarios with thousands of features show significant power

**Alternative Approaches**

- For better variable control: Use logistic regression
- For variable importance insights: Use decision trees with feature analysis
- Random forest provides automatic variable selection through ensemble voting
