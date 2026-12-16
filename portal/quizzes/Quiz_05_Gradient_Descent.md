# Gradient Descent, Optimization, Gradient, Batch Gradient Descent, Learning Rate, ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 01 Sep 2026
- **Questions:** 35
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/bbsd5x65boa3
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Optimization, Batch Gradient Descent, Learning Rate, Epochs, Stochastic Gradient Descent, Mini-batch Gradient Descent

---

## Questions

### Question 1/35

The learning rate α is a hyperparameter. Which dataset should be used to evaluate and select the best α?

- **A.** The training set
- **B.** The test set
- **C.** A held-out validation set
- **D.** Any random sample from the test set

---

### Question 2/35

Consider the following linear regression dataset: <inlineMath>(1,2)</inlineMath>, <inlineMath>(2,4)</inlineMath>, <inlineMath>(3,6)</inlineMath>, and <inlineMath>(4,8)</inlineMath>. Assume the initial parameters are <inlineMath>\theta_0 = 0</inlineMath> and <inlineMath>\theta_1 = 0</inlineMath>, the learning rate is <inlineMath>\alpha = 0.1</inlineMath>, and the mini-batch size is <inlineMath>b = 2</inlineMath>. The shuffled order of the samples is <inlineMath>\{\text{Sample }2,\ \text{Sample }4\}</inlineMath> followed by <inlineMath>\{\text{Sample }1,\ \text{Sample }3\}</inlineMath>. After computing the average gradient for the first mini-batch, perform one Mini-Batch Gradient Descent update. What are the updated parameter values after Mini-Batch 1? Express your answer as <inlineMath>(\theta_0,\theta_1)</inlineMath>.

- **A.** (0.6, 2.0)
- **B.** (0.5, 1.5)
- **C.** (0.400, 0.800)
- **D.** (0.840, 2.560)

---

### Question 3/35

For m = 1000 and batch size b = 100, how many parameter updates occur in one Mini-Batch GD epoch?

- **A.** 1000
- **B.** 100
- **C.** 10
- **D.** 1

---

### Question 4/35

What exactly does SGD randomize at each iteration?

- **A.** The values of the model parameters \theta
- **B.** The learning rate \alpha
- **C.** The index i_t of the training sample used to estimate the gradient
- **D.** The loss function itself

---

### Question 5/35

Why must the dataset be shuffled at the start of every SGD epoch?

- **A.** Shuffling speeds up matrix multiplication
- **B.** Without shuffling, consecutive updates may follow the dataset's inherent ordering pattern instead of the true learning signal
- **C.** Shuffling reduces the number of updates required per epoch
- **D.** Shuffling converts SGD into Mini-Batch GD

---

### Question 6/35

Consider the following linear regression dataset: <inlineMath>(1,2)</inlineMath>, <inlineMath>(2,4)</inlineMath>, <inlineMath>(3,6)</inlineMath>, and <inlineMath>(4,8)</inlineMath>. Assume the initial parameters are <inlineMath>\theta_0 = 0</inlineMath> and <inlineMath>\theta_1 = 0</inlineMath>, and the learning rate is <inlineMath>\alpha = 0.1</inlineMath>. Using Batch Gradient Descent, compute the average gradient over the entire dataset after one epoch. Express your answer as <inlineMath>\left(\mathrm{grad}_{\theta_0}, \mathrm{grad}_{\theta_1}\right)</inlineMath>.

- **A.** (-5, -15)
- **B.** (-2, -8)
- **C.** (-20, -60)
- **D.** (-8, -32)

---

### Question 7/35

Consider the following linear regression dataset: <inlineMath>(1,2)</inlineMath>, <inlineMath>(2,4)</inlineMath>, <inlineMath>(3,6)</inlineMath>, and <inlineMath>(4,8)</inlineMath>. Assume the initial parameters are <inlineMath>\theta_0 = 0</inlineMath> and <inlineMath>\theta_1 = 0</inlineMath>, and the learning rate is <inlineMath>\alpha = 0.1</inlineMath>. After computing the average gradient over the entire dataset using Batch Gradient Descent, perform the parameter update for one epoch. What are the updated parameter values? Express your answer as <inlineMath>(\theta_0,\theta_1)</inlineMath>.

- **A.** \theta = (0.5, 1.5)
- **B.** \theta = (0.5, 0.5)
- **C.** \theta = (-0.5, -1.5)
- **D.** \theta = (5, 15)

---

### Question 8/35

Consider the following linear regression dataset: <inlineMath>(1,2)</inlineMath>, <inlineMath>(2,4)</inlineMath>, <inlineMath>(3,6)</inlineMath>, and <inlineMath>(4,8)</inlineMath>. Assume the initial parameters are <inlineMath>\theta_0 = 0</inlineMath> and <inlineMath>\theta_1 = 0</inlineMath>, and the learning rate is <inlineMath>\alpha = 0.1</inlineMath>. During one epoch of Stochastic Gradient Descent (SGD), the shuffled visiting order is <inlineMath>\{\text{Sample }2,\ \text{Sample }4,\ \text{Sample }1,\ \text{Sample }3\}</inlineMath>. What are the updated parameter values immediately after the first SGD update using <inlineMath>\text{Sample }2</inlineMath>? Express your answer as <inlineMath>(\theta_0,\theta_1)</inlineMath>.

- **A.** (0.400, 0.800)
- **B.** (0.5, 1.5)
- **C.** (-4.000, -8.000)
- **D.** (0.840, 2.560)

---

### Question 9/35

A student claims: 'The loss must decrease after every single SGD update.' Which correction applies?

- **A.** This claim is correct
- **B.** The full training loss can temporarily increase after a noisy update; the important trend is the decrease over many updates, not every single step
- **C.** Loss only decreases in BGD, never in SGD
- **D.** Loss is undefined for SGD

---

### Question 10/35

Why are batch sizes like 32, 64, or 128 commonly preferred over very small sizes such as 1 or 2 in deep learning?

- **A.** They are mathematically required for gradient descent to converge
- **B.** Powers of two fit efficiently into GPU parallel architectures, improving hardware utilization  the underlying math does not require them
- **C.** They guarantee zero sampling noise
- **D.** They reduce the required number of epochs to exactly one

---

### Question 11/35

If the mini-batch size b = 1, Mini-Batch GD becomes mathematically identical to:

- **A.** Batch GD
- **B.** SGD, since an update occurs after every single sample
- **C.** Neither, because mini-batch always averages more than one sample
- **D.** A hybrid method distinct from both

---

### Question 12/35

According to the worksheet, why is the SGD gradient estimator described as 'unbiased'?

- **A.** It always points exactly toward the minimum
- **B.** Its average direction over many random sample choices equals the full-gradient direction \nabla J(\theta), even though any single draw can be far from that average
- **C.** It never changes value between iterations
- **D.** It equals zero on average

---

### Question 13/35

In non-convex optimization (e.g., neural networks), why can SGD's noise sometimes be beneficial?

- **A.** It guarantees convergence to the global minimum
- **B.** It can help the optimizer bounce out of shallow local minima or flat/saddle regions
- **C.** It eliminates the need to choose a learning rate
- **D.** It reduces the number of model parameters

---

### Question 14/35

How does SGD's per-step update differ from vanilla gradient descent's, and what is the main consequence?

- **A.** SGD uses the gradient from just one training example per step, which is noisier but much cheaper, letting it take many more updates in the same time
- **B.** SGD uses a larger dataset than vanilla GD, making it slower but more accurate
- **C.** SGD never updates the parameters, only vanilla GD does
- **D.** SGD is identical to vanilla GD but uses a different loss function

---

### Question 15/35

Identity 2 states that the derivative of <inlineMath>a^{T}w</inlineMath> with respect to <inlineMath>w</inlineMath> equals <inlineMath>a</inlineMath>. In the expanded loss function, the linear term is <inlineMath>-2y^{T}Xw</inlineMath>. What is the derivative of this term with respect to <inlineMath>w</inlineMath>?

- **A.** -2 * X^T * y
- **B.** -2 * y^T * X
- **C.** 2 * X^T * X * w
- **D.** The zero vector

---

### Question 16/35

After differentiating the expanded loss function and setting the gradient equal to zero, which equation is obtained?

- **A.** X * w = y
- **B.** X^{T}Xw=X^{T}y
- **C.** w = X^T * y
- **D.** X^T * w = y^T * X

---

### Question 17/35

A dataset has <inlineMath>p=100</inlineMath> features. The closed-form OLS solution requires inverting the matrix <inlineMath>X^{T}X</inlineMath>. Approximately how many operations does this inversion require?

- **A.** 100 (linear in p)
- **B.** 10,000 (approximately p squared)
- **C.** 1,000,000 (approximately p cubed)
- **D.** 100,000,000 (approximately p to the fourth power)

---

### Question 18/35

In the Batch Gradient Descent update step, how are the multiple parameters in θ updated?

- **A.** Sequentially, using the newly updated parameters to compute gradients for the rest
- **B.** Simultaneously, using partial derivatives computed from the old parameter values
- **C.** Randomly, updating one parameter per epoch
- **D.** Only if their specific partial derivative is strictly positive

---

### Question 19/35

Which NumPy expression correctly represents the matrix-vector multiplication for computing predictions ŷ = Xθ?

- **A.** `X @ theta`
- **B.** `theta @ X.T`
- **C.** `X.T @ theta`
- **D.** `X * theta`

---

### Question 20/35

A recommendation model is trained on 500GB of user-item logs that cannot fit entirely in RAM. Which BGD limitation does this scenario primarily illustrate?

- **A.** Slow feedback
- **B.** Memory and I/O pressure
- **C.** Redundant work
- **D.** High cost per update from large d

---

### Question 21/35

A fraud detection system must adapt immediately to new incoming transactions. Which BGD limitation is most relevant here?

- **A.** Slow feedback
- **B.** Memory and I/O pressure
- **C.** Redundant work
- **D.** Deterministic path

---

### Question 22/35

A dataset contains 10 million nearly identical ad impressions. Which BGD limitation does this scenario create?

- **A.** Slow feedback
- **B.** Memory and I/O pressure
- **C.** Redundant work
- **D.** High cost per update

---

### Question 23/35

Consider the following linear regression dataset: <inlineMath>(1,2)</inlineMath>, <inlineMath>(2,4)</inlineMath>, <inlineMath>(3,6)</inlineMath>, and <inlineMath>(4,8)</inlineMath>. Assume the initial parameters are <inlineMath>\theta_0 = 0</inlineMath> and <inlineMath>\theta_1 = 0</inlineMath>, and the learning rate is <inlineMath>\alpha = 0.1</inlineMath>. During one epoch of Stochastic Gradient Descent (SGD), the shuffled visiting order is <inlineMath>\{\text{Sample }2,\ \text{Sample }4,\ \text{Sample }1,\ \text{Sample }3\}</inlineMath>. After Step 3, the parameter values are <inlineMath>\theta = (0.700,\ 2.420)</inlineMath>. Step 4 uses <inlineMath>\text{Sample }3</inlineMath>, where <inlineMath>(x,y)=(3,6)</inlineMath>. What are the updated parameter values after completing Step 4? Express your answer as <inlineMath>(\theta_0,\theta_1)</inlineMath>.

- **A.** (0.504, 1.832)
- **B.** (0.700, 2.420)
- **C.** (1.960, 5.880)
- **D.** (0.840, 2.560)

---

### Question 24/35

Which implementation mistake silently turns an SGD implementation back into Batch GD?

- **A.** Forgetting to shuffle the dataset each epoch
- **B.** Accumulating gradients across the full sample loop and updating theta only once, after the loop ends
- **C.** Using a decreasing learning rate schedule
- **D.** Computing the prediction before the gradient

---

### Question 25/35

Which of these is a genuine LIMITATION of SGD specifically (not of Batch GD)?

- **A.** Requires a full-dataset scan before any update can occur
- **B.** High cost per update proportional to O(md)
- **C.** Iteration-level loss fluctuates rapidly, making a clean stopping criterion harder to define
- **D.** Cannot be used at all on large datasets

---

### Question 26/35

Consider the following linear regression dataset: <inlineMath>(1,2)</inlineMath>, <inlineMath>(2,4)</inlineMath>, <inlineMath>(3,6)</inlineMath>, and <inlineMath>(4,8)</inlineMath>. Assume the initial parameters are <inlineMath>\theta_0 = 0</inlineMath> and <inlineMath>\theta_1 = 0</inlineMath>, the learning rate is <inlineMath>\alpha = 0.1</inlineMath>, and the mini-batch size is <inlineMath>b = 2</inlineMath>. The shuffled order of the samples is <inlineMath>\{\text{Sample }2,\ \text{Sample }4,\ \text{Sample }1,\ \text{Sample }3\}</inlineMath>. After the first mini-batch update, the parameter values are <inlineMath>\theta = (0.6,\ 2.0)</inlineMath>. The second mini-batch consists of <inlineMath>\{\text{Sample }1,\ \text{Sample }3\}</inlineMath>. What are the updated parameter values after completing the Mini-Batch 2 update? Express your answer as <inlineMath>(\theta_0,\theta_1)</inlineMath>.

- **A.** (0.540, 1.880)
- **B.** (0.6, 2.0)
- **C.** (0.700, 2.420)
- **D.** (0.504, 1.832)

---

### Question 27/35

If the design matrix <inlineMath>X</inlineMath> has dimensions <inlineMath>n\times(p+1)</inlineMath>, what are the dimensions of the matrix <inlineMath>X^{T}X</inlineMath>?

- **A.** n x n
- **B.** (p+1) x n
- **C.** (p+1) x (p+1)
- **D.** n x (p+1)

---

### Question 28/35

For a full-rank convex quadratic loss like Mean Squared Error (MSE), Batch Gradient Descent with an appropriately chosen learning rate will converge to:

- **A.** A random local minimum that depends on initialization
- **B.** A global minimum, which is identical to the OLS solution
- **C.** A local maximum
- **D.** An infinite loss value over time

---

### Question 29/35

The proof that matrix inversion takes O(p^3) time uses Gauss-Jordan elimination with three nested loops on the augmented matrix [A | I]. What does each loop iterate over?

- **A.** Outer: rows (n iterations), Middle: columns (p iterations), Inner: features (p iterations)
- **B.** Outer: columns for pivots (p iterations), Middle: rows to eliminate (p iterations), Inner: elements across the augmented row (~2p iterations)
- **C.** Outer: data points (n iterations), Middle: features (p iterations), Inner: parameters (p+1 iterations)
- **D.** Outer: elements of w (p+1 iterations), Middle: residuals (n iterations), Inner: loss function terms (3 iterations)

---

### Question 30/35

A dataset has <inlineMath>3</inlineMath> features: <inlineMath>x_1</inlineMath> (temperature in Celsius), <inlineMath>x_2</inlineMath> (temperature in Fahrenheit), and <inlineMath>x_3</inlineMath> (humidity). An engineer attempts to compute the OLS solution <inlineMath>w^{*}=(X^{T}X)^{-1}X^{T}y</inlineMath> but gets an error that the matrix cannot be inverted. What is the most likely cause?

- **A.** The dataset has too many rows (n is too large) for the inverse to be computed
- **B.** The humidity feature x3 contains negative values, making the matrix singular
- **C.** Features x1 and x2 are linearly dependent (x2 = 1.8*x1 + 32), causing multicollinearity and making X^T*X singular
- **D.** The intercept column of 1s was accidentally included twice in the design matrix

---

### Question 31/35

In the OLS derivation, when differentiating the quadratic term <inlineMath>w^{T}X^{T}Xw</inlineMath>, the identity for the derivative of a quadratic form requires the matrix to be symmetric. Why is <inlineMath>X^{T}X</inlineMath> always a symmetric matrix?

- **A.** Because X itself is always a square symmetric matrix
- **B.** Because the transpose of X^{T}X equals (X^{T}X)^{T}=X^{T}(X^{T})^{T}=X^{T}X, which is the same matrix.
- **C.** Because the column of 1s in X forces symmetry in the product
- **D.** Because the parameter vector w is always symmetric

---

### Question 32/35

Which of the following is the CORRECT order of steps in the complete OLS derivation for Multiple Linear Regression?

- **A.** Define residual vector -> Write prediction equation -> Expand loss -> Set gradient to zero -> Matrix form -> Derive identities -> Solve for w^*
- **B.** Write prediction equation \hat{y}=Xw → Convert to matrix form \hat{y}=Xw → Define residual vector e=y-Xw → Write total squared error E=e^{T}e → Expand loss function → Derive matrix calculus identities → Differentiate and set the gradient to zero \frac{\partial E}{\partial w}=0 → Solve for w^{*}=(X^{T}X)^{-1}X^{T}y.
- **C.** Derive identities -> Write prediction equation -> Define residual -> Solve for w^* -> Expand loss -> Set gradient to zero
- **D.** Convert to matrix form -> Solve for w^* -> Define residual -> Expand loss -> Derive identities -> Set gradient to zero

---

### Question 33/35

Which method offers the best overall balance of stability, update speed, and GPU/hardware efficiency for deep learning on large datasets?

- **A.** Batch GD
- **B.** Stochastic GD
- **C.** Mini-Batch GD
- **D.** All three are equivalent in this respect

---

### Question 34/35

What is the correct vectorized Batch Gradient Descent update rule for MSE loss defined as ^1/m ||Xθ - y||^2?

- **A.** `θ = θ - α * X^T(y - Xθ)`
- **B.** `θ = θ - α * ^2/m X^T(Xθ - y)`
- **C.** `θ = θ + α * ^1/m X(Xθ - y)`
- **D.** `θ = θ - α * (X^TX)^-1X^Ty`

---

### Question 35/35

In a dataset predicting scores, if attendance values are large (e.g., 70-100) and hours studied are small (e.g., 1-5), what happens during the first Batch Gradient Descent update?

- **A.** The hours coefficient changes more because small features have larger gradients
- **B.** The attendance coefficient updates much more because its larger numerical scale produces larger partial derivatives
- **C.** Both coefficients update by exactly the same amount because they share the learning rate α
- **D.** The bias term dominates, so neither feature coefficient updates

---

## Topics covered

**Syllabus units:** 2.3 Gradient Descent — Batch, Stochastic & Mini-batch; 2.2 Multiple Linear Regression — the Normal Equation

- Choosing the learning rate on a validation set, Q1
- Hand-computing gradients and parameter updates for BGD/SGD/mini-batch on a 4-point dataset, Q2, Q6, Q7, Q8, Q23, Q26
- Updates per epoch in mini-batch GD; b = 1 is SGD, Q3, Q11
- SGD: random sample index, shuffling each epoch, noisy loss, unbiased estimator, escaping shallow minima, Q4, Q5, Q9, Q12, Q13, Q14
- Batch sizes as powers of two for GPU efficiency; mini-batch as the best balance, Q10, Q33
- Simultaneous parameter updates and the vectorised BGD rule θ − α·(2/m)Xᵀ(Xθ − y), Q18, Q34
- Predictions as `X @ theta`, Q19
- BGD limitations: memory/I-O pressure, slow feedback, redundant work, Q20, Q21, Q22
- Implementation bug that turns SGD back into BGD; SGD-specific limitation (noisy stopping), Q24, Q25
- BGD on convex MSE converges to the OLS solution, Q28
- Effect of feature scale on the first BGD update, Q35
- Normal equation derivation: derivative identities, XᵀXw = Xᵀy, symmetry of XᵀX, step order, Q15, Q16, Q31, Q32
- Shape of XᵀX and the O(p³) cost of inverting it (Gauss–Jordan loops), Q17, Q27, Q29
- Singular XᵀX from linearly dependent features (°C and °F), Q30
