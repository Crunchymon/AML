# CART Algorithm, Gini Index, Entropy in DT, Handling Overfitting in DT, Pruning i ... - Post Class

- **Subject:** AML Lab 1 - E
- **Type:** Assignment (Post Class)
- **Questions:** 2
- **Assignments list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Assignments&subject=ikkfgdbw9xj4
- Each question below has its own original link.

---

## Questions

### Question 1/2: Student Performance Predictor — Decision Tree Classifier

**Type:** Newton Box · **Difficulty:** Easy · **Portal topic tag:** Entropy in DT

**Original link:** https://my.newtonschool.co/playground/newton-box/9mirltsg6mbi/

You're building a **Student Performance Predictor** using a Decision Tree classifier. A synthetic dataset represents 500 students with four features — study hours, attendance percentage, assignments submitted, and mock score — and a binary label: `pass` (1) or `fail` (0).

Complete two functions:

- **`train_model(X_train, y_train)`** — trains and returns a `DecisionTreeClassifier` with `max_depth=4` and `random_state=42`, fitted on the training data.
- **`evaluate_model(clf, X_test, y_test)`** — uses the trained classifier to predict on `X_test` and returns a dict with four evaluation metrics: `accuracy`, `precision`, `recall`, and `f1` (all as floats).

Use `DecisionTreeClassifier` from `sklearn.tree` and `accuracy_score`, `precision_score`, `recall_score`, `f1_score` from `sklearn.metrics`. The dataset and train/test split are provided — do not modify them.

---

### Question 2/2: Telecom Churn Predictor

**Type:** Newton Box · **Difficulty:** Hard · **Portal topic tag:** Decision Trees

**Original link:** https://my.newtonschool.co/playground/newton-box/no7ymxqpp3ci/

A Jio subscriber analytics team in Pune wants to predict which customers are likely to cancel their mobile plans. A decision tree is a natural fit, but choosing the right tree depth is critical: a tree that is too shallow underfits, while one that is too deep memorises the training data and performs poorly on new subscribers.

Complete the following two functions:

- **`train_tree(X_train, y_train, max_depth)`** — Train a `DecisionTreeClassifier` with the given `max_depth` and `random_state=42`. Return the fitted tree.
- **`get_accuracy_scores(X_train, y_train, X_test, y_test, depths)`** — For each depth in `depths`, call `train_tree` and compute both training accuracy and test accuracy using `accuracy_score`. Return a dictionary with two keys:

   - `"train_scores"` — list of training accuracies, one per depth
   - `"test_scores"` — list of test accuracies, one per depth

The shared code calls your functions with `depths = list(range(1, 11))` and stores the results in `train_scores` and `test_scores`. Observe how training accuracy climbs toward 1.0 as depth increases while test accuracy plateaus and then falls — that gap is overfitting.

**Tip:** At large depths the tree has enough leaves to assign a unique label to almost every training sample, giving near-perfect training accuracy but poor generalisation.

---

## Topics covered

**Syllabus units:** 6.1 Decision Trees; 6.2 Overfitting in Trees — Depth, Pruning & Feature Importance

- Training a DecisionTreeClassifier and reporting accuracy, precision, recall and F1, Q1
- Sweeping max_depth: training accuracy climbs while test accuracy plateaus and falls (overfitting), Q2
