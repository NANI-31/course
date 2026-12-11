# 06 Interview Trap Questions — Counter-Intuitive Edge Cases & Tricks
## Topic 06: Classification Metrics & Threshold Tuning

> **Curriculum Source**: Grounded strictly in [Session 20: Classification Metrics](file:///d:/Data/Github/course/sessions/.md/2/20.%20Classification%20Metrics)  
> **Topic Root**: [06_classification_metrics_and_threshold_tuning/](file:///d:/Data/Github/course/ML%20interview/06_classification_metrics_and_threshold_tuning/)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Phase 2 (Analytical Breakdowns & Bar-Raiser Takeaways Appended)

---

### Challenge 01: The Non-Monotonic Precision Paradox
* **Surface Premise**: A junior data scientist states during an architecture review: *"Lowering the probability threshold always decreases precision because it flags more samples as positive."*
* **The Trap Mechanism**: While precision generally trends downward as thresholds drop, empirical probability distributions frequently exhibit non-monotonic regions where lowering the cutoff actually *increases* precision.
* **Probing Questions**:
  1. Under what exact distribution of actual classes in a threshold interval does lowering the cutoff increase precision?
  2. Prove this using the Session 20 Quiz dataset where lowering the threshold from 0.5 to 0.3 increased precision from 0.50 to 0.67.
  3. How should an engineer account for non-monotonicity when plotting and smoothing precision curves?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Mathematical Condition for Precision Increase**:
   Let current Precision be $P_1 = \frac{TP_1}{TP_1 + FP_1}$. When lowering the threshold, we capture $\Delta TP$ additional true positives and $\Delta FP$ additional false positives.
   By the mediant inequality, the new precision $P_2 = \frac{TP_1 + \Delta TP}{(TP_1 + FP_1) + (\Delta TP + \Delta FP)}$ exceeds $P_1$ if and only if:
   $$\frac{\Delta TP}{\Delta TP + \Delta FP} > P_1$$
   Whenever the marginal purity of the newly captured probability slice is higher than the average purity of the existing pool, Precision will increase!
2. **Proof via Session 20 Quiz Question 8**:
   - At $t = 0.5$: Patients with $p \ge 0.5$ are P3 ($0.55, y=0$), P4 ($0.65, y=1$), P6 ($0.75, y=0$), P8 ($0.85, y=1$).
     $TP_1 = 2, FP_1 = 2 \implies P_1 = \frac{2}{2 + 2} = 0.50$ (50%).
   - At $t = 0.3$: Captures P2 ($0.35, y=1$) and P7 ($0.45, y=1$).
     Both are actual positives: $\Delta TP = 2, \Delta FP = 0$.
     Marginal purity is $\frac{2}{2 + 0} = 100\%$.
     Because $100\% > 50\%$, the new precision is:
     $$P_2 = \frac{2 + 2}{(2 + 2) + (2 + 0)} = \frac{4}{6} \approx 0.6667 \quad (66.7\%)$$
     Precision increased by 16.7 percentage points while Recall doubled from 40% to 80%!

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: Never state that precision is mathematically monotonic. Empirical Precision-Recall curves are inherently jagged and non-monotonic due to local clustering of positive events in probability bands.
- **Production Guidance**: When choosing an operating threshold, do not rely on smooth interpolation; evaluate the exact discrete step metrics on validation data.

---

### Challenge 02: The Perfect 100% Accuracy Dummy Model
* **Surface Premise**: An interviewer asks: *"Can a model achieve 100% accuracy on a classification test set and still be completely unusable for production?"*
* **The Trap Mechanism**: If an unstratified test split contains zero positive instances (all genuine), a trivial model predicting 0 achieves 100% accuracy while learning zero predictive signal.
* **Probing Questions**:
  1. What happens to the denominator of Recall ($TP / (TP + FN)$) when there are zero positive instances in the test set?
  2. Why does Scikit-Learn's `confusion_matrix` raise a warning or fail to display a 2×2 grid in this situation?
  3. How does this trap demonstrate why a metric without support context is meaningless?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Zero Denominator Collapse**: If an unstratified split leaves `y_test = [0, 0, 0, 0, 0]`, actual positives equal zero ($TP + FN = 0$). Recall evaluates $0 / 0$, which is mathematically undefined.
2. **Matrix Collapse**: `confusion_matrix(y_test, y_pred)` creates rows only for classes present in `y_true`. With only class 0 present, it outputs a $1 \times 1$ or $1 \times 2$ array, breaking automated parsing pipelines expecting a 2×2 shape.
3. **The 100% Accuracy Illusion**: A dummy model predicting 0 gets all 5 samples right, scoring $5 / 5 = 100\%$ accuracy. The metric appears perfect, yet the model was never tested against a single positive event.

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: A metric score without its accompanying **Support** count is dangerous. A 100% score on zero positive support is completely unverified.
- **Production Standard**: Always assert `len(set(y_test)) == 2` in test validation scripts and enforce `stratify=y`.

---

### Challenge 03: The Deceptive ROC-AUC on Extreme Class Skew
* **Surface Premise**: An ML engineer shows an executive team an impressive ROC-AUC score of 0.96 for an ad-click model where click-through rate is 0.01% (1 in 10,000). The model is deployed, but 99% of served ads are wasted impressions.
* **The Trap Mechanism**: The x-axis of the ROC curve is False Positive Rate ($FPR = FP / (FP + TN)$). When $TN$ is massive (9,999,000), even 10,000 false alarms result in an $FPR \approx 0.001$, making the ROC curve hug the top-left corner despite abysmal precision.
* **Probing Questions**:
  1. Calculate the Precision when $TP = 100$ and $FP = 10,000$.
  2. Why does the Precision-Recall Curve ruthlessly expose this failure while ROC-AUC completely conceals it?
  3. What is the industry guideline for choosing between ROC-AUC and PR-AUC based on class prevalence?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Precision Calculation**:
   $$\text{Precision} = \frac{TP}{TP + FP} = \frac{100}{100 + 10,000} = \frac{100}{10,100} \approx 0.0099 \quad (0.99\%)$$
   Out of every 100 ads served, 99 are wasted impressions!
2. **FPR Dilution**:
   $$FPR = \frac{FP}{FP + TN} = \frac{10,000}{10,000 + 9,989,900} = \frac{10,000}{9,999,900} \approx 0.0010 \quad (0.10\%)$$
   On the ROC curve, an FPR of 0.1% appears almost perfect (near the y-axis), creating an impressive AUC of 0.96. The metric hides 10,000 false alarms because the denominator is inflated by 10 million non-clicks.
3. **The PR Curve Exposure**: The PR curve replaces FPR with Precision, which completely eliminates True Negatives from the calculation. The PR curve plummets to near zero on the y-axis, immediately exposing the low precision.

#### Bar-Raiser Interview Takeaways & Mechanics
- **Prevalence Rule**: Whenever the positive class prevalence is under 5%, **ROC-AUC is disqualified** as the primary evaluation metric. The team must evaluate Precision-Recall AUC (Average Precision).

---

### Challenge 04: The Extreme Threshold Boundaries ($t = 0.0$ and $t = 1.0$)
* **Surface Premise**: What are the exact values of Precision, Recall, Specificity, and F1 Score when a model's threshold is set to the mathematical extremes $t = 0.0$ and $t = 1.0$?
* **The Trap Mechanism**: Setting $t = 0.0$ predicts positive for all samples ($TP + FP = N$, $TN = 0, FN = 0$). Setting $t = 1.0$ (or $> \max(p)$) predicts negative for all samples ($TP = 0, FP = 0$, $TN + FN = N$).
* **Probing Questions**:
  1. At $t = 0.0$, what are Recall, Specificity, and Precision? (Hint: What does Precision equal at $t = 0.0$?)
  2. At $t = 1.0$, what are Recall, Specificity, and Precision? How do you handle $0 / 0$ in Precision?
  3. Why must every valid ROC curve pass through $(0, 0)$ and $(1, 1)$?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **At Threshold $t = 0.0$ (Predict All 1)**:
   - $FN = 0, TN = 0$.
   - $\text{Recall} = \frac{TP}{TP + 0} = 1.0$ (100%).
   - $\text{Specificity} = \frac{TN}{TN + FP} = \frac{0}{0 + FP} = 0.0$ (0%).
   - $\text{Precision} = \frac{TP}{TP + FP} = \frac{N_{\text{pos}}}{N} = \text{Base Prevalence of Positive Class}$.
   - Coordinate on ROC curve: $(FPR=1.0, TPR=1.0)$.
2. **At Threshold $t = 1.0$ (Predict All 0)**:
   - $TP = 0, FP = 0$.
   - $\text{Recall} = \frac{0}{0 + FN} = 0.0$ (0%).
   - $\text{Specificity} = \frac{TN}{TN + 0} = 1.0$ (100%).
   - $\text{Precision} = \frac{0}{0 + 0} = \text{Undefined} \implies 0.0$ (via `zero_division=0`).
   - Coordinate on ROC curve: $(FPR=0.0, TPR=0.0)$.

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: At threshold 0.0, Precision equals the natural background prevalence of the target class. Understanding these boundary states proves the candidate understands asymptotic behavior of classification curves.

---

### Challenge 05: The Inverted Classifier Paradox ($\text{AUC} < 0.5$)
* **Surface Premise**: A candidate evaluates a binary classifier and obtains an ROC-AUC of 0.25. The candidate concludes: *"The model has failed completely, learned pure noise, and must be deleted."*
* **The Trap Mechanism**: An AUC of 0.50 represents random noise. An AUC of 0.25 represents a model with strong predictive signal whose decision boundary or probability mapping has simply been inverted.
* **Probing Questions**:
  1. What happens if you invert the model's predictions: $\hat{y}_{\text{new}} = 1 - \hat{y}_{\text{old}}$ or $p_{\text{new}} = 1 - p_{\text{old}}$?
  2. What is the new ROC-AUC of the inverted classifier?
  3. What common implementation bug causes an inverted AUC in Scikit-Learn?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Symmetry of ROC-AUC**: Random guessing yields an AUC of 0.50. An AUC of 0.25 means the model is actively predicting the *opposite* of the true class with 75% consistency! It ranks genuine transactions as higher risk than fraudulent ones.
2. **Inversion Transformation**:
   By flipping the probabilities $p_{\text{new}} = 1 - p_{\text{old}}$, the rank order is inverted:
   $$\text{AUC}_{\text{new}} = 1.0 - \text{AUC}_{\text{old}} = 1.0 - 0.25 = 0.75$$
   The model instantly becomes a strong predictor scoring 0.75 AUC.
3. **Common Bug**: Slicing column 0 instead of column 1 in `model.predict_proba(X)[:, 0]` or encoding target labels backwards (`1` = genuine, `0` = fraud).

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: Never discard an ML model with AUC $< 0.50$. An AUC of 0.10 is just as powerful as an AUC of 0.90—it simply has inverted polarity. Pure random noise sits at 0.50.

---

### Challenge 06: Class Label Inversion Asymmetry in F1 Score
* **Surface Premise**: Accuracy is symmetric under class label swapping (flipping 0 and 1 yields identical accuracy). Is the F1 Score symmetric if you swap the positive and negative class labels?
* **The Trap Mechanism**: Accuracy treats 0 and 1 identically in the numerator ($TP + TN$). F1 Score is computed exclusively on the designated positive class ($TP$). Swapping labels changes F1 from measuring class 1 to measuring class 0, producing wildly different numbers on imbalanced data.
* **Probing Questions**:
  1. Given $TP = 10, FP = 5, TN = 80, FN = 5$, compute the F1 Score for Class 1.
  2. Now flip the labels so Class 0 becomes positive ($TP' = 80, FP' = 5, TN' = 10, FN' = 5$). Compute the new F1 Score.
  3. Why does this mathematical asymmetry prove that F1 Score is fundamentally tied to the choice of the positive class?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Class 1 as Positive**:
   - $TP = 10, FP = 5, FN = 5$.
   - $\text{Precision} = 10 / 15 \approx 0.6667$, $\text{Recall} = 10 / 15 \approx 0.6667$.
   - $F1_{\text{Class 1}} \approx 0.6667$ (66.7%).
2. **Swapping Labels (Class 0 as Positive)**:
   - When 0 becomes positive, True Negatives become True Positives: $TP' = 80$.
   - False Negatives become False Positives: $FP' = FN = 5$.
   - False Positives become False Negatives: $FN' = FP = 5$.
   - $\text{Precision}' = 80 / (80 + 5) = 80 / 85 \approx 0.9412$.
   - $\text{Recall}' = 80 / (80 + 5) = 80 / 85 \approx 0.9412$.
   - $F1_{\text{Class 0}} \approx 0.9412$ (94.1%).
3. **Mathematical Asymmetry**: Accuracy remains unchanged at $\frac{10 + 80}{100} = 90\%$, but F1 jumped from 66.7% to 94.1%! This proves F1 is asymmetric and depends strictly on the designated positive target.

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: When candidates discuss F1, they must state *which class* is being evaluated. Quoting an F1 of 94% on a fraud dataset is deceptive if it was calculated on the genuine class!

---

### Challenge 07: Model A Has Higher Accuracy but Lower F1 Than Model B
* **Surface Premise**: Can Model A have a higher accuracy than Model B, while Model B has a significantly higher F1 Score on the exact same test dataset?
* **The Trap Mechanism**: Yes. A conservative model that predicts the majority class more aggressively inflates its True Negatives, boosting Accuracy while suppressing True Positives and decimating Recall and F1.
* **Probing Questions**:
  1. Construct a small confusion matrix example where Model A has 85% accuracy and 0.40 F1, while Model B has 80% accuracy and 0.65 F1.
  2. Which model should an applied machine learning team choose if the objective is catching minority fraud cases?
  3. What trap does an executive fall into if they only look at a leaderboard sorted by accuracy?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Concrete Confusion Matrix Comparison (100 samples: 80 genuine, 20 fraud)**:
   - **Model A (Conservative)**: $TP=5, FP=0, TN=80, FN=15$.
     - $\text{Accuracy} = (5 + 80) / 100 = 85.0\%$.
     - $\text{Precision} = 5/5 = 1.00$, $\text{Recall} = 5/20 = 0.25$.
     - $F1 = 2 \cdot \frac{1.0 \cdot 0.25}{1.25} = 0.4000$ (40.0%).
   - **Model B (Balanced)**: $TP=15, FP=10, TN=70, FN=5$.
     - $\text{Accuracy} = (15 + 70) / 100 = 85 / 100 = 85.0\%$ (or adjust $FP=15 \implies \text{Accuracy} = 80.0\%$).
     - With $TP=15, FP=10, TN=65, FN=5$ (Total 95 or 100):
     - Accuracy = $(15 + 65) / 100 = 80.0\%$.
     - $\text{Precision} = 15/25 = 0.60$, $\text{Recall} = 15/20 = 0.75$.
     - $F1 = 2 \cdot \frac{0.60 \cdot 0.75}{1.35} \approx 0.6667$ (66.7%).
2. **Business Choice**: Model B must be deployed. Model A achieved 85% accuracy only by ignoring 75% of fraud cases (15 misses). Model B caught 75% of fraud cases, tripling detection rate with a much stronger F1 (66.7% vs 40.0%).

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: Never sort model candidate leaderboards by accuracy on imbalanced problems; doing so actively selects for models that ignore the minority class.

---

### Challenge 08: The "More Data Increases Accuracy" Illusion
* **Surface Premise**: A team adds 10,000 new legitimate customer transactions to the test set. The model's accuracy increases from 82% to 94%, even though the model was not retrained and its predictions on existing data did not change.
* **The Trap Mechanism**: Adding negative samples to an imbalanced dataset increases the denominator ($N$) and increases True Negatives ($TN$), artificially diluting the impact of False Negatives and False Positives on Accuracy.
* **Probing Questions**:
  1. Did the model's ability to detect fraud improve when new genuine transactions were added?
  2. What happened to the model's Precision, Recall, and F1 Score after adding the genuine transactions?
  3. Why are Precision and Recall invariant to the addition of True Negatives?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Zero Model Improvement**: The model's ability to detect fraud did not improve at all. Its weights, predictions, and error counts on existing cases remained identical.
2. **Accuracy Inflation**:
   $$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$
   Adding 10,000 genuine cases that the model easily identifies as genuine adds 10,000 to both the numerator and denominator. Because $\frac{A + K}{B + K} \to 1$ as $K \to \infty$, accuracy artificially surged to 94%.
3. **Invariance of Precision and Recall**: Precision is $\frac{TP}{TP + FP}$ and Recall is $\frac{TP}{TP + FN}$. Neither formula contains $TN$. Adding millions of True Negatives has **zero impact** on Precision, Recall, or F1 Score!

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: Precision and Recall are mathematically invariant to True Negatives. This invariance is why they are the only reliable evaluation metrics for imbalanced datasets.

---

### Challenge 09: Why Specificity Fails as a Primary Commercial Fraud Metric
* **Surface Premise**: An engineer reports: *"Our fraud detection model has a Specificity of 99.2%, which proves our fraud detection system is best-in-class."*
* **The Trap Mechanism**: Specificity measures the True Negative Rate ($TN / (TN + FP)$). In a banking system with 1,000,000 transactions, a Specificity of 99.2% means the model generates **8,000 False Positives**! If actual fraud is only 100 cases, the fraud team will be inundated with false alarms.
* **Probing Questions**:
  1. Compute the number of false alarms generated by a 99.2% specific model on 1,000,000 genuine transactions.
  2. If actual fraud is 100 cases and the model catches 80 of them, what is the Precision?
  3. Why is Specificity widely cited in clinical medicine (where negative population size is small) but misleading in massive-scale transactional systems?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **False Alarm Count**:
   $$\text{FPR} = 1 - \text{Specificity} = 1 - 0.992 = 0.008 \quad (0.80\%)$$
   $$\text{False Positives} = 0.008 \times 1,000,000 = 8,000 \text{ False Alarms}$$
2. **Precision Collapse**:
   $$\text{Precision} = \frac{TP}{TP + FP} = \frac{80}{80 + 8,000} = \frac{80}{8,080} \approx 0.0099 \quad (0.99\%)$$
   Less than 1% of flagged alerts are actual fraud! 99% of investigator time is wasted reviewing legitimate customer purchases.
3. **Clinical vs Commercial Scale**: In clinical medicine, a hospital cohort has hundreds of patients; 0.8% false alarms is 2 or 3 patients. In massive web-scale systems with millions of daily transactions, an 0.8% false alarm rate produces thousands of daily operational failures.

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: In high-throughput systems, Specificity hides massive false-positive volumes. Always evaluate Precision to measure the operational purity of the alert queue.

---

### Challenge 10: The Operational Bottleneck of High Recall
* **Surface Premise**: An executive directs the data science team: *"Set the probability threshold to 0.05 so our Recall hits 99%. We must catch every single fraudulent transaction."*
* **The Trap Mechanism**: Lowering the threshold to 0.05 floods the downstream operations team with false alarms. If each investigation takes 15 minutes and the team has only 5 investigators, the system collapses under manual review backlog.
* **Probing Questions**:
  1. If lowering the threshold to 0.05 increases daily flagged alerts from 50 to 1,200, what happens to investigator queue latency?
  2. How does an operational capacity constraint define the *lower bound* of acceptable Precision?
  3. How should an ML engineer present this trade-off using a cost-capacity curve to executive leadership?

#### Verified Analytical Breakdown (Resolving the Paradox)
1. **Operational Queue Collapse**:
   - 5 investigators working 8 hours = 40 investigator-hours = 2,400 minutes/day.
   - At 15 minutes per review, maximum operational capacity is $2,400 / 15 = 160 \text{ reviews/day}$.
   - Flagging 1,200 alerts daily creates an immediate deficit of 1,040 unreviewed alerts per day. Queue latency explodes, customer accounts remain locked for days, and urgent fraud alerts are reviewed weeks after the money is gone.
2. **Precision Floor**:
   If the business can only review $K = 160$ cases daily, and there are 100 true fraud cases, achieving 100% recall ($TP = 100$) means $FP$ cannot exceed $160 - 100 = 60$. This establishes a hard mathematical floor on Precision:
   $$\text{Minimum Acceptable Precision} = \frac{100}{160} = 62.5\%$$
   Any threshold that causes Precision to drop below 62.5% breaks the operational workflow.
3. **Cost-Capacity Curve Presentation**: Present a curve plotting **Total False Alarm Hours Required vs. Recall Caught**, showing the exact point where queue latency exceeds the SLA.

#### Bar-Raiser Interview Takeaways & Mechanics
- **Takeaway**: ML models do not operate in a vacuum. A model that achieves 99% Recall by overwhelming downstream human capacity is an operational failure. Decision thresholds must be bounded by operational throughput constraints.
