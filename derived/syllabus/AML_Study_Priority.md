# AML — Study Priority List (for the End Sem)

Built from every question on the portal: 279 AML questions across 14 revision quizzes, 4 lab quizzes, 3 exam papers (Contest 1, Mid Sem Part 1 and Part 2) and 19 lab assignments. Read it alongside [[AML_Topic_Map]]. Every section number (e.g. [[AML_Topic_Map#6.1 Decision Trees — CART, Gini & Entropy|6.1]]) links to that sub-topic's concept list, notes and practice files.

**Assumptions**
- You know the pre-mid-sem syllabus (Topics 1–5) but aren't fully comfortable with it, so it gets a **targeted revision** pass, not a skim.
- The End Sem is next. It covers the whole course and is **40% of the grade**. Later topics (decision trees, ensembles, clustering) are untested so far and are expected to carry **more End Sem weight**, so they come first.
- The contests and the Mid Sem are the evidence for what the exams ask. Revision quizzes show what each lecture stressed.

---

## 1. What the data shows

### Questions per sub-topic (all portal questions so far)

| Sub-topic | Questions | XP (marks proxy) | Question types | In exams (C1 / MS) | Exam XP |
|---|---|---|---|---|---|
| [[AML_Topic_Map#2.1 Simple Linear Regression — Ordinary Least Squares\|2.1]] SLR / OLS | 12 | 189 | 9 MCQ, 3 coding | C1 3, MS 2 | 89 |
| [[AML_Topic_Map#5.2 MLE, Binary Cross-Entropy & Regularized Logistic Regression\|5.2]] MLE, BCE, logistic GD | 18 | 177 | 17 MCQ, 1 coding | MS 2 | 126 |
| [[AML_Topic_Map#2.3 Gradient Descent — Batch, Stochastic & Mini-batch\|2.3]] Gradient descent | 37 | 176 | 34 MCQ, 3 coding | C1 5, MS 2 | 16 |
| [[AML_Topic_Map#2.4 Regression Metrics — MAE, MSE, RMSE, MAPE, R² & Adjusted R²\|2.4]] Regression metrics | 29 | 151 | 24 MCQ, 3 coding, 2 numeric | C1 5, MS 1 | 16 |
| [[AML_Topic_Map#1.3 EDA & Data Preprocessing — Missing Values, Outliers, Encoding, Scaling, Leakage\|1.3]] EDA & preprocessing | 10 | 141 | 7 MCQ, 3 coding | C1 2, MS 2 | 87 |
| [[AML_Topic_Map#3.4 Principal Component Analysis\|3.4]] PCA | 16 | 124 | 14 MCQ, 2 coding | MS 1 | 4 |
| [[AML_Topic_Map#5.1 Logistic Regression — Sigmoid, Log-Odds & Decision Boundary\|5.1]] Logistic regression | 22 | 119 | 20 MCQ, 2 coding | MS 1 | 40 |
| [[AML_Topic_Map#3.2 Bias–Variance Tradeoff, Overfitting & Cross-Validation\|3.2]] Bias–variance | 22 | 110 | 18 MCQ, 2 numeric, 2 coding | C1 4, MS 3 | 22 |
| [[AML_Topic_Map#2.2 Multiple Linear Regression — the Normal Equation\|2.2]] MLR / normal equation | 17 | 89 | 16 MCQ, 1 coding | C1 3, MS 1 | 9 |
| [[AML_Topic_Map#6.1 Decision Trees — CART, Gini & Entropy\|6.1]] Decision trees (CART, Gini) | 12 | 84 | 10 MCQ, 2 coding | none yet | 0 |
| [[AML_Topic_Map#3.3 Feature Selection — Filter, Wrapper & Embedded Methods\|3.3]] Feature selection | 19 | 83 | 18 MCQ, 1 coding | C1 3, MS 3 | 15 |
| [[AML_Topic_Map#4.1 Time Series Foundations — Components, Lags, ACF & PACF\|4.1]] Time series foundations | 10 | 76 | 7 MCQ, 3 coding | MS 1 | 2 |
| [[AML_Topic_Map#3.5 Regularization — Ridge (L2) & Lasso (L1)\|3.5]] Ridge & Lasso | 19 | 74 | 17 MCQ, 1 numeric, 1 coding | MS 2 | 10 |
| [[AML_Topic_Map#3.1 Polynomial Regression & Linear Regression Assumptions\|3.1]] Polynomial regression & assumptions | 7 | 73 | 5 MCQ, 2 coding | C1 3, MS 1 | 9 |
| [[AML_Topic_Map#6.4 Boosting — Gradient Boosting\|6.4]] Gradient boosting | 10 | 46 | 10 MCQ (9 numerical) | none yet | 0 |
| [[AML_Topic_Map#6.2 Overfitting in Trees — Depth, Pruning & Feature Importance\|6.2]] Tree overfitting & pruning | 1 | 40 | 1 coding | none yet | 0 |
| [[AML_Topic_Map#2.5 Classification Metrics — Confusion Matrix, Precision, Recall, F1 & Thresholds\|2.5]] Classification metrics & thresholds | 8 | 35 | 7 MCQ, 1 numeric | C1 1, MS 3 | 18 |
| [[AML_Topic_Map#4.2 Forecasting with AR & MA Models\|4.2]] AR & MA models | 3 | 24 | 2 MCQ, 1 coding | none | 0 |
| [[AML_Topic_Map#1.2 The ML Project Life Cycle\|1.2]] ML project life cycle | 4 | 11 | 4 MCQ | C1 1, MS 1 | 3 |
| [[AML_Topic_Map#1.1 AI, ML & Types of Learning\|1.1]] AI, ML & data types | 2 | 6 | 2 MCQ | MS 1 | 2 |
| [[AML_Topic_Map#5.3 Multiclass — One-vs-Rest & Softmax\|5.3]] OvR & softmax | 1 | 6 | 1 MCQ | MS 1 | 6 |
| [[AML_Topic_Map#6.3 Ensembles — Bagging & Random Forest\|6.3]] Bagging & Random Forest, [[AML_Topic_Map#7.1 K-Means — Elbow Method, K-Means++ & Silhouette Score\|7.1]] K-Means, [[AML_Topic_Map#7.2 Density-Based Clustering — DBSCAN\|7.2]] DBSCAN, [[AML_Topic_Map#7.3 Gaussian Mixture Models — Soft Clustering\|7.3]] GMM, [[AML_Topic_Map#8.1 End-to-End ML Pipeline\|8.1]] Capstone | 0 | 0 | none on the portal yet | none | 0 |

Each question is counted once, under its main sub-topic. The mapping was built by reading every question (it lives in `tools/freq.py`), so scenario questions that touch two sub-topics are counted under one only. XP is what the portal awards; revision-quiz XP is each quiz's total split evenly across its questions. The CN load-balancer lab filed under AML ([[portal/assignments/AML_01_CN_lab_ALB_Section_E|AML_01]]) is left out.

### What this means
1. **Post-mid-sem topics have little or no practice.** Trees and boosting have only lab-quiz questions; bagging, Random Forest, K-Means, DBSCAN and GMM have none. The End Sem will be their first real test, so their priority comes from **syllabus weight**, not frequency.
2. **Marks concentrate on coding.** In the Mid Sem, the four coding questions were worth 320 XP; the 24 MCQs were worth 104. That's why [[AML_Topic_Map#5.2 MLE, Binary Cross-Entropy & Regularized Logistic Regression|5.2]], [[AML_Topic_Map#2.1 Simple Linear Regression — Ordinary Least Squares|2.1]] and [[AML_Topic_Map#1.3 EDA & Data Preprocessing — Missing Values, Outliers, Encoding, Scaling, Leakage|1.3]] top the exam-XP column: logistic regression with batch GD from scratch (120), OLS from scratch (80) and a leakage-free preprocessing pipeline (80).
3. **The MCQs are scenario judgements, not definitions.** Contest 1 and the Mid Sem use assertion–reason, "how many recommendations are justified", true/false sequences, matching, and "which evaluation is best supported". Know *why* each rule holds.
4. **Pre-mid themes repeat across papers.** Bias–variance diagnosis (7 exam questions), gradient descent (7), feature selection (6), regression metrics (6) and classification metrics and thresholds (4) all came up in both Contest 1 and the Mid Sem. Expect them again in the End Sem's MCQ section.
5. **The lab quizzes are hand-computation heavy.** Nine of the 10 boosting questions and most tree questions ask you to compute Gini, weighted MSE, residuals, log-odds or leaf values. Expect End Sem numericals in the same style.

---

## 2. Priority list

### 🔴 Priority 1: post-mid-sem core (study first, in this order)

New, untested in any exam so far, and 3 of the handbook's 11 weeks (8–10). The order follows dependencies.

| # | Sub-topic | Concepts to master | Likely question types |
|---|---|---|---|
| 1 | **[[AML_Topic_Map#6.1 Decision Trees — CART, Gini & Entropy\|6.1]] Decision trees: CART, Gini & entropy** | Tree vocabulary; candidate thresholds (midpoints); **Gini 1 − Σp²** and weighted Gini; entropy and information gain; recursive splits on each child's rows; regression trees (leaf mean, weighted MSE) | Compute Gini or weighted MSE and pick the split (Lab_Quiz_02, Lab_Quiz_03); trace rows through a tree; true/false on CART behaviour; DecisionTreeClassifier coding |
| 2 | **[[AML_Topic_Map#6.4 Boosting — Gradient Boosting\|6.4]] Gradient boosting** | Start from the mean (regression) or log-odds (classification); fit trees to residuals = negative gradient; **Fₘ = Fₘ₋₁ + α·Tₘ**; residual shrinks by (1 − α) each round; classification leaf value **γ = Σ(y − p)/Σp(1 − p)**; sigmoid of the final score | Multi-round hand computations exactly like Lab_Quiz_04 (9 of the 10 are numericals); boosting vs bagging |
| 3 | **[[AML_Topic_Map#7.1 K-Means — Elbow Method, K-Means++ & Silhouette Score\|7.1]] K-Means** | Assign → update loop; **WCSS/inertia**; elbow method; **K-Means++**; **silhouette score**; hard clustering; failure on overlapping or non-spherical clusters | Run 1–2 K-Means iterations by hand; pick K from an elbow plot; compute a silhouette value; "why did K-Means fail here?"; K-Means from scratch (handbook lab) |
| 4 | **[[AML_Topic_Map#6.3 Ensembles — Bagging & Random Forest\|6.3]] Bagging & Random Forest** | Bootstrap sampling; vote/average aggregation; variance reduction; random feature subsets per split; feature importance | Bagging vs boosting (bias vs variance); why RF beats a single deep tree; RandomForestClassifier coding |
| 5 | **[[AML_Topic_Map#6.2 Overfitting in Trees — Depth, Pruning & Feature Importance\|6.2]] Tree overfitting & pruning** | Zero training error of a fully grown tree; max_depth / min samples; pre- vs post-pruning; **cost-complexity pruning**; train vs test accuracy across depths | Pick the depth where test accuracy peaks (Lab_19 Q2); explain why a deep tree overfits |
| 6 | **[[AML_Topic_Map#7.3 Gaussian Mixture Models — Soft Clustering\|7.3]] Gaussian Mixture Models** | Soft clustering with membership probabilities; means, covariances, mixing weights; EM steps; log-likelihood | "Why GMM where K-Means fails" (the handbook repeats this in its aims, objectives and outcomes). Lec 26 tagged GMM but has no notes; check how far it was taught. |
| 7 | **[[AML_Topic_Map#7.2 Density-Based Clustering — DBSCAN\|7.2]] DBSCAN** | eps and minPts; core, border and noise points; arbitrary shapes; no K | Label points core/border/noise for given eps and minPts; DBSCAN vs K-Means |

### 🟠 Priority 2: pre-mid-sem revision, ordered by exam evidence

You've seen these, but the Mid Sem and Contest 1 show they carry marks. Aim to be fast and accurate on the patterns that repeat.

| # | Sub-topic | Revise these recurring patterns |
|---|---|---|
| 8 | **[[AML_Topic_Map#5.2 MLE, Binary Cross-Entropy & Regularized Logistic Regression\|5.2]] MLE, BCE & logistic GD** (most exam XP) | **Logistic regression with batch GD from scratch** (Mid Sem coding, 120 XP): clipped sigmoid, dw = Xᵀ(p − y)/n, db, loss history. BCE = negative log-likelihood; dℓ/dz = p − y; one hand update (Mid Sem Q23, Quiz_13 Q23); L2 term; perfect separation |
| 9 | **[[AML_Topic_Map#5.1 Logistic Regression — Sigmoid, Log-Odds & Decision Boundary\|5.1]] Logistic regression** | Sigmoid, odds, logit; β as change in log-odds; linear vs curved boundaries; the five assumptions; sklearn pipeline with confusion matrix (Mid Sem coding Q1) |
| 10 | **[[AML_Topic_Map#1.3 EDA & Data Preprocessing — Missing Values, Outliers, Encoding, Scaling, Leakage\|1.3]] Preprocessing & leakage** | **Fit imputer, scaler and encoder on train only** (asked in 5 MCQs, plus an 80 XP Mid Sem coding question); median vs mean imputation; one-hot for nominal, ordinal codes for ordered; drop IDs |
| 11 | **[[AML_Topic_Map#3.2 Bias–Variance Tradeoff, Overfitting & Cross-Validation\|3.2]] Bias–variance** | **Diagnose from train vs validation error** (C1 Q4, Q30; MS Q1, Q19, Q20); MSE = Bias² + Variance + σ²; learning curves; fix high bias with flexibility, high variance with data or regularization |
| 12 | **[[AML_Topic_Map#2.3 Gradient Descent — Batch, Stochastic & Mini-batch\|2.3]] Gradient descent** | **One BGD epoch by hand** (C1 Q27, Quiz_05 ×6); ∇L = (2/m)Xᵀ(Xθ − y); updates per epoch (1, n, ⌈n/b⌉); SGD noise and shuffling; batch size vs gradient variance |
| 13 | **[[AML_Topic_Map#2.4 Regression Metrics — MAE, MSE, RMSE, MAPE, R² & Adjusted R²\|2.4]] Regression metrics** | **R² and adjusted R² by hand** (C1 Q17, Q28, Q29; Quiz_06 Q15); R² never falls with a new feature, adjusted R² can; MAE vs MSE vs MAPE behaviour (outliers, y = 0) |
| 14 | **[[AML_Topic_Map#2.1 Simple Linear Regression — Ordinary Least Squares\|2.1]] SLR / OLS** | Slope and intercept formulas; line through (x̄, ȳ); undefined slope when x is constant; **OLS from scratch** (Mid Sem coding, 80 XP) |
| 15 | **[[AML_Topic_Map#3.3 Feature Selection — Filter, Wrapper & Embedded Methods\|3.3]] Feature selection** | Filter vs wrapper vs embedded vs extraction (matching); **zero Pearson ≠ no relationship** (y = x²); 2ᵖ − 1 subsets; greedy search can miss; low-correlation feature that still helps |
| 16 | **[[AML_Topic_Map#2.5 Classification Metrics — Confusion Matrix, Precision, Recall, F1 & Thresholds\|2.5]] Classification metrics & thresholds** | F1 from a multiclass confusion matrix; macro vs micro; **threshold choice by error cost** (MS Q11–13); recall for rare critical classes |
| 17 | **[[AML_Topic_Map#3.5 Regularization — Ridge (L2) & Lasso (L1)\|3.5]] Ridge & Lasso** | λ too small overfits, too large underfits; tune on validation; L1 zeros vs L2 shrinkage; Ridge normal equation; Lasso clipping |
| 18 | **[[AML_Topic_Map#3.4 Principal Component Analysis\|3.4]] PCA** | Standardise first (MS Q15); explained-variance ratio and choosing k (Quiz_10, Lab_13); eigenvalue = variance along the PC; PCA → logistic regression pipeline |
| 19 | **[[AML_Topic_Map#2.2 Multiple Linear Regression — the Normal Equation\|2.2]] MLR / normal equation** | XᵀXθ = Xᵀy; singular XᵀX from dependent columns (asked 3 times); p + 1 parameters; O(p³) inversion |
| 20 | **[[AML_Topic_Map#3.1 Polynomial Regression & Linear Regression Assumptions\|3.1]] Polynomial regression & assumptions** | Polynomial terms keep the model linear in parameters (C1 Q6, Q15); which assumption statements are false (C1 Q16); autocorrelated residuals (MS Q24); VIF |
| 21 | **[[AML_Topic_Map#4.1 Time Series Foundations — Components, Lags, ACF & PACF\|4.1]] & [[AML_Topic_Map#4.2 Forecasting with AR & MA Models\|4.2]] Time series** | Trend vs seasonality vs AR vs MA (MS Q18); why K-fold leaks; ACF vs PACF; AR(p) equation; variance explained by trend + seasonality |
| 22 | **[[AML_Topic_Map#5.3 Multiclass — One-vs-Rest & Softmax\|5.3]] OvR & softmax** | Softmax for mutually exclusive classes (MS Q2, 6 XP); OvR mechanics; the handbook's multiclass project |

### 🟢 Priority 3: low-effort or low-yield (skim last)

| # | Sub-topic | Why it's low priority |
|---|---|---|
| 23 | **[[AML_Topic_Map#1.2 The ML Project Life Cycle\|1.2]] ML project life cycle** | 4 cheap questions so far; know the stage order, parameters vs hyperparameters, and why tuning on test data is wrong |
| 24 | **[[AML_Topic_Map#1.1 AI, ML & Types of Learning\|1.1]] AI, ML & data types** | 2 questions; a matching question on data types (MS Q8) is the likely form |
| 25 | **[[AML_Topic_Map#8.1 End-to-End ML Pipeline\|8.1]] Capstone pipeline** | Assessed through projects and viva (20%), not the End Sem paper. The Mid Sem coding round is the model answer. |

---

## 3. The "general questions": patterns that keep repeating

Know these cold. Each has come up at least twice.

| Pattern | Formula / key idea | Seen in |
|---|---|---|
| One GD step or epoch by hand | θ ← θ − α·(2/m)Xᵀ(Xθ − y); logistic: θ ← θ − α·mean((p − y)x) | Quiz_05 Q2, Q6–Q8, Q23, Q26; C1 Q27; MS Q23; Quiz_13 Q23 |
| R² and adjusted R² | R² = 1 − RSS/TSS; R²adj = 1 − (n − 1)/(n − p − 1)·(1 − R²) | Quiz_06 Q13, Q15, Q17; Quiz_07 Q1; C1 Q17–Q19, Q28, Q29; MS Q17 |
| Diagnose fit from train vs validation error | big gap → high variance; both high → high bias | Quiz_08 Q5, Q6, Q11; C1 Q4, Q30; MS Q1, Q19, Q20; Lab_10 |
| Bias–variance decomposition | MSE = Bias² + Variance + σ² | Quiz_08 Q7, Q13; C1 Q5, Q12 |
| Leakage-free preprocessing | fit on train only, transform val/test | Quiz_02 Q4; C1 Q11, Q25; MS Q3; MS coding Q2; Lab_Quiz_01 Q10 |
| Zero Pearson correlation ≠ independence | y = x² on symmetric x gives r = 0 | Lab_Quiz_01 Q11; C1 Q1; MS Q10 |
| Filter / wrapper / embedded / extraction | variance threshold & correlation / subset search / L1 / PCA | C1 Q2, Q7; MS Q4; Lab_Quiz_01 Q6–Q8 |
| Singular XᵀX | linearly dependent columns (x and 2x + 1, °C and °F) | Quiz_05 Q30; Quiz_08 Q8; C1 Q23 |
| Normal equation | XᵀXθ = Xᵀy → θ = (XᵀX)⁻¹Xᵀy | Quiz_05 Q16; C1 Q10; MS Q5 |
| Threshold and cost | lower t → FN can't rise, FP can't fall; choose t by total cost | Quiz_07 Q2, Q5; MS Q11–Q13 |
| Ridge penalty strength | small λ overfits, large λ underfits; tune on validation | Quiz_11 Q4; MS Q9, Q16 |
| PCA variance retained | cumulative Σλ / total; standardise first | Quiz_10 Q8–Q10; Lab_13; MS Q15 |
| Gini split choice | weighted Gini = Σ (nᵢ/n)·Gᵢ; choose the lowest, not the one with a pure child | Lab_Quiz_02 Q3; Lab_Quiz_03 Q1–Q3, Q5 |
| Regression tree split | weighted MSE of children; leaf = mean | Lab_Quiz_02 Q4; Lab_Quiz_03 Q4, Q6 |
| Gradient boosting by hand | residuals from F₀, F += α·tree; classification γ = Σ(y − p)/Σp(1 − p) | Lab_Quiz_04 Q1, Q2, Q4, Q6–Q10 |
| Logistic regression pipeline in code | scale (train-fit) → [PCA] → LogisticRegression or GD from scratch → confusion matrix / F1 | MS coding Q1, Q2, Q4; Lab_17 |

## 4. Most important questions to prepare (by expected marks)

1. **One from-scratch NumPy model** (the Mid Sem's 120 XP question was logistic regression with batch GD). For the End Sem, practise: logistic regression with GD, a decision-tree split finder (Gini), and K-Means from scratch.
2. **One scikit-learn pipeline** with train-only preprocessing: impute → scale → encode → [PCA] → model → accuracy, F1, confusion matrix. Swap in DecisionTreeClassifier, RandomForestClassifier, gradient boosting and KMeans.
3. **Tree numericals:** Gini, entropy, weighted impurity, regression-tree MSE splits.
4. **Boosting numericals:** residuals, Fₘ after several rounds, log-odds start, leaf γ, final probability.
5. **Clustering numericals:** a K-Means iteration, WCSS, silhouette, DBSCAN point labels.
6. **Pre-mid numericals:** one GD epoch, R² and adjusted R², explained variance in PCA.
7. **Scenario MCQs** (6 XP each in the Mid Sem): train/validation diagnosis, threshold by cost, which features to keep, Ridge λ choice.
8. **Short "why" answers** to rehearse:
   - why GMM handles overlapping clusters where K-Means fails
   - bagging vs boosting
   - why a fully grown tree overfits, and how pruning helps
   - why BCE is the negative log-likelihood
   - why fit preprocessing on training data only

## 5. Suggested study sequence

1. **Trees:** [[AML_Topic_Map#6.1 Decision Trees — CART, Gini & Entropy|6.1]] → [[AML_Topic_Map#6.2 Overfitting in Trees — Depth, Pruning & Feature Importance|6.2]]. Work every question in [[portal/quizzes/Lab_Quiz_02_Multinomial_Logistic_Regression|Lab_Quiz_02]] and [[portal/quizzes/Lab_Quiz_03_CART_Algorithm|Lab_Quiz_03]] by hand (no answers on the portal, so check your Gini arithmetic carefully).
2. **Ensembles:** [[AML_Topic_Map#6.3 Ensembles — Bagging & Random Forest|6.3]] → [[AML_Topic_Map#6.4 Boosting — Gradient Boosting|6.4]]. Redo [[portal/quizzes/Lab_Quiz_04_Ensemble_Models|Lab_Quiz_04]] end to end.
3. **Clustering:** [[AML_Topic_Map#7.1 K-Means — Elbow Method, K-Means++ & Silhouette Score|7.1]] → [[AML_Topic_Map#7.2 Density-Based Clustering — DBSCAN|7.2]] → [[AML_Topic_Map#7.3 Gaussian Mixture Models — Soft Clustering|7.3]]. Code K-Means from scratch once; read about GMM/EM even if class only touched it.
4. **Logistic regression refresh:** [[AML_Topic_Map#5.1 Logistic Regression — Sigmoid, Log-Odds & Decision Boundary|5.1]]–[[AML_Topic_Map#5.3 Multiclass — One-vs-Rest & Softmax|5.3]]. Re-solve Mid Sem coding Q4 ([[portal/contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_1_Co|Mid_Sem_P1_Coding]]) without looking.
5. **Pre-mid revision sprint:** re-solve [[portal/contests/Advanced_Machine_Learning_Contest_1_2024_Batch|Contest_1]] and [[portal/contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_2_MC|Mid_Sem_P2_MCQ]] (answers are in the collapsible blocks), then Priority 2 items 10–22 in order.
6. **Skim** Priority 3.
