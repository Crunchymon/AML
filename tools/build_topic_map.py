"""Render syllabus/AML_Topic_Map.md from the structure below plus freq.py's question mapping.

Usage: python3 -I tools/build_topic_map.py <repo_root> [--force]
Lecture links come from portal/data/lectures_table.md; Practice links from freq.py (every file with
a question classified, primarily or secondarily, to the sub-topic).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freq  # noqa: E402

RAW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "portal")


def lecture_urls():
    main, lab = {}, {}
    for line in open(os.path.join(RAW, "data", "lectures_table.md")):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 5 and c[0].isdigit():
            (main if c[1] == "Lecture" else lab)[int(c[0])] = c[4]
    return main, lab


TOPICS = [
    ("1. Foundations — AI, ML and the Project Life Cycle", "Handbook week 1 (and the life-cycle half of weeks 2–3)."),
    ("2. Linear Regression, Gradient Descent & Evaluation", "Handbook weeks 2–3: SLR and MLR with OLS, gradient descent, and the MAE/MSE/R² evaluation the labs ask for. Classification metrics were taught in the same lecture block (Lec 9), so they sit here."),
    ("3. Regression Diagnostics, Feature Selection, Regularization & PCA", "Handbook weeks 4–5."),
    ("4. Time Series", "Handbook week 6."),
    ("5. Logistic Regression & Multiclass Classification", "Handbook week 7."),
    ("6. Decision Trees & Ensembles", "Handbook weeks 8–9. Taught after the Mid Sem."),
    ("7. Clustering", "Handbook week 10. Taught after the Mid Sem."),
    ("8. Capstone Integration", "Handbook week 11."),
]

# sub-topic -> (main lectures, lab lectures, notes files, exams, concepts)
NOTE = "portal/notes/{}.pdf"
SUB = {
"1.1": ([1, 2], [1, 2], ["Lecture_01_Whiteboard"], "C1, MS, ES", [
    "Programming paradigms: traditional programming (rules + data → answers) vs ML (data + answers → rules)",
    "AI ⊃ ML ⊃ Deep Learning",
    "Learning paradigms: supervised (labelled data), unsupervised (unlabelled), semi-supervised, reinforcement learning",
    "ML tasks: regression, classification, clustering",
    "Data types: structured, semi-structured (JSON key–value, nested records), unstructured (images, raw text); time series data",
    "Feature types: numerical (discrete, continuous) vs categorical (nominal, ordinal)",
]),
"1.2": ([1, 2, 3], [4], ["Lecture_01_Whiteboard"], "C1, MS, ES", [
    "Phases: problem definition (measurable target, success metric, resource limits) → data collection → EDA → preprocessing → feature engineering → model selection → hyperparameter tuning → training → testing → deployment",
    "Parameters (learned weights) vs hyperparameters (learning rate, epochs, λ)",
    "Train / validation / test split; tuning on the test set destroys its independence",
    "One training iteration: forward pass → loss → backward pass → weight update",
    "Post-deployment monitoring, model drift, retraining cycle",
    "Business judgement on a metric: is a small MAE gain worth the training cost?",
]),
"1.3": ([3], [3, 4], [], "C1, MS, ES", [
    "Univariate, bivariate and multivariate analysis",
    "Missing values: deletion vs imputation (mean; median for skewed data with outliers; mode for categoricals)",
    "Duplicate rows, inconsistent data, outlier detection (IQR)",
    "Categorical encoding: label, ordinal (ordered categories like low/medium/high), one-hot (nominal), binary encoding",
    "Feature scaling: standardization, min–max normalization, max-abs scaling, median/IQR (robust) scaling",
    "Feature engineering and feature creation (e.g. BMI from height and weight); drop ID-like columns",
    "Class imbalance",
    "Data leakage: fit imputers, scalers and encoders on the training set only, then transform validation and test",
    "Lab skill: pandas EDA and cleaning (`isnull`, `duplicated`, `fillna`, one-hot encoding, train-only statistics)",
]),
"2.1": ([4], [5], ["Lecture_04_Whiteboard"], "C1, MS, ES", [
    "Residual (error): vertical gap between a point and the line",
    "Squared vs absolute error loss; squared loss is pulled harder by outliers",
    "OLS derivation: ∂E/∂c = 0 gives c = ȳ − m·x̄; substitute it back, then solve ∂E/∂m = 0",
    "Slope m = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)²; the denominator is n·Var(x) and is zero when every x is the same (slope undefined)",
    "The OLS line passes through (x̄, ȳ)",
    "OLS minimises squared (not absolute) error, so the line need not pass through every point",
    "Fitting a line by hand and predicting ŷ at a new x",
    "Lab skill: SLR / OLS from scratch in NumPy",
]),
"2.2": ([5], [6], ["Lecture_05_Whiteboard"], "C1, MS, ES", [
    "Model ŷ = w₀ + w₁x₁ + … + wₚxₚ = Xw; p features → p + 1 parameters",
    "\"Linear\" means linear in the parameters",
    "Design matrix X is n × (p+1) with a column of 1s; XᵀX is (p+1) × (p+1) and symmetric",
    "Expanded loss (y − Xw)ᵀ(y − Xw) = yᵀy − 2wᵀXᵀy + wᵀXᵀXw; identities ∂(aᵀw)/∂w = a and ∂(wᵀAw)/∂w = 2Aw",
    "Normal equation XᵀXw = Xᵀy → w* = (XᵀX)⁻¹Xᵀy; order of the derivation steps",
    "Inverting XᵀX costs O(p³) (Gauss–Jordan's three nested loops), which is why gradient descent is used for large p",
    "XᵀX is singular when columns are linearly dependent (°F = 1.8·°C + 32, x₂ = 2x₁, x and 2x + 1)",
    "Computing predictions Xβ by hand; NumPy `X @ theta`",
    "Lab skill: MLR with scikit-learn (intercept, coefficients, prediction)",
]),
"2.3": ([6, 7], [6, 7, 8], ["Lecture_06_Whiteboard", "Lecture_07_Whiteboard"], "C1, MS, ES", [
    "Gradient, optimization, update rule θ ← θ − α∇L",
    "Vectorised BGD for MSE: ∇L = (2/m)Xᵀ(Xθ − y); all parameters updated simultaneously from the old values",
    "One epoch in order: initialise → predict → residuals → gradient → update → repeat",
    "Hand-running one or two GD iterations on a small dataset",
    "Learning rate: too small is slow, too large diverges; halving α halves the step but keeps its direction; choose α on a validation set",
    "Epochs and updates per epoch: BGD 1, SGD n, mini-batch ⌈n/b⌉",
    "BGD limitations: slow feedback, memory and I/O pressure, redundant work on near-duplicate data, cost per update O(md)",
    "SGD: random sample index each step, unbiased but noisy gradient, shuffle every epoch, loss can rise temporarily, noise can escape shallow minima",
    "Mini-batch GD: b = 1 is SGD; batch sizes 32/64/128 for GPUs; larger batches give lower-variance gradient estimates",
    "Feature scale changes step sizes per coefficient, so scale features first",
    "On convex MSE, BGD converges to the OLS solution",
    "Lab skill: BGD, SGD and mini-batch GD from scratch; loss curves for each",
]),
"2.4": ([8, 9], [8, 9, 10], ["Lecture_08_Whiteboard"], "C1, MS, ES", [
    "Why metrics: a numerical language for judging predictions",
    "MAE = (1/n)Σ|yᵢ − ŷᵢ|; the absolute value stops positive and negative errors cancelling",
    "MSE and RMSE: squaring amplifies large errors and outliers; MSE is in squared units",
    "APE and MAPE: error relative to the actual value; undefined when yᵢ = 0; punishes errors on small actuals",
    "TSS, RSS and explained variation; R² = 1 − RSS/TSS",
    "R² never falls when a feature is added; a high training R² doesn't guarantee generalisation",
    "Adjusted R² = 1 − (n − 1)/(n − p − 1)·(1 − R²) penalises useless predictors",
    "Comparing models on validation R² and adjusted R²",
    "Lab skill: regression metrics calculator from scratch and with scikit-learn",
]),
"2.5": ([9], [10, 11], [], "C1, MS, ES", [
    "Confusion matrix: TP, FP, FN, TN",
    "Accuracy, and why it misleads on imbalanced or cost-sensitive problems",
    "Precision, recall, F1 score, including per-class F1 from a multiclass confusion matrix",
    "Macro, micro and weighted averages",
    "Choosing precision vs recall by business cost (fraud detection, disease screening)",
    "Decision threshold: lowering it can't increase false negatives or decrease false positives; pick the threshold by total error cost",
]),
"3.1": ([9, 10], [11], ["Lecture_10_Polynomial_Regression_and_LR_Assumptions"], "C1, MS, ES", [
    "Polynomial regression: add x², x³, x₁x₂ as columns; the model stays linear in its parameters",
    "Feature transformation",
    "Linear regression assumptions: linearity (in parameters), independence of errors (lag-1 residual correlation), homoscedasticity (constant residual spread), normality of residuals (not of inputs), no severe multicollinearity",
    "Residual analysis and homoscedasticity testing",
    "Multicollinearity makes XᵀX singular or unstable; detect it with the Variance Inflation Factor (VIF, handbook)",
    "Lab skill: linear vs degree-2 polynomial fit compared on R² and MSE",
]),
"3.2": ([10], [11], ["Lecture_10_Polynomial_Regression_and_LR_Assumptions"], "C1, MS, ES", [
    "Population true function f(x), noise ε with E(ε) = 0 and Var(ε) = E(ε²) = σ² (irreducible error, white noise)",
    "Model estimator; Bias = E[f̂(x)] − f(x); variance = spread of f̂ across training samples",
    "Bias–variance decomposition: MSE = Bias² + Variance + σ²",
    "Underfitting (high bias, low variance) vs overfitting (low bias, high variance)",
    "Diagnosing from training vs validation error (accuracy, RMSE or R² gaps)",
    "Model-complexity curve: pick the complexity with minimum total error",
    "Learning curves: high bias stays high with more data; high variance improves with more data",
    "Fixes: more flexibility for high bias; more data or regularization for high variance",
    "Cross-validation to estimate how stable performance is",
    "Lab skill: train vs test MSE to diagnose under/overfitting; high-degree polynomial overfitting",
]),
"3.3": ([11], [12], ["Lecture_11_Feature_Selection"], "C1, MS, ES", [
    "Feature selection (keep a subset of original columns) vs feature extraction (build new columns)",
    "Curse of dimensionality: b bins per feature → bᵖ cells",
    "Filter methods: variance threshold (remove when Var < τ), Pearson correlation with the target, removing duplicate or highly correlated features",
    "Pearson measures only linear relationships: y = x² on symmetric x gives r = 0",
    "Wrapper methods: generate subset → train → evaluate → repeat; exhaustive search (2ᵖ − 1 subsets), forward selection, backward elimination, RFE",
    "Greedy forward/backward search can miss the best combination",
    "Embedded methods: Lasso (L1) drives coefficients to zero",
    "A feature with low individual correlation can still help alongside others; validation decides",
    "Do feature selection inside each cross-validation training fold to avoid leakage",
    "Lab skill: RFE, sequential forward/backward selection and SelectFromModel on California Housing",
]),
"3.4": ([12], [13, 14], ["Lecture_12_PCA"], "MS, ES", [
    "PCA builds new axes (linear combinations) instead of choosing original columns",
    "Centering X_c = X − 1μᵀ; standardise when scales differ, or the large-range feature dominates PC1",
    "Covariance matrix S (symmetric, S_jk = S_kj); projection z = uᵀx; Var(z) = uᵀSu",
    "Eigenvectors and eigenvalues (Av = λv); PCs are orthogonal eigenvectors of S; eigenvalue = variance along that PC",
    "Explained variance ratio, cumulative explained variance, choosing k (e.g. ≥ 90% or 96%), scree plot",
    "PC scores are uncorrelated, not necessarily independent",
    "Top-k PCA minimises total squared reconstruction error",
    "Limitation: high variance isn't the same as useful for the target",
    "Lab skill: PCA from scratch; choosing n_components for a variance target; PCA before logistic regression",
]),
"3.5": ([13], [14, 15], ["Lecture_13_Regularization_Techniques"], "MS, ES", [
    "Overfitting as high variance; regularization adds a penalty term to the loss",
    "Ridge (L2): loss + λΣw²; SLR slope m = Σ(xᵢ − x̄)(yᵢ − ȳ) / [Σ(xᵢ − x̄)² + λ]",
    "λ sets penalty strength: large λ shrinks coefficients toward zero and underfits; tune λ on validation data",
    "Ridge normal equation W = (XᵀX + λI)⁻¹XᵀY; useful with N ≥ 2 correlated features (multicollinearity)",
    "Larger coefficients shrink fastest under the squared penalty",
    "Geometry: constraint w₁² + w₂² ≤ r², the solution sits on the boundary (\"ridge\")",
    "Lasso (L1): loss + λΣ|w|; sparsity, coefficients exactly zero, automatic feature selection",
    "Lasso update for m > 0 and m < 0: when the result breaks the sign assumption, clip it to 0",
    "Lasso for many useless columns, Ridge for correlated ones; Elastic Net combines both",
    "Lab skill: Lasso vs Ridge in scikit-learn, tuning the penalty",
]),
"4.1": ([14], [16], ["Lecture_14_Time_Series_Analysis"], "MS, ES", [
    "Classical ML assumes IID rows; time series rows are ordered and dependent",
    "Random K-fold trains on the future; use time-ordered splits",
    "Components: trend, seasonality, noise; decomposition",
    "How much variance trend + seasonality explain: is the series worth forecasting?",
    "Stationarity",
    "Lags (t − 1, t − k)",
    "ACF: correlation of yₜ with yₜ₋ₖ, from −1 to +1",
    "PACF removes the indirect \"ripple\" effect passed through intermediate lags",
    "Lab skill: decomposition and variance explained by trend vs seasonality",
]),
"4.2": ([14], [16, 17], ["Lecture_14_Time_Series_Analysis"], "MS, ES", [
    "AR(p): yₜ = c + φ₁yₜ₋₁ + … + φₚyₜ₋ₚ + εₜ; choose p from the PACF; a huge p (e.g. 365) overfits",
    "MA(q): yₜ = c + εₜ + θ₁εₜ₋₁ + … + θ_qεₜ₋q uses past shocks; choose q from the ACF",
    "Differencing y′ₜ = yₜ − yₜ₋₁",
    "ARIMA (handbook learning outcome)",
    "Lab skill: fitting AR and MA models (statsmodels `tsa`)",
]),
"5.1": ([15], [17], ["Lecture_15_Logistic_Regression"], "MS, ES", [
    "Why a raw linear score z = β₀ + β₁x₁ + … can't be a probability",
    "Sigmoid p = 1/(1 + e^(−z)): increasing, bounded in (0, 1)",
    "Threshold rule: ŷ = 1 when p ≥ t (usually 0.5)",
    "Odds p/(1 − p) and log-odds (logit): z = log[p/(1 − p)], so the model is linear in log-odds",
    "Coefficient βⱼ = change in log-odds per one-unit increase in xⱼ (not change in probability)",
    "Decision boundary z = 0 is a straight line in the original features; polynomial features make it curved",
    "Assumptions: binary target, independent observations, linearity in log-odds, no severe multicollinearity, enough data (about 10 rare-class events per feature)",
    "Computing z and p by hand",
    "Lab skill: logistic regression with scikit-learn after train-only scaling; confusion matrix",
]),
"5.2": ([15, 16], [18], ["Lecture_15_Logistic_Regression", "Lecture_16_Logistic_Regresssion_Part_2"], "MS, ES", [
    "Probability vs likelihood: what is fixed and what changes",
    "MLE: choose the parameters that make the observed data most likely; likelihood = product of per-row probabilities",
    "MLE of a Normal mean is the sample mean",
    "Bernoulli likelihood p^y (1 − p)^(1−y); binary cross-entropy (log loss) is its negative log-likelihood",
    "Per-row loss: −ln p when y = 1, −ln(1 − p) when y = 0; confident wrong predictions cost most",
    "Gradient dℓ/dz = p − y; batch gradient = mean of (p − y)·xⱼ; one GD update by hand",
    "Perfect separation makes coefficients grow without bound",
    "Regularized logistic regression: BCE + λΣβ² (L2), L1, Elastic Net; very large λ underfits",
    "Lab skill: logistic regression trained with batch GD from scratch (clipped sigmoid, gradients for w and b)",
]),
"5.3": ([16], [18, 19, 20, 21], ["Lecture_16_Logistic_Regresssion_Part_2"], "MS, ES", [
    "Multiclass classification",
    "One-vs-Rest: K binary classifiers, pick the most confident",
    "Softmax (multinomial logistic regression): joint probabilities over mutually exclusive classes, categorical cross-entropy",
    "Independent sigmoids vs softmax: which fits mutually exclusive classes",
]),
"6.1": ([17, 18, 19, 20], [19, 20, 21, 22, 23, 24], ["Lecture_17_Decision_Trees_I", "Lecture_18_Decision_Trees_Part_2"], "ES", [
    "Tree structure: root, decision nodes, leaves, depth; a prediction follows one root-to-leaf path",
    "CART: binary splits, greedy search over features and thresholds",
    "Candidate thresholds are midpoints between sorted distinct feature values",
    "Gini impurity G = 1 − Σpₖ²; weighted Gini of a split; impurity decrease (a split can lower Gini without lowering the error count)",
    "Entropy and information gain",
    "Each child is searched again using only its own rows",
    "Regression trees: a leaf predicts the mean of its targets; splits chosen by weighted MSE",
    "Rescaling a feature (hours → minutes) doesn't change the splits",
    "Lab skill: DecisionTreeClassifier on Iris and student data; accuracy, precision, recall, F1",
]),
"6.2": ([21], [22, 23, 24], ["Lecture_18_Decision_Trees_Part_2"], "ES", [
    "A fully grown tree reaches zero training error but overfits",
    "Controlling depth (max_depth) and leaf size",
    "Pre-pruning vs post-pruning; cost-complexity pruning (handbook)",
    "Training vs test accuracy across depths",
    "Feature importance",
    "Lab skill: sweep max_depth and pick the depth where test accuracy peaks",
]),
"6.3": ([21, 22], [25], ["Lecture_22_Ensemble_Part_1"], "ES", [
    "Ensemble learning: combine many models to cut error",
    "Bagging: bootstrap samples, aggregate by majority vote or average; reduces variance",
    "Random Forest: bagging + a random feature subset at each split; feature importance",
    "Bagging (parallel, variance) vs boosting (sequential, bias)",
]),
"6.4": ([23], [25], ["Lecture_23_Ensemble_Boosting_Models"], "ES", [
    "Boosting: models built in sequence, each correcting the current errors; earlier trees aren't refitted",
    "Gradient boosting for regression: F₀ = mean of y, fit each tree to residuals (the negative gradient of ½(y − F)²), Fₘ = Fₘ₋₁ + α·Tₘ",
    "Learning rate shrinks each correction: after m rounds the residual is (1 − α)ᵐ × the starting residual",
    "Negative gradients of squared, absolute and log losses",
    "Gradient boosting for classification: F₀ = log-odds of the class counts, targets y − p, leaf value γ = Σ(y − p)/Σp(1 − p), final probability = sigmoid(F)",
    "Hand-computing boosted predictions over several rounds",
]),
"7.1": ([24, 25, 26], [25], ["Lecture_24_K_Means"], "ES", [
    "Clustering; hard vs soft clustering",
    "K-Means: assign each point to the nearest centroid, recompute centroids as means, repeat until stable",
    "Objective: WCSS (inertia)",
    "Choosing K with the elbow method",
    "K-Means++ initialisation",
    "Cluster quality assessment: silhouette score",
    "Limitations: needs K, assumes spherical, similar-sized clusters, sensitive to initialisation and outliers, fails on overlapping or non-spherical data",
    "Lab skill: K-Means from scratch, tracking inertia",
]),
"7.2": ([25, 26], [26], ["Lecture_25_DBSCAN"], "ES", [
    "Density-based clustering: ε (eps) neighbourhood and minPts",
    "Core, border and noise points; density-reachable points form a cluster",
    "Finds arbitrary-shaped clusters and labels outliers; no K needed",
    "Struggles when cluster densities differ",
]),
"7.3": ([26], [25], [], "ES", [
    "Probabilistic (soft) clustering: each point gets a membership probability per cluster",
    "Mixture of Gaussians: means, covariances, mixing weights",
    "Expectation–Maximisation (E-step responsibilities, M-step updates), from the handbook; Lec 26 has no notes to confirm how far it went",
    "Why GMM handles overlapping, elliptical clusters where K-Means fails",
    "Evaluating with log-likelihood",
]),
"8.1": ([26], [], [], "ES (projects)", [
    "One dataset end to end: cleaning → feature selection → modelling → evaluation",
    "Fit every transform (impute, scale, encode, PCA) on training data only",
    "Model-selection rationale across families (regression, time series/PCA, classification, clustering)",
    "Integrated diagnostics; integration checklist and peer code review",
    "The Mid Sem coding round is a good template",
]),
}


def lec_links(nums, urls):
    return ", ".join(f"[{n}]({urls[n]})" for n in nums)


def render(vault):
    main_u, lab_u = lecture_urls()
    rows = freq.classify(os.path.join(vault, "portal"))
    prac = freq.practice_files(rows)
    out = []
    w = out.append
    w("# AML — Topic Map (Topics → Sub-topics → Concepts)\n")
    w("Advanced Machine Learning (AML - E + AML Lab 1 - E), CSA333, 2024 batch, Semester 5 (odd semester 2026).\n")
    w("**See also:** [[AML_Study_Priority]], which says what to study first.\n")
    w("**How to read this**")
    w("- `##` **Topic** = course module (the week rows of the handbook's Programme Outline)")
    w("- `###` **Sub-topic** = lecture-level unit (from the portal lecture titles and topic tags; there is no exam-wise syllabus doc for this subject)")
    w("- bullets = **Concepts** (handbook wording, filled out with what the quizzes, contests and labs actually test)")
    w("- The italic line under each sub-topic says where to study and practise it:")
    w("  - **Lec** = main-course lecture number on the portal, oldest first (each number links to that lecture)")
    w("  - **Lab** = lab lecture number on the portal (AML Lab 1 - E)")
    w("  - **Notes** = files in `portal/notes/`, named after the portal lecture they're attached to. `Combined.pdf` is your own merged copy. The whiteboard notes are handwritten, and several lectures have no notes.")
    w("  - **Exams** = which exam covers it: C1 = Contest 1, MS = Mid Sem, ES = End Sem")
    w("  - **Practice** = files in `portal/quizzes/`, `portal/contests/`, `portal/assignments/`. Each links back to the original question on the portal.")
    w("")
    w("**Sources:** [[derived/syllabus/AML_Syllabus|AML_Syllabus.md]] (handbook outline; PDF: [[faculty/syllabus/AML_Syllabus_Advanced_Machine_Learning.pdf|AML_Syllabus_Advanced_Machine_Learning.pdf]]), the portal lecture titles and topic tags, the lecture notes, and every quiz, contest and assignment question.\n")
    w("**Exam coverage at a glance**\n")
    w("| Exam | Covers |")
    w("|---|---|")
    w("| Contest 1 (25 Sep 2026) | Topic 1, Topic 2, and 3.1–3.3 (lectures 1–11). PCA (Lec 12, 17 Sep) was taught before it but not asked. |")
    w("| Mid Sem (15 Oct 2026; Part 1 coding, Part 2 MCQ) | Topics 1–5 (lectures 1–16). No decision-tree questions, though Lec 17–18 came before it. |")
    w("| Contest 2 | Not on the portal as of 2 Dec 2026. |")
    w("| End Sem | Whole course (40% of the grade). Topics 6–7 are new since the Mid Sem. |")
    w("")
    w("This coverage is inferred from each paper's date, the lecture dates and the questions each paper actually asked; the handbook gives no exam-wise split.\n")
    for title, blurb in TOPICS:
        n = title.split(".")[0]
        w("---\n")
        w(f"## {title}\n")
        w(blurb + "\n")
        for st in [s for s in freq.SUBTOPICS if s.split(".")[0] == n]:
            mains, labs, notes, exams, concepts = SUB[st]
            parts = []
            if mains:
                parts.append("Lec " + lec_links(mains, main_u))
            if labs:
                parts.append("Lab " + lec_links(labs, lab_u))
            parts.append("Notes: " + (", ".join(f"[[{NOTE.format(x)}|{x}]]" for x in notes) if notes else "none on the portal"))
            parts.append("Exams: " + exams)
            files = prac.get(st, [])
            parts.append("Practice: " + (", ".join(freq.link(f) for f in files) if files else "none on the portal yet"))
            w(f"### {freq.heading(st)}")
            w("*" + " · ".join(parts) + "*")
            for c in concepts:
                w(f"- {c}")
            w("")
    w("---\n")
    w("## Not AML content\n")
    w("[[portal/assignments/AML_01_CN_lab_ALB_Section_E|AML_01]] is an AWS Application Load Balancer lab (Computer Networks) that the portal filed under AML - E. It isn't part of this syllabus.")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    vault = sys.argv[1]
    path = os.path.join(vault, "derived", "syllabus", "AML_Topic_Map.md")
    assert not os.path.exists(path) or "--force" in sys.argv, "exists; move it to archive/old_build first or pass --force"
    open(path, "w").write(render(vault))
    print("wrote", path)
