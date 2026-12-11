### ### Clustering: Unsupervised Learning Technique for Data Segmentation

## [](https://students.masaischool.com/lectures/169603?tab=summary#overview)Overview

This lecture introduces clustering, an unsupervised machine learning technique used to identify and group similar data points without labeled target variables. The main goal is to discover hidden patterns and natural groupings within datasets.

## [](https://students.masaischool.com/lectures/169603?tab=summary#key-differences-supervised-vs-unsupervised-learning)Key Differences: Supervised vs. Unsupervised Learning

- **Supervised Learning**: Uses labeled target variables to train models (e.g., classification, regression)
- **Unsupervised Learning**: Works without target variables, discovering patterns and groupings independently
- **Clustering**: A core unsupervised technique that identifies groups of similar observations

## [](https://students.masaischool.com/lectures/169603?tab=summary#understanding-clustering-through-example)Understanding Clustering Through Example

When visualizing customer data with two variables (e.g., loans and salary):

- Natural groupings emerge visually, revealing distinct customer segments
- These segments can be treated differently for business applications (e.g., targeted marketing campaigns)
- Without predefined labels, clustering helps identify these meaningful groups automatically

## [](https://students.masaischool.com/lectures/169603?tab=summary#what-is-clustering)What is Clustering?

- **Definition**: Clustering is the process of grouping observations (data points) into clusters based on similarity
- **Goal**: Partition dataset with n observations and m features into K groups where similar observations are grouped together
- **Applications**: Customer segmentation, market analysis, targeted marketing campaigns

## [](https://students.masaischool.com/lectures/169603?tab=summary#popular-clustering-algorithms)Popular Clustering Algorithms

- **K-Means**: Most widely used algorithm; divides data into K groups
- **DBSCAN**: Density-based clustering approach
- **Gaussian Mixture Models (GMM)**: Probabilistic clustering technique
- **Note**: CNN is a deep learning technique, not a clustering algorithm

## [](https://students.masaischool.com/lectures/169603?tab=summary#k-means-algorithm-step-by-step-process)K-Means Algorithm: Step-by-Step Process

### [](https://students.masaischool.com/lectures/169603?tab=summary#algorithm-steps)Algorithm Steps:

1. **Random Initialization**: Select K random points as initial centroids (cluster centers)
   - K represents the number of clusters to create
   - Centroids can be initialized randomly in the feature space

2. **Distance Calculation**: Use Euclidean distance formula to calculate distances between points and centroids
   - Formula: √[(x₂ - x₁)² + (y₂ - y₁)²]
   - Measures how far each point is from each centroid

3. **Point Assignment**: Assign each data point to the nearest centroid
   - Points are grouped with their closest cluster center

4. **Centroid Recalculation**: Compute new centroids based on current cluster assignments
   - New centroid is the average position of all points in that cluster

5. **Iteration**: Repeat steps 3-4 until convergence criteria are met
   - **Stopping Criteria**:
     - No change in cluster assignments between iterations
     - Maximum iterations reached (default: 300)

### [](https://students.masaischool.com/lectures/169603?tab=summary#important-k-means-parameters)Important K-Means Parameters:

- **n_clusters (K)**: Number of clusters to form
- **n_init**: Number of times K-means runs with different initializations; selects best result
- **max_iter**: Maximum number of iterations for convergence
- **random_state**: Controls reproducibility of results

## [](https://students.masaischool.com/lectures/169603?tab=summary#determining-optimal-number-of-clusters)Determining Optimal Number of Clusters

### [](https://students.masaischool.com/lectures/169603?tab=summary#1-elbow-method)1. Elbow Method

- Plot within-cluster sum of squares (WCSS) against number of clusters
- Identify the "elbow point" where WCSS decrease becomes less sharp
- The elbow indicates the optimal K value
- Example: If WCSS drops significantly from K=2 to K=3, but plateaus afterward, K=3 is optimal

### [](https://students.masaischool.com/lectures/169603?tab=summary#2-silhouette-score)2. Silhouette Score

- **Range**: -1 to +1
  - Close to +1: Well-separated clusters (good clustering)
  - Close to 0: Overlapping clusters
  - Close to -1: Poorly separated clusters

- **Components**:
  - **Intra-cluster distance (A)**: Average distance from a point to others in same cluster
  - **Inter-cluster distance (B)**: Average distance from a point to nearest different cluster
  - **Formula**: Silhouette Score = (B - A) / max(A, B)

- **Interpretation**: Better clustering occurs when inter-cluster distance is larger than intra-cluster distance

### [](https://students.masaischool.com/lectures/169603?tab=summary#3-business-context-and-cluster-profiling)3. Business Context and Cluster Profiling

- Consider business requirements and practical implications
- Perform cluster profiling by analyzing average values of features per cluster
- Look for clear, meaningful separation between clusters
- Balance statistical metrics with business interpretability

## [](https://students.masaischool.com/lectures/169603?tab=summary#data-preprocessing-for-clustering)Data Preprocessing for Clustering

### [](https://students.masaischool.com/lectures/169603?tab=summary#scaling-variables)Scaling Variables

- **Importance**: Variables on different scales can bias clustering results
  - Example: Annual spend (thousands) vs. monthly frequency (single digits)
- **Method**: Use StandardScaler to normalize all variables
  - Transforms data to have mean=0 and standard deviation=1
  - Creates common scale across all features
  - Particularly important for K-Means algorithm

### [](https://students.masaischool.com/lectures/169603?tab=summary#implementation)Implementation:

```
from sklearn.preprocessing import StandardScaler
scalar = StandardScaler()
X_scaled = scalar.fit_transform(X)
```

## [](https://students.masaischool.com/lectures/169603?tab=summary#practical-application-customer-segmentation-example)Practical Application: Customer Segmentation Example

### [](https://students.masaischool.com/lectures/169603?tab=summary#dataset-features)Dataset Features:

- Customer ID, Annual Spend, Purchase Frequency, Average Basket Value, Loyalty Years

### [](https://students.masaischool.com/lectures/169603?tab=summary#workflow)Workflow:

1. Remove non-predictive variables (Customer ID)
2. Apply StandardScaler to normalize features
3. Apply K-Means with different K values (2, 3, 4, etc.)
4. Use Elbow Method to find optimal K
5. Verify with Silhouette Score
6. Perform cluster profiling to understand characteristics

### [](https://students.masaischool.com/lectures/169603?tab=summary#cluster-interpretation-example)Cluster Interpretation Example:

With three clusters:

- **Cluster 1** (High Value): High annual spend, frequent purchases, high basket value, high loyalty
- **Cluster 2** (Mid Value): Moderate spend, moderate frequency, moderate basket value
- **Cluster 3** (Low Value): Lower spend, lower frequency, lower basket value

## [](https://students.masaischool.com/lectures/169603?tab=summary#prediction-for-new-observations)Prediction for New Observations

- For new customers, calculate Euclidean distance to all cluster centroids
- Assign the new observation to the nearest centroid's cluster
- This enables classification of new data points into existing clusters

## [](https://students.masaischool.com/lectures/169603?tab=summary#model-comparison-and-selection)Model Comparison and Selection

### [](https://students.masaischool.com/lectures/169603?tab=summary#building-multiple-models)Building Multiple Models:

- Use pipelines to combine preprocessing and model training
- Compare multiple algorithms (Logistic Regression, Decision Tree, Random Forest)
- Evaluate using metrics: Accuracy, Precision, Recall, F1-Score

### [](https://students.masaischool.com/lectures/169603?tab=summary#model-explainability)Model Explainability

**Logistic Regression**:

- High explainability through interpretable coefficients
- Shows relationship direction (positive/negative) between features and target
- Coefficient magnitude indicates feature importance
- Business-friendly: Can explain decision rules to stakeholders

**Decision Trees**:

- Good explainability through tree structure
- Decision rules are interpretable (e.g., "If BMI < 25 then low risk")
- Easy to explain to non-technical audiences

**Random Forest**:

- Lower explainability due to multiple trees
- Provides feature importance scores
- Less transparent than simpler models but often more accurate
- Feature importance helps identify which variables drive predictions

### [](https://students.masaischool.com/lectures/169603?tab=summary#choosing-between-models)Choosing Between Models:

- Balance accuracy with interpretability
- Logistic Regression preferred when model explainability is critical
- Random Forest preferred when prediction accuracy is prioritized
- Consider business requirements and stakeholder needs

## [](https://students.masaischool.com/lectures/169603?tab=summary#key-takeaways)Key Takeaways

- Clustering is an unsupervised learning technique for discovering natural data groupings
- K-Means is an iterative algorithm that partitions data into K clusters
- Optimal K selection requires combining statistical metrics (Elbow, Silhouette) with business context
- Data scaling is essential before applying K-Means
- Cluster profiling reveals meaningful business insights from segments
- Model explainability is important for business trust and actionable recommendations
