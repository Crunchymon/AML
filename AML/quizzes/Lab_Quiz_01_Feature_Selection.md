# Feature Selection, Feature Extraction, Curse of Dimensionality, Filter Methods,  ... - Revision

- **Subject:** AML Lab 1 - E
- **Type:** Lecture revision quiz
- **Date:** 21 Sep 2026
- **Questions:** 11
- **Original link:** https://my.newtonschool.co/course/ikkfgdbw9xj4/assessment/jy0vfzlg1v8v
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=ikkfgdbw9xj4
- **Portal topic tags:** Feature Selection, Curse of Dimensionality, Filter Methods, Wrapper Methods, Variance Threshold, Pearson Correlation, Backward Elimination

---

## Questions

### Question 1/11

What is feature selection defined as?

- **A.** Choosing a subset of the original input columns while preserving or improving performance on unseen data
- **B.** Creating new input columns by mathematically transforming existing ones
- **C.** Increasing the number of input columns to boost training accuracy
- **D.** Replacing the target variable with a simpler proxy variable

---

### Question 2/11

Two columns, CGPA and CGPA_copy, contain exactly the same value in every row. What is the recommended action?

- **A.** Keep both columns to strengthen the signal
- **B.** Remove both columns entirely
- **C.** Keep one of them and remove the other
- **D.** Average the two columns into a single new feature

---

### Question 3/11

For feature <inlineMath>f_j</inlineMath>, the variance is <inlineMath>Var(f_j) = \frac{1}{n}\sum_{i=1}^{n}(x_{ij} - \bar{x}_j)^2</inlineMath>. Given a threshold <inlineMath>\tau</inlineMath>, what is the removal rule?

- **A.** Remove f_j when Var(f_j) < \tau
- **B.** Remove f_j when Var(f_j) > \tau
- **C.** Remove f_j only when Var(f_j) = 0
- **D.** Remove f_j when \tau < 0

---

### Question 4/11

Pearson correlation between a feature and the target measures what kind of relationship?

- **A.** The number of missing values in a feature
- **B.** Whether a feature is redundant with another feature
- **C.** The strength and direction of a linear relationship between the feature and the target
- **D.** Any kind of nonlinear relationship between the feature and the target

---

### Question 5/11

If a dataset has p features and each feature's range is divided into b equal bins, how many possible grid cells result?

- **A.** b^p
- **B.** p \times b
- **C.** p^b
- **D.** b + p

---

### Question 6/11

What does a filter method do during the feature screening step?

- **A.** It repeatedly trains the final predictive model on many candidate subsets
- **B.** It evaluates a feature using a simple rule without repeatedly training the final predictive model
- **C.** It always requires the target variable to be present
- **D.** It searches all possible subsets exhaustively

---

### Question 7/11

What is the correct order of steps in the wrapper-method loop?

- **A.** Evaluate a subset, then generate it, then train the model on it
- **B.** Train the model on all features once, then remove the target variable
- **C.** Generate a candidate subset, train the model on it, evaluate it, then generate the next candidate
- **D.** Stop the search immediately after generating the first candidate subset

---

### Question 8/11

Backward elimination begins with which starting subset of features?

- **A.** All available features
- **B.** No features at all
- **C.** Only the single best feature
- **D.** A randomly chosen half of the features

---

### Question 9/11

A feature takes the values [0, 0, 0, 0, 1] across five observations. What is its variance using <inlineMath>Var(f_j) = \frac{1}{n}\sum_{i=1}^{n}(x_{ij}-\bar{x}_j)^2</inlineMath>?

- **A.** 0
- **B.** 0.16
- **C.** 0.5
- **D.** 1.0

---

### Question 10/11

When should feature selection be performed to avoid data leakage?

- **A.** Before splitting the dataset
- **B.** After evaluating the test set
- **C.** Using the entire dataset before cross-validation
- **D.** Inside each training fold during cross-validation

---

### Question 11/11

For x = [-2,-1,0,1,2] and y = <inlineMath> x^2 </inlineMath> = [4,1,0,1,4], the sum <inlineMath>\sum_i (x_i - \bar{x})(y_i - \bar{y})</inlineMath> equals 0, so Pearson correlation is 0. What does this reveal about using a correlation-based filter here?

- **A.** The filter correctly identifies that x has no relationship with y
- **B.** The filter would incorrectly discard x, even though y is completely determined by x through a nonlinear relationship
- **C.** The filter proves that x and y are independent random variables
- **D.** The filter should instead use a higher correlation threshold to fix the issue

---

## Topics covered

**Syllabus unit:** 3.3 Feature Selection — Filter, Wrapper & Embedded Methods

- Definition of feature selection; dropping an exact duplicate column, Q1, Q2
- Variance threshold rule and computing a feature's variance, Q3, Q9
- Pearson correlation measures only linear relationships (y = x² gives r = 0), Q4, Q11
- Curse of dimensionality: bᵖ grid cells, Q5
- Filter methods vs wrapper methods; wrapper loop order; backward elimination starts from all features, Q6, Q7, Q8
- Feature selection inside each CV fold to avoid leakage, Q10
