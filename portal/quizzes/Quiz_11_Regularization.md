# Regularization, Ridge Regression, Lasso Regression, Data Sparsity - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 22 Sep 2026
- **Questions:** 16
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/h5f84pxr2nw7
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Regularization, Ridge Regression, Lasso Regression, Data Sparsity

---

## Questions

### Question 1/16

An overfitted linear regression model memorizes the noise and exact patterns of the training data rather than the underlying distribution. How is this typically characterized in terms of bias and variance?

- **A.** High Variance, Low Bias
- **B.** Low Variance, High Bias
- **C.** Low Variance, Low Bias
- **D.** High Variance, High Bias

---

### Question 2/16

What is regularization, as introduced to address overfitting in parametric models?

- **A.** A technique that increases the number of input features to capture more patterns
- **B.** A mathematical technique that induces an additional penalty into the model to reduce its complexity and prevent overfitting
- **C.** A technique that removes the intercept term from the regression equation
- **D.** A technique that always increases the slope coefficient to fit the data more closely

---

### Question 3/16

In the Ridge loss function <inlineMath>L_{Ridge} = \sum_{i=1}^{n}(y_i-(mx_i+b))^2 + \lambda m^2</inlineMath>, what does the hyperparameter <inlineMath>\lambda</inlineMath> control?

- **A.** The number of input features used by the model
- **B.** The mean value of the target variable
- **C.** Whether the intercept is included in the model
- **D.** The intensity of the penalty applied to the slope m

---

### Question 4/16

When a very large Ridge regularization value such as <inlineMath>\lambda = 200</inlineMath> is used, what happens to the model?

- **A.** The model fits the training data perfectly, with no bias at all
- **B.** The penalty heavily dominates the loss function, squashing the slope aggressively toward 0 so the regression line becomes essentially flat (y \approx b), underfitting the data
- **C.** The slope becomes exceptionally large, approaching infinity
- **D.** The penalty term has no effect on the slope at all

---

### Question 5/16

The standard OLS slope formula is <inlineMath>m = \frac{\sum(y_i-\bar{y})(x_i-\bar{x})}{\sum(x_i-\bar{x})^2}</inlineMath>. How does the Ridge Regression slope formula <inlineMath>m = \frac{\sum(y_i-\bar{y})(x_i-\bar{x})}{\sum(x_i-\bar{x})^2 + \lambda}</inlineMath> differ from it?

- **A.** The numerator is multiplied by \lambda
- **B.** The formula removes the mean-centering terms entirely
- **C.** The denominator is divided by \lambda instead of added to
- **D.** Ridge simply adds \lambda to the denominator, so because \lambda \geq 0, the denominator grows larger, driving the slope down asymptotically toward zero as \lambda \to \infty

---

### Question 6/16

What is the closed-form Normal Equation for Multiple Ridge Regression, given the unregularized OLS solution <inlineMath>W = (X^TX)^{-1}X^TY</inlineMath>?

- **A.** W = (X^TX + \lambda I)^{-1}X^TY
- **B.** W = (X^TX - \lambda I)^{-1}X^TY
- **C.** W = (X^TX)^{-1}X^TY + \lambda
- **D.** W = \lambda(X^TX)^{-1}X^TY

---

### Question 7/16

Lasso Regression is described as creating 'sparsity' in the resulting model. What does this mean?

- **A.** The model always uses fewer training observations
- **B.** The intercept term is always removed
- **C.** The MSE term is dropped from the loss function
- **D.** Lasso can drive the coefficients of less important features exactly to zero, so the resulting weight vector has multiple zero entries

---

### Question 8/16

Why is Lasso Regression described as acting like an automatic Feature Selection mechanism?

- **A.** If a feature does not significantly contribute to predicting the target, Lasso forces its coefficient exactly to 0, effectively removing it from the model
- **B.** It always keeps every feature's coefficient non-zero, like Ridge Regression
- **C.** It requires the user to manually pick which features to remove
- **D.** It only works when there is exactly one input feature

---

### Question 9/16

Given three unregularized OLS coefficients <inlineMath>w_1 = 5000</inlineMath>, <inlineMath>w_2 = 1000</inlineMath>, and <inlineMath>w_3 = 1</inlineMath>, and given that the Ridge penalty term is <inlineMath>\lambda w^2</inlineMath>, why does <inlineMath>w_1</inlineMath> shrink fastest as Ridge regularization is applied?

- **A.** All three coefficients shrink at exactly the same rate
- **B.** Because w_1 = 5000 contributes 25{,}000{,}000\lambda to the loss while w_3 = 1 only contributes 1\lambda, the optimization algorithm targets the large coefficient for the most aggressive reduction
- **C.** Because smaller coefficients always contribute more to the squared penalty term
- **D.** Because \lambda only affects coefficients above 1000

---

### Question 10/16

Ridge Regression can be viewed as a hard constraint problem: minimize the OLS loss subject to <inlineMath>w_1^2+w_2^2 \leq r^2</inlineMath>. Geometrically, why does the technique earn the name 'Ridge' Regression?

- **A.** Because the OLS contour ellipse always passes through the origin
- **B.** Because the radius r grows without bound as \lambda increases
- **C.** Because the solution is forced to lie on the boundary, or 'ridge,' of the constraint circle, at the point where the OLS contour ellipse is tangent to that boundary
- **D.** Because the constraint region has no boundary at all

---

### Question 11/16

A dataset has hundreds of columns, and many are suspected to be useless or highly correlated. Which regularization method is preferred in this scenario, and why?

- **A.** Ridge, because it never removes any features from the model
- **B.** Neither method should be used with high-dimensional data
- **C.** Ridge, because it is only useful when there is exactly one input feature
- **D.** Lasso, because it drops the irrelevant columns, simplifying the model and making it easier to interpret

---

### Question 12/16

According to the practical heuristic for applying Ridge Regression, when does Ridge Regression become genuinely useful?

- **A.** When the number of input features is N \geq 2, since Ridge manages multicollinearity and overfitting potential in multi-feature spaces
- **B.** Only when there is exactly one input feature (Simple Linear Regression)
- **C.** Only when the target variable is categorical
- **D.** Only when the regularization hyperparameter is set to exactly zero

---

### Question 13/16

For the Lasso update equation when <inlineMath>m > 0</inlineMath>, suppose the OLS part evaluates to <inlineMath>100/50 = 2</inlineMath>. If the regularization hyperparameter is increased to <inlineMath>\lambda = 50</inlineMath>, the numerator becomes <inlineMath>100 - 50 = 50</inlineMath>. What is the resulting value of <inlineMath>m</inlineMath>?

- **A.** m = 2
- **B.** m = 0
- **C.** m = 50/50 = 1
- **D.** m = 100

---

### Question 14/16

Continuing the same Lasso example, if <inlineMath>\lambda</inlineMath> is increased to 100, the numerator becomes <inlineMath>100-100=0</inlineMath>, giving <inlineMath>m=0</inlineMath>. If <inlineMath>\lambda</inlineMath> is pushed further to 150, the formula for the <inlineMath>m>0</inlineMath> case would output a negative number. What does the optimization algorithm do in this situation?

- **A.** It allows m to become negative, since the formula must always be trusted
- **B.** It restarts the entire derivation using a different loss function
- **C.** It increases \lambda further until the negative result becomes positive again
- **D.** It recognizes that the negative output violates the assumption m>0 used to derive the formula, and halts exactly at m=0

---

### Question 15/16

Why does Lasso (L1) force coefficients exactly to zero, while Ridge (L2) only pushes them close to zero?

- **A.** Because Ridge places \lambda in the numerator as a subtractive term, while Lasso places it in the denominator as a scaling factor
- **B.** Because Lasso's \lambda acts as a constant subtractive/additive penalty in the numerator of the coefficient update equation, forcefully zeroing the coefficient once \lambda surpasses the feature's inherent correlation with the target, whereas Ridge's \lambda sits in the denominator and only asymptotically shrinks the coefficient
- **C.** Because Lasso and Ridge use mathematically identical update equations
- **D.** Because Ridge's penalty term is undifferentiable at zero, while Lasso's penalty term is always smooth

---

### Question 16/16

For the Lasso case when <inlineMath>m < 0</inlineMath>, suppose the OLS part is <inlineMath>-100/50 = -2</inlineMath>. As <inlineMath>\lambda</inlineMath> increases to 100, the numerator becomes <inlineMath>-100+100=0</inlineMath>, giving <inlineMath>m=0</inlineMath>. If <inlineMath>\lambda</inlineMath> is pushed to 150, the formula outputs a positive value of <inlineMath>m=1</inlineMath>. What does this reveal?

- **A.** That the m<0 formula remains valid for any output, positive or negative
- **B.** That Lasso coefficients can freely switch sign without any boundary condition
- **C.** That this behavior only occurs for the intercept term, not the slope
- **D.** That the positive output violates the starting assumption m<0, so the algorithm clips the value and the coefficient stops exactly at 0, mirroring the same clipping behavior seen for m>0

---

## Topics covered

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
