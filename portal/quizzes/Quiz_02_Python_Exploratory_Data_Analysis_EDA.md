# Python-Exploratory Data Analysis (EDA), Handling missing values, Outlier Detecti ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 18 Aug 2026
- **Questions:** 5
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/2elo3ciztfr0
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Feature Engineering, One Hot Encoding, Data Leakage, Feature Creation, Convergence

---

## Questions

### Question 1/5

Which of the following is a correct example of Feature Creation ?

- **A.** Creating a new feature BMI using a person's height and weight
- **B.** Removing rows that contain missing values
- **C.** Converting all text values to lowercase.
- **D.** Scaling the Age feature to a range between 0 and 1.

---

### Question 2/5

Which of the following represents the correct order of operations during one training iteration of a machine learning model?

- **A.** Forward Pass → Calculate Loss → Backward Pass → Update Weights
- **B.** Forward Pass → Update Weights → Calculate Loss → Backward Pass
- **C.** Calculate Loss → Update Weights → Forward Pass → Backward Pass
- **D.** Backward Pass → Update Weights → Forward Pass → Calculate Loss

---

### Question 3/5

Which ***encoding method*** is commonly used for categorical data?

- **A.** One-hot encoding
- **B.** Dimensionality reduction encoding
- **C.** Min-max scaling encoding
- **D.** Imputation encoding

---

### Question 4/5

A data scientist computes the global mean salary from ALL 100000 rows of data, then splits into Train/Val/Test. They use that global mean to impute missing salary values in the Training Set. Which statement BEST describes this situation?

- **A.** This is acceptable because the mean is a simple statistic, not a model prediction
- **B.** This is Data Leakage because Test/Validation information influenced the Training Set
- **C.** This is Overfitting because the model saw the mean before training	This is Triggered Retraining because new data was introduced
- **D.** This is acceptable only if the dataset has more than 10000 rows

---

### Question 5/5

You train a Random Forest on a crop yield dataset. Feature Importance: Rainfall = 0.52, Soil_Moisture = 0.41, Farm_ID = 0.04, Owner_Name_Hash = 0.02, Door_Color_Code = 0.01. You also compute Growth_Index = Rainfall x Soil_Moisture. Which Feature Engineering decision is MOST defensible for the next training iteration?

- **A.** Keep all features including Farm_ID and Door_Color_Code because more features always improve Random Forest performance
- **B.** Drop Rainfall and Soil_Moisture since Growth_Index already captures their combined effect, and keep Farm_ID as a unique identifier
- **C.** Keep Growth_Index alongside Rainfall and Soil_Moisture; drop Farm_ID, Owner_Name_Hash, and Door_Color_Code using Embedded Method (Feature Importance below 0.05 threshold)
- **D.** Drop all original features and only use Growth_Index to reduce dimensionality
- **E.** Apply Filter Method: drop features with importance below 0.05, then recompute importance on the reduced set before adding Growth_Index

---

## Topics covered

**Syllabus units:** 1.3 EDA & Data Preprocessing; 1.2 The ML Project Life Cycle

- Feature creation (BMI from height and weight), Q1
- One training iteration: forward pass → loss → backward pass → update, Q2
- One-hot encoding for categorical data, Q3
- Data leakage: imputing with a mean computed on all rows before splitting, Q4
- Feature engineering decisions: keep a useful interaction feature, drop ID-like columns, Q5
