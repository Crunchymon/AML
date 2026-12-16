# Feature Extraction, Principal Component Analysis (PCA), Orthogonality, Covarianc ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 21 Sep 2026
- **Questions:** 13
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/ixwfoe169zp6
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Feature Extraction, Principal Component Analysis (PCA), Orthogonality, Covariance Matrix, Eigen vectors, Explained Variance Ratio

---

## Questions

### Question 1/13

How does feature selection differ from PCA in terms of the underlying question being asked?

- **A.** Feature selection asks whether a lower-dimensional linear combination of columns is useful
- **B.** Feature selection asks which original columns should remain, while PCA asks whether the information spread across columns can be represented by newly constructed features
- **C.** Feature selection and PCA both construct entirely new axes as weighted combinations of the original columns
- **D.** Feature selection always requires computing a covariance matrix, while PCA never does

---

### Question 2/13

The centering step is written as <inlineMath>X_c = X - \mathbf{1}\mu^T</inlineMath>. What is the purpose of this step?

- **A.** To rescale every feature to have unit variance
- **B.** To remove duplicate feature columns before analysis
- **C.** To divide each feature by its standard deviation
- **D.** To subtract the training mean of each feature so that every column of X_c has mean zero

---

### Question 3/13

For a unit direction u and a centered observation <inlineMath>x_i</inlineMath>, the scalar coordinate <inlineMath>z_i = u^Tx_i</inlineMath> represents what?

- **A.** The distance between x_i and the origin
- **B.** The variance of the entire dataset along direction u
- **C.** The one-dimensional score of point x_i projected onto direction u
- **D.** The eigenvalue associated with direction u

---

### Question 4/13

The equation <inlineMath>Av = \lambda v</inlineMath> describes an eigenvector v of matrix A. What does this equation mean?

- **A.** v is a direction that A rotates by 90 degrees
- **B.** v is any vector that becomes zero after the transformation A
- **C.** v is a direction whose length is always reduced to zero by A
- **D.** v is a non-zero direction that A does not rotate away from itself; it is only stretched, shrunk, or reversed by the factor \lambda

---

### Question 5/13

Why does the covariance matrix satisfy <inlineMath>S_{jk} = S_{kj}</inlineMath>?

- **A.** Because every covariance matrix has all entries equal to one another
- **B.** Because the matrix is always diagonal
- **C.** Because the matrix mirrors across the diagonal, reflecting that the covariance between feature j and k is the same as between k and j
- **D.** Because standardization forces this symmetry, but centering does not

---

### Question 6/13

For a unit direction u and centered data projected as <inlineMath>z = X_c u</inlineMath>, the sample variance of z can be written as which expression?

- **A.** Var(z) = u + Su
- **B.** Var(z) = \lambda u
- **C.** Var(z) = X_c u
- **D.** Var(z) = u^TSu

---

### Question 7/13

In a two-feature housing example where bedroom-area and washroom-area rise together, the covariance matrix produces eigenpairs <inlineMath>v_1=(1/\sqrt{2})[1,1]^T</inlineMath> with <inlineMath>\lambda_1=8</inlineMath> and <inlineMath>v_2=(1/\sqrt{2})[1,-1]^T</inlineMath> with <inlineMath>\lambda_2=0</inlineMath>. What does this result mean?

- **A.** The two features are unrelated, so PCA is not applicable
- **B.** PC2 captures all of the meaningful variation in the data
- **C.** PC1 captures all of the variance (100%), since the two features share one underlying degree of freedom and there is no remaining contrast variation
- **D.** The eigenvalue of PC1 has no relationship to the variance captured along that direction

---

### Question 8/13

Given eigenvalues 4.80, 2.70, 1.30, 0.70, 0.30, and 0.12 for six principal components in descending order, what is the cumulative explained variance through the first three components?

- **A.** 89%
- **B.** 48%
- **C.** 76%
- **D.** 96%

---

### Question 9/13

For centered observations <inlineMath>x_1=[-1,-1]^T</inlineMath>, <inlineMath>x_2=[0,0]^T</inlineMath>, <inlineMath>x_3=[1,1]^T</inlineMath>, the covariance matrix is <inlineMath>S=\begin{bmatrix}1 & 1\\1 & 1\end{bmatrix}</inlineMath> with eigenvalues 2 and 0. What is the explained variance ratio of PC1, and is one-dimensional compression lossless?

- **A.** PC1 explains 50% of the variance, and compression loses half the information
- **B.** PC1 explains 100% of the variance, so the centered points can be represented on one line without loss
- **C.** PC1 explains 0% of the variance, since the eigenvalue of PC2 is larger
- **D.** The explained variance ratio cannot be determined without knowing the eigenvectors

---

### Question 10/13

Given eigenvalues [6, 2, 1, 0.5] with a total variance of 9.5, the cumulative explained variance ratios are approximately 63.2%, 84.2%, 94.7%, and 100% for k = 1, 2, 3, and 4. What is the smallest k that retains at least 90% of the total variance?

- **A.** k = 1
- **B.** k = 2
- **C.** k = 3
- **D.** k = 4

---

### Question 11/13

A high-variance lighting change in an image dominates the top principal components, while a subtle low-variance texture is what actually separates the classes. What does this illustrate about PCA?

- **A.** PCA operationalizes information as variance, so it can discard a low-variance direction even if that direction is highly predictive of the target
- **B.** PCA always preserves the features most useful for classification
- **C.** PCA cannot be applied to image data for this reason
- **D.** High variance always corresponds to useful target signal in PCA

---

### Question 12/13

Among all k-dimensional linear subspaces, what property does the top-k PCA subspace have regarding reconstruction of the original centered data?

- **A.** It maximizes the number of retained original feature columns
- **B.** It guarantees zero reconstruction error regardless of how many components are kept
- **C.** It minimizes the total squared reconstruction error, which is the same geometry as maximizing retained variance
- **D.** It always reconstructs the data using only the lowest-variance directions

---

### Question 13/13

For principal-component scores, <inlineMath>Cov(z_r, z_s) = v_r^TSv_s = \lambda_s v_r^Tv_s = 0</inlineMath> for <inlineMath>r \neq s</inlineMath>. What does this result establish, and what does it not establish?

- **A.** It establishes that the component scores are statistically independent in every case
- **B.** It establishes that the eigenvalues are always equal to zero
- **C.** It establishes that all original features must be uncorrelated with each other
- **D.** It establishes that different principal-component score columns are uncorrelated (zero linear covariance), but this does not necessarily mean they are statistically independent

---

## Topics covered

**Syllabus unit:** 3.4 Principal Component Analysis

- Feature selection vs PCA (which columns vs new axes), Q1
- Centering the data, Q2
- Projection score z = uᵀx and Var(z) = uᵀSu, Q3, Q6
- Eigenvector meaning (Av = λv) and symmetry of the covariance matrix, Q4, Q5
- Explained variance ratio and cumulative variance; choosing k for 90%, Q7, Q8, Q9, Q10
- Limitation: high-variance directions need not separate classes, Q11
- Top-k PCA minimises reconstruction error, Q12
- PC scores are uncorrelated but not necessarily independent, Q13
