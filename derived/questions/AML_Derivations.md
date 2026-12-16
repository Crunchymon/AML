# AML: Derivations for the End Sem

The End Sem is a written paper and **derivations are one of its question types** ([[AML_Exam_Pattern_and_Chat_Material]]). This file has every derivation the course built in class or the faculty question bank ([[faculty/question_banks/AML_Practice_Subjective.pdf]]) asks for, written as an exam answer: state the setup, do the algebra, box the result, then give the one-line meaning.

In the paper, **Section F gives 3 derivations and you answer any 2** (5 marks each); only the first two you attempt are marked ([[faculty/syllabus/AML_End_Sem_Pattern_and_Syllabus]]). Be fluent in more than two so you can choose.

Practice questions per topic: [[derived/questions/AML_EndSem_Likely_Questions]]. Topic map: [[AML_Topic_Map]].

**Likelihood** (my estimate from the question bank, the worksheets and the past papers):
🔴 very likely · 🟠 likely · 🟢 possible

| # | Derivation | Topic | Likelihood |
|---|---|---|---|
| D1 | [[#D1. OLS slope and intercept (simple linear regression)\|OLS slope and intercept]] | 2.1 | 🔴 |
| D2 | [[#D2. Normal equation\|Normal equation]] | 2.2 | 🔴 |
| D3 | [[#D3. Gradient of MSE and the gradient-descent update\|Gradient of MSE]] | 2.3 | 🟠 |
| D4 | [[#D4. R², adjusted R² and RMSE ≥ MAE\|R², adjusted R², RMSE ≥ MAE]] | 2.4 | 🟠 |
| D5 | [[#D5. Bias–variance decomposition\|Bias–variance decomposition]] | 3.2 | 🔴 |
| D6 | [[#D6. Variance of a binary feature\|Variance of a binary feature]] | 3.3 | 🟢 |
| D7 | [[#D7. PCA: maximum variance gives an eigenvector\|PCA as an eigenvalue problem]] | 3.4 | 🔴 |
| D8 | [[#D8. Ridge regression: closed form\|Ridge closed form]] | 3.5 | 🔴 |
| D9 | [[#D9. Lasso: slope and why it reaches exactly zero\|Lasso slope and exact zeros]] | 3.5 | 🟠 |
| D10 | [[#D10. Differencing removes a linear trend\|Differencing removes a linear trend]] | 4.1 | 🟢 |
| D11 | [[#D11. Sigmoid identities and log-odds\|Sigmoid identities and log-odds]] | 5.1 | 🔴 |
| D12 | [[#D12. Maximum likelihood: coin and Normal mean\|MLE for a coin and a Normal mean]] | 5.2 | 🟠 |
| D13 | [[#D13. Binary cross-entropy from the likelihood, and its gradient\|BCE from likelihood, gradient (p − y)x]] | 5.2 | 🔴 |
| D14 | [[#D14. Softmax and its gradient\|Softmax gradient]] | 5.3 | 🟢 |
| D15 | [[#D15. Gini impurity is a mismatch probability\|Gini as a mismatch probability]] | 6.1 | 🔴 |
| D16 | [[#D16. Entropy, information gain and gain ratio\|Entropy, information gain, gain ratio]] | 6.1 | 🔴 |
| D17 | [[#D17. A regression-tree leaf predicts the mean\|Regression leaf = mean]] | 6.1 | 🟠 |
| D18 | [[#D18. Cost-complexity pruning: the weakest-link α\|Cost-complexity weakest link]] | 6.2 | 🟠 |
| D19 | [[#D19. A row is out of a bootstrap sample with probability ≈ 0.368\|Bootstrap: 0.368 out-of-bag]] | 6.3 | 🔴 |
| D20 | [[#D20. Variance of an averaged ensemble\|Variance of an average of correlated trees]] | 6.3 | 🔴 |
| D21 | [[#D21. Majority vote of independent classifiers\|Majority vote accuracy]] | 6.3 | 🟢 |
| D22 | [[#D22. Gradient boosting for regression\|Gradient boosting: regression]] | 6.4 | 🔴 |
| D23 | [[#D23. Gradient boosting for classification\|Gradient boosting: classification, Newton leaf γ]] | 6.4 | 🔴 |
| D24 | [[#D24. K-Means: centroid update and convergence\|K-Means centroid = mean, convergence]] | 7.1 | 🔴 |
| D25 | [[#D25. Silhouette score lies in [−1, 1]\|Silhouette range]] | 7.1 | 🟢 |
| D26 | [[#D26. GMM: soft membership by Bayes' rule\|GMM responsibilities]] | 7.3 | 🟢 |

---

## Pre-Mid Sem

### D1. OLS slope and intercept (simple linear regression)

**Setup.** Model $\hat y_i = m x_i + c$. Minimise the sum of squared errors
$$L(m,c)=\sum_{i=1}^{n}(y_i-mx_i-c)^2 .$$

**Intercept.** Set $\partial L/\partial c = 0$:
$$-2\sum (y_i-mx_i-c)=0 \;\Rightarrow\; \sum y_i - m\sum x_i - nc = 0 \;\Rightarrow\; \boxed{c=\bar y-m\bar x}$$

**Slope.** Substitute $c$, so $y_i - mx_i - c = (y_i-\bar y)-m(x_i-\bar x)$. Set $\partial L/\partial m=0$:
$$-2\sum (x_i-\bar x)\big[(y_i-\bar y)-m(x_i-\bar x)\big]=0
\;\Rightarrow\;\boxed{m=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sum (x_i-\bar x)^2}=\frac{S_{xy}}{S_{xx}}}$$

(Replacing $x_i$ by $x_i-\bar x$ in the first factor is allowed because $\sum(x_i-\bar x)\cdot\text{const}=0$.)

**Why it is a minimum.** $\partial^2L/\partial m^2 = 2\sum (x_i-\bar x)^2 > 0$: the loss is a convex bowl, so the stationary point is the global minimum.

**Consequences to quote.**
- The line passes through $(\bar x,\bar y)$.
- Residuals sum to zero: $\sum e_i = 0$ (that is the $\partial L/\partial c$ equation).
- If every $x_i$ is equal, $S_{xx}=0$ and the slope is undefined.
- Squared error, not $|e|$, is used because $|e|$ is not differentiable at 0 and gives no closed form.

---

### D2. Normal equation

**Setup.** $X$ is $n\times(p+1)$ with a first column of 1s, $\theta$ is $(p+1)\times 1$, $\hat y = X\theta$.
$$L(\theta)=(y-X\theta)^\top(y-X\theta)=y^\top y-2\theta^\top X^\top y+\theta^\top X^\top X\theta$$
(The two cross terms $y^\top X\theta$ and $\theta^\top X^\top y$ are equal scalars, so they combine.)

**Identities used.** $\nabla_\theta(\text{const})=0$, $\nabla_\theta(a^\top\theta)=a$, $\nabla_\theta(\theta^\top A\theta)=2A\theta$ for symmetric $A$. $X^\top X$ is symmetric because $(X^\top X)^\top = X^\top X$.

**Gradient = 0.**
$$\nabla L=-2X^\top y+2X^\top X\theta=0\;\Rightarrow\;X^\top X\theta=X^\top y\;\Rightarrow\;\boxed{\hat\theta=(X^\top X)^{-1}X^\top y}$$

**When it fails.** $(X^\top X)^{-1}$ does not exist when the columns of $X$ are linearly dependent (perfect multicollinearity, e.g. °C and °F, or $x_3=x_1+x_2$), or when $p+1>n$. Inverting a $k\times k$ matrix costs $O(k^3)$, so for very many features gradient descent is used instead.

---

### D3. Gradient of MSE and the gradient-descent update

$$J(\theta)=\frac1m\lVert X\theta-y\rVert^2=\frac1m(X\theta-y)^\top(X\theta-y)$$
Using D2's expansion and identities:
$$\boxed{\nabla J=\frac{2}{m}X^\top(X\theta-y)}\qquad\boxed{\theta := \theta-\alpha\,\frac{2}{m}X^\top(X\theta-y)}$$

- **Batch** GD uses all $m$ rows per update (1 update per epoch), **SGD** uses 1 row ($m$ updates), **mini-batch** uses $b$ rows ($\lceil m/b\rceil$ updates).
- With per-sample loss $\tfrac12(\hat y-y)^2$ the factor 2 disappears: $\nabla = \frac1m X^\top(X\theta-y)$.
- **Divergence example.** $f(\theta)=\theta^2$, $f'=2\theta$, update $\theta\leftarrow\theta-2\alpha\theta=(1-2\alpha)\theta$. It converges only if $|1-2\alpha|<1$, i.e. $0<\alpha<1$. With $\alpha=1.1$, $\theta$ is multiplied by $-1.2$ every step and blows up.

---

### D4. R², adjusted R² and RMSE ≥ MAE

**Decomposition.** $\text{TSS}=\sum(y_i-\bar y)^2$, $\text{RSS}=\sum(y_i-\hat y_i)^2$, $\text{ESS}=\sum(\hat y_i-\bar y)^2$. For OLS with an intercept, $\text{TSS}=\text{ESS}+\text{RSS}$ (the cross term $2\sum(y_i-\hat y_i)(\hat y_i-\bar y)=0$ because residuals sum to 0 and are uncorrelated with $\hat y$).

$$\boxed{R^2=\frac{\text{ESS}}{\text{TSS}}=1-\frac{\text{RSS}}{\text{TSS}}}$$
It compares the model with the "predict $\bar y$ always" baseline, for which RSS = TSS and $R^2=0$. On test data a model worse than that baseline gives $R^2<0$.

**R² never falls when a feature is added.** The bigger model can set the new coefficient to 0 and reproduce the old fit, so its minimum RSS is ≤ the old one.

**Adjusted R².** Replace sums by unbiased variances (divide by degrees of freedom):
$$\boxed{R^2_{adj}=1-\frac{\text{RSS}/(n-p-1)}{\text{TSS}/(n-1)}=1-(1-R^2)\frac{n-1}{n-p-1}}$$
Adding a useless feature raises $p$, which shrinks $n-p-1$ and can lower $R^2_{adj}$.

**RMSE ≥ MAE.** Since $\text{Var}(|e|)=\overline{e^2}-\overline{|e|}^2\ge 0$, we get $\overline{e^2}\ge\overline{|e|}^2$, so $\sqrt{\text{MSE}}\ge\text{MAE}$. Equality holds only when all $|e_i|$ are equal.

---

### D5. Bias–variance decomposition

**Setup.** $Y=f(x)+\varepsilon$ with $E[\varepsilon]=0$, $\text{Var}(\varepsilon)=\sigma^2$, and $\varepsilon$ independent of the fitted model $\hat f$ (which is random because the training set is). Write $\bar f=E[\hat f(x)]$.

$$E[(Y-\hat f)^2]=E[(f+\varepsilon-\hat f)^2]=E[(f-\hat f)^2]+2E[\varepsilon]E[f-\hat f]+E[\varepsilon^2]=E[(f-\hat f)^2]+\sigma^2$$

Add and subtract $\bar f$:
$$E[(f-\hat f)^2]=E[(f-\bar f+\bar f-\hat f)^2]=(f-\bar f)^2+2(f-\bar f)\underbrace{E[\bar f-\hat f]}_{=0}+E[(\hat f-\bar f)^2]$$

$$\boxed{E[(Y-\hat f(x))^2]=\underbrace{(\bar f-f)^2}_{\text{Bias}^2}+\underbrace{E[(\hat f-\bar f)^2]}_{\text{Variance}}+\underbrace{\sigma^2}_{\text{irreducible}}}$$

Also $\text{Var}(\varepsilon)=E[\varepsilon^2]-E[\varepsilon]^2=E[\varepsilon^2]$. $\sigma^2$ is irreducible because no model of $x$ can predict noise that is independent of $x$.

---

### D6. Variance of a binary feature

A 0/1 feature with $P(x=1)=q$: $E[x]=q$ and $E[x^2]=q$ (because $x^2=x$).
$$\boxed{\text{Var}(x)=q-q^2=q(1-q)}$$
Maximum 0.25 at $q=0.5$. A flag that is 1 in only 3% of rows has variance $0.03\times0.97=0.0291$: a variance threshold may drop it even if it is very predictive, which is why variance measures spread, not relevance.

---

### D7. PCA: maximum variance gives an eigenvector

**Setup.** Centre the data ($X_c$, column means 0). Covariance $S=\frac{1}{n-1}X_c^\top X_c$. Project on a unit vector $u$: $z=X_cu$.
$$\text{Var}(z)=\frac{1}{n-1}z^\top z=\frac{1}{n-1}u^\top X_c^\top X_c u=u^\top S u$$

**Maximise** $u^\top Su$ subject to $u^\top u=1$ (otherwise variance grows without bound by scaling $u$). Lagrangian:
$$\mathcal L=u^\top Su-\lambda(u^\top u-1),\qquad \nabla_u\mathcal L=2Su-2\lambda u=0\;\Rightarrow\;\boxed{Su=\lambda u}$$

So $u$ is an eigenvector of $S$, and the variance captured is $u^\top Su=\lambda u^\top u=\boxed{\lambda}$. To maximise it, **PC1 is the eigenvector with the largest eigenvalue**; PC2 the next one, orthogonal to PC1, and so on.

**Scores are uncorrelated.** For eigenvectors $u_i,u_j$ ($i\ne j$): $\text{Cov}(z_i,z_j)=u_i^\top S u_j=\lambda_j u_i^\top u_j=0$ because eigenvectors of a symmetric matrix are orthogonal.

**Explained-variance ratio** of PC$k$ $=\lambda_k/\sum_j\lambda_j$. Standardise first when features have different units, or the largest-unit feature dominates PC1.

---

### D8. Ridge regression: closed form

**One feature.** $L=\sum(y_i-mx_i-c)^2+\lambda m^2$ (the intercept is not penalised). $\partial L/\partial c=0$ still gives $c=\bar y-m\bar x$. Then
$$\frac{dL}{dm}=-2\sum(x_i-\bar x)\big[(y_i-\bar y)-m(x_i-\bar x)\big]+2\lambda m=0$$
$$\Rightarrow\; -S_{xy}+mS_{xx}+\lambda m=0\;\Rightarrow\;\boxed{m_{ridge}=\frac{S_{xy}}{S_{xx}+\lambda}}$$
λ sits in the denominator, so the slope shrinks smoothly towards 0 as λ grows but never reaches exactly 0 (unless $S_{xy}=0$).

**Matrix form.** $L=(y-X\beta)^\top(y-X\beta)+\lambda\beta^\top\beta$:
$$\nabla L=-2X^\top y+2X^\top X\beta+2\lambda\beta=0\;\Rightarrow\;\boxed{\hat\beta_{ridge}=(X^\top X+\lambda I)^{-1}X^\top y}$$

**Always invertible for λ > 0.** For any $v\ne0$: $v^\top(X^\top X+\lambda I)v=\lVert Xv\rVert^2+\lambda\lVert v\rVert^2>0$. The matrix is positive definite, so it has no zero eigenvalue. That is why Ridge fixes multicollinearity.

---

### D9. Lasso: slope and why it reaches exactly zero

$L=\sum(y_i-mx_i-c)^2+\lambda|m|$. $|m|$ is not differentiable at 0, so take cases.

**Case m > 0** ($d|m|/dm=+1$): $-2S_{xy}+2mS_{xx}+\lambda=0$, which gives $m=\dfrac{S_{xy}-\lambda/2}{S_{xx}}$.
The course worksheet writes this as $\boxed{m=\dfrac{S_{xy}-\lambda}{S_{xx}}}$ (the factor ½ is absorbed into λ, as if the penalty were $2\lambda|m|$). **Use the worksheet form in the exam**, and mention the convention if you want to be safe.

**Case m < 0:** $m=\dfrac{S_{xy}+\lambda}{S_{xx}}$ (same convention).

**Clipping.** If $|S_{xy}|\le\lambda$, both cases contradict their own assumption (the m > 0 formula gives a negative value, and vice versa), so the minimum is at the kink: $\boxed{m=0}$. This is soft thresholding: $m=\text{sign}(S_{xy})\max(|S_{xy}|-\lambda,0)/S_{xx}$.

**Why Ridge never hits 0 but Lasso does.** Ridge's penalty gradient $2\lambda m$ vanishes near 0, so a tiny data pull always wins. Lasso's penalty gradient stays $\pm\lambda$ right up to 0, so once the data pull $|S_{xy}|$ is weaker than λ the coefficient sits at exactly 0. Geometrically, the L1 constraint is a diamond whose corners lie on the axes, and the elliptical loss contours usually first touch it at a corner.

---

### D10. Differencing removes a linear trend

If $y_t=a+bt+\varepsilon_t$, then
$$\Delta y_t=y_t-y_{t-1}=b+(\varepsilon_t-\varepsilon_{t-1})$$
which has a constant mean $b$: the trend is gone. A quadratic trend needs a second difference; a seasonal pattern of period $s$ needs a seasonal difference $y_t-y_{t-s}$.

---

### D11. Sigmoid identities and log-odds

$\sigma(z)=\dfrac{1}{1+e^{-z}}$.

**Symmetry.** $1-\sigma(z)=\dfrac{e^{-z}}{1+e^{-z}}=\dfrac{1}{e^{z}+1}=\boxed{\sigma(-z)}$

**Derivative.**
$$\sigma'(z)=\frac{e^{-z}}{(1+e^{-z})^2}=\frac{1}{1+e^{-z}}\cdot\frac{e^{-z}}{1+e^{-z}}=\boxed{\sigma(z)\,(1-\sigma(z))}=p(1-p)$$
It is largest (0.25) at $z=0$.

**Log-odds.** Let $p=\sigma(z)$. Then $\dfrac{p}{1-p}=\dfrac{1/(1+e^{-z})}{e^{-z}/(1+e^{-z})}=e^{z}$, so
$$\boxed{\ln\frac{p}{1-p}=z=\beta_0+\beta_1x_1+\dots}$$
Logistic regression is linear in the log-odds. A 1-unit rise in $x_j$ multiplies the odds by $e^{\beta_j}$ (e.g. $\beta=0.8$ gives an odds ratio of $e^{0.8}\approx2.23$).

**Decision boundary.** $p=0.5 \iff z=0$, so the boundary $\beta_0+\beta^\top x=0$ is a line (hyperplane). With features $x_1^2,x_2^2$, $-4+x_1^2+x_2^2=0$ is a circle of radius 2.

---

### D12. Maximum likelihood: coin and Normal mean

**Coin.** $k$ heads in $n$ tosses: $L(p)=p^k(1-p)^{n-k}$, so $\ell(p)=k\ln p+(n-k)\ln(1-p)$.
$$\ell'(p)=\frac kp-\frac{n-k}{1-p}=0\;\Rightarrow\;k(1-p)=(n-k)p\;\Rightarrow\;\boxed{\hat p=\frac kn}$$
(7 heads in 10: $L(0.7)=0.7^7 0.3^3\approx0.00222$ beats $L(0.5)=0.5^{10}\approx0.00098$.)

**Normal mean.** $x_i\sim N(\mu,\sigma^2)$: $\ell(\mu)=-\dfrac{n}{2}\ln(2\pi\sigma^2)-\dfrac{1}{2\sigma^2}\sum(x_i-\mu)^2$.
$$\ell'(\mu)=\frac{1}{\sigma^2}\sum(x_i-\mu)=0\;\Rightarrow\;\boxed{\hat\mu=\bar x}$$
Maximising a Gaussian likelihood is the same as minimising squared error, which is why OLS is the MLE under Gaussian noise.

---

### D13. Binary cross-entropy from the likelihood, and its gradient

**Likelihood.** Each label is Bernoulli: $P(y_i\mid x_i)=p_i^{y_i}(1-p_i)^{1-y_i}$ with $p_i=\sigma(z_i)$. For independent rows,
$$L=\prod_i p_i^{y_i}(1-p_i)^{1-y_i},\qquad \ln L=\sum_i\big[y_i\ln p_i+(1-y_i)\ln(1-p_i)\big]$$
Maximising $\ln L$ = minimising its negative mean:
$$\boxed{\text{BCE}=-\frac1n\sum_i\big[y_i\ln p_i+(1-y_i)\ln(1-p_i)\big]}$$

**Gradient for one row.** $\ell=-[y\ln p+(1-y)\ln(1-p)]$, $p=\sigma(z)$, $z=\beta^\top x$. Chain rule:
$$\frac{\partial\ell}{\partial p}=-\frac yp+\frac{1-y}{1-p}=\frac{p-y}{p(1-p)},\qquad\frac{\partial p}{\partial z}=p(1-p)\ \text{(D11)}$$
$$\frac{\partial\ell}{\partial z}=\boxed{p-y},\qquad \frac{\partial\ell}{\partial\beta_j}=\boxed{(p-y)\,x_j}$$
Over the batch: $\nabla_\beta=\frac1n X^\top(p-y)$, with the update $\beta\leftarrow\beta-\alpha\nabla$. It has the same form as linear regression, but $p$ is the sigmoid output.

**With L2.** Adding $\lambda\sum_j\beta_j^2$ adds $2\lambda\beta_j$ to each gradient component (the intercept is not penalised).

**Why not MSE.** MSE on a sigmoid output gives a non-convex loss with flat regions (the gradient contains $p(1-p)$, which vanishes when the model is confidently wrong). BCE is convex in β, and its gradient $p-y$ stays large when the model is confidently wrong.

---

### D14. Softmax and its gradient

$p_k=\dfrac{e^{z_k}}{\sum_j e^{z_j}}$, loss $\ell=-\sum_k y_k\ln p_k$ (one-hot $y$).
$\dfrac{\partial p_k}{\partial z_j}=p_k(\delta_{kj}-p_j)$, so
$$\frac{\partial\ell}{\partial z_j}=-\sum_k y_k(\delta_{kj}-p_j)=-y_j+p_j\sum_k y_k=\boxed{p_j-y_j}$$
This is the multiclass version of D13. With two classes, softmax reduces to the sigmoid of $z_1-z_0$.

---

## Post-Mid Sem (heavier weight)

### D15. Gini impurity is a mismatch probability

Draw two items **with replacement** from a node with class proportions $p_1,\dots,p_K$.
$$P(\text{same class})=\sum_k p_k^2\;\Rightarrow\;\boxed{\text{Gini}=1-\sum_k p_k^2=P(\text{the two items differ})}$$
Example: 3 apples, 2 oranges: $1-(0.6^2+0.4^2)=1-0.52=0.48$.

**Range.** A pure node has Gini 0. Maximum when $p_k=1/K$: $1-K\cdot\frac1{K^2}=\boxed{1-\frac1K}$ (0.5 for two classes).

**Split score.** CART picks the split with the lowest **weighted** child Gini $\sum_c \frac{n_c}{n}\text{Gini}_c$, not the split that happens to have one pure child.

---

### D16. Entropy, information gain and gain ratio

$$H(S)=-\sum_k p_k\log_2 p_k,\qquad \text{IG}(S,A)=H(S)-\sum_{v}\frac{|S_v|}{|S|}H(S_v)$$

**Binary entropy is maximal at p = 0.5.** $H(p)=-p\log_2p-(1-p)\log_2(1-p)$.
$$H'(p)=-\log_2 p+\log_2(1-p)=\log_2\frac{1-p}{p}=0\;\Rightarrow\;p=\tfrac12,\quad H(\tfrac12)=1\text{ bit}$$
$H''<0$, so this is a maximum; $H(0)=H(1)=0$.

**Why an ID column wins IG but is useless.** Each ID value gets one row, so every child is pure: $\sum\frac{|S_v|}{|S|}H(S_v)=0$ and IG equals the maximum $H(S)$. The tree memorises and cannot generalise. C4.5 fixes this with
$$\text{SplitInfo}(A)=-\sum_v\frac{|S_v|}{|S|}\log_2\frac{|S_v|}{|S|},\qquad \boxed{\text{GainRatio}=\frac{\text{IG}}{\text{SplitInfo}}}$$
An ID column with $n$ values has $\text{SplitInfo}=\log_2 n$, which is large, so its gain ratio is small.

---

### D17. A regression-tree leaf predicts the mean

A leaf holding targets $y_1,\dots,y_k$ predicts the constant $c$ that minimises $\sum (y_i-c)^2$:
$$\frac{d}{dc}\sum(y_i-c)^2=-2\sum(y_i-c)=0\;\Rightarrow\;\boxed{c=\bar y_{\text{leaf}}}$$
The split score is the weighted child MSE $\sum_c\frac{n_c}{n}\text{MSE}_c$, where $\text{MSE}_c$ is the variance of that child's targets. (Under absolute error the best constant would be the median.)

---

### D18. Cost-complexity pruning: the weakest-link α

$$R_\alpha(T)=R(T)+\alpha\,|L(T)|$$
$R(T)$ = training error (misclassification rate or SSE), $|L(T)|$ = number of leaves, α = price per leaf.

For an internal node $t$ with subtree $T_t$: keep the subtree when $R(T_t)+\alpha|L(T_t)| < R(t)+\alpha\cdot1$; prune it to a single leaf when they are equal:
$$R(t)+\alpha=R(T_t)+\alpha|L(T_t)|\;\Rightarrow\;\boxed{\alpha_t=\frac{R(t)-R(T_t)}{|L(T_t)|-1}}$$
$\alpha_t$ is the error increase per leaf removed. **Prune the node with the smallest $\alpha_t$ first** (the weakest link), recompute, repeat. This gives a sequence of trees, and the final α (tree) is chosen on validation data or by cross-validation.

---

### D19. A row is out of a bootstrap sample with probability ≈ 0.368

A bootstrap sample draws $n$ rows **with replacement**. One draw misses a given row with probability $1-\frac1n$; all $n$ draws miss it with
$$P(\text{out})=\Big(1-\frac1n\Big)^n\;\xrightarrow{n\to\infty}\;\boxed{e^{-1}\approx0.368}$$
(using $\lim(1+\frac xn)^n=e^x$ with $x=-1$). So each tree sees about **63.2%** of the distinct rows, and the other ≈ 36.8% are its **out-of-bag (OOB)** rows, a free validation set. For n = 5: $0.8^5=0.328$; for n = 10: $0.9^{10}=0.349$.

---

### D20. Variance of an averaged ensemble

$B$ trees, each with prediction variance $\sigma^2$, pairwise correlation $\rho$. The forest predicts $\bar T=\frac1B\sum_b T_b$:
$$\text{Var}(\bar T)=\frac1{B^2}\Big[\sum_b\text{Var}(T_b)+\sum_{b\ne b'}\text{Cov}(T_b,T_{b'})\Big]=\frac1{B^2}\big[B\sigma^2+B(B-1)\rho\sigma^2\big]$$
$$\boxed{\text{Var}(\bar T)=\rho\sigma^2+\frac{1-\rho}{B}\sigma^2}$$

- Independent trees ($\rho=0$): $\sigma^2/B$, which goes to 0.
- As $B\to\infty$ the variance falls only to $\rho\sigma^2$. **More trees cannot beat the correlation floor.**
- Random Forest lowers ρ by trying a random subset of features at each split (`max_features`), so one strong feature cannot appear at the top of every tree.
- Averaging leaves the bias unchanged ($E[\bar T]=E[T_b]$), so bagging reduces **variance**, not bias.

---

### D21. Majority vote of independent classifiers

$M$ independent classifiers (M odd), each correct with probability $p$. The vote is correct when more than half are correct:
$$P(\text{vote correct})=\sum_{k>M/2}\binom Mk p^k(1-p)^{M-k}$$
With $M=3$, $p=0.7$: $3(0.7)^2(0.3)+0.7^3=0.441+0.343=\boxed{0.784}$; with $M=5$: 0.837. It rises only if the members are better than chance **and make different mistakes**. Identical members give no gain.

---

### D22. Gradient boosting for regression

**Loss** $L=\tfrac12(y-F)^2$ per row.

**Start.** The best constant minimises $\sum\tfrac12(y_i-F_0)^2$: $\frac{d}{dF_0}=-\sum(y_i-F_0)=0$, so $\boxed{F_0=\bar y}$.

**Pseudo-residuals = negative gradient.**
$$r_i=-\frac{\partial L}{\partial F}\Big|_{F=F_{m-1}(x_i)}=\boxed{y_i-F_{m-1}(x_i)}$$
Fit a regression tree $T_m$ to the $r_i$ (each leaf = mean residual, D17), then take a small step:
$$\boxed{F_m(x)=F_{m-1}(x)+\alpha\,T_m(x)},\qquad F_M=F_0+\alpha\sum_{m=1}^M T_m$$
This is gradient descent in **function space**: instead of moving parameters along $-\nabla$, we add a function that approximates $-\nabla$ at every training row.

**Shrinkage.** If the tree fits the residuals exactly, then $r^{new}=y-F_{m-1}-\alpha r=(1-\alpha)r$, so residuals shrink by the factor $(1-\alpha)$ each round. A small α needs more trees but generalises better.

Other losses: $L=(y-F)^2$ gives $-\nabla=2(y-F)$; $L=|y-F|$ gives $-\nabla=\text{sign}(y-F)$.

---

### D23. Gradient boosting for classification

The model output $F$ is a **log-odds score**, $p=\sigma(F)$, loss = BCE.

**Start.** The best constant probability is the class share $\bar p=N_1/N$ (D12), so
$$\boxed{F_0=\ln\frac{\bar p}{1-\bar p}=\ln\frac{N_1}{N_0}}$$

**Residuals.** From D13, $\partial\ell/\partial F=p-y$, so the negative gradient is $\boxed{r_i=y_i-p_i}$ (actual label minus current probability).

**Why a regression tree.** The targets $y-p$ are real numbers in $(-1,1)$, not classes, so each round fits a **regression** tree.

**Leaf value (one Newton step).** In leaf $R_j$ we want the constant γ that minimises $\sum_{i\in R_j}\ell(y_i,F_i+\gamma)$. A second-order Taylor expansion around γ = 0:
$$\sum_i\Big[\ell_i+g_i\gamma+\tfrac12h_i\gamma^2\Big],\qquad g_i=p_i-y_i,\quad h_i=\frac{\partial^2\ell}{\partial F^2}=p_i(1-p_i)$$
Setting the derivative to 0: $\sum g_i+\gamma\sum h_i=0$, so
$$\boxed{\gamma_j=\frac{\sum_{i\in R_j}(y_i-p_i)}{\sum_{i\in R_j}p_i(1-p_i)}}$$
Update $F_m=F_{m-1}+\alpha\gamma_j$ for rows in leaf $j$, then $p=\sigma(F_m)$. γ is a correction to the **score**, not a probability, and it can be negative.

---

### D24. K-Means: centroid update and convergence

**Objective (WCSS).** $J=\sum_{k=1}^K\sum_{x_i\in C_k}\lVert x_i-\mu_k\rVert^2$.

**Update step: the centroid is the mean.** Fix the assignments. For cluster $k$:
$$\nabla_{\mu_k}J=-2\sum_{x_i\in C_k}(x_i-\mu_k)=0\;\Rightarrow\;\boxed{\mu_k=\frac1{|C_k|}\sum_{x_i\in C_k}x_i}$$

**Assignment step.** With the centroids fixed, $J$ is a sum of separate terms, one per point, so giving each point its nearest centroid minimises $J$.

**Convergence.** Each step can only lower $J$ or leave it the same. There are finitely many ways to partition $n$ points, and $J\ge0$, so the algorithm stops in a finite number of steps. It reaches a **local** minimum that depends on initialisation, which is why K-Means++ and several restarts (`n_init`) are used.

**K-Means++.** Pick the first centroid uniformly at random. Pick each next centroid with probability $\dfrac{D(x)^2}{\sum D(x)^2}$, where $D(x)$ is the distance to the nearest centroid already chosen. Far points are likely, so the starting centroids are spread out.

**WCSS falls as K grows** (one more centroid can always copy an old one and move it to reduce error), and at $K=n$ every point is its own centroid, so WCSS = 0. That is why we look for the elbow instead of the minimum.

---

### D25. Silhouette score lies in [−1, 1]

$a_i$ = mean distance from point $i$ to the other points in its own cluster; $b_i$ = the smallest mean distance from $i$ to the points of another cluster.
$$s_i=\frac{b_i-a_i}{\max(a_i,b_i)}$$
If $a_i \lt b_i$: $s_i=1-a_i/b_i\in(0,1]$. If $a_i>b_i$: $s_i=b_i/a_i-1\in[-1,0)$. So $\boxed{-1\le s_i\le1}$: close to 1 is well clustered, close to 0 is on a boundary, and below 0 means it probably belongs to the other cluster. A singleton cluster's point gets $s=0$ by convention.

---

### D26. GMM: soft membership by Bayes' rule

The model: $p(x)=\sum_{k=1}^K\pi_k\,\mathcal N(x\mid\mu_k,\Sigma_k)$, with mixing weights $\pi_k\ge0$, $\sum\pi_k=1$.

The probability that point $x_i$ came from component $k$ (its "responsibility"):
$$\boxed{r_{ik}=P(k\mid x_i)=\frac{\pi_k\,\mathcal N(x_i\mid\mu_k,\Sigma_k)}{\sum_j\pi_j\,\mathcal N(x_i\mid\mu_j,\Sigma_j)}}$$
EM alternates: **E-step** computes $r_{ik}$; **M-step** re-estimates $\pi_k=\frac1n\sum_i r_{ik}$, $\mu_k=\frac{\sum_i r_{ik}x_i}{\sum_i r_{ik}}$ and $\Sigma_k$ (weighted covariances). K-Means is the limit where every $r_{ik}$ is forced to 0 or 1 and all clusters are equal round spheres.

Lecture 21 introduced GMM **conceptually only** and left EM for self-study, so a full EM derivation is unlikely. Expect "write the mixture density" or "compute a responsibility".
