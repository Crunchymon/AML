# Advanced Machine Learning Mid Semester Examination- Part 1 (Coding)

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Assignment contest (coding / subjective)
- **Questions:** 4
- **Contest list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Contest&subject=pz6ryvtph9zi
- Each question below has its own original link.

---

## Questions

### Question 1/4: Breast cancer prediction using Logistic Regression

**Type:** Newton Box · **Difficulty:** Medium

**Original link:** https://my.newtonschool.co/playground/newton-box/klztjv3k1wp6/

You are working for **Apollo MedTech Diagnostics**, a leading chain of **diagnostic centers** processing over 3 million pathology reports annually. The company wants to build an AI-powered screening tool that automatically classifies breast tumors as **Malignant** (cancerous) or **Benign** (non-cancerous). A missed malignant diagnosis can delay life-saving treatment, making model accuracy critical.  
**Objective**  
Your goal is to complete the provided Python script by implementing a classification model. You will use the `scikit-learn` library to train a modelthat learns from tumor measurement data and predicts whether a case is malignant or benign.  

**Dataset Specifications**  
The Wisconsin Breast Cancer Dataset (built into sklearn) contains:  
569 samples with 30 real-valued tumor measurement features.  
**Target: 0 = Malignant | 1 = BenignYour TaskComplete the functions in the boilerplate code below:**  
 1. Split the dataset into training and testing sets.  
 2. Scale the features using StandardScaler.  
 3. Train a classification model on the training data.  
 4. Predict on the test set.  
 5. Generate a confusion matrix.  

**Instructions:**  
   1. Do not remove or add any new code cell.  
   2. In any case if everything is fine and your code is not running, kindly do the kernel restart and run all.

---

### Question 2/4: Predict Customer Churn for a Digital Investment App

**Type:** Newton Box · **Difficulty:** Hard · **Portal topic tag:** Logistic Regression, Feature Scaling

**Original link:** https://my.newtonschool.co/playground/newton-box/0szsuvl1jnfz/

You are an ML engineer for a digital investment app. The customer success team wants to predict which account holders may cancel their membership. You have data for 1,000 customers, including `account_balance`, `age`, `investment_type`, and `region`. Some values are missing, and about 15% of customers have churned.

Using the provided training and test split:

1. Calculate numerical medians and categorical modes **from `X_train` only**, then use them to fill missing values in both sets.
2. Fit `StandardScaler` on the imputed training data and transform both sets.
3. Fit `OneHotEncoder(handle_unknown='ignore', sparse_output=False)` on the imputed training data and transform both sets.
4. Concatenate the scaled and encoded features column-wise into `X_train_processed` and `X_test_processed`.
5. Train `LogisticRegression(class_weight='balanced', random_state=42)`.
6. Predict on the test set and report accuracy and F1-score.

---

### Question 3/4: OLS Method implementation from scratch

**Type:** 

**Original link:** https://my.newtonschool.co/playground/code/9keuguv1x7qq/



---

### Question 4/4: Logistic Regression with Batch Gradient Descent

**Type:** Newton Box · **Portal topic tag:** Principal Component Analysis (PCA), Logistic Regression, Batch Gradient Descent

**Original link:** https://my.newtonschool.co/playground/newton-box/ai4tp6ruge82/

You are given the **Breast Cancer Wisconsin dataset** from `scikit-learn`. The dataset contains 30 numerical features and a binary target variable.

Your task is to build a binary classification model using the following pipeline:

**Standardization → PCA → Logistic Regression → Batch Gradient Descent → Evaluation**

You are provided with the dataset loading, train-test split, feature scaling, evaluation, and other supporting code.

You must complete **three TODO sections**:

1. Apply **PCA with 6 principal components**.
2. Implement the **Sigmoid function**.
3. Compute **Gradient**.
4. Implement **Batch Gradient Descent** for Logistic Regression.

Do **not** use `sklearn.linear_model.LogisticRegression` for the model training.  

  

#### Apply PCA

Reduce the standardized dataset from **30 original features to 6 principal components**.

You must:

- Create a `PCA` object with `n_components=6`.
- Fit PCA using **only the training data**.
- Transform both training and testing data using the fitted PCA.
- Ensure that the test data is transformed using the same PCA fitted on the training data.

**Expected result:**

- Training data should have 6 features.
- Testing data should have 6 features.

Complete the  **sigmoid(z)** function:

- Accept a NumPy array or scalar `z`.
- Return the corresponding sigmoid probability.
- Use clipping np.clip() to avoid numerical overflow in `np.exp()`.
Complete the **compute_gradient()** function to calculate the gradients

- Compute the gradient with respect to the bias. - Return `dw` and `db`.
Implement **full-batch gradient descent** to train Logistic Regression.

Your function must:

- Initialize the weights to zeros.
- Initialize the bias to `0.0`.
- Perform **full-batch** gradient descent.
- Calculate predictions using the sigmoid function.
- Calculate the gradients.
- Update both weights and bias.
- Store the loss after every epoch.
- Return `w`, `b`, and `loss_history`.

---

## Topics covered

**Syllabus units:** 5.1–5.2 Logistic Regression; 1.3 Data Preprocessing; 2.1 Simple Linear Regression; 3.4 PCA; 8.1 End-to-End ML Pipeline

- Logistic regression with scikit-learn on the breast-cancer data: split, scale, train, predict, confusion matrix, Q1
- Leakage-free preprocessing pipeline (train-only median/mode imputation, StandardScaler, OneHotEncoder) feeding a class-balanced logistic regression; accuracy and F1, Q2
- OLS from scratch, Q3
- Standardisation → PCA (6 components) → logistic regression trained with batch GD from scratch (sigmoid with clipping, gradients, loss history), Q4
