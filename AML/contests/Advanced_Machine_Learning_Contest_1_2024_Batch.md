# Advanced Machine Learning Contest 1_2024 Batch

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Quiz contest
- **Date:** 25 Sep 2026
- **Questions:** 30
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/gqkxmw27a1i0
- **Contest list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Contest&subject=pz6ryvtph9zi&contest-tab=quiz

---

## Questions

### Question 1/30

*XP: 1*

For symmetric values <inlineMath>x\in\{-2,-1,0,1,2\}</inlineMath> and target <inlineMath>y=x^2</inlineMath>, the Pearson correlation between <inlineMath>x</inlineMath> and <inlineMath>y</inlineMath> is zero. What conclusion is justified?

- **A.** Zero Pearson correlation can miss a strong nonlinear relationship, so x should not be discarded without further validation.
- **B.** The target is independent of x.
- **C.** The feature has zero variance.
- **D.** A variance threshold will always identify x as irrelevant.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Positive and negative linear contributions cancel under symmetry, even though y is completely determined by x. Pearson correlation measures linear association, not all dependence.

</details>

---

### Question 2/30

*XP: 1*

Which feature-selection family repeatedly trains and validates a chosen model on candidate feature subsets?

- **A.** Scaling
- **B.** Imputation
- **C.** Filter methods
- **D.** Wrapper methods

<details><summary>Answer</summary>

**Correct answer:** D

**Explanation:** Wrapper methods compare candidate subsets through model training and validation; filter methods screen features using simpler statistical or structural rules.

</details>

---

### Question 3/30

*XP: 1*

The four labelled points are candidate model complexities on the total expected error curve. Which represents the most optimal model complexity?  

![image](images/5ee061da21dd44079fca003693aaf722.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/23/5ee061da21dd44079fca003693aaf722.png)*

- **A.** Point A
- **B.** Point B
- **C.** Point C
- **D.** Point D

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Point B is at the minimum of total expected error, where the reduction in squared bias is balanced against the growth in variance.

</details>

---

### Question 4/30

*XP: 1*

![image](images/d428869ed55947bc9ab0105a16d56c78.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/17/d428869ed55947bc9ab0105a16d56c78.png)*

Which set of matches is correct?

- **A.** (i)--b--p, (ii)--c--q, (iii)--a--r
- **B.** (i)--a--r, (ii)--b--p, (iii)--c--q
- **C.** (i)--b--r, (ii)--c--p, (iii)--a--q
- **D.** (i)--c--q, (ii)--a--r, (iii)--b--p

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** High and similar scores indicate a good fit with low bias and variance; low and similar scores indicate underfitting with high bias; a large training-validation gap indicates overfitting and high variance.

</details>

---

### Question 5/30

*XP: 1*

How many of the following statements are correct, and which are they?  
a) The true bias and variance can always be calculated from a real-world dataset.  
b) <inlineMath>\mathrm{MSE}=\mathrm{Bias}+\mathrm{Variance}+\mathrm{Irreducible\ Error}</inlineMath>.  
c) Very high training accuracy but low validation accuracy is evidence of high variance.  
d) Adding more data always fixes a high-bias problem.  
e) Cross-validation helps estimate the stability of model performance.

- **A.** One statement: c only
- **B.** Two statements: c and e
- **C.** Three statements: b, c, and e
- **D.** Two statements: a and d

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Statements c and e are correct. Exact theoretical bias and variance are generally unavailable in real problems; the correct decomposition is \mathrm{MSE}=\mathrm{Bias}^2+\mathrm{Variance}+\mathrm{Irreducible\ Error}; and more data does not necessarily repair underfitting.

</details>

---

### Question 6/30

*XP: 1*

Assertion (A): Including <inlineMath>x^2</inlineMath> as a column in the design matrix allows the model to fit a non-linear (curved) relationship with respect to the input <inlineMath>x</inlineMath>, while remaining a linear model in its parameters.  

Reason (R): Ordinary Least Squares (OLS) requires every feature column in the design matrix to be a linear transformation of the raw input variables.

- **A.** Both A and R are true, and R correctly explains A.
- **B.** Both A and R are true, but R does not explain A.
- **C.** A is true, but R is false.
- **D.** A is false, but R is true.

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** The assertion is true but the reason is false. OLS requires linearity in the coefficients; predictor columns may contain transformations such as x^2, provided the model remains linear in the unknown parameters.

</details>

---

### Question 7/30

*XP: 1*

Suppose a dataset contains 11 features. Match the requirement in Column I with the appropriate feature-selection technique in Column II.  

![image](images/3dc93c8881314242981d4692f088fd5d.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/22/3dc93c8881314242981d4692f088fd5d.png)*

Which of the following is the correct matching?

- **A.** A–2, B–3, C–4, D–1
- **B.** A–3, B–2, C–4, D–1
- **C.** A–2, B–4, C–3, D–1
- **D.** A–1, B–3, C–2, D–4

<details><summary>Answer</summary>

**Correct answer:** A

</details>

---

### Question 8/30

*XP: 1*

Assume an epoch visits every training example once. Which statements are correct?  

I. BGD forms one update from all n training examples.  

II. SGD forms n one-example updates.  

III. Mini-batch GD with batch size b forms <inlineMath>\lceil n/b\rceil</inlineMath> updates.  

IV. Validation examples contribute to the training gradient by default.

- **A.** I, II, and III only
- **B.** I and IV only
- **C.** II and III only
- **D.** I, II, III, and IV

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** BGD, SGD, and mini-batch GD differ in the number of training examples used per update. Validation data is not used to compute training gradients.

</details>

---

### Question 9/30

*XP: 1*

The operations below are deliberately shuffled:  
I. Initialise <inlineMath>\boldsymbol{\theta}</inlineMath> and choose the number of epochs.  
II. Compute <inlineMath>\nabla L=\frac{2}{m}\mathbf{X}^\top(\mathbf{X}\boldsymbol{\theta}-\mathbf{y})</inlineMath>.  
III. Update <inlineMath>\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\alpha\nabla L</inlineMath>.  
IV. Compute predictions <inlineMath>\hat{\mathbf{y}}=\mathbf{X}\boldsymbol{\theta}</inlineMath>.  
V. Compute residuals <inlineMath>\hat{\mathbf{y}}-\mathbf{y}</inlineMath>.  
VI. Repeat until the chosen number of epochs is completed. Which ordering is correct?

- **A.** I, IV, II, V, III, VI
- **B.** I, IV, V, II, III, VI
- **C.** I, V, IV, III, II, VI
- **D.** I, II, IV, V, III, VI

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** After initialisation, predictions produce residuals; residuals produce the gradient; the gradient produces the parameter update; and the loop repeats. Every option keeps the first and last stages fixed, so the middle dependencies determine the answer.

</details>

---

### Question 10/30

*XP: 1*

Which equation is the normal equation obtained by setting the gradient of the MLR squared-error loss to zero?

- **A.** \mathbf{X}\boldsymbol{\theta}=\mathbf{X}^\top\mathbf{y}
- **B.** \mathbf{X}^\top\mathbf{X}\boldsymbol{\theta}=\mathbf{X}^\top\mathbf{y}
- **C.** \boldsymbol{\theta}^\top\mathbf{X}=\mathbf{y}^\top\mathbf{X}
- **D.** \mathbf{X}\mathbf{X}^\top\boldsymbol{\theta}=\mathbf{y}

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Differentiating the squared-error loss gives \mathbf{X}^\top(\mathbf{X}\boldsymbol{\theta}-\mathbf{y})=0, which rearranges to the normal equation.

</details>

---

### Question 11/30

*XP: 1*

Assertion (A): Even when the training, validation, and test sets are drawn from an identical distribution, scaling and imputation statistics must still be estimated from the training set alone.  

Reason (R): If evaluation-set statistics are used during preprocessing, the reported validation or test performance may appear better than the model's true generalisation ability, because the fitted transformations have absorbed information that should have remained unseen. Choose the correct relationship.

- **A.** Both A and R are true, and R correctly explains A.
- **B.** Both A and R are true, but R does not explain A.
- **C.** A is true, but R is false.
- **D.** A is false, but R is true.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Both statements are true. The assertion holds regardless of distributional similarity - what matters is procedural separation, not distributional identity. The reason correctly explains why: using evaluation data in preprocessing causes optimistic bias in reported performance, which is precisely the definition of data leakage.

</details>

---

### Question 12/30

*XP: 1*

Match each quantity in Column I with its formula in Column II.  

![image](images/6e038e4b81e040dbb1f1cba789836fcb.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/18/6e038e4b81e040dbb1f1cba789836fcb.png)*

  
Which set of pairings is correct?

- **A.** 1--c, 2--a, 3--d, 4--e, 5--b
- **B.** 1--c, 2--a, 3--e, 4--d, 5--b
- **C.** 1--d, 2--a, 3--c, 4--e, 5--b
- **D.** 1--c, 2--b, 3--d, 4--e, 5--a

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** 1--c: SLR slope uses the sum of products of deviations divided by the sum of squared deviations of x. 2--a: intercept is \bar y-m\bar x. 3--d: MSE gradient is \frac{2}{n}\mathbf{X}^\top(\mathbf{X}\boldsymbol{\theta}-\mathbf{y}). 4--e: BGD subtracts the scaled gradient from current parameters. 5--b: expected MSE decomposes into squared bias, variance, and irreducible noise. Option B swaps the gradient with the update rule. Option C confuses the slope formula with the gradient. Option D swaps the intercept formula with the decomposition.

</details>

---

### Question 13/30

*XP: 1*

The following workflow stages are labelled but not presented in execution order:  
I. Define a measurable target and success metric.  
II. Deploy the approved model.  
III. Acquire and inspect relevant data.  
IV. Train candidate models and validate the choices.  
V. Fit preprocessing and feature transformations on training data.  

Which of the following sequence is correct?

- **A.** I, III, V, IV, II
- **B.** I, V, III, IV, II
- **C.** III, I, V, IV, II
- **D.** I, III, IV, V, II

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Problem definition precedes data work; data is then inspected, training-fitted transformations are prepared, candidates are trained and validated, and only an approved model is deployed.

</details>

---

### Question 14/30

*XP: 1*

The three figures A, B, and C show different training-loss behaviors during gradient descent. Match each figure with the appropriate optimization method.  

![image](images/6db6dcc94f06444d89bc8b56e9f3ea6c.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/18/6db6dcc94f06444d89bc8b56e9f3ea6c.png)*

1. Stochastic Gradient Descent (SGD)  
 2. Mini-Batch Gradient Descent (Mini-Batch GD)  
 3. Batch Gradient Descent (BGD)

Which of the following correctly matches the figures with the optimization methods?

- **A.** A-1, B-2, C-3
- **B.** A-3, B-1, C-2
- **C.** A-2, B-1, C-3
- **D.** A-1, B-3, C-2

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Figure A → BGD: Uses the entire training dataset to calculate each gradient update, producing a relatively smooth loss curve. Figure B → SGD: Uses one training sample at a time, so the gradient estimate has high variance, producing a highly noisy and fluctuating loss curve. Figure C → Mini-Batch GD: Uses a small batch of samples for each update, giving a balance between the smoothness of BGD and the noise of SGD.

</details>

---

### Question 15/30

*XP: 2*

Assertion (A): A degree-3 polynomial regression model <inlineMath>\hat y=\beta_0+\beta_1 x+\beta_2 x^2+\beta_3 x^3</inlineMath> satisfies the linearity assumption of linear regression. Reason (R): The linearity assumption requires the model to be linear in its parameters <inlineMath>\boldsymbol{\beta}</inlineMath>, not in the input variable <inlineMath>x</inlineMath>. Choose the correct relationship.

- **A.** Both A and R are true, and R correctly explains A.
- **B.** Both A and R are true, but R does not explain A.
- **C.** A is true, but R is false.
- **D.** A is false, but R is true.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** The assertion is true: despite the nonlinear features x^2 and x^3, the model is a linear combination of its parameters \beta_0,\beta_1,\beta_2,\beta_3, so it satisfies the linearity assumption. The reason correctly explains why - linearity refers to linearity in the parameters, not in the original input.

</details>

---

### Question 16/30

*XP: 2*

Which pair of statements is false?  
a) Linearity does not require every observed point to lie exactly on the fitted line.  
b) Homoscedasticity requires the residual spread to be approximately constant across fitted values.  
c) Residual normality requires every input feature to be normally distributed.  
d) The independence assumption requires that the residual for one observation is not correlated with the residual for any other observation.  
e) The no-multicollinearity assumption means that no predictor can have any correlation at all with another predictor.

- **A.** a and d
- **B.** c and e
- **C.** b and c
- **D.** b and e

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Statements c and e are false. Normality concerns the residuals, not each input feature. No-multicollinearity forbids perfect or near-perfect linear dependence among predictors, not all correlation - some correlation is expected in real data. Statements a, b, and d are correct descriptions of the five linear regression assumptions.

</details>

---

### Question 17/30

*XP: 2*

A placement cell builds a multiple linear regression model to predict the annual package (<inlineMath>y</inlineMath>, in Lakhs) using three features: CGPA (<inlineMath>x_1</inlineMath>), IQ score (<inlineMath>x_2</inlineMath>), and Project Score (<inlineMath>x_3</inlineMath>). The fitted prediction equation on the training data is:  
<inlineMath>\hat y = 2.5 + 1.8(\mathrm{CGPA}) + 0.05(\mathrm{IQ}) + 0.3(\mathrm{Project\ Score})</inlineMath>.  
The model is trained on <inlineMath>n=20</inlineMath> students and yields <inlineMath>\mathrm{RSS} \text{ (Residual Sum of Squares)}=80</inlineMath> and <inlineMath>\mathrm{TSS} \text{ (Total Sum of Squares)}=400</inlineMath>.  
Use the formula <inlineMath>R^2_{\mathrm{adj}}=1-\frac{n-1}{n-p-1}(1-R^2)</inlineMath> where <inlineMath>p</inlineMath> is the number of predictors (excluding the intercept).  
Let <inlineMath>a=R^2</inlineMath> and <inlineMath>b=R^2_{\mathrm{adj}}</inlineMath>. Which of the following is correct?

- **A.** a+b=1.5625
- **B.** a-b=0.05
- **C.** 10a+10b=15.00
- **D.** a\times b=0.70

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** R^2=1-80/400=0.80, so a=0.80. R^2_{\mathrm{adj}}=1-(19/16)(0.20)=1-0.2375=0.7625, so b=0.7625. Correct Option : 0.80+0.7625=1.5625.

</details>

---

### Question 18/30

*XP: 2*

Assertion (A): On a fixed training sample, adding a predictor that produces a small positive reduction in SSE (Sum of Squared Errors) can raise ordinary <inlineMath>R^2</inlineMath> while lowering Adjusted <inlineMath>R^2</inlineMath>.  

Reason (R): Adjusted <inlineMath>R^2</inlineMath> scales the unexplained proportion by a degrees-of-freedom factor involving both the sample size and the number of predictors, whereas ordinary <inlineMath>R^2</inlineMath> does not penalise the predictor count. Choose the correct relationship.

- **A.** Both A and R are true, and R correctly explains A.
- **B.** Both A and R are true, but R does not explain A.
- **C.** A is true, but R is false.
- **D.** A is false, but R is true.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Both statements are true, and the reason explains the apparently conflicting movement: any SSE reduction can raise ordinary R^2, but the adjusted measure requires enough improvement to compensate for the lost degree of freedom.

</details>

---

### Question 19/30

*XP: 2*

Consider the following five statements about regression evaluation metrics.  

I. Adding a predictor to an OLS (Oridinary Least Squares) model with an intercept can never decrease training <inlineMath>R^2</inlineMath>.  

II. Adjusted <inlineMath>R^2</inlineMath> can decrease when a new predictor does not reduce SSE (Sum of Squared Errors) enough to justify the extra degree of freedom.  

III. Under MSE (Mean Square Error), a residual of magnitude 10 contributes exactly twice as much loss as a residual of magnitude 5.  

IV. A model with <inlineMath>R^2=0.95</inlineMath> on training data is guaranteed to generalise well to unseen data.  

V. MSE (Mean Square Error) penalises large errors more heavily than MAE (Mean Absolute Error) because it squares each residual.  

Let <inlineMath>a</inlineMath> be the number of correct statements and <inlineMath>b</inlineMath> the number of false statements. Which of the following holds?

- **A.** 2a+b=8
- **B.** a\times b=8
- **C.** a-b=3
- **D.** a+2b=5

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Statements I, II, and V are correct (a=3). Statement III is false (10^2/5^2=4 times, not twice). Statement IV is false (high training R^2 does not guarantee generalisation - overfitting is possible). Thus b=2, and 2a+b=2(3)+2=8. Option B: a\times b=6\neq8. Option C: a-b=1\neq3. Option D: a+2b=3+4=7\neq5.

</details>

---

### Question 20/30

*XP: 2*

Assertion (A): In Batch Gradient Descent, if the learning rate <inlineMath>\alpha</inlineMath> is halved while the gradient <inlineMath>\nabla L</inlineMath> remains unchanged, the direction of the parameter update vector stays the same but its magnitude is halved.  
Reason (R): The BGD update rule is <inlineMath>\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\alpha\nabla L</inlineMath>, so the update vector <inlineMath>-\alpha\nabla L</inlineMath> scales linearly with <inlineMath>\alpha</inlineMath>.  
Choose the correct relationship.

- **A.** Both A and R are true, and R correctly explains A.
- **B.** Both A and R are true, but R does not explain A.
- **C.** A is true, but R is false.
- **D.** A is false, but R is true.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Both statements are true. The update vector is -\alpha\nabla L. Halving \alpha multiplies every component by \frac{1}{2}, preserving direction (sign of each component unchanged) and halving magnitude. The reason directly explains this via the linear dependence on \alpha.

</details>

---

### Question 21/30

*XP: 2*

A model <inlineMath>\hat{y} = X\beta</inlineMath> is trained with an intercept. The dataset and coefficient vector are:  

![image](images/038ee110b8e047d598ffa1d41c3491e4.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/20/038ee110b8e047d598ffa1d41c3491e4.png)*

  
Compute the predictions <inlineMath>\hat{y}_1</inlineMath>, <inlineMath>\hat{y}_2</inlineMath>, and <inlineMath>\hat{y}_3</inlineMath>. Which of the following is correct?

- **A.** \hat y_1^2+\hat y_2^2+\hat y_3^2=279.20
- **B.** \hat y_1^2+\hat y_2^2+\hat y_3^2=289.20
- **C.** \hat y_1^2+\hat y_2^2+\hat y_3^2=280.20
- **D.** \hat y_1^2+\hat y_2^2+\hat y_3^2=269.20

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Predictions: \hat y_1=1.5+0.7(3)+1.3(4)=8.8, \hat y_2=1.5+0.7(5)+1.3(2)=7.6, \hat y_3=1.5+0.7(2)+1.3(7)=12.0. Sum of squares: 77.44+57.76+144.00=279.20.

</details>

---

### Question 22/30

*XP: 2*

Fit <inlineMath>\hat y=mx+c</inlineMath> using the four observations below and the usual OLS formulas.  

![image](images/2039cc428ed34a80910f9789171b3188.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/18/2039cc428ed34a80910f9789171b3188.png)*

  
If the fitted prediction at <inlineMath>x=5</inlineMath> is <inlineMath>\hat y(5)</inlineMath>, report <inlineMath>2\hat y(5)</inlineMath>.

- **A.** 10
- **B.** 15
- **C.** 18
- **D.** 20

<details><summary>Answer</summary>

**Correct answer:** D

**Explanation:** Here \bar x=2.5, \bar y=5, \sum(x_i-\bar x)(y_i-\bar y)=(-1.5)(-3)+(-0.5)(0)+(0.5)(-1)+(1.5)(4)=10, \sum(x_i-\bar x)^2=2.25+0.25+0.25+2.25=5. Thus m=10/5=2, c=5-2(2.5)=0, \hat y(5)=2(5)=10, and 2\hat y(5)=20.

</details>

---

### Question 23/30

*XP: 2*

Consider the following statements about simple and multiple linear regression.  

a) Squaring the residuals before summing prevents large positive and negative errors from cancelling, which is why MSE uses squared differences rather than signed differences.  

b) In SLR(Simple Linear Regression), the slope formula <inlineMath>m=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(y_i-\bar y)^2}</inlineMath> divides the sum of products of deviations of <inlineMath>x</inlineMath> and <inlineMath>y</inlineMath> from their means by the sum of squared deviations of <inlineMath>y</inlineMath> from its mean.  

c) If <inlineMath>\mathbf{X}</inlineMath> is <inlineMath>n\times(p+1)</inlineMath>, then <inlineMath>(\mathbf{X}^\top\mathbf{X})^{-1}</inlineMath> exists only when the <inlineMath>(p+1)</inlineMath> columns of <inlineMath>\mathbf{X}</inlineMath> are linearly independent.  

d) Two perfectly correlated but non-identical feature columns (e.g., <inlineMath>x</inlineMath> and <inlineMath>2x+1</inlineMath>) cannot cause <inlineMath>\mathbf{X}^\top\mathbf{X}</inlineMath> to become singular.  

e) The MLR prediction equation <inlineMath>\hat{\mathbf{y}}=\mathbf{X}\boldsymbol{\beta}</inlineMath> produces an <inlineMath>n\times 1</inlineMath> vector when <inlineMath>\mathbf{X}</inlineMath> is <inlineMath>n\times(p+1)</inlineMath> and <inlineMath>\boldsymbol{\beta}</inlineMath> is <inlineMath> (p+1)\times 1</inlineMath>.  

Which statements are correct?

- **A.** a, b, and e only
- **B.** a, c, and d only
- **C.** a, c, and e only
- **D.** b, c, and e only

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** Statement a is correct (squaring prevents cancellation). Statement b is false - the SLR slope denominator uses \sum(x_i-\bar x)^2, not \sum(y_i-\bar y)^2; a subtle but critical difference. Statement c is correct (invertibility requires linearly independent columns). Statement d is false - perfectly correlated columns (one is an affine transformation of the other) are linearly dependent and do make \mathbf{X}^\top\mathbf{X} singular. Statement e is correct (matrix dimensions match).

</details>

---

### Question 24/30

*XP: 2*

A student collects the following four observations and attempts to fit <inlineMath>\hat y=mx+c</inlineMath> using the standard OLS formulas for <inlineMath>m</inlineMath> and <inlineMath>c</inlineMath>.  

![image](images/31a9d05eae074ed59ef08ca4ff0cdc8e.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/18/31a9d05eae074ed59ef08ca4ff0cdc8e.png)*

  
Which conclusion is most accurate?

- **A.** \sum_i(x_i-\bar x)^2=0 and \sum_i(x_i-\bar x)(y_i-\bar y)=0, so the slope m=0 and the intercept c=\bar y=4.
- **B.** \sum_i(x_i-\bar x)^2=0, making the slope formula undefined; the only identifiable prediction is the intercept-only value \bar y=4.
- **C.** Since \bar x=4 and \bar y=4, the line \hat y=x is the unique OLS solution.
- **D.** The slope is identifiable because the variation in y (\sigma_y^2>0) compensates for the zero variation in x.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** All x_i equal \bar x=4, so \sum_i(x_i-\bar x)^2=0. The denominator of the slope formula is zero, making m undefined - not zero

</details>

---

### Question 25/30

*XP: 2*

A dataset has the following columns: Age (numerical, no missing values), City (categorical with 120 unique cities), Annual_Income (numerical, right-skewed with extreme outliers, 8% missing), and Customer_ID (unique integer identifier for each row).  
A student proposes these preprocessing steps after splitting into train/validation/test:  
a) Mean-impute Annual_Income using training statistics.  
b) Apply min-max scaling to Age using training statistics.  
c) One-hot encode City, fitting categories on training data.  
d) Include Customer_ID as a numerical predictor.  
e) Apply median imputation to Annual_Income using training statistics.  
Which combination produces a leakage-free and technically sound pipeline?

- **A.** a, b, c, and d
- **B.** a, b, and c only
- **C.** b, c, and e only
- **D.** b, c, d, and e

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** Median imputation (e) is preferred over mean imputation (a) for skewed data with outliers. Customer_ID is a unique identifier with no predictive value and risks overfitting, so (d) is wrong. Steps b, c, and e are leakage-free (fitted on training data) and technically appropriate.

</details>

---

### Question 26/30

*XP: 2*

A classification algorithm produces the following Multi-class Confusion Matrix:  

![image](images/9909efcce7af43bcb5ce3d7cee966d60.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/22/9909efcce7af43bcb5ce3d7cee966d60.png)*

  
For **Class 2**, calculate the **F1-score**. Which of the following is correct?

- **A.** F1 = 0.667
- **B.** F1 = 0.750
- **C.** F1 = 0.800
- **D.** F1 = 0.720

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** For Class 2: TP = 30. FP = 5 + 5 = 10. FN = 10 + 10 = 20. Precision = \frac{TP}{TP + FP} = \frac{30}{30 + 10} = 0.750. Recall = \frac{TP}{TP + FN} = \frac{30}{30 + 20} = 0.600. F1 = \frac{2 \times (Precision \times Recall)}{Precision + Recall}. = \frac{2 \times (0.750 \times 0.600)}{0.750 + 0.600} = 0.667.

</details>

---

### Question 27/30

*XP: 3*

Exam score is predicted from hours studied (<inlineMath>x_1</inlineMath>) and attendance percentage (<inlineMath>x_2</inlineMath>) with an intercept,  
using the MSE loss <inlineMath>L=\frac{1}{n}\sum_i(\hat y_i-y_i)^2</inlineMath> and  
gradient <inlineMath>\nabla L=\frac{2}{n}\mathbf{X}^\top(\mathbf{X}\boldsymbol{\theta}-\mathbf{y})</inlineMath>.  

![image](images/599c0c68ee284c90be73a54149976cda.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/18/599c0c68ee284c90be73a54149976cda.png)*

  
Use <inlineMath>\boldsymbol{\theta}_0=[0,0,0]^\top</inlineMath> and <inlineMath>\alpha=0.0001</inlineMath>. The dry-run steps for one epoch of Batch Gradient Descent are shown below with eight blanks labelled a-h.  
Step 1. Design matrix and targets:  

![image](images/5594f27b96e44cbbafac060cb639a4e6.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/18/5594f27b96e44cbbafac060cb639a4e6.png)*

Step 2. Predictions: <inlineMath>\hat{\mathbf{y}}=\mathbf{X}\boldsymbol{\theta}_0=[0,0,0,0]^\top</inlineMath>.  
Step 3. Residuals: <inlineMath>\mathbf{r}=\hat{\mathbf{y}}-\mathbf{y}=[-25,\,a,\,-45,\,b]^\top</inlineMath>.  
Step 4. <inlineMath>\mathbf{X}^\top\mathbf{r}=[c,\,d,\,e]^\top</inlineMath>.  
Step 5. Gradient: <inlineMath>\nabla L=\tfrac{2}{4}\,\mathbf{X}^\top\mathbf{r}=[f,\,g,\,h]^\top</inlineMath>.  
Step 6. Update: <inlineMath>\boldsymbol{\theta}_1=\boldsymbol{\theta}_0-\alpha\,\nabla L</inlineMath>.  

Let <inlineMath>S=a+b+c+d+e+f+g+h</inlineMath>. What is <inlineMath>-2S</inlineMath>?

- **A.** 29,910
- **B.** -29,910
- **C.** 14,955
- **D.** 29,660

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** The blanks are a=-35, b=-55, c=-160, d=-450, e=-9{,}300, f=-80, g=-225, h=-4{,}650. Thus S=-35-55-160-450-9{,}300-80-225-4{,}650=-14{,}955 and -2S=29{,}910.

</details>

---

### Question 28/30

*XP: 3*

**Integrated real-world case study**

Campus placement package prediction. An engineering college’s placement cell collects data on <inlineMath>n = 150</inlineMath> graduating students over three years. Four features are recorded for each student: CGPA on a <inlineMath>10</inlineMath>-point scale (<inlineMath>x_1</inlineMath>), number of internships completed (<inlineMath>x_2</inlineMath>), coding-contest score out of <inlineMath>100</inlineMath> (<inlineMath>x_3</inlineMath>), and communication-skills rating on a <inlineMath>1–5</inlineMath> scale from mock interviews (<inlineMath>x_4</inlineMath>). The target variable is the annual package offered (<inlineMath>y</inlineMath>, in Lakhs).

The data is split into <inlineMath>100</inlineMath> training students, <inlineMath>25</inlineMath> validation students, and <inlineMath>25</inlineMath> test students. Three models are fitted on the training data:  

![image](images/d5d9f11d40e24545a853a36f7b1d8a7b.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/21/d5d9f11d40e24545a853a36f7b1d8a7b.png)*

  
Use the Adjusted <inlineMath>R^2</inlineMath> formula: <inlineMath>R^2_{\mathrm{adj}} = 1 - \frac{n-1}{n-p-1}(1-R^2)</inlineMath>, where <inlineMath>n</inlineMath> is the number of observations in the relevant set and <inlineMath>p</inlineMath> is the number of predictors (excluding the intercept).  

Q. Compute the validation <inlineMath>R^2</inlineMath> for each of the three models. Let <inlineMath>j \in \{1, 2, 3\}</inlineMath> be the model number of the model with the highest validation <inlineMath>R^2</inlineMath> (i.e., <inlineMath>j=1</inlineMath> for M1, <inlineMath>j=2</inlineMath> for M2, <inlineMath>j=3</inlineMath> for M3). Let <inlineMath>v = \lfloor 100 \times R^2_{\mathrm{val}, j} \rfloor</inlineMath>, where <inlineMath>\lfloor \cdot \rfloor</inlineMath> denotes the floor function (rounding down to the nearest integer). Enter the value of <inlineMath>10j + v</inlineMath>.

*(Numerical answer type)*

<details><summary>Answer</summary>

**Correct answer:** 90.0

**Explanation:** R^2_{\mathrm{val},M1} = 1 - 140/300 \approx 0.5333, R^2_{\mathrm{val},M2} = 1 - 90/300 = 0.70, R^2_{\mathrm{val},M3} = 1 - 210/300 = 0.30. Model M2 has the highest validation R^2 (j = 2, v = \lfloor 70.0 \rfloor = 70). Answer: 10(2) + 70 = 90. Trap: M3 has the highest training R^2 (0.98) but the worst validation R^2 (0.30), a classic overfitting scenario.

</details>

---

### Question 29/30

*XP: 3*

**Integrated real-world case study**

Campus placement package prediction. An engineering college’s placement cell collects data on <inlineMath>n = 150</inlineMath> graduating students over three years. Four features are recorded for each student: CGPA on a <inlineMath>10</inlineMath>-point scale (<inlineMath>x_1</inlineMath>), number of internships completed (<inlineMath>x_2</inlineMath>), coding-contest score out of <inlineMath>100</inlineMath> (<inlineMath>x_3</inlineMath>), and communication-skills rating on a <inlineMath>1–5</inlineMath> scale from mock interviews (<inlineMath>x_4</inlineMath>). The target variable is the annual package offered (<inlineMath>y</inlineMath>, in Lakhs).

The data is split into <inlineMath>100</inlineMath> training students, <inlineMath>25</inlineMath> validation students, and <inlineMath>25</inlineMath> test students. Three models are fitted on the training data:  

![image](images/d5d9f11d40e24545a853a36f7b1d8a7b.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/21/d5d9f11d40e24545a853a36f7b1d8a7b.png)*

  
Q. Use the Adjusted <inlineMath>R^2</inlineMath> formula: <inlineMath>R^2_{\mathrm{adj}} = 1 - \frac{n-1}{n-p-1}(1-R^2)</inlineMath>, where <inlineMath>n</inlineMath> is the number of observations in the relevant set and <inlineMath>p</inlineMath> is the number of predictors (excluding the intercept).  
For the model selected in the previous question (the model with the highest validation <inlineMath>R^2</inlineMath>), compute its Adjusted <inlineMath>R^2</inlineMath> on the training set and on the validation set. Let <inlineMath>t = \lfloor 1000 \times R^2_{\mathrm{adj,train}} \rfloor</inlineMath> and <inlineMath>v = \lfloor 1000 \times R^2_{\mathrm{adj,val}} \rfloor</inlineMath>, where <inlineMath>\lfloor \cdot \rfloor</inlineMath> denotes the floor function (rounding down to the nearest integer).  

Enter the value of <inlineMath>t - v</inlineMath>.

*(Numerical answer type)*

<details><summary>Answer</summary>

**Correct answer:** 203.0

**Explanation:** M2 has the highest validation R^2 = 1 - \frac{90}{300} = 0.70 with p = 4. Training: R^2 = 1 - \frac{180}{1200} = 0.85, R^2_{\mathrm{adj}} = 1 - \frac{99}{95}(0.15) \approx 0.84368, so t = \lfloor 843.68 \rfloor = 843. Validation: R^2 = 1 - \frac{90}{300} = 0.70, R^2_{\mathrm{adj}} = 1 - \frac{24}{20}(0.30) = 0.6400, so v = \lfloor 640.0 \rfloor = 640. Thus, t - v = 843 - 640 = 203.

</details>

---

### Question 30/30

*XP: 3*

**Integrated real-world case study**

Campus placement package prediction. An engineering college’s placement cell collects data on <inlineMath>n = 150</inlineMath> graduating students over three years. Four features are recorded for each student: CGPA on a <inlineMath>10</inlineMath>-point scale (<inlineMath>x_1</inlineMath>), number of internships completed (<inlineMath>x_2</inlineMath>), coding-contest score out of <inlineMath>100</inlineMath> (<inlineMath>x_3</inlineMath>), and communication-skills rating on a <inlineMath>1–5</inlineMath> scale from mock interviews (<inlineMath>x_4</inlineMath>). The target variable is the annual package offered (<inlineMath>y</inlineMath>, in Lakhs).

The data is split into <inlineMath>100</inlineMath> training students, <inlineMath>25</inlineMath> validation students, and <inlineMath>25</inlineMath> test students. Three models are fitted on the training data:  

![image](images/d5d9f11d40e24545a853a36f7b1d8a7b.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/09/21/d5d9f11d40e24545a853a36f7b1d8a7b.png)*

  
Use the Adjusted <inlineMath>R^2</inlineMath> formula: <inlineMath>R^2_{\mathrm{adj}} = 1 - \frac{n-1}{n-p-1}(1-R^2)</inlineMath>, where <inlineMath>n</inlineMath> is the number of observations in the relevant set and <inlineMath>p</inlineMath> is the number of predictors (excluding the intercept).  

Q. A model is defined as overfitting if the generalization gap satisfies the strict inequality <inlineMath>R^2_{\mathrm{train}} - R^2_{\mathrm{val}} > 0.15</inlineMath>. Compute <inlineMath>R^2_{\mathrm{train}}</inlineMath> and <inlineMath>R^2_{\mathrm{val}}</inlineMath> for each of the three models (M1, M2, and M3). Let <inlineMath>k</inlineMath> be the total number of overfitting models. Among the models that overfit, let <inlineMath>g = \lfloor 100 \times \max(R^2_{\mathrm{train}} - R^2_{\mathrm{val}}) \rfloor</inlineMath>, where <inlineMath>\lfloor \cdot \rfloor</inlineMath> denotes the floor function (rounding down to the nearest integer). Enter the value of <inlineMath>10k + g</inlineMath>.

*(Numerical answer type)*

<details><summary>Answer</summary>

**Correct answer:** 78.0

**Explanation:** M1: R^2_{\mathrm{train}} = 0.60, R^2_{\mathrm{val}} = 0.5333, gap = 0.0667 \leq 0.15. M2: R^2_{\mathrm{train}} = 0.85, R^2_{\mathrm{val}} = 0.70, gap = 0.15 (not strictly > 0.15). M3: R^2_{\mathrm{train}} = 0.98, R^2_{\mathrm{val}} = 0.30, gap = 0.68 > 0.15 ✓. Only M3 overfits (k = 1), g = \lfloor 68.0 \rfloor = 68. Answer: 10(1) + 68 = 78. Trap: M2’s gap is exactly 0.15, which does not satisfy the strict inequality, so it is not classified as overfitting.

</details>

---

## Topics covered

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
