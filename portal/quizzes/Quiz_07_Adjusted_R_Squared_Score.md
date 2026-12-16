# Adjusted R-Squared Score, Classification Metrics, Accuracy, Confusion Matrix, Pr ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 08 Sep 2026
- **Questions:** 6
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/s1piem9gp9b6
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Adjusted R-Squared Score, Classification Metrics, Precision, Macro Average, Micro Average

---

## Questions

### Question 1/6

Two models predict marks for the same 60 students. Model 1 uses 3 features and achieves R^2=0.750. Model 2 uses 5 features and achieves R^2=0.758. Based on Adjusted R^2, which model should be preferred?

- **A.** Model 2, since more features always improve Adjusted R^2
- **B.** Both models are identical once n is this large
- **C.** Model 2, since it has the higher R^2
- **D.** Model 1, since its Adjusted R^2 (\approx 0.7366) is higher than Model 2's (\approx 0.7356) despite Model 2's higher R^2

---

### Question 2/6

A fraud classifier is used where missing a real fraud case is much more costly than sending a legitimate transaction for manual review. The model currently has precision = 0.90 and recall = 0.45 for the Fraud class. Which change is most directly aligned with the business objective?

- **A.** Prioritize increasing recall, even if precision decreases somewhat.
- **B.** Prioritize increasing precision, even if recall decreases.
- **C.** Use accuracy as the only evaluation metric.
- **D.** Increase specificity while ignoring false negatives.

---

### Question 3/6

Two classification models are evaluated on the same single-label multiclass test set. Model X has 80 correct predictions out of 100, while Model Y has 85 correct predictions. Which statement must be true?

- **A.** Model Y has higher micro precision, micro recall, and micro F1 than Model X.
- **B.** Model Y has higher macro F1 than Model X.
- **C.** Model Y has higher F1 for every individual class.
- **D.** Model Y has higher weighted F1 regardless of the class distribution.

---

### Question 4/6

A team compares two multiclass classifiers on the same data. Model A has class-wise F1 scores of 0.95, 0.90, and 0.20. Model B has scores of 0.75, 0.75, and 0.75. The three classes have similar support. Which conclusion is most defensible if every class is equally important?

- **A.** Model A is preferable because its highest class-wise F1 is larger.
- **B.** Model B is preferable because macro F1 gives each class equal influence.
- **C.** Model A is preferable because weighted F1 always rewards the weakest class most.
- **D.** The models must have identical accuracy because their F1 scores are comparable.

---

### Question 5/6

A classifier's overall accuracy increases from 70% to 78% after a model change. However, recall for an operationally critical minority class falls from 80% to 55%. Which evaluation decision is most appropriate?

- **A.** Automatically choose the new model because accuracy increased.
- **B.** Reject the new model automatically because any recall decrease is unacceptable.
- **C.** Evaluate the trade-off using the cost of missing that class and inspect class-wise metrics rather than relying on accuracy alone.
- **D.** Ignore recall because it is only useful for binary classification.

---

### Question 6/6

The worksheet presents six statements, in scrambled order, that together explain why R^2 can be misleading when a new feature is added: (i) This motivates the need for Adjusted R^2. (ii) The new feature fits accidental noise patterns in the data, slightly reducing RSS. (iii) A fair metric should penalize the added complexity if the gain is negligible. (iv) We add a new feature to the regression model. (v) R^2 reports that the model has improved. (vi) R^2 = 1-\frac{RSS}{TSS} increases whenever RSS decreases, regardless of the reason. What is the correct logical order of these six statements?

- **A.** i, ii, iii, iv, v, vi
- **B.** iv, vi, ii, v, iii, i
- **C.** iv, ii, v, vi, iii, i
- **D.** iv, ii, vi, v, iii, i

---

## Topics covered

**Syllabus units:** 2.4 Regression Metrics; 2.5 Classification Metrics

- Adjusted R² for choosing between models with different feature counts, Q1
- Ordering the argument for why plain R² misleads (motivates adjusted R²), Q6
- Precision vs recall trade-off by business cost (fraud), Q2
- Micro vs macro F1 for multiclass models, Q3, Q4
- Accuracy vs recall on a critical minority class, Q5
