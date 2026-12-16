# Multinomial Logistic Regression, Softmax Function, Tree-Based Models, Decision T ... - Revision

- **Subject:** AML Lab 1 - E
- **Type:** Lecture revision quiz
- **Date:** 04 Nov 2026
- **Questions:** 4
- **Original link:** https://my.newtonschool.co/course/ikkfgdbw9xj4/assessment/isk9bfh98pte
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=ikkfgdbw9xj4
- **Portal topic tags:** Decision Trees

---

## Questions

### Question 1/4

A placement tree is built as follows. **A**: Ask <inlineMath>\text{Hours} > 4</inlineMath>? If No, go to leaf **B** (Not Placed). If Yes, go to node **C**: Ask <inlineMath>\text{Mock} > 60</inlineMath>? If No, go to leaf **D** (Not Placed); if Yes, go to leaf **E** (Placed). Here, Hours is hours studied and Mock is the mock-test score.

**I.** Node A is at depth <inlineMath>0</inlineMath>, and leaves D and E are at depth <inlineMath>2</inlineMath>.

**II.** C is a decision node and is also a child of A.

**III.** A student with <inlineMath>\text{Hours}=3</inlineMath> reaches leaf B without answering the Mock question.

**IV.** A Yes answer at node A means the model predicts Placed for that student.

**Which statements are correct?**

- **A.** I and II only.
- **B.** I, II and IV only.
- **C.** I, II and III only.
- **D.** II, III and IV only.

---

### Question 2/4

A tree predicts Placed using Attendance and Hours. **Root**: ask <inlineMath>\text{Attendance} \gt 70</inlineMath>? If No, predict Not Placed. If Yes, ask <inlineMath>\text{Hours} \gt 5</inlineMath> only in this branch: No gives Not Placed and Yes gives Placed.

Four new students are given as (Hours, Attendance %): S = (6, 65), T = (4, 90), U = (7, 72), V = (5, 71).

**Which statement about their predictions is correct?**

- **A.** Only U is Placed; S stops at the first question, while T and V fail the Hours question.
- **B.** S and U are Placed; both have Hours above 5, so Attendance does not change their outcome.
- **C.** T and U are Placed; T has the highest Attendance, which is enough to pass the second question.
- **D.** U and V are Placed; V has Attendance above 70, and Hours equal to 5 satisfies the second question.

---

### Question 3/4

**A six-row table has Hours, Mentor (Yes/No) and label <inlineMath>y</inlineMath> (1 = Selected): A (1, <inlineMath>\text{No}</inlineMath>, 0), B (2, <inlineMath>\text{Yes}</inlineMath>, 1), C (4, <inlineMath>\text{Yes}</inlineMath>, 1), D (5, <inlineMath>\text{Yes}</inlineMath>, 0), E (3, <inlineMath>\text{No}</inlineMath>, 0), F (6, <inlineMath>\text{No}</inlineMath>, 0).**

The root question <inlineMath>\text{Mentor}=\text{Yes}</inlineMath> has the lowest weighted Gini (<inlineMath>\frac{2}{9}</inlineMath>) among all root candidates. Rows A, E, F (all <inlineMath>y=0</inlineMath>) become a pure leaf, and B, C, D form a mixed Yes child that is split further.

**I.** The next search uses only rows B, C and D.

**II.** Mentor remains a useful question inside this child because it was chosen at the root.

**III.** The valid local thresholds are <inlineMath>\text{Hours} \le 3</inlineMath> and <inlineMath>\text{Hours} \le 4.5</inlineMath>.

**IV.** The question <inlineMath>\text{Hours} \le 4.5</inlineMath> gives weighted Gini <inlineMath>0</inlineMath> in this child.

**Which statements are correct?**

- **A.** I, II and III only.
- **B.** II, III and IV only.
- **C.** I, III and IV only.
- **D.** I, II and IV only.

---

### Question 4/4

**A regression tree predicts test scores from Hours (studied) and other inputs.I.** Replacing Hours by <inlineMath>\text{Hours} \times 60</inlineMath> (minutes) leaves the row groups created by the best Hours thresholds unchanged.

**II.** A tree with one leaf per training row has training MSE <inlineMath>0</inlineMath>, so it must predict unseen rows accurately.

**III.** A leaf containing the targets <inlineMath>10</inlineMath>, <inlineMath>12</inlineMath> and <inlineMath>20</inlineMath> predicts <inlineMath>14</inlineMath>, the mean of its targets.

**IV.** A depth-<inlineMath>4</inlineMath> tree with <inlineMath>31</inlineMath> nodes must evaluate all <inlineMath>15</inlineMath> internal questions to predict one new row.

**Mark each statement True (T) or False (F), in order.**

- **A.** T; T; F; F.
- **B.** F; F; T; T.
- **C.** T; F; T; F.
- **D.** T; F; F; T.

---

## Topics covered

**Syllabus units:** 6.1 Decision Trees — CART, Gini & Entropy; 6.2 Overfitting in Trees

The quiz title says multinomial logistic regression, but every question is on decision trees.

- Tree structure: depth, decision nodes, leaves, root-to-leaf paths, Q1
- Tracing new rows through a tree to predictions, Q2
- Recursive CART search inside a child node, candidate thresholds and child Gini, Q3
- Regression trees: rescaling inputs, leaf mean prediction, one-path evaluation, and a zero-training-error tree that overfits, Q4
