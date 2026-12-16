# Evaluation Metrics, Regression Metrics, Mean Absolute Error (MAE), Mean Absolute ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 03 Sep 2026
- **Questions:** 18
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/ttt1vr53084y
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Regression Metrics, R-Squared Score, Mean Absolute Error (MAE), Mean Absolute Percentage Error (MAPE), Mean Squared Error (MSE), Residual Sum of Squares (RSS)

---

## Questions

### Question 1/18

A regression model has finished training and produced predictions for all students. According to the worksheet, why can we not simply look at the predictions and declare the model 'good'?

- **A.** Because evaluation needs a numerical language for judging prediction quality
- **B.** Because predictions must always be integers
- **C.** Because the model has not yet been trained
- **D.** Because actual marks are always unknown

---

### Question 2/18

Which formula correctly defines Mean Absolute Error (MAE)?

- **A.** MAE = \frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)
- **B.** MAE = \frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)^2
- **C.** MAE = \frac{1}{n}\sum_{i=1}^{n} |y_i - \hat{y}_i|
- **D.** MAE = \sum_{i=1}^{n} |y_i - \hat{y}_i|

---

### Question 3/18

For the NST Marks Dataset, the absolute errors for students A-E are 5, 2, 2, 2, and 2 marks. What is the MAE?

- **A.** 13
- **B.** 2.6
- **C.** 2.0
- **D.** 3.25

---

### Question 4/18

In the NST table, the errors for students A-E are -5, -2, 2, -2, 2. Why does MAE use the absolute value of each error instead of the raw error?

- **A.** Because absolute values are always larger
- **B.** Because raw errors are impossible to calculate
- **C.** Because marks cannot be negative
- **D.** Because positive and negative raw errors can cancel out and hide how wrong the model really is

---

### Question 5/18

Which expression correctly defines the Absolute Percentage Error (APE) for a single student i?

- **A.** APE_i = \frac{y_i - \hat{y}_i}{\hat{y}_i} \times 100
- **B.** APE_i = \frac{|y_i - \hat{y}_i|}{y_i} \times 100
- **C.** APE_i = |y_i - \hat{y}_i| \times 100
- **D.** APE_i = \frac{|y_i - \hat{y}_i|}{n} \times 100

---

### Question 6/18

Student B actually scored 50 marks and the model predicted 52. What is the Absolute Percentage Error (APE) for Student B?

- **A.** 4.00%
- **B.** 2.00%
- **C.** 3.85%
- **D.** 96.15%

---

### Question 7/18

According to the worksheet, what happens to MAPE if a student's actual mark y_i is zero?

- **A.** MAPE becomes exactly zero
- **B.** MAPE automatically switches to using the predicted mark instead
- **C.** MAPE becomes undefined, since it involves division by y_i
- **D.** MAPE is simply ignored for that student

---

### Question 8/18

How does MSE modify the individual error e_i = y_i - \hat{y}_i before averaging?

- **A.** It takes the absolute value, |e_i|
- **B.** It divides the error by y_i
- **C.** It leaves the error unchanged
- **D.** It squares the error, e_i^2

---

### Question 9/18

For the NST data, MSE = 8.2. What is the unit of this value, and why is this considered a limitation of MSE?

- **A.** Marks squared, because the error was squared before averaging
- **B.** Marks, because MSE is always in the same unit as the target
- **C.** Percentage, because MSE is a relative measure
- **D.** Unitless, because squaring removes the unit

---

### Question 10/18

In the Adjusted R^2 formula, what does p represent?

- **A.** The number of input features, excluding the intercept
- **B.** The number of students being evaluated
- **C.** The predicted mark for a student
- **D.** The percentage error of the model

---

### Question 11/18

Two models predict marks for students F (actual = 30) and G (actual = 90). Model X predicts 25 and 85; Model Y predicts 28 and 82. Both models have the same MAE of 5.0, but Model Y has a lower MAPE than Model X. What does this tell us?

- **A.** MAE and MAPE must always agree, so one of the calculations is wrong
- **B.** Model Y made smaller absolute errors than Model X on both students
- **C.** MAE is always a more reliable metric than MAPE
- **D.** MAPE weighs each error relative to the actual mark, so Model X's larger relative miss on the lower-scoring student F costs it more under MAPE even though the absolute errors average out the same

---

### Question 12/18

Consider two possible errors: Student X has an error of 2 marks, Student Y has an error of 5 marks. Under MAE, Student Y's mistake counts as 2.5 times worse than Student X's. Under MSE (before averaging), how many times worse is Student Y's squared error than Student X's squared error?

- **A.** 2.5 times
- **B.** 6.25 times
- **C.** 5 times
- **D.** 25 times

---

### Question 13/18

A regression model is evaluated on a small class where the Total Sum of Squares (TSS) is 500 and the Residual Sum of Squares (RSS) is 150. What is R^2 for this model?

- **A.** 0.70
- **B.** 0.30
- **C.** 0.35
- **D.** 3.33

---

### Question 14/18

A team adds a new input feature to their regression model - the last digit of each student's roll number. This feature has no real relationship with marks. According to the worksheet, what typically happens to R^2 after adding this feature?

- **A.** R^2 always decreases sharply, because irrelevant features actively harm the model
- **B.** R^2 stays exactly the same, because irrelevant features are automatically excluded
- **C.** R^2 usually stays the same or increases slightly, because the feature may fit accidental noise and reduce RSS a little
- **D.** R^2 becomes undefined, because irrelevant features break the formula

---

### Question 15/18

A model is evaluated on n=50 students using p=4 features, achieving R^2 = 0.85. What is the Adjusted R^2? (Round to 4 decimal places.)

- **A.** 0.8500
- **B.** 0.8367
- **C.** 0.8200
- **D.** 0.7500

---

### Question 16/18

A model's errors for three students are 3, 1, and 1 marks. A fourth student is added whose error is 15 marks (an outlier). By what factor does MAE increase, and by what factor does MSE increase?

- **A.** MAE increases about 16.1 times; MSE increases 3 times
- **B.** MAE increases 5 times; MSE increases 59 times
- **C.** MAE increases 3 times; MSE increases about 16.1 times
- **D.** Both MAE and MSE increase by the same factor, since they measure the same thing

---

### Question 17/18

A model achieves R^2=0.88 on a dataset where the Total Sum of Squares (TSS) is 2500. What is the Residual Sum of Squares (RSS)?

- **A.** 300
- **B.** 2200
- **C.** 220
- **D.** 2800

---

### Question 18/18

A model predicts marks reasonably well overall: its MAE is a modest 3 marks and its RMSE is close to that, showing no extreme outliers. However, most of this model's errors happen to fall on students who scored very low (under 10 marks), while high-scoring students are predicted almost perfectly. Which metric would most clearly expose that these errors are concentrated among low-scoring students, and why?

- **A.** Adjusted R^2, because it accounts for the number of features used
- **B.** MAPE, because it divides each error by the actual mark, so the same absolute error becomes a much larger percentage for low-scoring students
- **C.** MSE, because squaring always reveals which students are low-scoring
- **D.** RMSE, because it is expressed in the same unit as the marks

---

## Topics covered

**Syllabus unit:** 2.4 Regression Metrics — MAE, MSE, RMSE, MAPE, R² & Adjusted R²

- Why evaluation metrics are needed, Q1
- MAE: formula, computation, why absolute values, Q2, Q3, Q4
- APE and MAPE: formula, computation, undefined when y = 0, relative weighting, Q5, Q6, Q7, Q11, Q18
- MSE: squaring errors, squared units, sensitivity to outliers, Q8, Q9, Q12, Q16
- R² from TSS and RSS, and RSS from R², Q13, Q17
- R² never falls when an irrelevant feature is added, Q14
- Adjusted R²: meaning of p and computing it, Q10, Q15
