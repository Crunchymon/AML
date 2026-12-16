# Multiple Linear Regression, Normal Equation - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 25 Aug 2026
- **Questions:** 4
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/6is4qdf7pgt3
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Multiple Linear Regression, Normal Equation

---

## Questions

### Question 1/4

If a Multiple Linear Regression model has p = 5 input features, how many learnable parameters does the model have?

- **A.** 5
- **B.** 6
- **C.** 10
- **D.** 4

---

### Question 2/4

Despite having multiple input features, Multiple Linear Regression is still classified as a linear model. Why?

- **A.** Because the output y is always a positive number
- **B.** Because the prediction equation \hat{y}=w_0+w_1x_1+w_2x_2+\cdots+w_px_p is linear in the parameters w_0,w_1,w_2,\ldots,w_p.
- **C.** Because the design matrix X always has the same number of rows and columns
- **D.** Because the residuals are always zero when the model is trained correctly

---

### Question 3/4

For a dataset with p features, how many parameters are in the vector θ for a Multiple Linear Regression model?

- **A.** p parameters
- **B.** p + 1 parameters
- **C.** 2p parameters
- **D.** n parameters (where n is dataset size)

---

### Question 4/4

When the number of features p is very large, why is explicitly computing (X^TX)^-1 slow? Its cost grows approximately as:

- **A.** O(p)
- **B.** O(p^2)
- **C.** O(p^3)
- **D.** O(log p)

---

## Topics covered

**Syllabus unit:** 2.2 Multiple Linear Regression — the Normal Equation

- Number of parameters: p features → p + 1, Q1, Q3
- MLR is linear in its parameters, Q2
- Cost of inverting XᵀX grows as O(p³), Q4
