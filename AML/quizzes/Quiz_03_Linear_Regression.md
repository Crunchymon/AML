# Linear Regression, Simple Linear Regression, Ordinary Least Squares (OLS) - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 20 Aug 2026
- **Questions:** 5
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/j3yxbic27jti
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Ordinary Least Squares (OLS)

---

## Questions

### Question 1/5

The vertical gap between a data point and the regression line is called:

- **A.** Bias
- **B.** Residual (or error)
- **C.** Slope
- **D.** Intercept

---

### Question 2/5

Absolute error loss |e| is robust to outliers, while squared error loss e² is sensitive to outliers. Consider two models:  
**Model A:** Uses squared error loss  
**Model B:** Uses absolute error loss  

Both models fit the same dataset, which contains one extreme outlier. Which statement is most accurate?

- **A.** Model A will ignore the outlier completely; Model B will overfit to it
- **B.** Model A will be more strongly influenced by the outlier than Model B
- **C.** Both models will give identical predictions because they minimize error in the same way
- **D.** Model B will always have a lower total error than Model A

---

### Question 3/5

In the OLS derivation, we first solve for the intercept **c** by taking the partial derivative ∂E/∂c = 0, obtaining **c = ȳ − m·x̄**. We then substitute this expression back into E(m, c) before solving for **m**. Why is this substitution performed before optimizing the slope?

- **A.** Because c must be computed before m in all machine learning algorithms
- **B.** Because it reduces the number of independent variables from 2 to 1, simplifying the optimization to a single-variable problem
- **C.** Because the intercept has no relationship with the slope
- **D.** Because absolute error formulas require this order

---

### Question 4/5

You are given the dataset:

|  x |  y |
|---|---|
|  2 |  6 |  
|  4 |  10 |  
|  6 |  14 |  

Calculate x̄ and ȳ, and verify whether the OLS regression line passes through (x̄, ȳ). Which statement is correct?

- **A.** x̄ = 4, ȳ = 10, and the line does NOT pass through (4, 10)
- **B.** x̄ = 6, ȳ = 14, and the line passes through (6, 14)
- **C.** x̄ = 4, ȳ = 10, and the line passes through (4, 10)
- **D.** x̄ = 3, ȳ = 8, and we cannot verify without computing m and c

---

### Question 5/5

The denominator of the OLS slope formula is **Σ(xᵢ − x̄)²**. Which of the following does **NOT** correctly describe this term?

- **A.** It is the sum of squared deviations of x from its mean
- **B.** It is proportional to the variance of x
- **C.** It is the covariance between x and y
- **D.** It becomes zero if and only if all xᵢ values are identical

---

## Topics covered

**Syllabus unit:** 2.1 Simple Linear Regression — Ordinary Least Squares

- Residual as the vertical gap to the line, Q1
- Squared vs absolute error loss and outliers, Q2
- OLS derivation: solve for c = ȳ − m·x̄ first, then substitute, Q3
- The OLS line passes through (x̄, ȳ), Q4
- Slope denominator Σ(xᵢ − x̄)² (variance of x, not covariance), Q5
