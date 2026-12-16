# Ensemble Models, Clustering, Ensemble methods, Ensemble Learning, Bagging, Rando ... - Revision

- **Subject:** AML Lab 1 - E
- **Type:** Lecture revision quiz
- **Date:** 29 Nov 2026
- **Questions:** 10
- **Original link:** https://my.newtonschool.co/course/ikkfgdbw9xj4/assessment/o77d0rfjr0gn
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=ikkfgdbw9xj4
- **Portal topic tags:** Boosting

---

## Questions

### Question 1/10

Gradient boosting for regression with squared error starts from a constant prediction equal to the mean of the targets. The four training targets are 4, 8, 12, 20. What are the residuals (actual minus current prediction) that the first tree is trained on?

- **A.** +7,\ +3,\ -1,\ -9
- **B.** -7,\ -3,\ +1,\ +9
- **C.** -4,\ 0,\ +4,\ +12
- **D.** -6,\ -2,\ +2,\ +10

---

### Question 2/10

A gradient-boosting regressor with squared error is fitted to six rows <inlineMath>(x, y)</inlineMath>: <inlineMath>(1,3), (2,5), (3,7), (4,9), (5,15), (6,21)</inlineMath>. The initial model predicts the mean of <inlineMath>y</inlineMath>. Tree 1 is a stump that splits at <inlineMath>x \le 4.5</inlineMath> and predicts the mean residual in each leaf. The learning rate is <inlineMath>\alpha = 0.4</inlineMath>. After adding Tree 1, what is the new residual of the row <inlineMath>x = 6</inlineMath>?

- **A.** 11.0
- **B.** 3.0
- **C.** 7.8
- **D.** 17.8

---

### Question 3/10

For one training row the actual value is <inlineMath>y = 10</inlineMath> and the current prediction is <inlineMath>F = 7</inlineMath>. Which triple gives the <b>negative gradient with respect to <inlineMath>F</inlineMath></b> of (i) <inlineMath>L = \tfrac12(y - F)^2</inlineMath>, (ii) <inlineMath>L = (y - F)^2</inlineMath>, (iii) <inlineMath>L = |y - F|</inlineMath>?

- **A.** 3,\ 6,\ 1
- **B.** 3,\ 6,\ 3
- **C.** 3,\ 3,\ 1
- **D.** -3,\ -6,\ -1

---

### Question 4/10

A binary-classification boosting model starts from the log-odds of the class counts. The training set has 12 rows: 9 positive and 3 negative. What are the starting score <inlineMath>F_0</inlineMath>, the starting probability, and the correction targets <inlineMath>y - p</inlineMath> for the first tree?

- **A.** F_0 \approx 1.10, p = 0.75; targets +0.25 (positive rows) and -0.75 (negative rows)
- **B.** F_0 = 0.75, p = 0.75; targets +0.25 (positive rows) and -0.75 (negative rows)
- **C.** F_0 \approx 1.10, p = 0.75; targets +0.75 (positive rows) and -0.25 (negative rows)
- **D.** F_0 \approx -1.10, p = 0.25; targets +0.75 (positive rows) and -0.25 (negative rows)

---

### Question 5/10

Consider these statements about gradient boosting.  
I. For <inlineMath>L = \tfrac12(y - F)^2</inlineMath>, the negative gradient with respect to <inlineMath>F</inlineMath> equals the residual <inlineMath>y - F</inlineMath>.  
II. For binary cross-entropy with <inlineMath>F</inlineMath> the log-odds score, the negative gradient with respect to <inlineMath>F</inlineMath> is <inlineMath>p - y</inlineMath>.  
III. In every round, all earlier trees are re-fitted so that their rules agree with the latest residuals.  
IV. On a training set with equal numbers of both classes, the starting log-odds score <inlineMath>F_0</inlineMath> equals <inlineMath>0</inlineMath>.Which statements are correct?

- **A.** III and IV only.
- **B.** I and II only.
- **C.** I and IV only.
- **D.** II and III only.

---

### Question 6/10

A binary-classification boosting model has <inlineMath>F_0 = 0.4</inlineMath>, learning rate <inlineMath>\alpha = 0.5</inlineMath> and three trees. For a new input the trees output the corrections <inlineMath>T_1(x) = 1.2</inlineMath>, <inlineMath>T_2(x) = 0.6</inlineMath> and <inlineMath>T_3(x) = -0.4</inlineMath>. What is the predicted probability of class 1?

- **A.** \approx 0.704
- **B.** \approx 0.858
- **C.** \approx 0.668
- **D.** \approx 0.750

---

### Question 7/10

A row has actual value <inlineMath>y = 50</inlineMath> and the initial prediction is <inlineMath>F_0 = 30</inlineMath>. In every round the new tree predicts this row's current residual exactly, and the learning rate is <inlineMath>\alpha = 0.25</inlineMath>. What are the prediction <inlineMath>F_3</inlineMath> after three rounds and the remaining residual?

- **A.** F_3 \approx 50.00; residual \approx 0.00
- **B.** F_3 \approx 45.00; residual \approx 5.00
- **C.** F_3 \approx 41.56; residual \approx 8.44
- **D.** F_3 \approx 35.00; residual \approx 15.00

---

### Question 8/10

A gradient-boosting regressor with squared error is fitted to six rows with <inlineMath>x = 1, 2, \dots, 6</inlineMath> and targets <inlineMath>y = 4, 6, 8, 16, 18, 26</inlineMath>. The initial prediction is the mean of <inlineMath>y</inlineMath>, and the learning rate is <inlineMath>\alpha = 0.5</inlineMath>. Tree 1 is a stump with the split <inlineMath>x \le 3.5</inlineMath>. Tree 2 is a stump with the split <inlineMath>x \le 5.5</inlineMath>. Each leaf predicts the mean of the residuals of the model it is fitted to. What is the prediction <inlineMath>F_2</inlineMath> at <inlineMath>x = 4</inlineMath>?

- **A.** 14.60
- **B.** 15.55
- **C.** 15.20
- **D.** 16.50

---

### Question 9/10

A binary-classification boosting model is fitted to four rows with labels <inlineMath>y = 1, 1, 1, 0</inlineMath>. The starting score is the log-odds of the class counts and the starting probability is <inlineMath>0.75</inlineMath>. Tree 1 groups rows 1-3 in one leaf and row 4 in another. Each leaf's correction is <inlineMath>\gamma = \dfrac{\sum (y - p)}{\sum p(1-p)}</inlineMath> and the learning rate is <inlineMath>\alpha = 0.5</inlineMath>. After the update, what correction target does row 4 receive for Tree 2?

- **A.** \approx -0.674
- **B.** \approx -0.052
- **C.** \approx -0.119
- **D.** \approx -0.289

---

### Question 10/10

In a classification boosting round, a tree leaf contains three rows with current probabilities <inlineMath>p = 0.8,\ 0.5,\ 0.2</inlineMath> and labels <inlineMath>y = 1,\ 1,\ 0</inlineMath>. The leaf's correction to the log-odds score is <inlineMath>\gamma = \dfrac{\sum (y - p)}{\sum p(1-p)}</inlineMath> and the learning rate is <inlineMath>\alpha = 0.5</inlineMath>. The row with <inlineMath>p = 0.5</inlineMath> currently has score <inlineMath>F = 0</inlineMath>. After the update, what is this row's new probability?

- **A.** \approx 0.939
- **B.** \approx 0.706
- **C.** \approx 0.608
- **D.** \approx 0.521

---

## Topics covered

**Syllabus unit:** 6.4 Boosting — Gradient Boosting

- Gradient boosting for regression: start from the mean, fit to residuals, Q1
- Hand-computing boosted predictions with a stump and a learning rate, Q2, Q8
- Negative gradients of squared, absolute and log loss, Q3
- Classification boosting: starting log-odds, starting probability and targets y − p, Q4, Q9
- True/false on boosting (residual = negative gradient, BCE gradient, earlier trees not refitted, F₀ = 0 for balanced classes), Q5
- Converting summed log-odds corrections to a probability, Q6
- Residual shrinking by (1 − α) each round, Q7
- Leaf value γ = Σ(y − p)/Σp(1 − p), Q10
