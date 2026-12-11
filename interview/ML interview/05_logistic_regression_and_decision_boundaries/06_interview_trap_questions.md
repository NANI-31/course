# Topic 05: Logistic Regression & Decision Boundaries
## File 06: Interview Traps & Technical Nuances

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Orientation**: Tricky interview questions, edge cases, subtle mathematical traps, precision distinctions, and model defenses.  
> **Phase**: Complete Trap Descriptions, The Naive Trap Answer, The Technical Reality, and The Precision Response.

---

### Trap 01: "If Logistic Regression has a linear decision boundary, why not just use Linear Regression?"

#### The Trap & Why Interviewers Ask It
Interviewers ask this to test if the candidate truly understands why the sigmoid link function is necessary if the boundary in (x₁, x₂) space is just a straight line (wᵀ x + b = 0).

#### The Common Incorrect Answer (The Trap)
> *"Because Linear Regression is only for continuous numbers, and Logistic Regression is for classes."* (Superficial, doesn't address the geometry or mathematical optimization).

#### The Nuanced Technical Reality
While both models have linear hyperplanes, their **loss functions and optimization objectives are fundamentally different**:
1. **Unboundedness & Meaningless Probabilities**: Linear regression predicts outputs outside [0, 1] (e.g., -0.10 or $1.145).
2. **Distortion from Extreme Outliers**: Linear regression penalizes confident correct points (y=1, ŷ=3.0) with huge squared error (1 - 3)² = 4, pulling the regression line and shifting the decision boundary. Logistic regression squashes confident points through sigmoid (σ(z) → 1.0), generating zero loss and leaving the boundary stable.
3. **Loss Surface Convexity**: OLS minimizes MSE; Logistic Regression minimizes Log-Loss (MLE), which properly reflects Bernoulli likelihoods.

#### The Precision Answer
> *"Even though both models produce a linear decision boundary where wᵀ x + b = 0, Ordinary Linear Regression is broken for classification. OLS minimizes squared error from the line, meaning an applicant with high income and credit score who is definitively approved will be penalized heavily for having an output like $2.5. This penalization tilts the regression line and shifts the decision boundary, misclassifying boundary cases. Logistic Regression passes the linear score through the sigmoid function and optimizes Log-Loss; confident points saturate at probability 1.0, generating zero gradient penalty and keeping the boundary mathematically stable."*

---

### Trap 02: "What happens to the optimal weights of unregularized Logistic Regression if the dataset is perfectly linearly separable?"

#### The Trap & Why Interviewers Ask It
Tests if the candidate understands the numerical behavior of Maximum Likelihood Estimation (MLE) in the presence of complete separation.

#### The Common Incorrect Answer (The Trap)
> *"The model converges instantly with 0 loss and 100% accuracy, finding the best weights."*

#### The Nuanced Technical Reality
Under unregularized MLE, **no finite optimal weights exist**. If a hyperplane perfectly separates classes, multiplying the weight vector w by any constant c > 1 increases z for all positive points and decreases z for all negative points. As c → +∞, the sigmoid output becomes a vertical step function, and log-loss approaches 0. The optimization solver will drive weights toward positive and negative infinity (w → ± ∞) until numerical overflow occurs.

#### The Precision Answer
> *"If the dataset is perfectly linearly separable and no regularization is applied, the maximum likelihood estimate does not exist at finite values. To drive the log-loss to absolute zero, the optimizer drives the weights toward positive and negative infinity (w → ± ∞), attempting to turn the sigmoid curve into an infinitely steep step function. This causes infinite weight variance and numerical overflow. In scikit-learn, this is prevented because L2 regularization is applied by default (`C=1.0`), which penalizes large weights and forces the solver to converge to a finite solution."*

---

### Trap 03: "Does setting `random_state=42` in `LogisticRegression(solver='lbfgs')` change model accuracy?"

#### The Trap & Why Interviewers Ask It
Tests whether the candidate understands the difference between deterministic numerical optimization algorithms (L-BFGS) and stochastic solvers (SGD/SAGA).

#### The Common Incorrect Answer (The Trap)
> *"Yes, changing `random_state` changes the random initial weights, which changes where gradient descent converges."*

#### The Nuanced Technical Reality
For standard Logistic Regression, the log-loss objective function is strictly convex with a single global minimum. Furthermore, scikit-learn's default solver `lbfgs` is **completely deterministic**: it initializes weights analytically at zero (w = 0, b = 0) and computes deterministic gradient steps across the entire dataset. It does not perform random data shuffling or stochastic sampling. Therefore, `random_state` is completely ignored by `lbfgs`.

#### The Precision Answer
> *"No. When using scikit-learn's default `lbfgs` solver on standard logistic regression, `random_state` has zero effect on the weights, predictions, or accuracy. L-BFGS is a deterministic quasi-Newton solver that initializes parameters at zero and evaluates full-dataset gradients without random shuffling. The objective function is convex with a unique global minimum. `random_state` only impacts stochastic solvers like `sag`, `saga`, or `liblinear` when data shuffling or random coordinate selection is active."*

---

### Trap 04: "Can the sigmoid function ever output exactly 0.0 or 1.0 for finite input numbers?"

#### The Trap & Why Interviewers Ask It
Tests precision in mathematical definitions versus floating-point computation realities.

#### The Common Incorrect Answer (The Trap)
> *"Yes, for large numbers like 100, the sigmoid equals 1.0."*

#### The Nuanced Technical Reality
- **Mathematically**: The sigmoid function σ(z) = 1 / (1 + e⁻ᶻ) is an open mapping from \mathbb{R} → (0, 1). For any finite real number z ∈ (-∞, +∞), e⁻ᶻ > 0, so the denominator is strictly greater than 1, meaning σ(z) < 1.0. Similarly, the numerator is finite, so σ(z) > 0.0. It reaches 0 and 1 **only at asymptotic limits** (z = ± ∞).
- **Numerically (IEEE 754 Floating Point)**: In 64-bit floating point arithmetic, if z ≥ 37, e⁻ᶻ drops below machine epsilon (≈ 2.22 × 10^{-16}), causing 1.0 + e⁻ᶻ to round to exactly `1.0`.

#### The Precision Answer
> *"Mathematically, no. The sigmoid function maps the real line strictly to the open interval (0, 1), meaning σ(z) is never exactly 0.0 or 1.0 for any finite z. However, in computational practice using 64-bit floating-point numbers, machine precision limitations cause e⁻ᶻ to round to 0 when z > 36, resulting in an evaluated float of exactly `1.0`."*

---

### Trap 05: "If you multiply all feature values by 10, how do unregularized logistic regression coefficients and predictions change?"

#### The Trap & Why Interviewers Ask It
Tests understanding of scale equivariance and parameter scaling in linear models.

#### The Common Incorrect Answer (The Trap)
> *"The coefficients become 10 times larger to match the larger numbers."*

#### The Nuanced Technical Reality
In unregularized logistic regression, the linear score is z = ∑ wⱼ xⱼ + b. If every feature xⱼ is multiplied by 10 (xⱼ' = 10 xⱼ), to maintain the exact same linear score z and minimize the identical log-loss, the new optimal weights must scale inversely:
wⱼ' = (wⱼ) / (10)
The predicted probabilities, decision boundary, and accuracy remain **completely identical**, while the coefficients shrink by a factor of 10. (Note: In regularized models, L2 penalty alters this balance, which is why feature scaling is necessary).

#### The Precision Answer
> *"In an unregularized model, the coefficients will shrink by a factor of 10 (w' = w / 10), while the intercept, predicted probabilities, and decision boundary remain completely unchanged. Because the model optimizes log-loss over the linear combination z = wᵀ x + b, scaling features up forces the weights to scale down proportionally to produce the identical score z."*

---

### Trap 06: "In a 3-class problem, does `predict_proba()` return 3 independent binary probabilities, or do they interact?"

#### The Trap & Why Interviewers Ask It
Tests whether the candidate understands the difference between multi-label independent sigmoids and multiclass Softmax normalization.

#### The Common Incorrect Answer (The Trap)
> *"They are independent probabilities calculated by three separate sigmoid functions."*

#### The Nuanced Technical Reality
In multiclass logistic regression using the standard `multinomial` formulation, the probabilities are **not independent**; they interact directly through the **Softmax function**:
P(y = k | x) = eᶻᵏ / (∑_{j=1}^K eᶻʲ)
Because all terms share the denominator ∑ e^{zⱼ}, increasing the feature score for class 1 (z₁) automatically reduces the predicted probabilities for class 2 and class 3, guaranteeing they sum to exactly 1.0.

#### The Precision Answer
> *"They interact directly through the Softmax denominator. In multiclass logistic regression, the model evaluates P(y=k | x) = e^{zₖ} / ∑ e^{zⱼ}. The classes compete for probability mass: if feature changes cause the score for Class 1 to increase, its probability increases, which forces the probabilities of the other two classes to decrease so that the sum across all classes remains strictly 1.0."*

---

### Trap 07: "If we have 1,000 samples and only 5 positive default events, can we train a 20-feature logistic regression model reliably?"

#### The Trap & Why Interviewers Ask It
Tests candidate knowledge of sample size requirements and the **Events-Per-Variable (EPV)** rule of thumb in imbalanced domains.

#### The Common Incorrect Answer (The Trap)
> *"Yes, 1,000 samples is plenty of data to train 20 features, since N \gg P."*

#### The Nuanced Technical Reality
In binary classification, the statistical degrees of freedom are limited not by total N, but by the **minority class count (events)**. Here, N_{events} = 5.
EPV = (5) / (20) = 0.25
The established rule of thumb requires at least **10 to 20 events per variable** (EPV ≥ 10). With only 5 events and 20 features, the model has virtually zero power to estimate 20 weights reliably. The model will suffer from extreme coefficient instability, severe bias, and complete separation artifacts.

#### The Precision Answer
> *"No. In logistic regression, effective sample size is dictated by the minority class, governed by the Events-Per-Variable (EPV) rule which recommends 10 to 20 events per feature. With only 5 positive events and 20 features, your EPV is 0.25. The model will severely overfit, parameter estimates will be unstable, and coefficients will have massive standard errors. You would need to reduce dimensionality to 1 feature, use strong L1/L2 regularization, or collect significantly more minority event data."*

---

### Trap 08: "Does increasing the parameter C make the decision boundary smoother or more complex?"

#### The Trap & Why Interviewers Ask It
Tests whether the candidate knows that C is the inverse of regularization strength.

#### The Common Incorrect Answer (The Trap)
> *"Increasing C increases regularization, making the boundary simpler and smoother."*

#### The Nuanced Technical Reality
In scikit-learn, C = (1) / (λ). 
- Increasing C **decreases** regularization penalty.
- The model fits the training data more aggressively, allowing larger weights.
- When paired with non-linear feature expansions (e.g. polynomials), a larger C allows the boundary to wiggle and fit complex training clusters, increasing variance (more complex, less smooth).

#### The Precision Answer
> *"Increasing C makes the decision boundary more complex and less smooth. In scikit-learn, C is the inverse of regularization strength (C = 1 / λ). A larger C relaxes the weight penalty, allowing coefficients to grow larger to fit training instances closely, which increases model variance and boundary complexity."*

---

### Trap 09: "Why does scikit-learn optimize Log-Loss instead of 0-1 loss during training if accuracy is evaluated on 0-1 loss?"

#### The Trap & Why Interviewers Ask It
Tests understanding of mathematical optimization theory, differentiability, and surrogate loss functions.

#### The Common Incorrect Answer (The Trap)
> *"Because Log-Loss is more accurate than 0-1 loss."*

#### The Nuanced Technical Reality
0-1 loss (which counts misclassifications) is a step function:
Loss_{0-1} = I(ŷ ≠ y)
Its derivative is zero almost everywhere, and undefined (discontinuous) at the threshold z = 0. Gradient-based solvers (gradient descent, L-BFGS) cannot compute gradients on 0-1 loss because ∇Loss = 0, meaning the optimizer cannot determine which direction to adjust weights. Log-Loss is a smooth, continuous, strictly convex surrogate loss function with non-zero gradients everywhere, enabling gradient descent to find optimal parameters.

#### The Precision Answer
> *"0-1 loss is discontinuous and non-differentiable; its derivative is zero everywhere it is defined. Gradient-based optimization algorithms cannot operate on flat step functions because there is no directional gradient signal. Log-Loss is a smooth, continuous, strictly convex surrogate function that provides continuous gradient feedback everywhere, penalizing confident errors and allowing numerical solvers like L-BFGS to converge to a global minimum."*

---

### Trap 10: "At what probability does the decision boundary lie if the decision threshold is set to 0.7 instead of 0.5, and what is the value of z?"

#### The Trap & Why Interviewers Ask It
Tests candidate ability to calculate the linear score z corresponding to non-standard probability thresholds.

#### The Common Incorrect Answer (The Trap)
> *"The boundary is at probability 0.7, so z = 0.7."*

#### The Nuanced Technical Reality
The decision boundary occurs where P(y=1 | X) = τ = 0.7.
We find z by applying the logit function:
z = ln((p) / (1-p)) = ln((0.7) / (1 - 0.7)) = ln((0.7) / (0.3)) = ln(2.333) ≈ +0.8473
The boundary occurs at linear score z = +0.8473, not 0.7 or 0.0.

#### The Precision Answer
> *"The boundary lies at probability P = 0.7, which corresponds to a linear score of z = ln(0.7 / 0.3) = ln(2.333) ≈ +0.8473. The decision boundary equation shifts from wᵀ x + b = 0 to wᵀ x + b = 0.8473, translating the boundary hyperplane deeper into the positive class territory so that only instances with z ≥ 0.8473 are classified as positive."*
