# AML — Course Outline (Handbook)

Clean copy of the course handbook pages in [[faculty/syllabus/AML_Syllabus_Advanced_Machine_Learning.pdf|AML_Syllabus_Advanced_Machine_Learning.pdf]]. For the mid-sem topic list and the end-sem exam pattern, see [[AML_Exam_Pattern_and_Chat_Material]]. For how the topics map to lectures, notes and practice, see [[AML_Topic_Map]].

## 1. Course details

| | |
|---|---|
| Course title | Advanced Machine Learning |
| Course code | CSA333 |
| Programme | BTech CS & AI · BTech CS & DS (Batch 2024, NST) |
| Academic year and semester | 2026–27, Semester 5 |
| Credits | 4 |
| L-T-P | 2-0-4 |
| Category | Core |
| Mode | Regular classroom |
| Period | 11 weeks |
| Portal courses | AML - E (lectures) and AML Lab 1 - E (two labs a week) |

## 2. Subject overview

- **Aim:** move beyond importing libraries to understanding how ML works under the hood. Every algorithm is built from scratch in NumPy, from basic regressions to GMMs.
- **What's distinctive:** fundamentals before deep learning; Time Series taught right after Regression; GMMs shown as the fix for K-Means' mistakes; two labs a week.
- **Prerequisites:** Python; linear algebra, probability and statistics; prior exposure to basic ML.
- **Guiding questions:**
  - Can you write the math and code for a model yourself instead of importing it?
  - Why does a model fail on new data, and how do statistical tests show it is working?
  - When is linear regression enough, and when do you need a decision tree?
  - How do you forecast time series, or find groups when the data points overlap?

## 3. Educational objectives

- **Understand:** the math behind linear and logistic regression; how trend and seasonality affect time series; why GMMs are used when K-Means fails on overlapping data.
- **Apply:** write optimisation algorithms like gradient descent using only NumPy.
- **Analyze:** split model error into bias and variance; detect multicollinearity with VIF; inspect residuals to check assumptions such as homoscedasticity.
- **Evaluate:** compare logistic regression with decision trees on classification tasks; judge clustering with the silhouette score and log-likelihood.
- **Create:** a full ML pipeline (cleaning, feature selection, tuning); a forecasting system for a real time series; a GMM clustering solution for overlapping groups.

## 4. Learning outcomes

| Domain | Outcomes |
|---|---|
| Skills | Implement linear regression and GMMs from scratch in NumPy. Analyse time series for trend and seasonality, and use ACF/PACF plots to build ARIMA models. Use VIF and residual analysis to find and fix multicollinearity or biased predictions. |
| Knowledge | How logistic regression's decision boundary arises. Why GMMs handle overlapping data where K-Means fails. How gradient descent moves across a loss function to the best parameters. |
| Attitudes / values | Check assumptions and residuals instead of trusting accuracy. Watch for data leakage and hidden bias. Debug from-scratch code until the math and the results agree. |

## 5. Programme outline (week plan)

| Week | Content | In-class activity | Assignments / assessments |
|---|---|---|---|
| 1 | Introduction to AI, ML, DL; supervised, unsupervised and reinforcement learning; regression, classification, clustering; ML project life cycle (problem definition, data collection, EDA, data preprocessing) | In-class prerequisite knowledge assessment | P1: EDA and data preprocessing from scratch |
| 2–3 | ML project life cycle (feature engineering, model selection, hyperparameter tuning, training, testing, deployment); Simple Linear Regression with OLS; Multiple Linear Regression with OLS; Gradient Descent (mathematical formulation, loss functions, batch, stochastic and mini-batch GD) | Math behind SLR via the closed-form solution; intuition behind batch, stochastic and mini-batch GD | P1: SLR from scratch in NumPy. P2: evaluate models with MAE, MSE and R². P1: MLR from scratch. P2: visualise the effect of learning rate on GD convergence |
| 4–5 | Regression analysis and assumptions (TSS/RSS/ESS, linearity); feature selection and regularization (filter/wrapper methods, bias–variance tradeoff); dimensionality reduction (PCA) | Model diagnostics: multicollinearity with VIF. Shrinkage: geometric intuition of Ridge (L2) and Lasso (L1) | P1: residual analysis and homoscedasticity testing. P2: VIF to remove redundant features. P1: Lasso vs Ridge for sparsity. P2: Sequential Forward Selection |
| 6 | Time series foundations (trend, seasonality, noise, ACF/PACF intuition); forecasting logic (AR/MA) | Forecasting logic: AR/MA | P1: visual pattern spotting and decomposition of real datasets. P2: fit basic AR and MA models |
| 7 | Logistic regression and multiclass (sigmoid, log loss, MLE); classification strategies (One-vs-Rest, softmax regression) | Classification strategies: OvR and softmax | P1: logistic regression from scratch via MLE. P2: multiclass project (e.g. Iris/MNIST) |
| 8–9 | Decision trees (intuition, CART, Gini/entropy splitting); Random Forest | Tree management: overfitting, feature importance, pruning | P1: decision tree for classification and regression. P2: visualise trees and implement cost-complexity pruning |
| 10 | Clustering (K-Means: geometric intuition, elbow method); K-Means++ initialisation; Gaussian Mixture Models | Limitations of K-Means: hard-clustering failures on overlapping or non-spherical data | P1: K-Means from scratch, tracking inertia. P2: cluster quality with the silhouette score |
| 11 | Capstone integration: end-to-end pipeline on one dataset combining regression, time series/PCA, classification and clustering | Connect all prior techniques on one dataset; model-selection rationale across families; integrated diagnostics | P1: complete pipeline from scratch (cleaning, feature selection, modelling, evaluation) on one real dataset. P2: integration checklist and peer code review |

## 6. Evaluation

| Component | Weight |
|---|---|
| In-class and post-class assignments | 5% |
| Contest | 10% |
| Projects + viva | 20% |
| Mid Semester | 25% |
| End Semester | 40% |

## 7. Readings and references

**Readings**
- *An Introduction to Statistical Learning (ISLP)*, Gareth James et al. Primary text for regression, classification and decision trees.
- *Probabilistic Machine Learning: An Introduction*, Kevin Murphy. Recommended for GMMs and soft clustering.

**Videos / online**
- [Stanford CS229: Machine Learning (Andrew Ng)](https://www.youtube.com/playlist?list=PLoROMvodv4rMiGQp3WXShtMGgzqpfVfbU): the math behind classical ML algorithms.
- MIT 6.390: Introduction to Machine Learning: visualising linear and logistic regression; probability foundations.
- [NPTEL – Machine Learning (IIT Kharagpur/Madras)](https://www.youtube.com/playlist?list=PL1xHD4vteKYVpaIiy295pg6_SY5qznc77): academic rigour for advanced ML algorithms.

**Other resources**
- Statsmodels documentation: the `tsa` module for AR and MA models and ACF/PACF plots.
- Scikit-learn User Guide.
- UCI Machine Learning Repository: datasets for the clustering and time series labs.
- Google Colab / Jupyter Notebooks: required for all labs and from-scratch coding tasks.

The handbook gives links only for CS229 and NPTEL.
