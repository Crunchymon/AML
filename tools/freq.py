"""Classify every AML question to a topic-map sub-topic and count questions, XP and types.

Usage: python3 -I tools/freq.py portal
Prints a markdown table (sub-topic | questions | XP | types | exam questions) and writes
freq_output.json next to this script.

Classification is a hand-built mapping (built by reading every question), not keyword rules:
the portal questions are long scenario MCQs where keywords mislead. Each question has one
primary sub-topic (counted) and optional secondary sub-topics (used only for Practice links).
XP: contest MCQs carry their own XP in the md ("*XP: n*"); revision-quiz XP is the quiz total
from aml_lists.json split evenly over its questions; coding questions use earnable_points
from the assignment rows JSON.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.path.dirname(HERE), "portal")  # portal/data holds the raw JSON

SUBTOPICS = {
    "1.1": "AI, ML & Types of Learning",
    "1.2": "The ML Project Life Cycle",
    "1.3": "EDA & Data Preprocessing — Missing Values, Outliers, Encoding, Scaling, Leakage",
    "2.1": "Simple Linear Regression — Ordinary Least Squares",
    "2.2": "Multiple Linear Regression — the Normal Equation",
    "2.3": "Gradient Descent — Batch, Stochastic & Mini-batch",
    "2.4": "Regression Metrics — MAE, MSE, RMSE, MAPE, R² & Adjusted R²",
    "2.5": "Classification Metrics — Confusion Matrix, Precision, Recall, F1 & Thresholds",
    "3.1": "Polynomial Regression & Linear Regression Assumptions",
    "3.2": "Bias–Variance Tradeoff, Overfitting & Cross-Validation",
    "3.3": "Feature Selection — Filter, Wrapper & Embedded Methods",
    "3.4": "Principal Component Analysis",
    "3.5": "Regularization — Ridge (L2) & Lasso (L1)",
    "4.1": "Time Series Foundations — Components, Lags, ACF & PACF",
    "4.2": "Forecasting with AR & MA Models",
    "5.1": "Logistic Regression — Sigmoid, Log-Odds & Decision Boundary",
    "5.2": "MLE, Binary Cross-Entropy & Regularized Logistic Regression",
    "5.3": "Multiclass — One-vs-Rest & Softmax",
    "6.1": "Decision Trees — CART, Gini & Entropy",
    "6.2": "Overfitting in Trees — Depth, Pruning & Feature Importance",
    "6.3": "Ensembles — Bagging & Random Forest",
    "6.4": "Boosting — Gradient Boosting",
    "7.1": "K-Means — Elbow Method, K-Means++ & Silhouette Score",
    "7.2": "Density-Based Clustering — DBSCAN",
    "7.3": "Gaussian Mixture Models — Soft Clustering",
    "8.1": "End-to-End ML Pipeline",
}


def heading(num):
    return f"{num} {SUBTOPICS[num]}"


# file -> {sub-topic: "question ranges"} (primary classification)
PRIMARY = {
    "quizzes/Quiz_01_Semi_Supervised_Learning.md": {"1.1": "1", "1.2": "2"},
    "quizzes/Quiz_02_Python_Exploratory_Data_Analysis_EDA.md": {"1.3": "1,3-5", "1.2": "2"},
    "quizzes/Quiz_03_Linear_Regression.md": {"2.1": "1-5"},
    "quizzes/Quiz_04_Multiple_Linear_Regression.md": {"2.2": "1-4"},
    "quizzes/Quiz_05_Gradient_Descent.md": {"2.3": "1-14,18-26,28,33-35", "2.2": "15-17,27,29-32"},
    "quizzes/Quiz_06_Evaluation_Metrics.md": {"2.4": "1-18"},
    "quizzes/Quiz_07_Adjusted_R_Squared_Score.md": {"2.4": "1,6", "2.5": "2-5"},
    "quizzes/Quiz_08_Model_Tuning.md": {"3.2": "1-7,9-14", "3.1": "8"},
    "quizzes/Quiz_09_Feature_Selection.md": {"3.3": "1"},
    "quizzes/Quiz_10_Feature_Extraction.md": {"3.4": "1-13"},
    "quizzes/Quiz_11_Regularization.md": {"3.5": "1-16"},
    "quizzes/Quiz_12_Time_Series_Modelling.md": {"4.1": "1-4,6,8", "4.2": "5,7"},
    "quizzes/Quiz_13_Classification_Models.md": {
        "5.1": "1-6,9-16,18,22,24-27", "5.2": "7,8,17,19-21,23,28"},
    "quizzes/Quiz_14_Binary_Cross_Entropy.md": {"5.2": "1-8"},
    "quizzes/Lab_Quiz_01_Feature_Selection.md": {"3.3": "1-11"},
    "quizzes/Lab_Quiz_02_Multinomial_Logistic_Regression.md": {"6.1": "1-4"},
    "quizzes/Lab_Quiz_03_CART_Algorithm.md": {"6.1": "1-6"},
    "quizzes/Lab_Quiz_04_Ensemble_Models.md": {"6.4": "1-10"},
    "contests/Advanced_Machine_Learning_Contest_1_2024_Batch.md": {
        "3.3": "1,2,7", "3.2": "3-5,30", "3.1": "6,15,16", "2.3": "8,9,14,20,27",
        "2.2": "10,21,23", "1.3": "11,25", "2.1": "12,22,24", "1.2": "13",
        "2.4": "17-19,28,29", "2.5": "26"},
    "contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_1_Co.md": {
        "5.1": "1", "1.3": "2", "2.1": "3", "5.2": "4"},
    "contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_2_MC.md": {
        "3.2": "1,19,20", "5.3": "2", "1.3": "3", "3.3": "4,10,22", "2.2": "5",
        "2.3": "6,21", "1.2": "7", "1.1": "8", "3.5": "9,16", "2.5": "11-13",
        "2.1": "14", "3.4": "15", "2.4": "17", "4.1": "18", "5.2": "23", "3.1": "24"},
    "assignments/AML_01_CN_lab_ALB_Section_E.md": {"none": "1"},
    "assignments/Lab_01_Python_Exploratory_Data_Analysis_EDA_Handling_miss.md": {"1.3": "1"},
    "assignments/Lab_02_Python_Exploratory_Data_Analysis_EDA_Handling_miss_part2.md": {"1.3": "1"},
    "assignments/Lab_03_Gradient_Batch_Gradient_Descent_Learning_Rate_Epoc.md": {"2.3": "1"},
    "assignments/Lab_04_Gradient_Batch_Gradient_Descent_Learning_Rate_Epoc_part2.md": {
        "2.1": "1,2", "2.4": "3", "2.2": "4"},
    "assignments/Lab_05_Stochastic_Gradient_Descent_Mini_batch_Gradient_De.md": {"2.3": "1"},
    "assignments/Lab_06_Stochastic_Gradient_Descent_Mini_batch_Gradient_De_part2.md": {"2.3": "1"},
    "assignments/Lab_07_Evaluation_Metrics_Regression_Metrics_Mean_Absolut.md": {"2.4": "1"},
    "assignments/Lab_08_Evaluation_Metrics_Regression_Metrics_Mean_Absolut_part2.md": {"2.4": "1"},
    "assignments/Lab_09_Polynomial_Regression_Linear_regression_assumption.md": {"3.1": "1,2"},
    "assignments/Lab_10_Polynomial_Regression_Linear_regression_assumption_part2.md": {"3.2": "1,2"},
    "assignments/Lab_11_Feature_Selection_Curse_of_Dimensionality_Filter_M.md": {"3.3": "1"},
    "assignments/Lab_12_Feature_Selection_Curse_of_Dimensionality_Filter_M_part2.md": {"3.4": "1"},
    "assignments/Lab_13_Principal_Component_Analysis_PCA_Orthogonality_Cov.md": {"3.4": "1"},
    "assignments/Lab_14_Scree_Plot_Regularization_Ridge_Regression_Lasso_R.md": {"3.5": "1"},
    "assignments/Lab_15_Time_Series_Modelling_Time_Series_Data_Time_Series.md": {"4.2": "1", "4.1": "2"},
    "assignments/Lab_16_Time_Series_Modelling_Time_Series_Data_Time_Series_part2.md": {"4.1": "1,2"},
    "assignments/Lab_17_Moving_Average_MA_Model_Classification_Models_Logi.md": {"5.1": "1"},
    "assignments/Lab_18_Multinomial_Logistic_Regression_Softmax_Function_T.md": {"6.1": "1"},
    "assignments/Lab_19_CART_Algorithm_Gini_Index_Entropy_in_DT_Handling_O.md": {"6.1": "1", "6.2": "2"},
}

C1 = "contests/Advanced_Machine_Learning_Contest_1_2024_Batch.md"
MS1 = "contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_1_Co.md"
MS2 = "contests/Advanced_Machine_Learning_Mid_Semester_Examination_Part_2_MC.md"

# (file, question) -> secondary sub-topics (Practice links only, not counted)
SECONDARY = {
    (C1, 12): ["2.3", "3.2"], (C1, 23): ["2.1"], (C1, 30): ["2.4"],
    (MS1, 1): ["2.5"], (MS1, 2): ["5.1", "2.5", "8.1"], (MS1, 4): ["3.4", "2.3", "8.1"],
    (MS2, 2): ["5.1", "5.2", "3.1"], (MS2, 9): ["3.2"], (MS2, 15): ["1.3"], (MS2, 18): ["4.2"],
    (MS2, 20): ["3.5"], (MS2, 24): ["4.1"],
    ("quizzes/Quiz_02_Python_Exploratory_Data_Analysis_EDA.md", 2): ["2.3"],
    ("quizzes/Quiz_02_Python_Exploratory_Data_Analysis_EDA.md", 5): ["3.3"],
    ("quizzes/Quiz_05_Gradient_Descent.md", 30): ["3.1"],
    ("quizzes/Quiz_08_Model_Tuning.md", 8): ["2.2"],
    ("quizzes/Quiz_11_Regularization.md", 1): ["3.2"],
    ("quizzes/Quiz_12_Time_Series_Modelling.md", 2): ["3.2"],
    ("quizzes/Quiz_13_Classification_Models.md", 17): ["3.5"],
    ("quizzes/Quiz_14_Binary_Cross_Entropy.md", 4): ["3.5"],
    ("quizzes/Lab_Quiz_01_Feature_Selection.md", 10): ["1.3"],
    ("quizzes/Lab_Quiz_02_Multinomial_Logistic_Regression.md", 4): ["6.2"],
    ("quizzes/Lab_Quiz_03_CART_Algorithm.md", 6): ["6.2"],
    ("assignments/Lab_04_Gradient_Batch_Gradient_Descent_Learning_Rate_Epoc_part2.md", 4): ["1.3"],
    ("assignments/Lab_19_CART_Algorithm_Gini_Index_Entropy_in_DT_Handling_O.md", 1): ["2.5"],
}

EXAM_FILES = {C1: "C1", MS1: "MS", MS2: "MS"}


def label(rel):
    """Short link label for a practice file."""
    base = os.path.basename(rel)[:-3]
    if rel == C1:
        return "Contest_1"
    if rel == MS1:
        return "Mid_Sem_P1_Coding"
    if rel == MS2:
        return "Mid_Sem_P2_MCQ"
    m = re.match(r"(Lab_Quiz_\d+|Quiz_\d+|Lab_\d+|AML_\d+)", base)
    return m.group(1) if m else base


def link(rel, pipe="|"):
    return f"[[portal/{rel[:-3]}{pipe}{label(rel)}]]"


def expand(spec):
    out = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def parse_md(path):
    """Return {qnum: {"title", "xp", "numeric"}} from a generated md file."""
    s = open(path).read()
    body = s.split("## Questions", 1)[1].split("## Topics covered")[0]
    parts = re.split(r"^### Question (\d+)/\d+(?::\s*(.*))?$", body, flags=re.M)
    qs = {}
    for i in range(1, len(parts), 3):
        n, title, text = int(parts[i]), (parts[i + 1] or "").strip(), parts[i + 2]
        xp = re.search(r"^\*XP: ([\d.]+)\*", text, flags=re.M)
        qs[n] = {"title": title, "xp": float(xp.group(1)) if xp else None,
                 "numeric": "Numerical answer type" in text}
    return qs, s


def xp_sources():
    lists = json.load(open(os.path.join(RAW, "data", "aml_lists.json")))
    quiz_xp = {}
    for course in lists.values():
        for key in ("quiz", "quizcontest"):
            for it in course.get(key, []):
                quiz_xp[it["hash"]] = (it.get("earnable_xp") or {}).get("earnable_points")
    title_xp = {}
    for f in ("rows_aml_assign.json", "rows_aml_contest_assign.json", "rows_lab_assign.json"):
        for it in json.load(open(os.path.join(RAW, "data", "build", f)))["items"]:
            title_xp[it["question"]["question_title"].strip()] = it["question"]["earnable_points"]
    return quiz_xp, title_xp


def classify(vault):
    quiz_xp, title_xp = xp_sources()
    rows = []  # one per question
    for rel, spec in PRIMARY.items():
        qs, text = parse_md(os.path.join(vault, rel))
        mapped = {q: st for st, rng in spec.items() for q in expand(rng)}
        assert sorted(mapped) == sorted(qs), (rel, sorted(set(qs) ^ set(mapped)))
        coding = rel.startswith("assignments/") or rel == MS1
        h = re.search(r"/assessment/(\w+)", text)
        per_q = None
        if h and quiz_xp.get(h.group(1)) and rel not in (C1, MS2):
            per_q = quiz_xp[h.group(1)] / len(qs)
        for q, st in sorted(mapped.items()):
            info = qs[q]
            if coding:
                xp, kind = title_xp.get(info["title"], 0), "coding"
            else:
                xp = info["xp"] if info["xp"] is not None else (per_q or 0)
                kind = "numeric" if info["numeric"] else "MCQ"
            rows.append({"file": rel, "q": q, "sub": st, "xp": xp, "type": kind,
                         "exam": EXAM_FILES.get(rel), "also": SECONDARY.get((rel, q), [])})
    return rows


def summarise(rows):
    out = {}
    for r in rows:
        if r["sub"] == "none":
            continue
        d = out.setdefault(r["sub"], {"questions": 0, "xp": 0.0, "types": {}, "exam": {}, "exam_xp": 0.0})
        d["questions"] += 1
        d["xp"] += r["xp"]
        d["types"][r["type"]] = d["types"].get(r["type"], 0) + 1
        if r["exam"]:
            d["exam"][r["exam"]] = d["exam"].get(r["exam"], 0) + 1
            d["exam_xp"] += r["xp"]
    return out


def practice_files(rows):
    """sub-topic -> ordered list of practice files (primary or secondary)."""
    order = {"quizzes": 0, "contests": 1, "assignments": 2}
    res = {}
    for r in rows:
        for st in [r["sub"]] + r["also"]:
            if st != "none" and r["file"] not in res.setdefault(st, []):
                res[st].append(r["file"])
    for st in res:
        res[st].sort(key=lambda f: (order[f.split("/")[0]], f))
    return res


def main(vault):
    rows = classify(vault)
    summ = summarise(rows)
    print(f"Questions classified: {len(rows)} ({sum(1 for r in rows if r['sub'] == 'none')} not AML content)")
    print("| Sub-topic | Questions | XP | Types | Exam Qs (C1/MS) | Exam XP |")
    print("|---|---|---|---|---|---|")
    for st in SUBTOPICS:
        d = summ.get(st)
        if not d:
            print(f"| {st} {SUBTOPICS[st]} | 0 | 0 | none | 0 | 0 |")
            continue
        types = ", ".join(f"{n} {t}" for t, n in sorted(d["types"].items(), key=lambda x: -x[1]))
        exam = ", ".join(f"{k} {v}" for k, v in sorted(d["exam"].items())) or "0"
        print(f"| {st} {SUBTOPICS[st]} | {d['questions']} | {d['xp']:.0f} | {types} | {exam} | {d['exam_xp']:.0f} |")
    json.dump({"rows": rows, "summary": summ}, open(os.path.join(HERE, "freq_output.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
