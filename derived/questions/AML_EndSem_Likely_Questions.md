# AML: Likely End Sem Questions, Topic by Topic

Built for the official End Sem paper ([[faculty/syllabus/AML_End_Sem_Pattern_and_Syllabus]]): 3 hours, pen and paper, calculator allowed, **no coding**.

| Section | Type | Attempt | Marks | Where to practise here |
|---|---|---|---|---|
| A | MCQ (2 each) | 20 of 25 | 40 | **A** blocks below |
| B | True/False (2 each) | 5 of 7 | 10 | **B** blocks |
| C | Match the following (5 each) | 2 of 3 | 10 | **C** blocks |
| D | Very short answer (3 each) | 5 of 7 | 15 | **D** blocks |
| E | Numerical (5 each) | 3 of 5 | 15 | **E** blocks |
| F | Derivation (5 each) | 2 of 3 | 10 | [[derived/questions/AML_Derivations]] |

**How this was chosen.** Topics after the Mid Sem (decision trees, ensembles, clustering) carry more weight ([[derived/syllabus/AML_Exam_Pattern_and_Chat_Material]]) and have never been examined, so they get the most questions here. For pre-mid topics I kept the patterns that came up in **both** Contest 1 and the Mid Sem ([[derived/syllabus/AML_Study_Priority]]). The style copies the faculty question banks ([[faculty/question_banks/AML_Practice_MCQs.pdf]], [[faculty/question_banks/AML_Practice_Subjective.pdf]]) and the lab quizzes. These are **my predictions, not leaked questions**. Every numerical answer was checked by computer.

**Exam rule to remember:** only the first N answers you attempt in a section are marked. Pick before you write.

Likelihood: 🔴 very likely · 🟠 likely · 🟢 possible

**Contents**
- Post-Mid Sem: [[#16. Decision Trees: CART]] · [[#17. Decision Trees: ID3 and Pruning]] · [[#18. Ensembles: Voting, Stacking, Bagging, Random Forest, Extra Trees]] · [[#19. Gradient Boosting]] · [[#20. K-Means and K-Means++]] · [[#21. DBSCAN and GMM (intro)]]
- Pre-Mid Sem: [[#1–2. ML Project Lifecycle and Preprocessing]] · [[#3–4. Linear Regression (OLS, Normal Equation)]] · [[#5–6. Gradient Descent]] · [[#7. Evaluation Metrics]] · [[#8–9. Polynomial Regression, Assumptions, Bias–Variance]] · [[#10. Feature Selection]] · [[#11. PCA]] · [[#12. Regularization]] · [[#13. Time Series]] · [[#14–15. MLE, Logistic Regression, Multiclass]]
- [[#Last-day checklist]]

---

# Post-Mid Sem (higher weight)

## 16. Decision Trees: CART

Notes: [[portal/notes/Lecture_17_Decision_Trees_I.pdf|Lecture 17 notes]] · Worksheet: [[faculty/worksheets/Lecture_16_Worksheet_Filled.pdf|W16]] · Past practice: [[portal/quizzes/Lab_Quiz_03_CART_Algorithm|Lab_Quiz_03]], [[portal/quizzes/Lab_Quiz_02_Multinomial_Logistic_Regression|Lab_Quiz_02]]

### A. MCQ

**🔴 A16.1** A node has 6 rows of class P and 2 of class Q. Its Gini impurity is
(a) 0.25 (b) 0.375 (c) 0.5 (d) 0.75

<details><summary>Answer</summary>

**(b)** $1-(0.75^2+0.25^2)=1-0.625=0.375$.
</details>

**🔴 A16.2** CART is comparing two splits. Split X has children with Gini 0 and 0.48; split Y has children with Gini 0.2 and 0.2. Both send half the rows to each child. Which does CART choose?
(a) X, because it has a pure child (b) Y, because its weighted Gini is lower (c) X, because its weighted Gini is lower (d) Either; they tie

<details><summary>Answer</summary>

**(b)** X: $0.5(0)+0.5(0.48)=0.24$. Y: $0.5(0.2)+0.5(0.2)=0.2$. CART minimises **weighted** impurity, so a pure child is not enough. This is the trap Lab_Quiz_03 tests.
</details>

**🟠 A16.3** A numerical feature has sorted unique values 2, 5, 9, 12. Which thresholds does CART try?
(a) 2, 5, 9, 12 (b) 3.5, 7, 10.5 (c) 7 only (the median) (d) 5, 9

<details><summary>Answer</summary>

**(b)** The midpoints between consecutive sorted unique values: $n$ unique values give $n-1$ candidates.
</details>

**🟠 A16.4** A regression-tree leaf contains targets 10, 12 and 20. What does it predict for a new row?
(a) 12 (median) (b) 14 (mean) (c) 20 (max) (d) the value of the nearest row

<details><summary>Answer</summary>

**(b)** The mean minimises squared error in the leaf (derivation D17).
</details>

**🟢 A16.5** Why don't decision trees need feature scaling?
(a) They normalise internally (b) A split compares one feature with a threshold, so a monotone rescaling moves the threshold but not the partition (c) They only use categorical features (d) Gini is scale-invariant only after standardising

<details><summary>Answer</summary>

**(b)**
</details>

### B. True/False

**🔴 B16.1** CART always makes binary splits, even on a categorical feature with three values.
**🔴 B16.2** A fully grown tree with no depth limit usually reaches 100% training accuracy.
**🟠 B16.3** The maximum Gini impurity for a 3-class problem is 0.5.
**🟠 B16.4** Decision boundaries of a single tree are axis-aligned (made of rectangles/cuboids).

<details><summary>Answers</summary>

1. **True.** CART asks "Degree = UG?" (UG vs rest), not a three-way split.
2. **True**, unless identical feature values have different labels. That is why it overfits.
3. **False.** The maximum is $1-1/K=1-1/3\approx0.667$; 0.5 is the maximum for 2 classes.
4. **True.** Each split tests one feature against a threshold.
</details>

### D. Very short answer

**🔴 D16.1** Give two advantages and two limitations of decision trees.
**🟠 D16.2** Show that Gini equals the probability that two items drawn with replacement belong to different classes. (Basket: 3 apples, 2 oranges.)
**🟠 D16.3** Why do trees not need one-hot encoding or scaling, while linear models do?

<details><summary>Model answers</summary>

1. **Advantages:** easy to interpret (if–else rules); no scaling needed; handles numerical and categorical features; captures non-linear interactions. **Limitations:** high variance (small changes in data change the tree); overfits when deep; axis-aligned boundaries approximate diagonal ones badly; greedy splits are not globally optimal.
2. $P(\text{same})=0.6^2+0.4^2=0.52$, so $P(\text{differ})=0.48=1-\sum p_k^2$. See D15.
3. A tree uses a threshold on one feature at a time, so the units do not change which rows fall on each side. Linear and distance-based models combine features numerically, so scale and arbitrary codes distort them.
</details>

### E. Numerical

**🔴 E16.1 (classification split, 5 marks).** Nine students, study hours and result (Y = pass, N = fail):

| Hours | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Result | N | N | N | N | Y | N | Y | Y | Y |

(a) Find the root Gini. (b) Compute the weighted Gini for thresholds 4.5 and 6.5. (c) Which does CART choose? (d) Compute the information gain of the 4.5 split.

<details><summary>Answer</summary>

(a) 4 Y, 5 N: $1-\big((4/9)^2+(5/9)^2\big)=1-(0.1975+0.3086)=\mathbf{0.494}$.
(b) **4.5:** left NNNN (Gini 0); right Y N Y Y Y: $1-(0.8^2+0.2^2)=0.32$. Weighted $=\frac49(0)+\frac59(0.32)=\mathbf{0.178}$.
**6.5:** left NNNNYN: $1-((1/6)^2+(5/6)^2)=0.278$; right YYY (0). Weighted $=\frac69(0.278)=\mathbf{0.185}$.
(c) **4.5** (0.178 < 0.185). Both splits have a pure child; the weighted score decides. (Checking all 8 thresholds, 4.5 is the overall best.)
(d) $H(\text{root})=0.991$. Right child $H(0.8)=0.722$. $\text{IG}=0.991-\frac59(0.722)=\mathbf{0.590}$ bits.
</details>

**🔴 E16.2 (regression split).** $x$: 1, 2, 3, 4, 5, 6; $y$: 5, 6, 7, 15, 16, 20. Compare the splits $x\le2.5$ and $x\le3.5$ by weighted MSE and give the leaf predictions of the better one.

<details><summary>Answer</summary>

**x ≤ 2.5:** left {5, 6} mean 5.5, MSE 0.25; right {7, 15, 16, 20} mean 14.5, MSE 22.25. Weighted $=\frac26(0.25)+\frac46(22.25)=\mathbf{14.92}$.
**x ≤ 3.5:** left {5, 6, 7} mean 6, MSE 0.667; right {15, 16, 20} mean 17, MSE 4.667. Weighted $=\frac36(0.667)+\frac36(4.667)=\mathbf{2.67}$.
Choose **x ≤ 3.5**; leaves predict **6** and **17**. (Parent MSE was 32.92, so the split removes most of the variance.)
</details>

### F. Derivation
🔴 Gini as mismatch probability and its maximum $1-1/K$ ([[derived/questions/AML_Derivations#D15. Gini impurity is a mismatch probability|D15]]). 🟠 Leaf = mean ([[derived/questions/AML_Derivations#D17. A regression-tree leaf predicts the mean|D17]]).

---

## 17. Decision Trees: ID3 and Pruning

Notes: [[portal/notes/Lecture_18_Decision_Trees_Part_2.pdf|Lecture 18 notes]] · Worksheet: [[faculty/worksheets/Lecture_17_Worksheet_Filled.pdf|W17]] · Lab: [[portal/assignments/Lab_19_CART_Algorithm_Gini_Index_Entropy_in_DT_Handling_O|Lab_19]]

### A. MCQ

**🔴 A17.1** Entropy of a node with 4 positives and 4 negatives is
(a) 0 (b) 0.5 (c) 1 (d) 2

<details><summary>Answer</summary>

**(c)** $-0.5\log_2 0.5-0.5\log_2 0.5=1$ bit, the maximum for two classes.
</details>

**🔴 A17.2** Which feature does basic ID3 favour unfairly?
(a) Binary features (b) Features with many distinct values, such as Student_ID (c) Numerical features (d) Features with missing values

<details><summary>Answer</summary>

**(b)** Each ID value gives a pure child, so IG is maximal; gain ratio (C4.5) corrects this.
</details>

**🟠 A17.3** A node has 6 rows, `min_samples_split = 4`, `min_samples_leaf = 2`. Which split is allowed?
(a) 1 | 5 (b) 2 | 4 (c) both (d) neither, since 6 < 4 is false

<details><summary>Answer</summary>

**(b)** The node may split (6 ≥ 4), but each child needs at least 2 rows, so 1 | 5 is not allowed.
</details>

**🟠 A17.4** In cost-complexity pruning, increasing α
(a) grows a deeper tree (b) prunes more, giving a smaller tree (c) has no effect on training error (d) changes the split criterion to entropy

<details><summary>Answer</summary>

**(b)** α is the price per leaf in $R(T)+\alpha|L(T)|$.
</details>

### B. True/False

**🔴 B17.1** ID3 can create more than two branches from a categorical feature.
**🟠 B17.2** Pre-pruning stops growth early; post-pruning grows the full tree and then removes branches.
**🟠 B17.3** In reduced-error pruning, a subtree is pruned only if validation accuracy strictly increases.
**🟢 B17.4** Information gain can be negative.

<details><summary>Answers</summary>

1. **True.** One branch per value (UG, PG, PhD).
2. **True.**
3. **False.** It is pruned if validation accuracy **does not decrease** (equal is enough, since the simpler tree is preferred).
4. **False.** The weighted child entropy is never larger than the parent's, so IG ≥ 0.
</details>

### C. Match the following

**🟠 C17.1** Match each control to what it limits.

| Control | | Effect |
|---|---|---|
| 1. `max_depth` | | P. a split must reduce impurity by at least this much |
| 2. `min_samples_split` | | Q. the longest root-to-leaf path |
| 3. `min_samples_leaf` | | R. the fewest rows a node needs before it may split |
| 4. `max_leaf_nodes` | | S. the fewest rows allowed in any child |
| 5. `min_impurity_decrease` | | T. the total number of leaves |

<details><summary>Answer</summary>

1–Q, 2–R, 3–S, 4–T, 5–P.
</details>

### D. Very short answer

**🔴 D17.1** Compare CART and ID3 (split criterion, split arity, tasks).
**🟠 D17.2** Why does a deep tree overfit? Name one pre-pruning and one post-pruning remedy.

<details><summary>Model answers</summary>

1. **CART:** Gini (classification) or MSE (regression); always binary splits; classification and regression; numerical and categorical features. **ID3:** entropy / information gain; multiway split on categorical features; classification only; basic ID3 needs categorical features.
2. Each extra split fits fewer rows, so deep leaves memorise noise (low bias, high variance). Training accuracy rises while test accuracy falls. **Pre:** `max_depth` / `min_samples_leaf`. **Post:** cost-complexity pruning (choose α on validation) or reduced-error pruning.
</details>

### E. Numerical

**🔴 E17.1 (ID3).** Degree and employment (E = employed, U = unemployed):

| Degree | UG | UG | UG | PG | PG | PG | PhD | PhD |
|---|---|---|---|---|---|---|---|---|
| Outcome | U | U | E | E | E | U | E | E |

Compute (a) the root entropy, (b) the information gain of Degree, (c) its split info and gain ratio.

<details><summary>Answer</summary>

(a) 5 E, 3 U: $H=-\frac58\log_2\frac58-\frac38\log_2\frac38=\mathbf{0.954}$.
(b) UG (1E, 2U): 0.918; PG (2E, 1U): 0.918; PhD (2E): 0.
Weighted $=\frac38(0.918)+\frac38(0.918)+0=0.689$. $\text{IG}=0.954-0.689=\mathbf{0.266}$.
(c) $\text{SplitInfo}=-2\cdot\frac38\log_2\frac38-\frac28\log_2\frac28=1.061+0.5=\mathbf{1.561}$. $\text{GR}=0.266/1.561=\mathbf{0.170}$.
</details>

**🟠 E17.2 (weakest link).** Subtree A: leaf error if collapsed $R(t)=0.20$, subtree error $R(T_t)=0.05$, 4 leaves. Subtree B: $R(t)=0.12$, $R(T_t)=0.06$, 3 leaves. Which is pruned first?

<details><summary>Answer</summary>

$\alpha_A=\frac{0.20-0.05}{4-1}=0.05$; $\alpha_B=\frac{0.12-0.06}{3-1}=0.03$. **Prune B first** (smallest α = least error gained per leaf removed).
</details>

### F. Derivation
🔴 Binary entropy is maximal at p = 0.5; IG; why ID columns win; gain ratio ([[derived/questions/AML_Derivations#D16. Entropy, information gain and gain ratio|D16]]). 🟠 Weakest-link α ([[derived/questions/AML_Derivations#D18. Cost-complexity pruning: the weakest-link α|D18]]).

---

## 18. Ensembles: Voting, Stacking, Bagging, Random Forest, Extra Trees

Notes: [[portal/notes/Lecture_22_Ensemble_Part_1.pdf|Lecture 22 notes]] · Worksheet: [[faculty/worksheets/Lecture_18_Worksheet_Filled.pdf|W18]]

### A. MCQ

**🔴 A18.1** Bagging mainly reduces
(a) bias (b) variance (c) irreducible noise (d) training time

<details><summary>Answer</summary>

**(b)** Averaging leaves the expected prediction (bias) unchanged and lowers variance (D20).
</details>

**🔴 A18.2** In a bootstrap sample of size n drawn from n rows, roughly what fraction of the original rows is left out?
(a) 0% (b) 10% (c) 36.8% (d) 50%

<details><summary>Answer</summary>

**(c)** $(1-1/n)^n\to e^{-1}\approx0.368$ (D19).
</details>

**🔴 A18.3** What makes a Random Forest different from plain bagging of trees?
(a) It uses boosting weights (b) At each split it considers only a random subset of features (c) It uses shallow stumps (d) It trains trees one after another

<details><summary>Answer</summary>

**(b)** That lowers the correlation between trees, so averaging removes more variance.
</details>

**🟠 A18.4** Extra Trees add which randomness on top of a Random Forest?
(a) Random labels (b) Random split thresholds instead of the best threshold (c) Random learning rate (d) Random row weights

<details><summary>Answer</summary>

**(b)** Extremely randomised trees draw thresholds at random, and by default use the whole dataset instead of bootstrap samples. That gives even lower correlation and faster training, at a slightly higher bias.
</details>

**🟠 A18.5** Why must the meta-model in stacking be trained on out-of-fold predictions?
(a) To save memory (b) Base models' predictions on their own training rows are over-optimistic, so the meta-model would learn to trust them too much (leakage) (c) Because the meta-model must be linear (d) To make voting possible

<details><summary>Answer</summary>

**(b)**
</details>

### B. True/False

**🔴 B18.1** Adding more trees to a Random Forest keeps reducing its variance towards zero.
**🔴 B18.2** The OOB score gives a validation estimate without a separate hold-out set.
**🟠 B18.3** Soft voting averages predicted probabilities; hard voting counts predicted labels.
**🟠 B18.4** An ensemble of identical models is more accurate than one of those models.

<details><summary>Answers</summary>

1. **False.** The variance falls to the floor $\rho\sigma^2$, not 0 (D20).
2. **True.** Each row is scored only by the trees that did not see it.
3. **True.**
4. **False.** Members must make **different** mistakes; identical members give the same answer.
</details>

### C. Match the following

**🔴 C18.1**

| Method | | Description |
|---|---|---|
| 1. Hard voting | | P. meta-model learns how to combine base predictions |
| 2. Soft voting | | Q. majority of predicted labels |
| 3. Stacking | | R. bootstrap samples + random feature subsets per split |
| 4. Random Forest | | S. random thresholds, usually no bootstrap |
| 5. Extra Trees | | T. average of predicted probabilities |

<details><summary>Answer</summary>

1–Q, 2–T, 3–P, 4–R, 5–S.
</details>

### D. Very short answer

**🔴 D18.1** Why does a Random Forest generalise better than a single deep tree?
**🔴 D18.2** What is an out-of-bag row, and how is the OOB score computed?
**🟠 D18.3** Give two strengths and two limitations of Random Forest.

<details><summary>Model answers</summary>

1. A deep tree has low bias and high variance. A forest averages many such trees trained on different bootstrap samples and feature subsets. The errors partly cancel, so variance falls while bias stays low.
2. A row not drawn into a tree's bootstrap sample (≈36.8% of rows per tree). For each row, collect predictions only from trees for which it was OOB, take the vote/average, and compare with the true label. The OOB score is the accuracy (or R²) over all rows.
3. **Strengths:** robust to overfitting compared with one tree; little tuning; handles mixed features; gives feature importance; OOB estimate built in. **Limitations:** less interpretable; larger and slower to predict; impurity-based importance favours high-cardinality features; cannot extrapolate beyond the training range in regression.
</details>

### E. Numerical

**🔴 E18.1 (voting).** Three classifiers give P(class 1) = 0.90, 0.40, 0.45 for one sample. What do hard voting and soft voting predict (threshold 0.5)?

<details><summary>Answer</summary>

Hard: labels 1, 0, 0, so the majority is **class 0**. Soft: mean $=(0.90+0.40+0.45)/3=0.583>0.5$, so **class 1**. Soft voting uses the first model's confidence.
</details>

**🔴 E18.2 (bootstrap and variance).** (a) For n = 10, find the probability a given row is OOB for one tree. (b) Trees have variance σ² = 4 and pairwise correlation ρ = 0.5. Find the variance of a forest of 10 trees and of an infinite forest.

<details><summary>Answer</summary>

(a) $(0.9)^{10}=\mathbf{0.349}$.
(b) $\rho\sigma^2+\frac{1-\rho}{B}\sigma^2=0.5(4)+\frac{0.5(4)}{10}=2+0.2=\mathbf{2.2}$; as $B\to\infty$: $\mathbf{2.0}$. Lowering ρ (smaller `max_features`) lowers the floor.
</details>

**🟢 E18.3 (majority vote).** Three independent classifiers are each 70% accurate. What is the accuracy of their majority vote?

<details><summary>Answer</summary>

$3(0.7)^2(0.3)+(0.7)^3=0.441+0.343=\mathbf{0.784}$ (D21).
</details>

### F. Derivation
🔴 Bootstrap 0.368 ([[derived/questions/AML_Derivations#D19. A row is out of a bootstrap sample with probability ≈ 0.368|D19]]). 🔴 Variance of an averaged ensemble ([[derived/questions/AML_Derivations#D20. Variance of an averaged ensemble|D20]]). 🟢 Majority vote ([[derived/questions/AML_Derivations#D21. Majority vote of independent classifiers|D21]]).

---

## 19. Gradient Boosting

Notes: [[portal/notes/Lecture_23_Ensemble_Boosting_Models.pdf|Lecture 23 notes]] · Worksheet: [[faculty/worksheets/Lecture_19_Worksheet_Filled.pdf|W19]] · Past practice: [[portal/quizzes/Lab_Quiz_04_Ensemble_Models|Lab_Quiz_04]] (9 of 10 questions were numericals)

### A. MCQ

**🔴 A19.1** For squared-error loss, gradient boosting starts from
(a) 0 (b) the median of y (c) the mean of y (d) the first row's y

<details><summary>Answer</summary>

**(c)** It minimises $\sum(y_i-F_0)^2$ (D22).
</details>

**🔴 A19.2** For classification with 30 positives and 10 negatives, $F_0$ is
(a) 0.75 (b) $\ln 3\approx1.099$ (c) 3 (d) $\ln 0.75$

<details><summary>Answer</summary>

**(b)** $F_0=\ln(N_1/N_0)=\ln(30/10)$. Its sigmoid is 0.75.
</details>

**🔴 A19.3** A tree fits the residuals exactly and the learning rate is 0.2. After the update, each residual becomes
(a) 0 (b) 0.2 × old (c) 0.8 × old (d) 1.2 × old

<details><summary>Answer</summary>

**(c)** $r^{new}=(1-\alpha)r$.
</details>

**🟠 A19.4** In gradient boosting for classification, each tree is a
(a) classification tree predicting labels (b) regression tree fitted to $y-p$ (c) stump predicting probabilities directly (d) linear model

<details><summary>Answer</summary>

**(b)** The targets $y-p$ are real numbers.
</details>

**🟠 A19.5** Compared with Random Forest, boosting typically uses
(a) deep trees in parallel (b) shallow trees in sequence (c) deep trees in sequence (d) shallow trees in parallel

<details><summary>Answer</summary>

**(b)** Shallow trees are high-bias learners; boosting reduces bias step by step.
</details>

### B. True/False

**🔴 B19.1** Boosting reduces mainly bias, while bagging reduces mainly variance.
**🔴 B19.2** A smaller learning rate usually needs more trees but generalises better.
**🟠 B19.3** In classification boosting, the leaf value γ is a probability between 0 and 1.
**🟠 B19.4** Gradient boosting cannot overfit because each tree is small.

<details><summary>Answers</summary>

1. **True.**
2. **True.**
3. **False.** γ is a correction to the log-odds score and can be negative.
4. **False.** Too many trees or a high learning rate fits noise; tune on validation, use early stopping.
</details>

### C. Match the following

**🟠 C19.1** Match the loss to its negative gradient with respect to F (one row, $y=10$, $F=7$).

| Loss | | Negative gradient |
|---|---|---|
| 1. $\tfrac12(y-F)^2$ | | P. $+1$ |
| 2. $(y-F)^2$ | | Q. $+3$ |
| 3. $\lvert y-F\rvert$ | | R. $+6$ |

<details><summary>Answer</summary>

1–Q ($y-F=3$), 2–R ($2(y-F)=6$), 3–P ($\text{sign}(y-F)=+1$). This is Lab_Quiz_04 Q3.
</details>

### D. Very short answer

**🔴 D19.1** Compare boosting and bagging in three points.
**🔴 D19.2** Why is gradient boosting called "gradient descent in function space"?
**🟠 D19.3** Predict the effect: learning rate 1.0 with 500 trees; learning rate 0.01 with 20 trees.

<details><summary>Model answers</summary>

1. **Training:** bagging is parallel and independent; boosting is sequential, and each tree depends on the previous ones. **What each tree learns:** bagging fits the original target on a bootstrap sample; boosting fits the current residuals (negative gradient). **Error reduced:** bagging reduces variance (deep trees); boosting reduces bias (shallow trees).
2. At each step we compute $-\partial L/\partial F$ at every training row (the pseudo-residuals) and add a tree that approximates it, times a step size α. That is a gradient step where the "parameter" is the prediction function itself.
3. α = 1.0, 500 trees: each tree's full correction is added, so the model chases noise and overfits (validation error rises). α = 0.01, 20 trees: the total step is tiny ($1-0.99^{20}\approx18\%$ of the residual removed), so the model underfits.
</details>

### E. Numerical

**🔴 E19.1 (regression, 2 rounds).** $x$ = 1, 2, 3, 4; $y$ = 2, 4, 9, 13; learning rate 0.5. Each tree is the stump $x\le2.5$ with leaf = mean residual. Find $F_0$, the residuals, $F_1$, the new residuals, and $F_2$.

<details><summary>Answer</summary>

$F_0=\bar y=7$. $r_0=(-5,-3,2,6)$. Tree 1 leaves: $(-5-3)/2=-4$ and $(2+6)/2=4$.
$F_1=7+0.5(-4,-4,4,4)=(5,5,9,9)$. $r_1=(-3,-1,0,4)$.
Tree 2 leaves: $-2$ and $2$. $F_2=(5,5,9,9)+0.5(-2,-2,2,2)=\mathbf{(4,4,10,10)}$; residuals $(-2,0,-1,3)$.
</details>

**🔴 E19.2 (classification, 1 round).** Labels $y$ = 1, 1, 1, 0; learning rate 0.1. Tree 1 puts rows 1–2 in leaf L and rows 3–4 in leaf R. Find $F_0$, $p_0$, the residuals, $\gamma_L$, $\gamma_R$, the new scores and probabilities.

<details><summary>Answer</summary>

$F_0=\ln(3/1)=\mathbf{1.099}$, $p_0=0.75$ for every row. Residuals $y-p=(0.25,0.25,0.25,-0.75)$; $p(1-p)=0.1875$.
$\gamma_L=\frac{0.25+0.25}{2(0.1875)}=\mathbf{1.333}$; $\gamma_R=\frac{0.25-0.75}{2(0.1875)}=\mathbf{-1.333}$.
Rows 1–2: $F_1=1.099+0.1(1.333)=1.232$, so $p=\sigma(1.232)=\mathbf{0.774}$.
Rows 3–4: $F_1=1.099-0.133=0.965$, so $p=\mathbf{0.724}$.
Row 4 (y = 0) moved the right way. Row 3 moved the wrong way because it shares a leaf with row 4, so later trees must separate them.
</details>

### F. Derivation
🔴 $F_0=\bar y$, residual = negative gradient, update rule ([[derived/questions/AML_Derivations#D22. Gradient boosting for regression|D22]]). 🔴 $F_0=\ln(N_1/N_0)$, gradient $p-y$, Newton leaf γ ([[derived/questions/AML_Derivations#D23. Gradient boosting for classification|D23]]).

---

## 20. K-Means and K-Means++

Notes: [[portal/notes/Lecture_24_K_Means.pdf|Lecture 24 notes]] · Worksheet: [[faculty/worksheets/Lecture_20_Worksheet_Filled.pdf|W20]]

### A. MCQ

**🔴 A20.1** As K increases from 1 to n, WCSS
(a) first falls then rises (b) never increases, and reaches 0 at K = n (c) stays constant (d) always increases

<details><summary>Answer</summary>

**(b)** That is why we look for the elbow, not the minimum.
</details>

**🔴 A20.2** A point's silhouette score is −0.3. This means
(a) it is at the centre of its cluster (b) it is on the boundary (c) it is closer on average to another cluster than to its own (d) the clustering has converged

<details><summary>Answer</summary>

**(c)** $b \lt a$ makes $s$ negative.
</details>

**🔴 A20.3** K-Means++ chooses each new initial centroid
(a) uniformly at random (b) with probability proportional to $D(x)^2$, the squared distance to the nearest chosen centroid (c) as the farthest point always (d) as the global mean

<details><summary>Answer</summary>

**(b)**
</details>

**🟠 A20.4** On which dataset does K-Means fail most clearly?
(a) three round, well-separated blobs (b) two interleaving half-moons (c) four equal-sized spheres (d) two distant points clouds of equal spread

<details><summary>Answer</summary>

**(b)** K-Means assumes compact, roughly spherical clusters split by straight (Voronoi) boundaries.
</details>

### B. True/False

**🔴 B20.1** K-Means always finds the global minimum of WCSS.
**🔴 B20.2** Features should be scaled before K-Means.
**🟠 B20.3** Lower WCSS on one run proves that its silhouette score is higher.
**🟠 B20.4** K-Means is a hard-clustering method.

<details><summary>Answers</summary>

1. **False.** It finds a local minimum that depends on initialisation (hence K-Means++ and `n_init`).
2. **True.** It uses Euclidean distance, so large-unit features dominate.
3. **False.** WCSS uses squared distances to centroids; silhouette compares average distances between points.
4. **True.** Each point belongs to exactly one cluster.
</details>

### D. Very short answer

**🔴 D20.1** Write the steps of Lloyd's algorithm and why it converges.
**🔴 D20.2** Explain the elbow method and its weakness.
**🟠 D20.3** List three limitations of K-Means.

<details><summary>Model answers</summary>

1. Choose K initial centroids → **assign** each point to its nearest centroid → **update** each centroid to the mean of its points → repeat until assignments stop changing. Each step never increases WCSS, WCSS ≥ 0 and there are finitely many partitions, so it stops (D24).
2. Plot WCSS against K and pick the K where the curve bends (extra clusters stop giving big drops). The weakness is that the bend can be unclear or subjective, so it is only a suggestion; confirm with silhouette or domain knowledge.
3. K must be chosen in advance; it is sensitive to initialisation and outliers (the mean is pulled); it assumes spherical, similar-size clusters; it needs scaled features; every point is forced into a cluster (no noise label).
</details>

### E. Numerical

**🔴 E20.1 (one iteration).** Points A(1,1), B(2,1), C(1,2), D(4,3), E(5,4), F(5,5); K = 2; initial centroids A and E. Assign points, update centroids, compute WCSS, and say whether it has converged.

<details><summary>Answer</summary>

Squared distances to (1,1) / (5,4): A 0/25, B 1/18, C 1/20, D 13/**2**, E 25/0, F 32/**1**.
Clusters: {A, B, C} and {D, E, F}. WCSS with the initial centroids = 0+1+1+2+0+1 = 5.
New centroids: $\mu_1=(4/3,4/3)\approx(1.33,1.33)$; $\mu_2=(14/3,4)\approx(4.67,4)$.
WCSS $=(0.222+0.556+0.556)+(1.444+0.111+1.111)=1.333+2.667=\mathbf{4.0}$.
Reassigning with the new centroids gives the same clusters, so it has **converged**.
</details>

**🔴 E20.2 (silhouette).** 1-D clusters $C_1=\{1,2,3\}$ and $C_2=\{8,9\}$. Compute the silhouette of points 3 and 1.

<details><summary>Answer</summary>

Point 3: $a=(|3-1|+|3-2|)/2=1.5$, $b=(5+6)/2=5.5$, $s=(5.5-1.5)/5.5=\mathbf{0.727}$.
Point 1: $a=(1+2)/2=1.5$, $b=(7+8)/2=7.5$, $s=(7.5-1.5)/7.5=\mathbf{0.8}$.
</details>

**🟠 E20.3 (K-Means++).** 1-D points 0, 1, 3, 6. The first centroid chosen is 0. Give the probability that each point is picked as the second centroid.

<details><summary>Answer</summary>

$D^2$ = 0, 1, 9, 36; sum 46. Probabilities: **0, 0.022, 0.196, 0.783**. The far point 6 is most likely.
</details>

**🟠 E20.4 (choosing K).** K = 2..6 give WCSS 410, 190, 120, 104, 95 and mean silhouette 0.48, 0.61, 0.57, 0.42, 0.38. Choose K.

<details><summary>Answer</summary>

The biggest drop in WCSS is 2 → 3 (−220), then 3 → 4 (−70), then small, so the elbow is at about **K = 3**. Silhouette peaks at K = 3 (0.61) too, so **K = 3**.
</details>

### F. Derivation
🔴 Centroid = mean; why K-Means converges; WCSS falls with K ([[derived/questions/AML_Derivations#D24. K-Means: centroid update and convergence|D24]]). 🟢 Silhouette in [−1, 1] ([[derived/questions/AML_Derivations#D25. Silhouette score lies in [−1, 1]|D25]]).

---

## 21. DBSCAN and GMM (intro)

Notes: [[portal/notes/Lecture_25_DBSCAN.pdf|Lecture 25 notes]] · Worksheet: [[faculty/worksheets/Lecture_21_Worksheet_Filled.pdf|W21]]. The course counts **MinPts including the point itself**.

### A. MCQ

**🔴 A21.1** MinPts = 4. A point has 3 **other** points within ε. It is
(a) core (b) border or noise, depending on its neighbours (c) always noise (d) a centroid

<details><summary>Answer</summary>

**(a)** Counting itself gives 4 ≥ MinPts. Forgetting to count the point itself is the common mistake.
</details>

**🔴 A21.2** Which point type can start a density-reachability chain?
(a) core only (b) border only (c) core or border (d) noise

<details><summary>Answer</summary>

**(a)** Border points are reachable but cannot reach others, which is why density-reachability is not symmetric.
</details>

**🔴 A21.3** Which method gives each point a probability of belonging to each cluster?
(a) K-Means (b) DBSCAN (c) GMM (d) hierarchical clustering

<details><summary>Answer</summary>

**(c)** GMM is soft clustering.
</details>

**🟠 A21.4** Raising ε (with MinPts fixed) generally
(a) creates more noise points (b) merges clusters and reduces noise (c) has no effect (d) increases K directly

<details><summary>Answer</summary>

**(b)**
</details>

### B. True/False

**🔴 B21.1** DBSCAN needs the number of clusters in advance.
**🔴 B21.2** Density-connectivity is symmetric.
**🟠 B21.3** DBSCAN struggles when clusters have very different densities.
**🟠 B21.4** K-Means is a special case of GMM in which memberships are forced to 0 or 1 and all clusters are equal spheres.

<details><summary>Answers</summary>

1. **False.** It finds K itself; it needs ε and MinPts.
2. **True.** Both points are density-reachable from a common core point. (Density-reachability alone is not symmetric.)
3. **True.** One global ε cannot suit both a dense and a sparse cluster.
4. **True.**
</details>

### C. Match the following

**🔴 C21.1** Pick the best method: K-Means, DBSCAN or GMM.

| Scenario | | Method |
|---|---|---|
| 1. GPS pickups along winding roads, with GPS glitches | | P. K-Means |
| 2. Viewers who like two genres and need % membership | | Q. DBSCAN |
| 3. Five round, similar-size groups; new points must be labelled fast | | R. GMM |
| 4. Find fraud transactions as outliers | | |

<details><summary>Answer</summary>

1–Q (arbitrary shapes, glitches = noise), 2–R (soft membership), 3–P, 4–Q (noise points).
</details>

### D. Very short answer

**🔴 D21.1** Define core, border and noise points.
**🔴 D21.2** Compare K-Means and DBSCAN on cluster shape, number of clusters and outliers.
**🟠 D21.3** Why can GMM handle overlapping clusters where K-Means fails?

<details><summary>Model answers</summary>

1. **Core:** at least MinPts points (including itself) within ε. **Border:** fewer than MinPts in its own ε-neighbourhood but within ε of a core point. **Noise:** neither; it belongs to no cluster.
2. **Shape:** K-Means needs compact, round clusters; DBSCAN finds any shape. **K:** K-Means needs K; DBSCAN discovers it. **Outliers:** K-Means forces every point into a cluster (and outliers pull the means); DBSCAN labels them noise.
3. Each cluster is a Gaussian with its own mean, covariance (any orientation or ellipse) and weight. A point in the overlap gets partial membership (e.g. 0.6 / 0.4) instead of a forced hard label, and elongated clusters are modelled by the covariance.
</details>

### E. Numerical

**🔴 E21.1 (DBSCAN).** 1-D points 1, 2, 3, 3.5, 8, 8.5, 9, 15; ε = 1, MinPts = 3 (including the point). Label every point and list the clusters.

<details><summary>Answer</summary>

Neighbourhoods (distance ≤ 1): 1 → {1, 2} (2); 2 → {1, 2, 3} (3); 3 → {2, 3, 3.5} (3); 3.5 → {3, 3.5} (2); 8, 8.5, 9 → {8, 8.5, 9} (3 each); 15 → {15} (1).
**Core:** 2, 3, 8, 8.5, 9. **Border:** 1 (near core 2), 3.5 (near core 3). **Noise:** 15.
**Clusters:** {1, 2, 3, 3.5} and {8, 8.5, 9}; 15 is noise.
</details>

**🟢 E21.2 (GMM responsibility).** Two 1-D components with equal weights 0.5: $N(0,1)$ and $N(4,1)$. Find the probability that $x=1$ belongs to component 1.

<details><summary>Answer</summary>

$r_1=\frac{e^{-1/2}}{e^{-1/2}+e^{-9/2}}=\frac{1}{1+e^{-4}}=\mathbf{0.982}$ (the constants and equal weights cancel).
</details>

### F. Derivation
🟢 GMM density and responsibility ([[derived/questions/AML_Derivations#D26. GMM: soft membership by Bayes' rule|D26]]). The lecture said EM is beyond the course, so a full EM derivation is unlikely.

---

# Pre-Mid Sem (revise the repeating patterns)

## 1–2. ML Project Lifecycle and Preprocessing

**🔴 A1.1** A scaler is fitted on the full dataset before the train/test split. The problem is
(a) underfitting (b) data leakage: test statistics influence training (c) the scaler will fail (d) none

<details><summary>Answer</summary>

**(b)** Split first, then fit imputer/scaler/encoder on the training set only and transform validation and test.
</details>

**🟠 A1.2** Which statistic should impute a right-skewed income column?
(a) mean (b) median (c) mode (d) max

<details><summary>Answer</summary>

**(b)** The median is not pulled by the long tail.
</details>

**🔴 B1.1** Label encoding Red = 0, Green = 1, Blue = 2 is safe for a linear model. **🟠 B1.2** The learning rate is a hyperparameter; a regression weight is a parameter.

<details><summary>Answers</summary>

1. **False.** It implies an order and spacing that do not exist; use one-hot. (It is fine for trees.)
2. **True.**
</details>

**🔴 C1.1** Match scaler to formula: 1 Min-Max, 2 Standardisation, 3 Robust, 4 Max-Abs — P $(x-\text{median})/\text{IQR}$, Q $(x-\min)/(\max-\min)$, R $x/\max|x|$, S $(x-\mu)/\sigma$.

<details><summary>Answer</summary>

1–Q, 2–S, 3–P, 4–R. Robust scaling resists outliers best.
</details>

**🟠 D1.1** Why is the test set used only once? <details><summary>Model answer</summary>Every time you check the test set and change the model, you tune to it, so its score is no longer an unbiased estimate of performance on new data. Tune on validation (or CV); use test once at the end.</details>

---

## 3–4. Linear Regression (OLS, Normal Equation)

**🔴 A3.1** The OLS line always passes through
(a) the origin (b) $(\bar x,\bar y)$ (c) the first point (d) $(0,\bar y)$

<details><summary>Answer</summary>

**(b)** From $c=\bar y-m\bar x$.
</details>

**🔴 A3.2** $X^\top X$ is singular when
(a) n > p (b) two columns are linearly dependent, e.g. temperature in °C and °F (c) the target is skewed (d) features are scaled

<details><summary>Answer</summary>

**(b)**
</details>

**🟠 B3.1** OLS residuals (with an intercept) always sum to zero. <details><summary>Answer</summary>**True** — it is the $\partial L/\partial c=0$ condition.</details>

**🔴 E3.1** $x$ = 1, 2, 3, 4, 5; $y$ = 2, 4, 5, 4, 5. Find $m$, $c$, $R^2$ and adjusted $R^2$.

<details><summary>Answer</summary>

$\bar x=3$, $\bar y=4$, $S_{xy}=6$, $S_{xx}=10$ → $m=\mathbf{0.6}$, $c=4-1.8=\mathbf{2.2}$.
Predictions 2.8, 3.4, 4.0, 4.6, 5.2 → RSS = 2.4; TSS = 6. $R^2=1-2.4/6=\mathbf{0.6}$. $R^2_{adj}=1-0.4\cdot\frac{4}{3}=\mathbf{0.467}$.
</details>

**F:** 🔴 [[derived/questions/AML_Derivations#D1. OLS slope and intercept (simple linear regression)|D1 OLS]], 🔴 [[derived/questions/AML_Derivations#D2. Normal equation|D2 Normal equation]].

---

## 5–6. Gradient Descent

**🔴 A5.1** With 1,000 rows and batch size 100, how many updates happen per epoch in BGD, SGD and mini-batch?
(a) 1, 1000, 10 (b) 1000, 1, 10 (c) 10, 1000, 1 (d) 1, 100, 10

<details><summary>Answer</summary>

**(a)**
</details>

**🟠 B5.1** SGD must shuffle the data every epoch. **🟠 B5.2** A learning rate that is too large can make the loss increase.

<details><summary>Answers</summary>

1. **True** — otherwise the order of rows biases the updates (e.g. sorted data).
2. **True** — it overshoots and can diverge.
</details>

**🔴 E5.1** $\hat y=\theta_0+\theta_1x$, data (1, 2), (2, 4), (3, 6), $\theta=(0,0)$, $\alpha=0.1$, $J=\frac1m\sum(\hat y-y)^2$. Do one BGD step.

<details><summary>Answer</summary>

Errors $\hat y-y=(-2,-4,-6)$. $\nabla_{\theta_0}=\frac23(-12)=-8$; $\nabla_{\theta_1}=\frac23(-2-8-18)=-18.67$.
$\theta_0=0-0.1(-8)=\mathbf{0.8}$, $\theta_1=0-0.1(-18.67)=\mathbf{1.867}$.
</details>

**F:** 🟠 [[derived/questions/AML_Derivations#D3. Gradient of MSE and the gradient-descent update|D3 Gradient of MSE]].

---

## 7. Evaluation Metrics

**🔴 A7.1** Adding a useless feature to a linear regression will
(a) lower R² (b) leave R² the same or raise it, and possibly lower adjusted R² (c) raise adjusted R² always (d) lower both

<details><summary>Answer</summary>

**(b)**
</details>

**🔴 B7.1** Lowering the classification threshold from 0.5 to 0.3 can only raise (or keep) recall. **🟠 B7.2** MAPE is reliable when actual values are close to zero.

<details><summary>Answers</summary>

1. **True** — more rows are predicted positive, so FN cannot rise; precision usually falls.
2. **False** — dividing by near-zero actuals explodes the percentage.
</details>

**🔴 C7.1** Match the situation to a metric: 1 cancer screening, 2 spam filter that must not lose real mail, 3 house prices where big misses are costly, 4 comparing models with different numbers of features — P precision, Q recall, R RMSE, S adjusted R².

<details><summary>Answer</summary>

1–Q, 2–P, 3–R, 4–S.
</details>

**🔴 E7.1** TP = 40, FP = 10, FN = 20, TN = 130. Find accuracy, precision, recall, F1 and specificity.

<details><summary>Answer</summary>

Accuracy $=170/200=\mathbf{0.85}$; precision $=40/50=\mathbf{0.80}$; recall $=40/60=\mathbf{0.667}$; F1 $=\frac{2(0.8)(0.667)}{1.467}=\mathbf{0.727}$; specificity $=130/140=\mathbf{0.929}$.
</details>

**F:** 🟠 [[derived/questions/AML_Derivations#D4. R², adjusted R² and RMSE ≥ MAE|D4 R² and adjusted R²]].

---

## 8–9. Polynomial Regression, Assumptions, Bias–Variance

**🔴 A8.1** Train accuracy 99%, validation 82%. The model has
(a) high bias (b) high variance (c) both low (d) irreducible error only

<details><summary>Answer</summary>

**(b)** A big gap means overfitting; get more data, regularise or simplify. (Train 70% / validation 68% would be high bias.)
</details>

**🔴 B8.1** $\hat y=\beta_0+\beta_1x+\beta_2x^2$ is still linear regression. <details><summary>Answer</summary>**True** — it is linear in the parameters β.</details>

**🟠 B8.2** A Durbin–Watson statistic of 0.5 indicates positive autocorrelation of residuals. <details><summary>Answer</summary>**True** (≈2 means none; near 0 means strong positive autocorrelation).</details>

**🔴 E8.1** True $f(x_0)=7$, $\sigma^2=0.5$. Four models trained on different samples predict 4, 5, 6, 5 at $x_0$. Find bias², variance and expected MSE.

<details><summary>Answer</summary>

Mean prediction 5, bias $=5-7=-2$, **bias² = 4**. **Variance** $=\frac{(1+0+1+0)}{4}=\mathbf{0.5}$. Expected MSE $=4+0.5+0.5=\mathbf{5.0}$. It is bias-dominated: use a more flexible model.
</details>

**F:** 🔴 [[derived/questions/AML_Derivations#D5. Bias–variance decomposition|D5 Bias–variance decomposition]].

---

## 10. Feature Selection

**🔴 A10.1** $x=[-2,-1,0,1,2]$, $y=x^2$. The Pearson correlation is
(a) 1 (b) −1 (c) 0, although y depends perfectly on x (d) undefined

<details><summary>Answer</summary>

**(c)** Pearson measures only linear association.
</details>

**🔴 C10.1** Match: 1 variance threshold, 2 recursive feature elimination, 3 Lasso, 4 PCA — P filter, Q wrapper, R embedded, S feature extraction.

<details><summary>Answer</summary>

1–P, 2–Q, 3–R, 4–S.
</details>

**🟠 B10.1** Exhaustive search over 20 features evaluates over a million subsets. <details><summary>Answer</summary>**True** — $2^{20}-1=1{,}048{,}575$.</details>

**🟠 D10.1** Why should a Student_ID column be removed even though it has very high variance? <details><summary>Model answer</summary>Variance measures spread, not relevance. A unique ID carries no pattern that generalises; a model can only memorise it. See D6 for the binary-feature variance $q(1-q)$.</details>

---

## 11. PCA

**🔴 A11.1** Why standardise before PCA when features are in ₹ and years?
(a) PCA needs integers (b) Otherwise the feature with the largest variance (units) dominates PC1 (c) To make eigenvalues negative (d) It is not needed

<details><summary>Answer</summary>

**(b)**
</details>

**🟠 B11.1** Principal-component scores are uncorrelated with each other. <details><summary>Answer</summary>**True** — eigenvectors of the covariance matrix are orthogonal (D7).</details>

**🔴 E11.1** Eigenvalues: 5.0, 2.5, 1.5, 0.6, 0.4. How many PCs keep at least 90% of the variance?

<details><summary>Answer</summary>

Total 10. Cumulative: 50%, 75%, **90%**, 96%, 100% → **3 PCs**.
</details>

**F:** 🔴 [[derived/questions/AML_Derivations#D7. PCA: maximum variance gives an eigenvector|D7 PCA as an eigenvalue problem]].

---

## 12. Regularization

**🔴 A12.1** Which can set a coefficient exactly to zero?
(a) Ridge (b) Lasso (c) OLS (d) none

<details><summary>Answer</summary>

**(b)**
</details>

**🔴 B12.1** Very large λ in Ridge leads to underfitting. **🟠 B12.2** The intercept is penalised in Ridge.

<details><summary>Answers</summary>

1. **True** — all slopes shrink to ≈ 0.
2. **False** — penalising it would shift predictions towards 0 for no reason.
</details>

**🔴 E12.1** $x$ = 1, 2, 3; $y$ = 2, 3, 5. Find the OLS slope, the Ridge slope for λ = 2, and the Lasso slope (course formula $m=(S_{xy}-\lambda)/S_{xx}$) for λ = 1 and λ = 4.

<details><summary>Answer</summary>

$S_{xy}=3$, $S_{xx}=2$. OLS $m=\mathbf{1.5}$. Ridge $3/(2+2)=\mathbf{0.75}$. Lasso λ = 1: $(3-1)/2=\mathbf{1.0}$. Lasso λ = 4: $(3-4)/2<0$ contradicts $m>0$, so it is clipped to $\mathbf{0}$.
</details>

**F:** 🔴 [[derived/questions/AML_Derivations#D8. Ridge regression: closed form|D8 Ridge]], 🟠 [[derived/questions/AML_Derivations#D9. Lasso: slope and why it reaches exactly zero|D9 Lasso]].

---

## 13. Time Series

**🔴 A13.1** The PACF cuts off after lag 2 and the ACF decays slowly. Suggested model:
(a) AR(2) (b) MA(2) (c) AR(0) (d) white noise

<details><summary>Answer</summary>

**(a)** PACF picks p for AR; ACF cutting off picks q for MA.
</details>

**🔴 B13.1** K-fold cross-validation with random shuffling is fine for time series. <details><summary>Answer</summary>**False** — it trains on the future to predict the past (leakage); use time-ordered splits.</details>

**🟠 E13.1** Difference the series 100, 105, 110, 115, 122 once. Is the trend removed? <details><summary>Answer</summary>5, 5, 5, 7: roughly constant, so the linear trend is gone (D10).</details>

**🟠 C13.1** Match: 1 trend, 2 seasonality, 3 AR, 4 MA — P depends on past values, Q long-term rise/fall, R depends on past shocks (errors), S pattern that repeats with a fixed period.

<details><summary>Answer</summary>

1–Q, 2–S, 3–P, 4–R.
</details>

---

## 14–15. MLE, Logistic Regression, Multiclass

**🔴 A14.1** In logistic regression, $\beta_1=0.8$ means a 1-unit increase in $x_1$
(a) raises p by 0.8 (b) multiplies the odds by $e^{0.8}\approx2.23$ (c) raises the odds by 0.8 (d) raises the log-odds by $e^{0.8}$

<details><summary>Answer</summary>

**(b)** (Equivalently, it adds 0.8 to the log-odds.)
</details>

**🔴 B14.1** BCE is the negative log-likelihood of a Bernoulli model. **🔴 B14.2** The gradient of BCE with respect to z is $p-y$. **🟠 B14.3** Softmax is preferred over one-vs-rest when classes are mutually exclusive.

<details><summary>Answers</summary>

All three **True** (D13, D14).
</details>

**🔴 E14.1** One GD step: $x=(1,2)$, $y=(1,0)$, $w=0.5$, $b=0$, $\alpha=0.5$. Find $p$, the BCE, $\partial/\partial w$, $\partial/\partial b$ and the new $w$, $b$ (use mean gradients).

<details><summary>Answer</summary>

$z=(0.5,1.0)$, $p=(0.622,0.731)$. BCE $=-\frac12[\ln0.622+\ln(1-0.731)]=\mathbf{0.894}$.
$p-y=(-0.378,0.731)$. $\partial w=\frac12(-0.378\cdot1+0.731\cdot2)=\mathbf{0.542}$; $\partial b=\frac12(-0.378+0.731)=\mathbf{0.177}$.
$w=0.5-0.5(0.542)=\mathbf{0.229}$; $b=0-0.5(0.177)=\mathbf{-0.088}$.
</details>

**🟠 E14.2** 7 heads in 10 tosses: compare $L(0.5)$ and $L(0.7)$ and give the MLE. <details><summary>Answer</summary>$L(0.5)=0.000977$, $L(0.7)=0.7^7 0.3^3=0.00222$; MLE $\hat p=0.7$ (D12).</details>

**F:** 🔴 [[derived/questions/AML_Derivations#D11. Sigmoid identities and log-odds|D11 Sigmoid and log-odds]], 🔴 [[derived/questions/AML_Derivations#D13. Binary cross-entropy from the likelihood, and its gradient|D13 BCE and its gradient]], 🟠 [[derived/questions/AML_Derivations#D12. Maximum likelihood: coin and Normal mean|D12 MLE]].

---

## Last-day checklist

**Section F (pick 2 of 3).** Be fluent in at least five so you can choose: OLS (D1), normal equation (D2), bias–variance (D5), PCA (D7), Ridge (D8), BCE gradient (D13), bootstrap 0.368 (D19), ensemble variance (D20), gradient-boosting regression and classification (D22, D23), K-Means centroid = mean (D24).

**Section E (pick 3 of 5).** Most likely: a Gini/entropy split (E16.1, E17.1), a boosting round (E19.1, E19.2), a K-Means iteration or silhouette (E20.1, E20.2), a DBSCAN labelling (E21.1), plus one pre-mid numerical (OLS/R², GD step, confusion metrics, PCA variance).

**Formulas to write on the first page of rough work:**
Gini $1-\sum p^2$ · entropy $-\sum p\log_2p$ · IG · gain ratio · weighted impurity · $\alpha_t=\frac{R(t)-R(T_t)}{|L|-1}$ · $(1-1/n)^n\to0.368$ · $\rho\sigma^2+\frac{1-\rho}{B}\sigma^2$ · $F_m=F_{m-1}+\alpha T_m$ · $F_0=\ln\frac{N_1}{N_0}$ · $\gamma=\frac{\sum(y-p)}{\sum p(1-p)}$ · WCSS · $s=\frac{b-a}{\max(a,b)}$ · $R^2_{adj}=1-(1-R^2)\frac{n-1}{n-p-1}$ · $m=S_{xy}/S_{xx}$ · ridge $S_{xy}/(S_{xx}+\lambda)$ · $\nabla=\frac2mX^\top(X\theta-y)$ · BCE gradient $(p-y)x$.
