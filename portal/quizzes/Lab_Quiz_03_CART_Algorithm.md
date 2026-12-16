# CART Algorithm, Gini Index, Entropy in DT, Handling Overfitting in DT, Pruning i ... - Revision

- **Subject:** AML Lab 1 - E
- **Type:** Lecture revision quiz
- **Date:** 23 Nov 2026
- **Questions:** 6
- **Original link:** https://my.newtonschool.co/course/ikkfgdbw9xj4/assessment/gq2knbt96ef0
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=ikkfgdbw9xj4
- **Portal topic tags:** CART Algorithm, Gini Index

---

## Questions

### Question 1/6

**Gini impurity is <inlineMath>G = 1 - \sum_k p_k^2</inlineMath>. It equals the probability that an actual label and an independently guessed label (drawn with the same class proportions) disagree. A node contains 8 rows: 6 of class A and 2 of class B.I.** The Gini of this node is <inlineMath>\frac{1}{4}</inlineMath>, because Gini equals the error of the majority-class prediction.

**II.** Predicting class A for every row has error <inlineMath>\frac{1}{4}</inlineMath>, which differs from the Gini of this node.

**III.** A node with three equally frequent classes has Gini <inlineMath>\frac{2}{3}</inlineMath>.

**IV.** A node containing rows of only one class has Gini <inlineMath>0</inlineMath>.

**Which statements are correct?**

- **A.** I, II and III only.
- **B.** I and II only.
- **C.** I, III and IV only.
- **D.** II, III and IV only.

---

### Question 2/6

A parent node has 12 rows: 6 positive and 6 negative. Two candidate questions are compared with Gini.  
Question P sends 2 rows to Yes (both positive) and 10 rows to No (4 positive, 6 negative).  
Question Q sends 6 rows to Yes (5 positive, 1 negative) and 6 rows to No (1 positive, 5 negative).  
A classmate says, "Choose P, because it creates a completely pure child."  
Which evaluation is best supported?

- **A.** Choose P; its pure two-row child gives weighted Gini 2/5, which is below Q's 5/18.
- **B.** Choose Q; its weighted Gini 5/18 is below P's 2/5, so its impurity decrease is larger.
- **C.** Choose P; the pure child makes its decrease from the parent larger than the decrease for Q.
- **D.** Choose Q; equal child sizes always give a lower weighted impurity than unequal child sizes.

---

### Question 3/6

Seven training rows have the numerical input Hours and a binary label <inlineMath>y</inlineMath>, shown as (Hours, <inlineMath>y</inlineMath>): (2,0), (4,1), (4,0), (6,1), (8,1), (8,0), (9,1). CART generates candidate thresholds from this feature.

**I.** The distinct Hours values give four candidate thresholds: <inlineMath>3</inlineMath>, <inlineMath>5</inlineMath>, <inlineMath>7</inlineMath> and <inlineMath>8.5</inlineMath>.

**II.** A threshold on Hours can send the two rows with <inlineMath>\text{Hours}=4</inlineMath> to different children, because their labels differ.

**III.** For the question <inlineMath>\text{Hours} \le 5</inlineMath>, the Yes child has Gini <inlineMath>\frac{4}{9}</inlineMath>.

**IV.** Each candidate threshold is the average of the target labels of two neighbouring rows.

**Which statements are correct?**

- **A.** I and III only.
- **B.** I and II only.
- **C.** II and III only.
- **D.** I, III and IV only.

---

### Question 4/6

A regression tree is grown on six rows. The input is Hours; the target is Test Score.

|  Hours |  1 |  2 |  3 |  4 |  5 |  6 |
|---|---|---|---|---|---|---|
|  Score |  10 |  14 |  20 |  30 |  40 |  50 |  

Two root questions are compared with squared-error CART: <inlineMath>\text{Hours} \le 1.5</inlineMath> and <inlineMath>\text{Hours} \le 3.5</inlineMath>. A student argues: "Hours <inlineMath>\le 1.5</inlineMath> should win, because one child has MSE <inlineMath>0</inlineMath>."

Which evaluation, including the resulting leaf predictions, is best supported?

- **A.** Hours \le 1.5, because it creates a pure leaf with zero MSE; leaf predictions are 10 and 30.8.
- **B.** Hours \le 3.5, because its weighted MSE is 376/9 \approx 41.78, below 142.13; leaf predictions are 14.67 and 40.
- **C.** Hours \le 3.5, because its weighted MSE is 376/9 \approx 41.78, below 142.13; leaf predictions are 14 and 40.
- **D.** Hours \le 1.5, because its weighted MSE is 142.13, below 376/9 \approx 41.78; leaf predictions are 10 and 30.8.

---

### Question 5/6

A node has 8 training rows: 6 positive and 2 negative. A candidate question sends 4 rows to Yes (all positive) and 4 rows to No (2 positive, 2 negative). The No child may predict either class. A student says, "This split is useless, because the number of training errors stays at 2 out of 8."  
Which evaluation is best supported?

- **A.** The claim is correct: unchanged error means the weighted Gini must also remain at 3/8.
- **B.** The claim is incorrect: the weighted Gini rises from 3/8 to 1/2 because the No child has Gini 1/2.
- **C.** The claim is correct: Gini is defined as the error of the majority prediction, so the two cannot differ.
- **D.** The claim is incorrect: the weighted Gini falls from 3/8 to 1/4, even though the error stays at 2/8.

---

### Question 6/6

**A regression tree uses only the input Hours. The four training rows are (Hours, Score): (1,10), (2,12), (2,20), (3,30). The tree is grown with squared-error CART until no further Hours split is possible.I.** The root should be <inlineMath>\text{Hours} \le 1.5</inlineMath>, because it isolates a single row with MSE <inlineMath>0</inlineMath>.

**II.** The root should be <inlineMath>\text{Hours} \le 2.5</inlineMath>, with weighted MSE <inlineMath>14</inlineMath>.

**III.** In the final tree, the two rows with <inlineMath>\text{Hours}=2</inlineMath> share a leaf predicting <inlineMath>16</inlineMath>, and the training MSE is <inlineMath>8</inlineMath>.

**IV.** The training MSE can be driven to <inlineMath>0</inlineMath>, because a deep enough tree can separate any two rows.

**Which statements are correct?**

- **A.** II and III only.
- **B.** I and III only.
- **C.** I and IV only.
- **D.** II and IV only.

---

## Topics covered

**Syllabus units:** 6.1 Decision Trees — CART, Gini & Entropy; 6.2 Overfitting in Trees

- Gini impurity values and its link to misclassification probability, Q1
- Choosing a split by weighted Gini, not by "has a pure child", Q2
- A split can lower weighted Gini even when the error count is unchanged, Q5
- Candidate thresholds as midpoints of distinct values; child Gini, Q3
- Regression trees: weighted MSE to choose the root split, leaf means as predictions, Q4, Q6
- Growing a tree until no split is possible, and the training MSE that remains, Q6
