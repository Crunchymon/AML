# Advanced Machine Learning Mid Semester Examination- Part 2 (MCQs + Puzzles)

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Quiz contest
- **Date:** 15 Oct 2026
- **Questions:** 24
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/aykjey6h397e
- **Contest list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Contest&subject=pz6ryvtph9zi&contest-tab=quiz

---

## Questions

### Question 1/24

*XP: 6*

A researcher compares four regression models:

|  **Model** |    |  **Training RMSE** |  **Validation RMSE** |
|---|---|---|---|
|  A |    |  1.2 |  8.5 |  
|  B |    |  3.1 |  5.2 |  
|  C |    |  4.6 |  5.0 |  
|  D |    |  7.0 |  7.3 |  

The researcher makes the following observations:  
 1. **A** has learned the training relationship most accurately because it has the lowest training RMSE.  
 2. **D** should generalise best because its training and validation errors are closest.  
 3. **C** provides the strongest evidence of good generalisation among the four models.  
**Which evaluation is best supported by the evidence?**

- **A.** Claims 1 and 2 are supported because training fit and error gap indicate generalisation quality.
- **B.** Claims 1 and 3 are supported because training fit and validation error indicate generalisation quality.
- **C.** Claims 2 and 3 are supported because error gap and validation error indicate generalisation quality.
- **D.** Claims 1 and 3 are supported because training fit and error gap indicate generalisation quality.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Claim 1 is true because lowest training error means the model fits the training data best. Claim 3 is true because Model C has the lowest validation error and a small gap, indicating strong generalisation. Claim 2 is false; D has the closest gap but very high errors, indicating underfitting, not good generalisation. Option D in the question incorrectly uses 'error gap' instead of 'validation error' as the justification for Claim 3.

</details>

---

### Question 2/24

*XP: 6*

A researcher builds the following classifier for **three mutually exclusive classes**.  

**Model pipeline**  

![image](images/57c5fe92f0e54ce69871456f25956768.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/10/05/57c5fe92f0e54ce69871456f25956768.png)*

  

  

  

  

  

  

  

  

  

  
During model development, the researcher observes:

- The three classes are mutually exclusive.
- The class boundary is curved.
- The polynomial expansion creates very large coefficients.
- Two predictors are strongly correlated.
- Several observations come from the same individual.
-  The researcher interprets β1 as: “A one-unit increase in x1 increases probability by β1.”

The researcher concludes: “The pipeline is theoretically sound because sigmoid gives probabilities, BCE corresponds to maximum likelihood, gradient descent finds the parameters, and polynomial features allow nonlinear classification.”  

**Which evaluation of the pipeline is most defensible?**

- **A.** The pipeline is mostly valid; replace sigmoid with Softmax, retain polynomial features, and interpret coefficients directly as probability changes.
- **B.** The pipeline needs revision; use Softmax for joint multiclass probabilities, retain polynomial features with L2, and interpret coefficients through log-odds.
- **C.** The pipeline is mostly valid; use independent sigmoid models, remove L2, and interpret each coefficient as its direct probability effect.
- **D.** The pipeline needs revision; replace BCE with squared error, remove polynomial features, and use gradient descent only after independent observations are ensured.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Since the three classes are mutually exclusive (①), Softmax should replace Sigmoid, which is for independent binary outcomes. BCE is incorrect for a single multiclass label. L2 regularisation is correctly retained to handle large polynomial coefficients (③) and correlated predictors (④). The coefficient \beta_1 changes log-odds, not probabilities directly, making the researcher's interpretation (⑥) flawed.

</details>

---

### Question 3/24

*XP: 4*

Choose the correct preprocessing statements.  

Machine types have no order; severity is low, medium or high. Median means middle value; IQR is the width of the middle 50% of values. Min–max scaling uses the training minimum and maximum.  

I. Median/IQR scaling is less affected by extreme values than min–max scaling.  
II. Choose missing-value replacements using training data only.  
III. Use separate 0/1 columns for machine types and ordered codes for severity.  
IV. A copied record in training and validation is independent new evidence.  
V. Min–max scaling fitted on training data maps all test-set values to [0,1].  

Which statements are correct?

- **A.** I, II and IV only.
- **B.** II, III and V only.
- **C.** I, IV and V only.
- **D.** I, II and III only.

<details><summary>Answer</summary>

**Correct answer:** D

**Explanation:** I–III are correct. Copies are not independent records. A test-set value outside the training range can scale below 0 or above 1. For severity, codes such as 1, 2, 3 preserve the order; they do not prove equal gaps between levels.

</details>

---

### Question 4/24

*XP: 2*

A feature is an input column. Match the methods, in order.  
i. Remove constant inputs without fitting a prediction model.  
ii. Add one input feature at a time, using validation scores.  
iii. Fit with an L1 (absolute-coefficient) penalty, allowing zero coefficients.  
iv. Combine original inputs into new principal-component coordinates.

- **A.** Wrapper; embedded; extraction; filter.
- **B.** Filter; wrapper; embedded; extraction.
- **C.** Extraction; filter; wrapper; embedded.
- **D.** Filter; embedded; wrapper; extraction.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** The methods are filter screening, wrapper selection, embedded selection using Lasso, and feature extraction using PCA. D swaps wrapper and embedded selection. B is now the only correct option.

</details>

---

### Question 5/24

*XP: 4*

A regression model uses six training examples and two input features.

- <inlineMath>(X)</inlineMath> is the input table written as a matrix: six rows and three columns. The first column is all 1s, for the intercept.
- <inlineMath>(y)</inlineMath> is the column of six actual outputs.
- <inlineMath>\beta=(\beta_0,\beta_1,\beta_2)^\top</inlineMath> contains the intercept and two input coefficients.
- Predictions are <inlineMath>X\beta</inlineMath>.
- The superscript <inlineMath>\top</inlineMath> means transpose: interchange rows and columns.
- Let <inlineMath>A=X^\top X</inlineMath>.
- <inlineMath>L(\beta)</inlineMath> is the sum of squared prediction errors:

<inlineMath>L(\beta)=(y-X\beta)^\top(y-X\beta)=y^\top y-2\beta^\top X^\top y+\beta^\top A\beta</inlineMath>.

The coefficients were found by **differentiating (L)with respect to each coefficient** and setting the derivatives to zero. This gives the normal equations:

<inlineMath>A\hat\beta=X^\top y</inlineMath>.

The hat marks fitted coefficients.  

![image](images/d283cebf1bdf4abe9566175950d1de8f.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/10/06/d283cebf1bdf4abe9566175950d1de8f.png)*

**Mark each statement True (T) or False (F).I.** The model has two input features and three fitted coefficients.

**II.** The residual column <inlineMath>y-X\hat\beta</inlineMath> contains six errors.

**III.** The column of derivatives of <inlineMath>\beta^\top A\beta</inlineMath> is <inlineMath>A\beta</inlineMath>.

**IV.** Because all diagonal entries of <inlineMath>A</inlineMath> are positive, <inlineMath>A</inlineMath> is invertible and the normal equations yield exactly one solution.

- **A.** T; T; F; T.
- **B.** F; T; T; T.
- **C.** T; F; F; F.
- **D.** F; F; T; F.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** I is true: two input features plus an intercept give three coefficients. II is true: six training examples give six residuals. The derivative of \beta^\top A\beta is 2A\beta, not A\beta, so III is false. IV is true: A is diagonal with positive entries (6, 2, 4), so it is invertible and the normal equations have exactly one solution.

</details>

---

### Question 6/24

*XP: 4*

A gradient is the loss derivative with respect to the model weights. Different training examples give different gradients.  

At the *same weights*, compare mean gradients from batches of 4 and 32 examples. Examples are drawn independently, with equal chance, from the same training set.  

Which statement about the 32-example batch is justified?

- **A.** It divides the expected training gradient by eight.
- **B.** Its mean gradient estimates a different training objective.
- **C.** Its mean gradient varies less between random batches.
- **D.** It guarantees descent for the full training loss.

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** Averaging more independent examples reduces variation between batch gradients. It does not change the expected gradient or the underlying loss. A particular batch can still point away from the full-training-loss descent direction.

</details>

---

### Question 7/24

*XP: 2*

Mark each statement True (T) or False (F), in order.  
I. Define the prediction goal, success measure and resource limits before training.  
II. Learned weights are parameters; the chosen learning rate is a hyperparameter.  
III. Repeatedly choosing settings from test results leaves the test set independent.  
IV. After deployment (real use), monitor prediction errors and changes in data.

- **A.** T; T; F; T.
- **B.** T; F; T; T.
- **C.** T; T; F; F.
- **D.** F; F; T; F.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** I, II and IV are true. Using test results to choose settings makes the model selection depend on the test set, so III is false. Option C incorrectly rejects post-deployment monitoring.

</details>

---

### Question 8/24

*XP: 2*

Match Column I with Column II. Use each label once.

|  Column I: Example |  Column II: Type |
|---|---|
|  1. Student table with fixed columns |  a. Ordinal |  
|  2. Nested records with flexible named fields |  b. Unstructured |  
|  3. Raw photographs |  c. Continuous |  
|  4. Shirt colour: red, blue, green |  d. Structured |  
|  5. Priority: low, medium, high |  e. Discrete |  
|  6. Number of books borrowed |  f. Nominal |  
|  7. Height measured on a continuous scale |  g. Semi-structured |

- **A.** 1-d; 2-b; 3-g; 4-f; 5-a; 6-c; 7-e.
- **B.** 1-g; 2-d; 3-b; 4-a; 5-f; 6-e; 7-c.
- **C.** 1-d; 2-g; 3-b; 4-f; 5-a; 6-e; 7-c.
- **D.** 1-d; 2-g; 3-b; 4-a; 5-f; 6-c; 7-e.

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** Fixed tables are structured; flexible named fields are semi-structured; raw images are unstructured. Colour has no order (nominal), priority has an order (ordinal), book counts are discrete, and height is continuous.

</details>

---

### Question 9/24

*XP: 6*

A Ridge regression model is tested at two penalty strengths on the same data.

![image](images/8227f8c61c9546cda79eeff3a0929b54.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/10/05/8227f8c61c9546cda79eeff3a0929b54.png)*

How many of the following recommendations are justified?

**I.** The <inlineMath>\lambda = 0.01</inlineMath> model is the better choice because its lower training error shows superior learning.

**II.** The <inlineMath>\lambda = 10</inlineMath> model shows signs of underfitting because both errors are high and close together.

**III.** The best <inlineMath>\lambda</inlineMath> must be one of these two tested values and no other value needs checking.

**IV.** Trying a moderate <inlineMath>\lambda</inlineMath> between <inlineMath>0.01</inlineMath> and <inlineMath>10</inlineMath> is worth exploring using validation performance.

*(Numerical answer type)*

<details><summary>Answer</summary>

**Correct answer:** 2.0

**Explanation:** II and IV are justified. The λ= 0.01 model has a large train-validation gap (3 vs 15), indicating
overfitting, so I is false. At λ= 10, both errors are high and close (12 vs 13), suggesting underfitting (II). The
best penalty may lie between these extremes, so III is false. Trying intermediate values and selecting based on
validation is standard practice (IV).

</details>

---

### Question 10/24

*XP: 4*

Three available features (input columns) are *temperature*, *vibration* and a rare 0/1 *alarm*. The team fits models using different nonempty subsets, such as {temperature} or {temperature, alarm}, and compares validation scores.  

Variance measures spread; Pearson correlation measures a straight-line relationship. Which statements are correct?  
I. A constant column cannot distinguish examples. Removing an exact copied column can reduce repeated information.  
II. An alarm must be useless if it rarely changes, and zero Pearson correlation proves that two variables have no relationship.  
III. Checking every nonempty subset of these three features requires checking seven subsets.  
IV. Adding one input at a time or removing one input at a time must find the best possible group, just because validation scores are used.  
V. Forward selection adds inputs one at a time; backward elimination removes them one at a time. Either method can miss a useful combination.

- **A.** I, II and IV only.
- **B.** I, III and V only.
- **C.** II, III and IV only.
- **D.** III, IV and V only.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** I, III and V are correct. Low variance or zero Pearson correlation does not establish irrelevance or independence. There are 2^3-1=7 nonempty subsets. One-at-a-time searches are cheaper but can miss the best combination. Use validation for subset choice; reserve the test set for final evaluation.

</details>

---

### Question 11/24

*XP: 6*

A fraud detection model flags transactions when the predicted fraud probability exceeds a threshold.

Results on <inlineMath>1{,}000</inlineMath> validation transactions (<inlineMath>20</inlineMath> actual frauds, <inlineMath>980</inlineMath> legitimate):

![image](images/029c6a954105463eb1cb49486cd10bb8.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/10/05/029c6a954105463eb1cb49486cd10bb8.png)*

Each missed fraud costs <inlineMath>500</inlineMath> units; each false alarm costs <inlineMath>10</inlineMath> units. The total costs are shown above.

How many of the following recommendations are justified?

**I.** At these costs, threshold <inlineMath>0.40</inlineMath> is the better choice because its total cost is lower.

**II.** Threshold <inlineMath>0.60</inlineMath> is always better because fewer false alarms guarantees lower total cost.

**III.** If both error types had equal cost per error, threshold <inlineMath>0.40</inlineMath> would still be the cheaper choice.

**IV.** The best threshold depends on the business costs assigned to each type of error.

*(Numerical answer type)*

<details><summary>Answer</summary>

**Correct answer:** 2.0

**Explanation:** I and IV are justified. I: 1,500 <3,150, so threshold 0.4 has lower cost at these rates. II: “always”
is wrong; high missed-fraud costs can outweigh savings from fewer false alarms. III: at equal cost per error,
threshold 0.4 has 2 + 50 = 52 total errors versus 6 + 15 = 21 for threshold 0.6, making 0.6 cheaper — so III is
false. IV: the optimal threshold changes with cost ratios, so it is a business decision

</details>

---

### Question 12/24

*XP: 6*

A disease screening model assigns each patient a risk probability p. Patients are flagged when p ≥ t  
(the threshold). Results on 500 validation patients:

|  Threshold t |  Diseases detected |  Diseases missed |  False alarms |
|---|---|---|---|
|  0.5 |  42 out of 50 |  8 |  15 |  
|  0.3 |  48 out of 50 |  2 |  35 |  

The hospital wants to miss as few diseases as possible while keeping false alarms below 40. Which evaluation is best supported?

- **A.** Use t=0.5; fewer false alarms always indicates a more effective screening policy overall.
- **B.** Use t=0.3; lowering the threshold always reduces both missed cases and false alarms.
- **C.** Use t=0.5; the miss rate at this threshold is acceptable since false alarms cost more.
- **D.** Use t=0.3; it meets both constraints and detects more diseases than t=0.5 does.

<details><summary>Answer</summary>

**Correct answer:** D

**Explanation:** At t=0.3, only 2 diseases are missed and false alarms (35) remain below the 40 limit — both constraints are met, and more diseases are detected. A ignores the primary goal of detecting diseases and uses "always" incorrectly. B is wrong: lowering the threshold increased false alarms from 15 to 35. C introduces an unsupported cost assumption.

</details>

---

### Question 13/24

*XP: 4*

A machine gets an alert when its predicted fault probability p is at least threshold t.

|  Actual condition |  Alert |  No alert |
|---|---|---|
|  Fault |  Detected fault |  Missed fault (false negative) |  
|  No fault |  False alarm (false positive) |  Correct rejection |  

Keep the same machines and probabilities, but lower t. Which statement is guaranteed, even if no probability lies between the two thresholds?

- **A.** False negatives cannot increase; false positives cannot decrease.
- **B.** False negatives cannot decrease; false positives cannot increase.
- **C.** False negatives cannot increase; false positives cannot increase.
- **D.** False negatives cannot decrease; false positives cannot decrease.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Lowering the threshold can add alerts but cannot remove an existing alert. It can therefore reduce missed faults and increase false alarms. Either count may stay unchanged; a strict improvement or deterioration is not guaranteed. No numerical calculation is needed.

</details>

---

### Question 14/24

*XP: 4*

A straight line is fitted by ordinary least squares (OLS) to three data points. Here x is the input and y is the actual output.  

|  x |  0 |  2 |  4 |
|---|---|---|---|
|  y |  3 |  9 |  9 |  

The OLS line is <inlineMath>\hat y=4+1.5x</inlineMath>. Its predictions are 4, 7, 10 — none exactly equal to y.  

**Assertion:** It is expected that the OLS line does not pass through every point when the points are not perfectly collinear.  

**Reason:** OLS selects the line with the smallest sum of absolute prediction errors.

- **A.** Both are true, and the Reason correctly explains the Assertion.
- **B.** Both are true, but the Reason does not explain the Assertion.
- **C.** The Assertion is true, but the Reason is false.
- **D.** The Assertion is false, but the Reason is true.

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** Non-collinear points cannot all lie on a straight line, so the OLS line generally does not pass through all of them — the assertion is true. OLS minimises the sum of *squared* prediction errors, not absolute errors, so the stated reason is false.

</details>

---

### Question 15/24

*XP: 4*

Two input features are used: monthly salary (range 20,000–80,000) and years of experience (range 1–30). PCA (principal component analysis) is applied *without* standardising the inputs to equal spread.  

Which statement best describes the first principal component?

- **A.** It is dominated by salary because salary has a much larger numerical range and variance.
- **B.** It gives equal weight to both features because PCA automatically adjusts for different scales.
- **C.** It aligns with experience because experience has fewer distinct values in the dataset.
- **D.** It captures correlation between the two features without being affected by their units.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** PCA finds directions of maximum variance. Without standardisation, the feature with the larger numerical range (salary, spanning tens of thousands) dominates the variance, so the first component aligns almost entirely with salary. PCA does not automatically correct for different measurement scales; the inputs must be standardised beforehand if they have different units or ranges.

</details>

---

### Question 16/24

*XP: 4*

Two Ridge models use the same features and training data. Only the penalty strength differs. Ridge adds a penalty on squared input coefficients to the training loss.  

**Assertion:** The stronger-penalty model need not have lower validation error.  

**Reason:** Stronger shrinkage can reduce sensitivity to training samples but increase systematic prediction error.

- **A.** Both are true, and the Reason correctly explains the Assertion.
- **B.** Both are true, but the Reason cannot explain the Assertion.
- **C.** Assertion is true, but the given Reason statement is false.
- **D.** Assertion is false, but the given Reason statement is true.

<details><summary>Answer</summary>

**Correct answer:** A

**Explanation:** Both statements are true and the reason explains the assertion. Regularisation can reduce variance while increasing bias. Too much can cause underfitting, so choose penalty strength using validation performance rather than assuming that stronger is better.

</details>

---

### Question 17/24

*XP: 4*

**A regression model predicts a numerical output. Several error measures are commonly used:**

- **MAE (mean absolute error)** averages the absolute prediction errors.
- **MSE (mean squared error)** averages the squared prediction errors; RMSE is its square root.
- **<inlineMath>R^2</inlineMath>** measures the fraction of output variation explained by the model.
- **Adjusted <inlineMath>R^2</inlineMath>** modifies <inlineMath>R^2</inlineMath> by penalising additional input features.
- **MAPE** averages <inlineMath>100\left|\frac{y-\hat y}{y}\right|</inlineMath> over all examples.

**Mark each statement True (T) or False (F).I.** RMSE gives more weight to large errors than MAE because squaring amplifies bigger deviations before averaging.

**II.** Adding a feature to a least-squares model can never decrease <inlineMath>R^2</inlineMath> on the same training data.

**III.** Adjusted <inlineMath>R^2</inlineMath> can decrease when a newly added feature does not reduce error enough to offset the complexity penalty.

**IV.** MAPE is well defined for every dataset regardless of the actual output values.

- **A.** T; F; T; F.
- **B.** T; T; F; T.
- **C.** F; T; T; F.
- **D.** T; T; T; F.

<details><summary>Answer</summary>

**Correct answer:** D

**Explanation:** I: squaring amplifies large errors, so RMSE gives them more weight than MAE — true. II: adding a feature can only maintain or reduce SSE on training data, so R^2 cannot decrease — true. III: the adjusted formula penalises complexity, so adjusted R^2 can drop even when R^2 rises slightly — true. IV: MAPE divides by the actual output y; it is undefined when any y=0 — false.

</details>

---

### Question 18/24

*XP: 2*

For time-ordered data, match the descriptions below. AR means autoregressive; MA means moving-average model.  
i. Sales rise steadily over several years.  
ii. A sales pattern repeats every December.  
iii. A model uses earlier observed values.  
iv. A model uses current and earlier random shocks (unpredictable new errors).

- **A.** Seasonality; trend; AR; MA.
- **B.** Trend; seasonality; AR; MA.
- **C.** Trend; seasonality; MA; AR.
- **D.** Seasonality; trend; MA; AR.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Trend is long-term movement; seasonality repeats at a fixed period. AR uses earlier observations; MA uses random shocks. An MA model is not a rolling average of observations.

</details>

---

### Question 19/24

*XP: 6*

A flexible polynomial model has training RMSE of 1 and validation RMSE of 15. A simpler linear model has training RMSE of 9 and validation RMSE of 10. Both use the same training data.

How many of the following conclusions are supported by this evidence?

**I.** The polynomial model likely has high variance because its predictions are overly sensitive to the training sample.

**II.** The linear model generalises better than the polynomial model based on the validation evidence.

**III.** The polynomial model’s low training error proves it will also have low error on new unseen data.

**IV.** Adding more training data is more likely to help the polynomial model than the linear model.

*(Numerical answer type)*

<details><summary>Answer</summary>

**Correct answer:** 3.0

**Explanation:** I, II and IV are supported. The polynomial’s large train-validation gap (1 vs 15) indicates high
variance and overfitting (I). The linear model’s validation RMSE (10) is lower (II). III is false: low training
error with high validation error is the hallmark of overfitting, not a guarantee of good new-data performance.
High-variance models benefit more from additional training data (IV)

</details>

---

### Question 20/24

*XP: 4*

Both models have been trained to convergence using representative data and proper training/validation splits.

|  Model |  Training versus validation error |  As training data increase |
|---|---|---|
|  A |  Both high and nearly equal |  Both stay high |  
|  B |  Training low; validation high |  Validation error decreases |  

Regularisation penalises large coefficients. Greater flexibility lets a model represent more complex patterns.  

Which pair of next steps is best supported?

- **A.** A: increase regularisation strength; B: increase model flexibility.
- **B.** A: increase model flexibility; B: increase model flexibility.
- **C.** A: increase model flexibility; B: increase training data.
- **D.** A: increase regularisation strength; B: increase training data.

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** A shows underfitting: similar high errors that do not improve with more comparable data. Greater flexibility is worth testing. B shows a generalisation gap that narrows with more data, supporting additional independent training examples. Neither diagnosis guarantees improvement, so check the changes on validation data.

</details>

---

### Question 21/24

*XP: 4*

In mini-batch gradient descent, the batch size determines how many training examples are used to compute each gradient update. Full-batch gradient descent uses all training examples in every update.  

Which statement about full-batch gradient descent is correct?

- **A.** It gives the noisiest gradient estimates because it averages over all training examples.
- **B.** It computes the exact training gradient, removing all sampling randomness from updates.
- **C.** It always converges faster in wall-clock time than using any smaller mini-batch size.
- **D.** It guarantees escape from any shallow local minimum because it sees the entire dataset.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** Using all examples gives the exact gradient of the full training loss, with no sampling noise. A is backwards: averaging more examples reduces noise. C ignores that smaller batches allow more frequent updates and better hardware parallelism. D is wrong: the exact gradient can point directly into a local minimum, offering no escape mechanism.

</details>

---

### Question 22/24

*XP: 6*

A team builds a house-price prediction model. Feature A (area in square metres) has a Pearson correlation of 0.85 with price. Feature B (neighbourhood rating) has a correlation of 0.15 with price. When B is added alongside A, the validation RMSE drops from 42 to 31.  

Which evaluation is best supported?

- **A.** Drop B; its low individual correlation proves it carries no useful information for prediction.
- **B.** Drop B; only features with high individual correlation should ever be included in a model.
- **C.** Keep B; the validation improvement shows it adds useful information beyond what A provides.
- **D.** Keep B; any feature that changes the validation score should always be included automatically.

<details><summary>Answer</summary>

**Correct answer:** C

**Explanation:** A feature with low marginal correlation can still improve predictions by capturing information not already in other features. The validation RMSE drop (42 to 31) directly supports keeping B. A and B rely solely on individual correlation, ignoring joint predictive value. D's "always" is too strong: each addition should be evaluated against complexity.

</details>

---

### Question 23/24

*XP: 6*

A logistic-regression model has two features: <inlineMath>z=\beta_0+\beta_1x_1+\beta_2x_2</inlineMath> and the predicted probability is obtained using the sigmoid function.  

For one batch, the model produces the following predictions:  

![image](images/57b863820d2e4aa0bf1a9a37709defcf.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/10/14/57b863820d2e4aa0bf1a9a37709defcf.png)*

  
For each feature, the batch gradient is calculated by taking the average of:  

<inlineMath>(\text{predicted probability}-\text{actual value})\times\text{feature value}</inlineMath>

The parameter update is then:

<inlineMath>\text{new parameter}=\text{old parameter}-\text{learning rate}\times\text{batch gradient}</inlineMath>

The learning rate is **0.3**.  

The training process can be viewed as:  

![image](images/786613cbe7d441088f4558f39b8cd66b.png)

*(original: https://d3dyfaf3iutrxo.cloudfront.net/ckeditor_uploads/2026/10/05/786613cbe7d441088f4558f39b8cd66b.png)*

  
A student makes the following argument:  
"Observation 1 strongly underpredicts the positive class, so <inlineMath>\beta_1</inlineMath> and <inlineMath>\beta_2</inlineMath> should both increase. Observation 2 is confidently wrong, so its error should dominate the entire batch. Therefore, the batch update should increase both coefficients."  

Which evaluation is best supported?

- **A.** The argument is correct because the prediction error alone determines the direction of every coefficient update.
- **B.** The argument is incorrect because feature values also determine each gradient, and all observations contribute before updating.
- **C.** The argument is correct because the largest prediction error determines the direction of every coefficient update.
- **D.** The argument is incorrect because each coefficient should use only the error of its corresponding observation.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** The student's reasoning is incorrect because a coefficient's gradient depends on **both the prediction error and the corresponding feature value**.  

For Observation 1:  
• Prediction error = 0.20 - 1 = -0.80  
• Contribution to \beta_1 = -0.80 \times 2 = -1.60  
• Contribution to \beta_2 = -0.80 \times (-1) = +0.80  
For Observation 2:  
• Prediction error = 0.80 - 0 = +0.80  
• Contribution to \beta_1 = +0.80 \times 1 = +0.80  
• Contribution to \beta_2 = +0.80 \times 2 = +1.60  
For Observation 3:  
• Prediction error = 0.60 - 1 = -0.40  
• Contribution to \beta_1 = -0.40 \times (-1) = +0.40  
• Contribution to \beta_2 = -0.40 \times (-2) = +0.80  

The batch gradient for \beta_1 is: \mathbf{(-1.60 + 0.80 + 0.40) / 3 = -0.1333}  

Therefore: \mathbf{\text{new }\beta_1 = \text{old }\beta_1 - 0.3 \times (-0.1333) \approx \text{old }\beta_1 + 0.04}. So **\beta_1 increases**.  

The batch gradient for \beta_2 is: \mathbf{(0.80 + 1.60 + 0.80) / 3 = 1.0667}  

Therefore: \mathbf{\text{new }\beta_2 = \text{old }\beta_2 - 0.3 \times 1.0667 \approx \text{old }\beta_2 - 0.32}. So **\beta_2 decreases**.  

Therefore, the two coefficients move in **different directions**. The largest prediction error does not simply determine every parameter update. Each feature's value affects the direction and magnitude of its gradient, and **all observations contribute to the batch gradient before the parameters are updated**.

</details>

---

### Question 24/24

*XP: 4*

A model with input features  <inlineMath>x_1, x_2</inlineMath>  predicts  <inlineMath>\hat y=\beta_0+\beta_1x_1+\beta_2x_2+\beta_3x_1^2+\beta_4x_1x_2+\beta_5x_2^2</inlineMath>. Here <inlineMath>\beta_0</inlineMath> is the intercept and the other <inlineMath>\beta</inlineMath> values are fitted coefficients. The input table has one column for each term, including a column of 1s for the intercept.

Residuals (actual minus predicted outputs) have a roughly bell-shaped histogram and similar spread across prediction sizes. However, correlation between each residual and the next residual in time is 0.85; this is called lag-1 correlation.

**Mark these statements T or F:I.** The input table has six columns: an intercept column and five other columns.

**II.** Predictions can be curved in the inputs while being linear in the coefficients: no coefficient is squared or multiplied by another coefficient.

**III.** A bell-shaped residual histogram proves that the inputs are also bell-shaped and successive errors are uncorrelated.

**IV.** The strong relationship between successive errors still needs attention, despite the histogram and similar spread.

- **A.** T; T; T; F.
- **B.** T; T; F; T.
- **C.** T; F; T; T.
- **D.** F; T; T; T.

<details><summary>Answer</summary>

**Correct answer:** B

**Explanation:** I, II and IV are true. Squares and interactions create design columns; coefficients still enter linearly. Residual normality neither requires normal predictors nor establishes uncorrelated errors. All options mark three statements true, so the number of true statements cannot identify the answer. A misjudges error dependence, C misclassifies coefficient linearity, and D miscounts the columns; all three wrongly accept III.

</details>

---

## Topics covered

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
