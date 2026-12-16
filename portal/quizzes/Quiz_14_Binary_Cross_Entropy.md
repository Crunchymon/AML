# Binary Cross-Entropy, Multiclass Classification, OvR (One-vs-Rest), Multinomial  ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 01 Oct 2026
- **Questions:** 8
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/wtnxqvjbbtfl
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Binary Cross-Entropy

---

## Questions

### Question 1/8

For a single observation, the loss formula unfolds into only one active term depending on the actual label. What is the loss when y = 1, and what is it when y = 0?

- **A.** When y = 1: loss = -\ln(p); when y = 0: loss = -\ln(1-p)
- **B.** When y = 1: loss = p; when y = 0: loss = 1-p, with no logarithm involved
- **C.** The loss is always -\ln(p), regardless of the actual label
- **D.** The loss is always zero unless the prediction is exactly wrong

---

### Question 2/8

What is the compact formula for the probability assigned to the observed label of row i, combining both the <inlineMath>y_i=1</inlineMath> and <inlineMath>y_i=0</inlineMath> cases?

- **A.** p_i + (1-p_i)
- **B.** p_i - (1-p_i)
- **C.** p_i \times (1-p_i)
- **D.** p_i^{y_i} (1-p_i)^{1-y_i}

---

### Question 3/8

How should Binary Cross-Entropy (Log Loss) be understood in relation to Maximum Likelihood Estimation?

- **A.** It is an arbitrary penalty unrelated to any probability model
- **B.** It is the negative log-likelihood of the Bernoulli model used for binary classification
- **C.** It is only used when the Normal distribution is assumed
- **D.** It is a completely separate objective that has nothing to do with likelihood

---

### Question 4/8

How do L2 (Ridge), L1 (Lasso), and Elastic Net regularization differ in their main effect on coefficients?

- **A.** L2 shrinks coefficients toward zero but usually does not make them exactly zero; L1 can force some coefficients exactly to zero; Elastic Net combines both to balance sparsity and smooth shrinkage
- **B.** L2 always forces coefficients exactly to zero, while L1 never does
- **C.** All three methods produce mathematically identical coefficient values
- **D.** Elastic Net is only usable when there is exactly one feature in the model

---

### Question 5/8

For L2 regularization, the derivative of the penalty term <inlineMath>\lambda\beta_j^2</inlineMath> is <inlineMath>2\lambda\beta_j</inlineMath>, so the regularized gradient becomes <inlineMath>\text{BCE gradient} + 2\lambda\beta_j</inlineMath>. What effect does this extra term have during training?

- **A.** It has no effect on the coefficient values at all
- **B.** It pushes every coefficient toward the same fixed positive value
- **C.** It only affects the intercept \beta_0, never the feature coefficients
- **D.** It pulls \beta_j toward zero, with a stronger pull for larger coefficients, which is why L2 regularization shrinks coefficients smoothly

---

### Question 6/8

When deriving the gradient of the one-row loss with respect to z, the chain rule gives <inlineMath>\frac{d\ell}{dz} = \frac{d\ell}{dp}\cdot\frac{dp}{dz} = \frac{(p-y)}{p(1-p)}\times p(1-p)</inlineMath>. What is the key simplification that results from this cancellation?

- **A.** The result simplifies to \frac{d\ell}{dz} = 0 for every observation
- **B.** The result simplifies to \frac{d\ell}{dz} = p - y, meaning the model's probability error appears directly as the gradient signal
- **C.** The result simplifies to \frac{d\ell}{dz} = p(1-p), independent of y
- **D.** The result simplifies to \frac{d\ell}{dz} = y, independent of p

---

### Question 7/8

For an actual positive case (y = 1), the loss at p = 0.90 is about 0.105, while the loss at p = 0.10 is about 2.303 (since <inlineMath>-\ln(0.10) \approx 2.303</inlineMath>). Why is the second loss so much larger?

- **A.** Because the model was confidently wrong: it assigned a low probability to the class that actually occurred, and the logarithm makes confident wrong predictions very expensive
- **B.** Because p = 0.10 is mathematically impossible and always produces an error
- **C.** Because the loss formula is different when p is below 0.50
- **D.** Because y = 1 always produces a fixed loss of 2.303 regardless of p

---

### Question 8/8

If the regularization strength <inlineMath>\lambda</inlineMath> becomes very large in Regularized Logistic Regression, what will the model prioritize, and what is the risk?

- **A.** The model will prioritize fitting the training data perfectly, risking overfitting
- **B.** The model will prioritize keeping coefficients small over fitting the data, which risks underfitting
- **C.** The model will ignore the BCE term completely and produce undefined predictions
- **D.** The model becomes immune to both overfitting and underfitting at any value of \lambda

---

## Topics covered

**Syllabus unit:** 5.2 MLE, Binary Cross-Entropy & Regularized Logistic Regression

- Per-row BCE loss for y = 1 and y = 0, and why confident wrong predictions cost most, Q1, Q7
- Compact Bernoulli probability p^y (1 − p)^(1−y), Q2
- BCE as the negative log-likelihood of the Bernoulli model, Q3
- L1 vs L2 vs Elastic Net effects on coefficients, Q4
- L2 gradient term 2λβ pulls coefficients toward zero; very large λ underfits, Q5, Q8
- Gradient simplification dℓ/dz = p − y, Q6
