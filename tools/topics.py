"""Hand-written 'Topics covered' sections, keyed by output file path. Inserted at <!-- TOPICS -->.

Usage: python3 -I topics.py <vault_dir>
Unit numbers refer to syllabus/AML_Topic_Map.md. Written after reading every question.
"""
import os
import sys

T = {
# ---------------- revision quizzes (AML - E) ----------------
"quizzes/Quiz_01_Semi_Supervised_Learning.md": """
**Syllabus units:** 1.1 AI, ML & Types of Learning; 1.2 The ML Project Life Cycle

- Data types: semi-structured data (JSON key–value), Q1
- Problem definition: judging whether a small MAE gain over a baseline justifies the cost, Q2
""",
"quizzes/Quiz_02_Python_Exploratory_Data_Analysis_EDA.md": """
**Syllabus units:** 1.3 EDA & Data Preprocessing; 1.2 The ML Project Life Cycle

- Feature creation (BMI from height and weight), Q1
- One training iteration: forward pass → loss → backward pass → update, Q2
- One-hot encoding for categorical data, Q3
- Data leakage: imputing with a mean computed on all rows before splitting, Q4
- Feature engineering decisions: keep a useful interaction feature, drop ID-like columns, Q5
""",
"quizzes/Quiz_03_Linear_Regression.md": """
**Syllabus unit:** 2.1 Simple Linear Regression — Ordinary Least Squares

- Residual as the vertical gap to the line, Q1
- Squared vs absolute error loss and outliers, Q2
- OLS derivation: solve for c = ȳ − m·x̄ first, then substitute, Q3
- The OLS line passes through (x̄, ȳ), Q4
- Slope denominator Σ(xᵢ − x̄)² (variance of x, not covariance), Q5
""",
"quizzes/Quiz_04_Multiple_Linear_Regression.md": """
**Syllabus unit:** 2.2 Multiple Linear Regression — the Normal Equation

- Number of parameters: p features → p + 1, Q1, Q3
- MLR is linear in its parameters, Q2
- Cost of inverting XᵀX grows as O(p³), Q4
""",
"quizzes/Quiz_05_Gradient_Descent.md": """
**Syllabus units:** 2.3 Gradient Descent — Batch, Stochastic & Mini-batch; 2.2 Multiple Linear Regression — the Normal Equation

- Choosing the learning rate on a validation set, Q1
- Hand-computing gradients and parameter updates for BGD/SGD/mini-batch on a 4-point dataset, Q2, Q6, Q7, Q8, Q23, Q26
- Updates per epoch in mini-batch GD; b = 1 is SGD, Q3, Q11
- SGD: random sample index, shuffling each epoch, noisy loss, unbiased estimator, escaping shallow minima, Q4, Q5, Q9, Q12, Q13, Q14
- Batch sizes as powers of two for GPU efficiency; mini-batch as the best balance, Q10, Q33
- Simultaneous parameter updates and the vectorised BGD rule θ − α·(2/m)Xᵀ(Xθ − y), Q18, Q34
- Predictions as `X @ theta`, Q19
- BGD limitations: memory/I-O pressure, slow feedback, redundant work, Q20, Q21, Q22
- Implementation bug that turns SGD back into BGD; SGD-specific limitation (noisy stopping), Q24, Q25
- BGD on convex MSE converges to the OLS solution, Q28
- Effect of feature scale on the first BGD update, Q35
- Normal equation derivation: derivative identities, XᵀXw = Xᵀy, symmetry of XᵀX, step order, Q15, Q16, Q31, Q32
- Shape of XᵀX and the O(p³) cost of inverting it (Gauss–Jordan loops), Q17, Q27, Q29
- Singular XᵀX from linearly dependent features (°C and °F), Q30
""",
"quizzes/Quiz_06_Evaluation_Metrics.md": """
**Syllabus unit:** 2.4 Regression Metrics — MAE, MSE, RMSE, MAPE, R² & Adjusted R²

- Why evaluation metrics are needed, Q1
- MAE: formula, computation, why absolute values, Q2, Q3, Q4
- APE and MAPE: formula, computation, undefined when y = 0, relative weighting, Q5, Q6, Q7, Q11, Q18
- MSE: squaring errors, squared units, sensitivity to outliers, Q8, Q9, Q12, Q16
- R² from TSS and RSS, and RSS from R², Q13, Q17
- R² never falls when an irrelevant feature is added, Q14
- Adjusted R²: meaning of p and computing it, Q10, Q15
""",
"quizzes/Quiz_07_Adjusted_R_Squared_Score.md": """
**Syllabus units:** 2.4 Regression Metrics; 2.5 Classification Metrics

- Adjusted R² for choosing between models with different feature counts, Q1
- Ordering the argument for why plain R² misleads (motivates adjusted R²), Q6
- Precision vs recall trade-off by business cost (fraud), Q2
- Micro vs macro F1 for multiclass models, Q3, Q4
- Accuracy vs recall on a critical minority class, Q5
""",
"quizzes/Quiz_08_Model_Tuning.md": """
**Syllabus units:** 3.2 Bias–Variance Tradeoff, Overfitting & Cross-Validation; 3.1 Linear Regression Assumptions

- Irreducible error and the noise term: E(ε) = 0, Var(ε) = E(ε²), Q1, Q2, Q3
- Model estimators, Q4
- High bias/low variance vs low bias/high variance from repeated fits, Q5, Q6, Q14
- Bias–variance decomposition MSE = Bias² + Variance + σ², and computing bias and total error, Q7, Q9, Q13
- Multicollinearity makes XᵀX singular, Q8
- Variance across cross-validation folds, Q10
- High-bias learning curve, Q11
- Assertion–reason: linear model on non-linear data underfits, Q12
""",
"quizzes/Quiz_09_Feature_Selection.md": """
**Syllabus unit:** 3.3 Feature Selection — Filter, Wrapper & Embedded Methods

- Goal of feature selection, Q1
""",
"quizzes/Quiz_10_Feature_Extraction.md": """
**Syllabus unit:** 3.4 Principal Component Analysis

- Feature selection vs PCA (which columns vs new axes), Q1
- Centering the data, Q2
- Projection score z = uᵀx and Var(z) = uᵀSu, Q3, Q6
- Eigenvector meaning (Av = λv) and symmetry of the covariance matrix, Q4, Q5
- Explained variance ratio and cumulative variance; choosing k for 90%, Q7, Q8, Q9, Q10
- Limitation: high-variance directions need not separate classes, Q11
- Top-k PCA minimises reconstruction error, Q12
- PC scores are uncorrelated but not necessarily independent, Q13
""",
"quizzes/Quiz_11_Regularization.md": """
**Syllabus unit:** 3.5 Regularization — Ridge (L2) & Lasso (L1)

- Overfitting as high variance, low bias, Q1
- What regularization is; λ as penalty strength; large λ squashes the slope, Q2, Q3, Q4
- Ridge slope formula (λ added to the denominator) and Ridge normal equation (XᵀX + λI)⁻¹XᵀY, Q5, Q6
- Lasso sparsity and automatic feature selection, Q7, Q8
- Larger coefficients shrink fastest under L2, Q9
- Ridge as a constrained problem (why "ridge"), Q10
- Lasso vs Ridge for many useless columns; when Ridge is useful, Q11, Q12
- Lasso update for m > 0 and m < 0: clipping to zero when the sign assumption breaks, Q13, Q14, Q16
- Why L1 reaches exactly zero and L2 doesn't, Q15
""",
"quizzes/Quiz_12_Time_Series_Modelling.md": """
**Syllabus units:** 4.1 Time Series Foundations — Components, Lags, ACF & PACF; 4.2 Forecasting with AR & MA Models

- IID assumption in classical ML vs ordered time series data, Q1
- Why random K-fold leaks the future in time series, Q2
- Seasonality and lags, Q3, Q4
- ACF values near −1, Q6
- PACF and the indirect "ripple" effect, Q8
- AR(p) equation, Q5
- Effect of setting the AR order p far too high, Q7
""",
"quizzes/Quiz_13_Classification_Models.md": """
**Syllabus units:** 5.1 Logistic Regression — Sigmoid, Log-Odds & Decision Boundary; 5.2 MLE, Binary Cross-Entropy & Regularized Logistic Regression

- Why a raw linear score can't be a probability; the intercept's role, Q1, Q2
- Sigmoid formula, monotonicity and the threshold rule, Q3, Q4, Q5
- Odds, log-odds (logit) and solving the sigmoid for z, Q6, Q9, Q10, Q11
- Coefficient sign and interpretation as change in log-odds, Q12, Q24
- Assumptions: binary target, independent observations, linearity in log-odds, enough data, no multicollinearity, Q13, Q14, Q16, Q22, Q25
- Polynomial features give curved boundaries while the model stays linear; the plain boundary stays straight, Q15, Q26, Q27
- Computing the score z for a student, Q18
- Probability vs likelihood and the idea of MLE, Q7, Q8
- Likelihood of a dataset as a product of probabilities, Q19, Q20
- MLE of a Normal mean, Q21
- One gradient-descent update of a coefficient, Q23
- L2-regularized BCE loss, Q17
- Perfect separation makes coefficients diverge; regularization fixes it, Q28
""",
"quizzes/Quiz_14_Binary_Cross_Entropy.md": """
**Syllabus unit:** 5.2 MLE, Binary Cross-Entropy & Regularized Logistic Regression

- Per-row BCE loss for y = 1 and y = 0, and why confident wrong predictions cost most, Q1, Q7
- Compact Bernoulli probability p^y (1 − p)^(1−y), Q2
- BCE as the negative log-likelihood of the Bernoulli model, Q3
- L1 vs L2 vs Elastic Net effects on coefficients, Q4
- L2 gradient term 2λβ pulls coefficients toward zero; very large λ underfits, Q5, Q8
- Gradient simplification dℓ/dz = p − y, Q6
""",
# ---------------- lab revision quizzes (AML Lab 1 - E) ----------------
"quizzes/Lab_Quiz_01_Feature_Selection.md": """
**Syllabus unit:** 3.3 Feature Selection — Filter, Wrapper & Embedded Methods

- Definition of feature selection; dropping an exact duplicate column, Q1, Q2
- Variance threshold rule and computing a feature's variance, Q3, Q9
- Pearson correlation measures only linear relationships (y = x² gives r = 0), Q4, Q11
- Curse of dimensionality: bᵖ grid cells, Q5
- Filter methods vs wrapper methods; wrapper loop order; backward elimination starts from all features, Q6, Q7, Q8
- Feature selection inside each CV fold to avoid leakage, Q10
""",
"quizzes/Lab_Quiz_02_Multinomial_Logistic_Regression.md": """
**Syllabus units:** 6.1 Decision Trees — CART, Gini & Entropy; 6.2 Overfitting in Trees

The quiz title says multinomial logistic regression, but every question is on decision trees.

- Tree structure: depth, decision nodes, leaves, root-to-leaf paths, Q1
- Tracing new rows through a tree to predictions, Q2
- Recursive CART search inside a child node, candidate thresholds and child Gini, Q3
- Regression trees: rescaling inputs, leaf mean prediction, one-path evaluation, and a zero-training-error tree that overfits, Q4
""",
"quizzes/Lab_Quiz_03_CART_Algorithm.md": """
**Syllabus units:** 6.1 Decision Trees — CART, Gini & Entropy; 6.2 Overfitting in Trees

- Gini impurity values and its link to misclassification probability, Q1
- Choosing a split by weighted Gini, not by "has a pure child", Q2
- A split can lower weighted Gini even when the error count is unchanged, Q5
- Candidate thresholds as midpoints of distinct values; child Gini, Q3
- Regression trees: weighted MSE to choose the root split, leaf means as predictions, Q4, Q6
- Growing a tree until no split is possible, and the training MSE that remains, Q6
""",
"quizzes/Lab_Quiz_04_Ensemble_Models.md": """
**Syllabus unit:** 6.4 Boosting — Gradient Boosting

- Gradient boosting for regression: start from the mean, fit to residuals, Q1
- Hand-computing boosted predictions with a stump and a learning rate, Q2, Q8
- Negative gradients of squared, absolute and log loss, Q3
- Classification boosting: starting log-odds, starting probability and targets y − p, Q4, Q9
- True/false on boosting (residual = negative gradient, BCE gradient, earlier trees not refitted, F₀ = 0 for balanced classes), Q5
- Converting summed log-odds corrections to a probability, Q6
- Residual shrinking by (1 − α) each round, Q7
- Leaf value γ = Σ(y − p)/Σp(1 − p), Q10
""",
# ---------------- contests ----------------
"contests/Advanced_Machine_Learning_Contest_1_2024_Batch.md": """
**Syllabus units:** Topic 1 (Foundations), Topic 2 (Linear Regression, Gradient Descent & Evaluation), 3.1–3.3 (Regression Diagnostics, Bias–Variance, Feature Selection)

- ML workflow order; leakage-free preprocessing (train-only statistics, median imputation for skewed data, dropping IDs), Q11, Q13, Q25
- SLR / OLS: fitting a line, undefined slope when x has no variation; formula matching, Q12, Q22, Q24
- MLR: normal equation, computing Xβ, true/false on XᵀX invertibility, Q10, Q21, Q23
- Gradient descent: updates per epoch, BGD step order, loss-curve matching, learning-rate scaling, one BGD epoch by hand, Q8, Q9, Q14, Q20, Q27
- Regression metrics: R² and adjusted R² by hand, R² vs adjusted R² behaviour, true/false on MSE vs MAE, Q17, Q18, Q19
- Case study: validation R², train vs validation adjusted R², Q28, Q29
- Classification metrics: per-class F1 from a multiclass confusion matrix, Q26
- Polynomial features and the linearity assumption; which assumption statements are false, Q6, Q15, Q16
- Bias–variance: optimal complexity, train/validation diagnosis, decomposition true/false, overfitting gap in the case study, Q3, Q4, Q5, Q30
- Feature selection: zero Pearson correlation misses non-linear links, wrapper methods, matching techniques to requirements, Q1, Q2, Q7
""",
"contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_1_Co.md": """
**Syllabus units:** 5.1–5.2 Logistic Regression; 1.3 Data Preprocessing; 2.1 Simple Linear Regression; 3.4 PCA; 8.1 End-to-End ML Pipeline

- Logistic regression with scikit-learn on the breast-cancer data: split, scale, train, predict, confusion matrix, Q1
- Leakage-free preprocessing pipeline (train-only median/mode imputation, StandardScaler, OneHotEncoder) feeding a class-balanced logistic regression; accuracy and F1, Q2
- OLS from scratch, Q3
- Standardisation → PCA (6 components) → logistic regression trained with batch GD from scratch (sigmoid with clipping, gradients, loss history), Q4
""",
"contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_2_MC.md": """
**Syllabus units:** Topics 1–5 (everything up to logistic regression and multiclass)

- Data types (structured, semi-structured, nominal, ordinal, discrete, continuous), Q8
- Life cycle: problem definition, parameters vs hyperparameters, test-set independence, monitoring, Q7
- Preprocessing: robust scaling, train-only imputation, encoding nominal vs ordinal, duplicated records, Q3
- OLS line and squared vs absolute error (assertion–reason), Q14
- Normal equations and the residual vector (true/false), Q5
- Gradient descent: batch size and gradient variance; full-batch GD, Q6, Q21
- Regression metrics true/false (RMSE vs MAE, R², adjusted R², MAPE), Q17
- Classification thresholds: total error cost, constraint-based threshold choice, what lowering t guarantees, Q11, Q12, Q13
- Linear regression assumptions with polynomial terms and autocorrelated residuals, Q24
- Bias–variance diagnosis from train and validation error; next steps for high bias vs high variance, Q1, Q19, Q20
- Feature selection: filter/wrapper/embedded/extraction matching, subsets and greedy search, low-correlation feature that still helps, Q4, Q10, Q22
- Ridge penalty strength and validation error, Q9, Q16
- PCA without standardisation, Q15
- Time series components and AR vs MA, Q18
- Logistic regression batch-gradient update by hand, Q23
- Multiclass pipeline critique: softmax for mutually exclusive classes, regularization, correlated predictors, dependent rows, coefficient interpretation, Q2
""",
# ---------------- assignments ----------------
"assignments/AML_01_CN_lab_ALB_Section_E.md": """
**Syllabus unit:** none. This is a Computer Networks AWS lab that the portal filed under AML - E.

- Building a highly available web app with an Application Load Balancer, VPC, subnets in two AZs and security-group chaining, Q1
""",
"assignments/Lab_01_Python_Exploratory_Data_Analysis_EDA_Handling_miss.md": """
**Syllabus unit:** 1.3 EDA & Data Preprocessing

- Loading data, counting missing values, mean imputation, removing duplicate rows, Q1
""",
"assignments/Lab_02_Python_Exploratory_Data_Analysis_EDA_Handling_miss_part2.md": """
**Syllabus unit:** 1.3 EDA & Data Preprocessing

- EDA on hotel bookings: duplicate count, column mean, percentage of null cells, most frequent category, counting cancellations, Q1
""",
"assignments/Lab_03_Gradient_Batch_Gradient_Descent_Learning_Rate_Epoc.md": """
**Syllabus unit:** 2.3 Gradient Descent — Batch, Stochastic & Mini-batch

- Batch gradient descent for linear regression (the portal didn't expose the statement; judged from the title), Q1
""",
"assignments/Lab_04_Gradient_Batch_Gradient_Descent_Learning_Rate_Epoc_part2.md": """
**Syllabus units:** 2.1 Simple Linear Regression; 2.2 Multiple Linear Regression; 2.4 Regression Metrics

- Best-fit line and OLS implementation (statements not exposed; judged from titles), Q1, Q2
- Evaluating a linear regression model (statement not exposed; judged from title), Q3
- MLR on student data: missing-value imputation, scatter plot and histogram, fitting MLR, intercept, coefficients and a prediction, Q4
""",
"assignments/Lab_05_Stochastic_Gradient_Descent_Mini_batch_Gradient_De.md": """
**Syllabus unit:** 2.3 Gradient Descent — Batch, Stochastic & Mini-batch

- Stochastic gradient descent (statement not exposed; judged from title), Q1
""",
"assignments/Lab_06_Stochastic_Gradient_Descent_Mini_batch_Gradient_De_part2.md": """
**Syllabus unit:** 2.3 Gradient Descent — Batch, Stochastic & Mini-batch

- Mini-batch gradient descent for linear regression (statement not exposed; judged from title), Q1
""",
"assignments/Lab_07_Evaluation_Metrics_Regression_Metrics_Mean_Absolut.md": """
**Syllabus unit:** 2.4 Regression Metrics

- Regression error metrics and R² (statement not exposed; judged from title), Q1
""",
"assignments/Lab_08_Evaluation_Metrics_Regression_Metrics_Mean_Absolut_part2.md": """
**Syllabus unit:** 2.4 Regression Metrics

- Regression error metrics calculator (statement not exposed; judged from title), Q1
""",
"assignments/Lab_09_Polynomial_Regression_Linear_regression_assumption.md": """
**Syllabus unit:** 3.1 Polynomial Regression & Linear Regression Assumptions

- Linear vs degree-2 polynomial regression compared on R² and MSE, and why the polynomial fits better, Q1
- Polynomial regression exercise (statement not exposed; judged from title), Q2
""",
"assignments/Lab_10_Polynomial_Regression_Linear_regression_assumption_part2.md": """
**Syllabus unit:** 3.2 Bias–Variance Tradeoff, Overfitting & Cross-Validation

- Diagnosing underfitting vs overfitting from train and test MSE, Q1
- High-degree polynomial overfitting: fitted curves and train vs test MSE and R², Q2
""",
"assignments/Lab_11_Feature_Selection_Curse_of_Dimensionality_Filter_M.md": """
**Syllabus unit:** 3.3 Feature Selection — Filter, Wrapper & Embedded Methods

- Wrapper and embedded methods on California Housing: RFE, sequential forward and backward selection, SelectFromModel, Q1
""",
"assignments/Lab_12_Feature_Selection_Curse_of_Dimensionality_Filter_M_part2.md": """
**Syllabus unit:** 3.4 Principal Component Analysis

- PCA implementation from scratch (statement not exposed; judged from title), Q1
""",
"assignments/Lab_13_Principal_Component_Analysis_PCA_Orthogonality_Cov.md": """
**Syllabus unit:** 3.4 Principal Component Analysis

- Smallest number of components that explains at least 96% of the variance, Q1
""",
"assignments/Lab_14_Scree_Plot_Regularization_Ridge_Regression_Lasso_R.md": """
**Syllabus unit:** 3.5 Regularization — Ridge (L2) & Lasso (L1)

- Lasso and Ridge in scikit-learn; tuning the penalty and observing its effect, Q1
""",
"assignments/Lab_15_Time_Series_Modelling_Time_Series_Data_Time_Series.md": """
**Syllabus units:** 4.2 Forecasting with AR & MA Models; 4.1 Time Series Foundations

- Time series forecasting (statement not exposed; judged from title), Q1
- Forecast readiness: decompose into trend, seasonality and noise, and measure variance explained by signal, Q2
""",
"assignments/Lab_16_Time_Series_Modelling_Time_Series_Data_Time_Series_part2.md": """
**Syllabus unit:** 4.1 Time Series Foundations — Components, Lags, ACF & PACF

- Percentage of variance explained by trend + seasonality, Q1
- Whether seasonality explains more variance than trend, Q2
""",
"assignments/Lab_17_Moving_Average_MA_Model_Classification_Models_Logi.md": """
**Syllabus unit:** 5.1 Logistic Regression

- Logistic regression with scikit-learn (statement not exposed; judged from title), Q1
""",
"assignments/Lab_18_Multinomial_Logistic_Regression_Softmax_Function_T.md": """
**Syllabus unit:** 6.1 Decision Trees — CART, Gini & Entropy

- Decision tree classifier on Iris; test accuracy, Q1
""",
"assignments/Lab_19_CART_Algorithm_Gini_Index_Entropy_in_DT_Handling_O.md": """
**Syllabus units:** 6.1 Decision Trees; 6.2 Overfitting in Trees — Depth, Pruning & Feature Importance

- Training a DecisionTreeClassifier and reporting accuracy, precision, recall and F1, Q1
- Sweeping max_depth: training accuracy climbs while test accuracy plateaus and falls (overfitting), Q2
""",
}


def main(root):
    missing = []
    for rel, text in T.items():
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            missing.append(rel)
            continue
        s = open(p).read()
        if "<!-- TOPICS -->" not in s:
            print("already filled:", rel)
            continue
        s = s.replace("<!-- TOPICS -->", text.strip())
        open(p, "w").write(s)
    left = [os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs
            if f.endswith(".md") and "<!-- TOPICS -->" in open(os.path.join(d, f)).read()]
    print("missing files:", missing)
    print("files still without topics:", left)


if __name__ == "__main__":
    main(sys.argv[1])
