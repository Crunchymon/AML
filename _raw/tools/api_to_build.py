"""Convert data saved with the portal's own API (see references/portal.md, "API route") into the
input files build_md.py reads.

Usage: python3 -I api_to_build.py <config.json> <data_dir>

Reads from <data_dir>:
  <p>lists.json                {courseHash: {quiz, quizcontest, assign, contest_assign}}  (list API results)
  <p>quizzes.json              {assessmentHash: /assessment/h/<a>/questions/ response}
  <p>assignment_questions.json {"<assignmentHash>/<questionHash>": /question/h/<q>/details/ response}
where <p> is the config's file_prefix (e.g. "aml_").
Writes (into <data_dir>/build/): list_<key>_quiz.json, list_<key>_quizcontest.json, quiz_<hash>.json,
rows_<key>_assign.json, rows_<key>_contest_assign.json, pg_<code>.json.
Then run: build_md.py <config_without_prefix> <data_dir>/build <vault>  (this script writes that config too).
"""
import json
import os
import sys

cfg_path, data = sys.argv[1], sys.argv[2]
cfg = json.load(open(cfg_path))
p = cfg.get("file_prefix", "")
out = os.path.join(data, "build")
os.makedirs(out, exist_ok=True)

lists = json.load(open(os.path.join(data, f"{p}lists.json")))
quizzes = json.load(open(os.path.join(data, f"{p}quizzes.json")))
details = json.load(open(os.path.join(data, f"{p}assignment_questions.json")))

PG_SLUG = {"Game": "game", "Newton Box": "newton-box", "Subjective Text AI": "subjective",
           "Subjective": "subjective", "Coding": "code", "Frontend": "frontend"}


def dump(name, obj):
    with open(os.path.join(out, name), "w") as f:
        json.dump(obj, f)


def topic_names(ts):
    return [t.get("title", t.get("slug", "")) if isinstance(t, dict) else str(t) for t in (ts or [])]


missing = []
for subj in cfg["subjects"]:
    key, course = subj["key"], subj["course"]
    L = lists.get(course, {})
    for kind in ("quiz", "quizcontest"):
        # newest first (build_md reverses to number oldest first)
        items = sorted(L.get(kind, []), key=lambda a: a.get("start_timestamp") or "", reverse=True)
        if not items:
            continue
        for a in items:
            a["topics"] = topic_names(a.get("topics"))
        dump(f"list_{key}_{kind}.json", items)
        for a in items:
            q = quizzes.get(a["hash"])
            if not q or q.get("__status"):
                missing.append(("quiz", a["title"]))
                continue
            dump(f"quiz_{a['hash']}.json", {"title": q.get("assessment_title") or a["title"],
                                             "questions": q.get("questions", [])})
    for kind, name in (("assign", "assign"), ("contest_assign", "contest_assign")):
        groups = sorted(L.get(kind, []), key=lambda g: str(g.get("start_timestamp") or ""), reverse=True)
        if not groups:
            continue
        rows = {"page": f"https://my.newtonschool.co/course/{cfg['sem']}/details?tab=course&subTab="
                        f"{'Contest' if kind == 'contest_assign' else 'Assignments'}&subject={course}",
                "groupTitles": [], "items": []}
        for g in groups:
            items = []
            for q in g.get("assignment_questions", []):
                d = details.get(f"{g['hash']}/{q['hash']}")
                if not d or d.get("__status") or not d.get("assignment_question"):
                    missing.append(("assignment", g["title"] + " / " + q["question_title"]))
                    continue
                aq = dict(d["assignment_question"])
                aq.setdefault("question_title", q.get("question_title", ""))
                if not aq.get("question_title"):
                    aq["question_title"] = q.get("question_title", "")
                slug = d.get("type") or PG_SLUG.get(aq.get("question_type_text"), "code")
                code = d["hash"]
                q2 = dict(q)
                q2["topics"] = topic_names(q.get("topics") or aq.get("topics"))
                items.append({"courseHash": course, "assignmentHash": g["hash"], "question": q2,
                              "playground": f"/playground/{slug}/{code}/"})
                dump(f"pg_{code}.json", {"url": f"https://my.newtonschool.co/playground/{slug}/{code}/",
                                         "question": aq})
            if items:
                rows["groupTitles"].append(g["title"])
                rows["items"] += items
        # build_md numbers assignments oldest-first by reversing the list; the API is newest-first too
        dump(f"rows_{key}_{name}.json", rows)

cfg2 = dict(cfg)
cfg2.pop("file_prefix", None)
json.dump(cfg2, open(os.path.join(out, "config.json"), "w"), indent=2)
print("wrote", len(os.listdir(out)), "files to", out)
for m in missing:
    print("  missing", *m)
