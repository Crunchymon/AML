# Classification Models, Logistic Regression, Decision boundary, Sigmoid Function, ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 29 Sep 2026
- **Questions:** 28
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/nm1jcs22370w
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Logistic Regression, Decision boundary, Sigmoid Function, Logit Transformation, Maximum Likelihood Estimation

---

## Questions

### Question 1/28

A linear model produces an unrestricted score such as <inlineMath>z=\beta_0+\beta_1x_1+\beta_2x_2</inlineMath>. Why can this raw value not be used directly as a probability?

- **A.** Because z is always exactly equal to 0.5
- **B.** Because z can be any real number (e.g. -0.40 or 1.30), while a valid probability must stay between 0 and 1
- **C.** Because z can only take integer values
- **D.** Because z always equals the target label exactly

---

### Question 2/28

In the score <inlineMath>z = \beta_0 + \beta_1 x_1 + \beta_2 x_2</inlineMath>, what role does <inlineMath>\beta_0</inlineMath> play?

- **A.** It represents the probability of the positive class
- **B.** It is the learning rate used during gradient descent
- **C.** It tells us how the score changes when x_1 increases by one unit
- **D.** It is the intercept, which shifts the boundary without depending on any feature

---

### Question 3/28

What is the formula for the sigmoid function used to convert the score z into a probability p?

- **A.** p = z^2
- **B.** p = \sigma(z) = \frac{1}{1+\exp(-z)}
- **C.** p = \beta_0 + \beta_1 x_1 + \beta_2 x_2
- **D.** p = \ln\left(\frac{p}{1-p}\right)

---

### Question 4/28

What is true about the relationship between the score z and the sigmoid output p?

- **A.** The sigmoid is decreasing, so a larger z always produces a smaller p
- **B.** The relationship between z and p is completely random
- **C.** p only depends on whether z is an integer or not
- **D.** The sigmoid is increasing, so a larger z always produces a larger p, and p approaches 1 as z becomes very large while approaching 0 as z becomes very negative

---

### Question 5/28

After the sigmoid produces a probability p, how is the final class label ŷ typically decided?

- **A.** Predict \hat{y} = 1 when p \geq t, otherwise predict \hat{y} = 0, where the common default threshold is t = 0.5
- **B.** Predict \hat{y} = 1 only when p is exactly equal to 1
- **C.** The class label is always chosen randomly regardless of p
- **D.** The threshold must always be set to 0, never to any other value

---

### Question 6/28

For a probability p, how are the odds of class 1 defined?

- **A.** odds = p \times (1-p)
- **B.** odds = \dfrac{p}{1-p}
- **C.** odds = p + (1-p)
- **D.** odds = 1 - p

---

### Question 7/28

In the distinction between probability and likelihood, what is fixed and what changes in each type of question?

- **A.** In a probability question, the model/parameter is fixed and the possible outcome changes; in a likelihood question, the observed data is fixed and the model/parameter changes
- **B.** In both probability and likelihood questions, the observed data changes while the parameter stays fixed
- **C.** In both probability and likelihood questions, the parameter changes while the observed data stays fixed
- **D.** Probability questions always require more data than likelihood questions

---

### Question 8/28

What is the main idea behind Maximum Likelihood Estimation (MLE)?

- **A.** Choose model parameters randomly and average the results over many trials
- **B.** Choose the parameter values that make the observed data as likely as possible
- **C.** Choose the parameter values that minimize the number of observations needed
- **D.** Choose parameters that always equal zero to keep the model simple

---

### Question 9/28

How are odds defined in terms of a probability P that an event happens?

- **A.** odds = P + (1-P)
- **B.** odds = P \times (1-P)
- **C.** odds = \dfrac{P}{1-P}
- **D.** odds = 1 - P

---

### Question 10/28

Why is taking the natural log of odds (producing log-odds, or the logit) useful for building a linear model?

- **A.** Log-odds are always exactly equal to the probability P
- **B.** Log-odds are restricted to the range 0 to 1, just like probability
- **C.** Log-odds can only take positive values, simplifying the model
- **D.** Odds range from 0 to positive infinity, but log-odds can range from negative infinity to positive infinity, matching the range of a linear equation

---

### Question 11/28

Starting from the sigmoid <inlineMath>P = 1/(1+e^{-z})</inlineMath> and solving for z, what central interpretation results?

- **A.** z = \log\left[\dfrac{P}{1-P}\right], meaning Logistic Regression is linear in the log-odds, not linear in the probability itself
- **B.** z = P^2, meaning Logistic Regression is linear in the squared probability
- **C.** z = 1 - P, meaning the score directly equals one minus the probability
- **D.** z has no algebraic relationship to P

---

### Question 12/28

If the coefficient <inlineMath>\beta_j</inlineMath> is positive, what happens to the log-odds of the positive class as feature <inlineMath>x_j</inlineMath> increases, holding other features fixed?

- **A.** The log-odds always decrease
- **B.** The log-odds increase
- **C.** The log-odds remain exactly unchanged
- **D.** The log-odds become undefined

---

### Question 13/28

What does the 'binary target' condition for binary Logistic Regression require, and why does it matter?

- **A.** The outcome must be a continuous numerical value, since probabilities must be continuous
- **B.** The outcome must have at least three classes, or the sigmoid cannot be applied
- **C.** The outcome must have exactly two classes (0 and 1), because the Bernoulli likelihood and sigmoid probability are designed for two-class problems
- **D.** The outcome must always be labeled with words rather than numbers

---

### Question 14/28

Why does the 'independent observations' assumption matter for Logistic Regression?

- **A.** Because the sigmoid function only works when rows are grouped together
- **B.** Because independence is required before computing any log-odds at all
- **C.** Because dependent rows always produce exactly the same predicted probability
- **D.** Because likelihood multiplication assumes observations give separate evidence; repeated users, grouped data, or time-ordered data may violate this

---

### Question 15/28

How can polynomial features create a curved decision boundary while Logistic Regression remains, in a technical sense, a linear model?

- **A.** The sigmoid is applied to a linear combination of the chosen features (which may include terms like x_1^2), so the model stays linear in the transformed features even though the boundary looks curved in the original feature space
- **B.** Polynomial features replace the sigmoid function entirely with a new nonlinear function
- **C.** Polynomial features are only used in Linear Regression, never in Logistic Regression
- **D.** The decision boundary can never be curved, regardless of which features are added

---

### Question 16/28

Does the 'linearity assumption' in Logistic Regression require that probability change linearly with x?

- **A.** Yes, probability must always increase in a perfectly straight line as x increases
- **B.** Yes, and this cannot be worked around under any circumstances
- **C.** No, because Logistic Regression does not use probability or log-odds at all
- **D.** No — the assumption is that the log-odds should be represented as a linear combination of the chosen features, not that probability itself changes linearly with x

---

### Question 17/28

What is the Regularized Logistic Regression loss when L2 regularization is applied to the ordinary Binary Cross-Entropy (BCE)?

- **A.** \text{Regularized loss} = BCE + \lambda\sum_j \beta_j^2
- **B.** \text{Regularized loss} = BCE - \lambda\sum_j \beta_j^2
- **C.** \text{Regularized loss} = BCE \times \lambda\sum_j |\beta_j|
- **D.** \text{Regularized loss} = \lambda alone, with BCE removed

---

### Question 18/28

Using the temporary score <inlineMath>z = -8 + 0.7(\text{CGPA}) + 0.04(\text{Aptitude})</inlineMath>, what is z for a student with CGPA = 8.0 and Aptitude = 75?

- **A.** z = -1.60
- **B.** z = 0.60
- **C.** z = 8.00
- **D.** z = -8.00

---

### Question 19/28

For four observations with actual-class probabilities [0.80, 0.70, 0.70, 0.80] assigned by Model A, what is the likelihood of Model A, assuming independence given the features?

- **A.** 0.80 + 0.70 + 0.70 + 0.80 = 3.00
- **B.** 0.80 - 0.70 - 0.70 - 0.80 = -1.40
- **C.** (0.80+0.70+0.70+0.80)/4 = 0.75
- **D.** 0.80 \times 0.70 \times 0.70 \times 0.80 = 0.3136

---

### Question 20/28

For four students with observed-label probabilities 0.80, 0.70, 0.60, and 0.90, what is the likelihood of the dataset, assuming independence?

- **A.** 0.80+0.70+0.60+0.90=3.00
- **B.** (0.80+0.70+0.60+0.90)/4=0.75
- **C.** 0.80\times0.70\times0.60\times0.90=0.3024
- **D.** 0.80-0.70-0.60-0.90=-1.40

---

### Question 21/28

Differentiating the Normal log-likelihood with respect to <inlineMath>\mu</inlineMath> and setting <inlineMath>\sum(x_i-\mu)=0</inlineMath> leads to which result for the MLE of <inlineMath>\mu</inlineMath>?

- **A.** \hat{\mu} = \sum x_i, with no division by n
- **B.** \hat{\mu} = (\sum x_i)/n, the sample mean
- **C.** \hat{\mu} = n / \sum x_i
- **D.** \hat{\mu} cannot be determined from this derivation

---

### Question 22/28

According to the practical guideline for the 'enough data' condition in Logistic Regression, what rough rule of thumb is suggested for the smaller (rare) class?

- **A.** The rare class must contain at least 50% of all observations
- **B.** There is no minimum number of examples needed in the rare class
- **C.** A rough guideline is at least about 10 events in the rare class per feature used in the model
- **D.** The rare class must have exactly the same number of examples as the majority class

---

### Question 23/28

For one observation with <inlineMath>x_1=2</inlineMath>, <inlineMath>x_2=1</inlineMath>, <inlineMath>y=1</inlineMath>, predicted <inlineMath>p=0.40</inlineMath>, and learning rate <inlineMath>\eta=0.10</inlineMath>, with current coefficient <inlineMath>\beta_1=0.30</inlineMath>, what is the updated value of <inlineMath>\beta_1</inlineMath> using <inlineMath>d\ell/d\beta_1=(p-y)x_1</inlineMath>?

- **A.** \beta_1 = 0.30 - 0.10(-0.60) = 0.36
- **B.** \beta_1 = 0.30 + 0.10(-1.20) = 0.18
- **C.** \beta_1 = 0.30 - 0.10(-1.20) = 0.42
- **D.** \beta_1 = 0.30 - 0.10(0.60) = 0.24

---

### Question 24/28

In Binary Logistic Regression, compared to Linear Regression's 'change in predicted target' interpretation, how should a coefficient <inlineMath>\beta_j</inlineMath> be interpreted?

- **A.** \beta_j represents the exact predicted probability of class 1
- **B.** \beta_j has no interpretable meaning in Logistic Regression
- **C.** \beta_j represents the change in the misclassification count
- **D.** \beta_j represents the change in log-odds for a one-unit increase in x_j, holding other features fixed; equivalently, a one-unit increase in x_j multiplies the odds by \exp(\beta_j)

---

### Question 25/28

In a dataset, CGPA and CGPA_copy are almost identical columns. Which Logistic Regression assumption or condition does this situation raise a concern about, and what is the consequence?

- **A.** The binary target condition, because CGPA_copy changes the number of classes in the outcome
- **B.** The independent observations condition, because CGPA_copy makes different rows dependent on each other
- **C.** The 'enough data' condition, because CGPA_copy reduces the number of available training examples
- **D.** No severe multicollinearity, because features that are almost duplicates of each other make coefficients unstable and hard to interpret, even though predictions may still work

---

### Question 26/28

A Logistic Regression model uses the score <inlineMath>z = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \beta_3 x_1^2 + \beta_4 x_2^2</inlineMath>. Is this still Logistic Regression, and will its decision boundary necessarily be a straight line in the original <inlineMath>x_1, x_2</inlineMath> space?

- **A.** It is not Logistic Regression anymore, since squared terms are not allowed in the sigmoid
- **B.** It is still Logistic Regression, and the boundary must always remain a straight line regardless of the added terms
- **C.** It is still Logistic Regression, because the sigmoid is applied to a linear combination of the chosen features; the boundary can be curved in the original feature space because x_1^2 and x_2^2 are included
- **D.** It is still Logistic Regression, but adding squared terms always causes underfitting

---

### Question 27/28

Does applying the S-shaped sigmoid function make the two-feature Logistic Regression decision boundary itself curved?

- **A.** Yes, the sigmoid always bends the boundary into a curve
- **B.** No , with the original features, the boundary where p = 0.5 is still exactly z = 0, a linear line; the sigmoid changes the probability scale, not the shape of the boundary
- **C.** Yes, but only when the threshold is set below 0.5
- **D.** The boundary shape depends entirely on the learning rate, not on the sigmoid

---

### Question 28/28

If the classes in a dataset are perfectly separable, what can happen to the Logistic Regression coefficients during Maximum Likelihood Estimation, and how can this problem be addressed?

- **A.** The coefficients are guaranteed to stay small and stable without any intervention
- **B.** The coefficients immediately become exactly zero for every feature
- **C.** The coefficients can keep growing without bound; regularization prevents this extreme behavior and improves stability
- **D.** The sigmoid function stops working entirely, and no probability can be computed

---

## Topics covered

**Syllabus units:** 5.1 Logistic Regression — Sigmoid, Log-Odds & Decision Boundary; 5.2 MLE, Binary Cross-Entropy & Regularized Logistic Regression

- Why a raw linear score can't be a probability; the intercept's role, Q1, Q2
- Sigmoid formula, monotonicity and the threshold rule, Q3, Q4, Q5
- Odds, log-odds (logit) and solving the sigmoid for z, Q6, Q9, Q10, Q11
- Coefficient sign and interpretation as change in log-odds, Q12, Q24
- Assumptions: binary target, independent observations, linearity in log-odds, enough data, no multicollinearity, Q13, Q14, Q16, Q22, Q25
- Polynomial features give curved boundaries while the model stays linear; the plain boundary stays straight, Q15, Q26, Q27
- Computing the score z for a student, Q18
- Probability vs likelihood and the idea of MLE, Q7, Q8
- Likelihood of a dataset as a product of probabilities, Q19, Q20
- MLE of a Normal mean, Q21
- One gradient-descent update of a coefficient, Q23
- L2-regularized BCE loss, Q17
- Perfect separation makes coefficients diverge; regularization fixes it, Q28
