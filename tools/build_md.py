"""Build Obsidian-ready Markdown for a Newton School subject's quizzes, contests and assignments
from the raw portal JSON saved by portal_snippets.js.

Usage: python3 -I build_md.py <config.json> <data_dir> <vault_dir>

config.json:
{
  "sem": "<semester hash from /course/<sem>/details>",
  "subjects": [
    {"key": "mca", "course": "<subject course hash>", "name": "MCA - E (Modern Computer Architecture)",
     "short": "MCA", "title_prefix": "MCA |"},
    {"key": "lab", "course": "<lab course hash>", "name": "MCA - Lab - E", "short": "Lab", "title_prefix": "MCA |"}
  ]
}
Optional "file_prefix": "mca_" if the files still carry the download prefix.
Data files (any missing ones are skipped): list_<key>_quiz.json, list_<key>_quizcontest.json,
quiz_<assessmentHash>.json, rows_<key>_assign.json, rows_<key>_contest_assign.json, pg_<playgroundCode>.json.
Writes <vault>/{quizzes,contests,assignments}/*.md (+ images/). A '<!-- TOPICS -->' line marks where
the hand-written "Topics covered" section goes.
"""
import html
import json
import os
import re
import sys
import urllib.request
from datetime import datetime
from html.parser import HTMLParser

CFG_PATH, DATA, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
with open(CFG_PATH) as _f:
    CFG = json.load(_f)
BASE = "https://my.newtonschool.co"
SEM = CFG["sem"]


PREFIX = CFG.get("file_prefix", "")  # e.g. "mca_" if files kept the download prefix


def _path(name):
    for cand in (PREFIX + name, name):
        if os.path.exists(os.path.join(DATA, cand)):
            return os.path.join(DATA, cand)
    return os.path.join(DATA, PREFIX + name)


def load(name):
    with open(_path(name)) as f:
        return json.load(f)


def has(name):
    return os.path.exists(_path(name))


# ---------------- HTML -> Markdown ----------------
class H2M(HTMLParser):
    def __init__(self, img_cb):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.img_cb = img_cb
        self.in_pre = 0
        self.in_code = 0
        self.list_stack = []
        self.href = None
        self.in_cell = 0
        self.rows_done = 0
        self.cols = 0
        self.skip = 0  # inside <style>/<script>/<head>: drop content

    def w(self, s):
        if self.in_cell and not self.in_pre:
            s = s.replace("\n", " ").replace("|", "\\|") if s not in (" | ",) else s
        self.out.append(s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("style", "script", "head", "title"):
            self.skip += 1
            return
        if self.skip:
            return
        if tag in ("br",):
            self.w("\n" if self.in_pre else "  \n")
        elif tag in ("p", "div"):
            self.w("\n\n")
        elif tag in ("strong", "b"):
            self.w("**")
        elif tag in ("em", "i"):
            self.w("*")
        elif tag == "code" and not self.in_pre:
            self.in_code += 1
            self.w("`")
        elif tag == "pre":
            self.in_pre += 1
            self.w("\n\n```\n")
        elif tag in ("ul", "ol"):
            self.list_stack.append([tag, 0])
            self.w("\n")
        elif tag == "li":
            depth = len(self.list_stack) - 1
            if self.list_stack and self.list_stack[-1][0] == "ol":
                self.list_stack[-1][1] += 1
                self.w("\n" + "   " * depth + f"{self.list_stack[-1][1]}. ")
            else:
                self.w("\n" + "   " * max(depth, 0) + "- ")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.w("\n\n#### ")
        elif tag == "img":
            src = a.get("src", "")
            self.w(self.img_cb(src))
        elif tag == "a":
            self.href = a.get("href")
            self.w("[")
        elif tag == "sup":
            self.w("^")
        elif tag == "table":
            self.rows_done = 0
            self.w("\n\n")
        elif tag == "tr":
            self.cols = 0
            self.out.append("\n|")
        elif tag in ("td", "th"):
            self.cols += 1
            self.in_cell += 1
            self.out.append(" ")
        elif tag == "hr":
            self.w("\n\n---\n\n")

    def handle_endtag(self, tag):
        if tag in ("style", "script", "head", "title"):
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag in ("strong", "b"):
            self.w("**")
        elif tag in ("em", "i"):
            self.w("*")
        elif tag == "code" and not self.in_pre:
            self.in_code -= 1
            self.w("`")
        elif tag == "pre":
            self.in_pre -= 1
            if self.out:
                self.out[-1] = self.out[-1].rstrip()
            self.w("\n```\n\n")
        elif tag in ("ul", "ol"):
            if self.list_stack:
                self.list_stack.pop()
            self.w("\n")
        elif tag in ("p", "div"):
            self.w("\n\n")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.w("\n\n")
        elif tag == "a":
            self.w(f"]({self.href})" if self.href else "]")
            self.href = None
        elif tag in ("td", "th"):
            self.in_cell = max(0, self.in_cell - 1)
            self.out.append(" |")
        elif tag == "tr":
            self.rows_done += 1
            if self.rows_done == 1 and self.cols:
                self.out.append("\n|" + "---|" * self.cols)
        elif tag == "table":
            self.out.append("\n\n")

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_pre:
            if self.out and self.out[-1].endswith("```\n"):
                data = data.lstrip("\n")
            self.w("\n".join(l.rstrip() for l in data.split("\n")))
        else:
            self.w(re.sub(r"[ \t\r\n]+", " ", data))


def fix_inline_code(md):
    # `a`<br>`b` inside code spans that had <br> -> turn multi-line code spans into fenced blocks
    def repl(m):
        body = m.group(1)
        if "\n" in body:
            lines = [l.rstrip() for l in body.replace("  \n", "\n").split("\n")]
            return "\n\n```\n" + "\n".join(l.strip() for l in lines) + "\n```\n\n"
        return m.group(0)
    return re.sub(r"(?<!`)`([^`]+)`(?!`)", repl, md)


def tidy_outside_fences(md):
    parts = re.split(r"(```.*?```)", md, flags=re.S)
    for k in range(0, len(parts), 2):  # even indexes are outside fences
        p = parts[k]
        p = re.sub(r"\n +(?![-*] |\d+\. )(?=\S)", "\n", p)
        p = re.sub(r"^ +(?![-*] |\d+\. )(?=\S)", "", p)
        p = re.sub(r"\n[ \t]+\n", "\n\n", p)
        parts[k] = p
    return "".join(parts)


def to_md(s, img_cb):
    if s is None:
        return ""
    # Portal fill-in-the-blank markers look like [[name]]; Obsidian would treat them as wikilinks.
    s = re.sub(r"\[\[([^\[\]]{1,40})\]\]", r"`[\1]`", str(s))
    if not re.search(r"<[a-zA-Z/][^>]*>", s):
        # plain text (may still contain entities and CRLF)
        return html.unescape(s).replace("\r\n", "\n").strip()
    p = H2M(img_cb)
    p.feed(s.replace("\r\n", "\n"))
    p.close()
    md = "".join(p.out)
    md = md.replace(" ", " ")
    md = fix_inline_code(md)
    md = re.sub(r"\*\*\s*\*\*", "", md)
    md = re.sub(r"[ \t]+\n", lambda m: "  \n" if m.group(0).startswith("  ") else "\n", md)
    md = tidy_outside_fences(md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip()


# ---------------- images ----------------
class Images:
    def __init__(self, folder):
        self.folder = folder
        self.count = 0

    def cb(self, src):
        if src.startswith("data:image/"):
            # inline image: decode and save under a content-hash name
            import base64, hashlib
            m = re.match(r"data:image/([a-zA-Z0-9.+-]+);base64,(.*)", src, re.S)
            if not m:
                return ""
            raw = base64.b64decode(m.group(2))
            ext = {"jpeg": "jpg", "svg+xml": "svg"}.get(m.group(1), m.group(1))
            name = hashlib.md5(raw).hexdigest()[:16] + "." + ext
            os.makedirs(os.path.join(self.folder, "images"), exist_ok=True)
            local = os.path.join(self.folder, "images", name)
            if not os.path.exists(local):
                with open(local, "wb") as f:
                    f.write(raw)
            return f"\n\n![image](images/{name})\n\n"
        src = src.split("?")[0]
        if not src:
            return ""
        name = os.path.basename(src)
        os.makedirs(os.path.join(self.folder, "images"), exist_ok=True)
        local = os.path.join(self.folder, "images", name)
        if not os.path.exists(local):
            try:
                req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=30) as r, open(local, "wb") as f:
                    f.write(r.read())
                self.count += 1
            except Exception as e:  # keep the remote link if download fails
                print("IMG FAIL", src, e)
                return f"\n\n![image]({src})\n\n"
        return f"\n\n![image](images/{name})\n\n*(original: {src})*\n\n"


def slug(s, n=60):
    s = re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")
    return s[:n].rstrip("_")


def fmt_date(ts):
    if not ts:
        return ""
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00")).strftime("%d %b %Y")
    except Exception:
        return str(ts)


def quote_block(text):
    return "\n".join("> " + l if l.strip() else ">" for l in text.split("\n"))


# ---------------- quizzes ----------------
def render_mcq(i, total, q, imgs):
    m = q["multiple_choice_question"]
    t = m.get("question_type")
    L = [f"### Question {i}/{total}", ""]
    marks = (q.get("earnable_points") or {}).get("earnable_points")
    if marks is not None:
        L += [f"*XP: {marks}*", ""]
    L += [to_md(m.get("question_text"), imgs.cb), ""]
    if m.get("question_thumbnail"):
        L += [imgs.cb(m["question_thumbnail"]).strip(), ""]
    ans_lines = []
    if t == 1:  # single-correct MCQ
        letters = "ABCDE"
        for idx, ch in enumerate(letters):
            txt = m.get(f"choice_{ch}_text")
            img = m.get(f"choice_{ch}_image")
            if not txt and not img:
                continue
            body = to_md(txt, imgs.cb) if txt else ""
            if img:
                body = (body + " " + imgs.cb(img).strip()).strip()
            if "\n" in body:
                L.append(f"- **{ch}.**")
                L.append("")
                L.append("  ```")
                L += ["  " + l for l in html.unescape(txt).replace("\r\n", "\n").split("\n")]
                L.append("  ```")
            else:
                L.append(f"- **{ch}.** {body}")
        L.append("")
        cc = m.get("correct_choice_text") or (letters[m["correct_choice"] - 1] if m.get("correct_choice") else None)
        if cc:
            ans_lines.append(f"**Correct answer:** {cc}")
    elif t == 2:  # numeric / fill answer
        L += ["*(Numerical answer type)*", ""]
        if m.get("correct_puzzle_answer"):
            ans_lines.append(f"**Correct answer:** {m['correct_puzzle_answer']}")
    elif t == 3:  # named blanks
        maps = m.get("key_value_correct_answer_mappings") or []
        L += ["*(Fill in the blanks: " + ", ".join(f"`{x['name']}`" for x in maps) + ")*", ""]
        if maps:
            ans_lines.append("**Correct answers:** " + "; ".join(f"{x['name']} = {x['correct_answer']}" for x in maps))
    elif t == 4:  # match the column
        mc = m.get("match_the_columns") or {}
        left = mc.get("left_items") or []
        right = mc.get("right_items") or []
        L += ["| # | Column A | Column B |", "|---|---|---|"]
        for k in range(max(len(left), len(right))):
            a = left[k]["text"] if k < len(left) else ""
            b = right[k]["text"] if k < len(right) else ""
            L.append(f"| {k+1} | {html.unescape(a)} | {html.unescape(b)} |")
        L.append("")
        maps = m.get("key_value_correct_answer_mappings") or []
        if maps:
            ans_lines.append("**Correct matching:**")
            ans_lines += [f"- {html.unescape(x['display_text'] or x['name'])} → {html.unescape(x['correct_answer'])}" for x in maps]
    else:
        L += [f"*(question type {t})*", ""]
    expl = to_md(m.get("correct_choice_explanation"), imgs.cb)
    if expl:
        ans_lines += ["", "**Explanation:** " + expl]
    if ans_lines:
        L += ["<details><summary>Answer</summary>", "", *ans_lines, "", "</details>", ""]
    return L


_USED = set()


def unique(folder, fname):
    """Never let two outputs share a file name (contests often reuse titles)."""
    base, ext = os.path.splitext(fname)
    cand, n = fname, 1
    while os.path.join(folder, cand) in _USED:
        n += 1
        cand = f"{base}_part{n}{ext}"
    _USED.add(os.path.join(folder, cand))
    return cand


def write_quiz(folder, fname, meta_lines, data, imgs_folder=None):
    fname = unique(folder, fname)
    os.makedirs(folder, exist_ok=True)
    imgs = Images(folder)
    qs = data["questions"]
    L = [f"# {data['title']}", ""] + meta_lines + ["", "---", "", "## Questions", ""]
    for i, q in enumerate(qs, 1):
        L += render_mcq(i, len(qs), q, imgs)
        L += ["---", ""]
    L += ["## Topics covered", "", "<!-- TOPICS -->", ""]
    path = os.path.join(folder, fname)
    with open(path, "w") as f:
        f.write("\n".join(L))
    return path


# ---------------- coding / subjective ----------------
def render_problem(i, total, item, pg, imgs):
    q = pg["question"]
    L = [f"### Question {i}/{total}: {html.unescape(q['question_title'])}", ""]
    diff = {1: "Easy", 2: "Medium", 3: "Hard"}.get(q.get("difficulty_type"), "")
    kind = q.get("question_type_text") or ""
    langs = ", ".join(x.get("language_text", "") for x in (q.get("assignment_question_language_mappings") or []))
    tags = ", ".join((item["question"].get("topics") or []))
    meta = [f"**Type:** {kind}" + (f" ({langs})" if langs else "")]
    if diff:
        meta.append(f"**Difficulty:** {diff}")
    if tags:
        meta.append(f"**Portal topic tag:** {tags}")
    L += [" · ".join(meta), "", f"**Original link:** {pg['url']}", ""]
    L += [to_md(q.get("question_text"), imgs.cb), ""]
    if q.get("question_thumbnail"):
        L += [imgs.cb(q["question_thumbnail"]).strip(), ""]
    for key, label in (("input", "Input"), ("output", "Output"), ("constraints", "Constraints")):
        v = q.get(key)
        if v and str(v).strip() and str(v).strip().upper() != "N/A" or (key == "constraints" and v):
            txt = to_md(v, imgs.cb)
            plain = html.unescape(str(v)).replace("\r\n", "\n").strip()
            looks_like_data = all(len(l.split()) <= 4 for l in plain.split("\n"))
            if key in ("input", "output") and not re.search(r"<[a-z]", str(v)) and looks_like_data:
                L += [f"**{label}:**", "", "```", html.unescape(str(v)).replace("\r\n", "\n").strip(), "```", ""]
            else:
                L += [f"**{label}:**", "", txt, ""]
    if q.get("example"):
        ex = str(q["example"])
        if re.search(r"<[a-z]", ex):
            L += ["**Example:**", "", to_md(ex, imgs.cb), ""]
        else:
            L += ["**Example:**", "", "```", html.unescape(ex).replace("\r\n", "\n").strip(), "```", ""]
    starter = None
    for lm in q.get("assignment_question_language_mappings") or []:
        code = "".join(filter(None, [lm.get("pre_function_code"), lm.get("function_code"), lm.get("post_function_code")]))
        if code.strip():
            starter = (lm.get("language_text", ""), code)
            break
    if starter:
        lang = "verilog" if "verilog" in starter[0].lower() else ("asm" if "mips" in starter[0].lower() else "")
        L += [f"**Starter code ({starter[0]}):**", "", f"```{lang}", starter[1].replace("\r\n", "\n").rstrip(), "```", ""]
    return L


def group_items(rows):
    """Group row items by assignmentHash in first-appearance order, pairing with page group titles."""
    order, groups = [], {}
    for it in rows["items"]:
        h = it["assignmentHash"]
        if h not in groups:
            order.append(h)
            groups[h] = []
        groups[h].append(it)
    titles = rows["groupTitles"]
    assert len(titles) == len(order), (titles, order)
    return [(titles[k], h, groups[h]) for k, h in enumerate(order)]


def pg_for(it):
    code = it["playground"].strip("/").split("/")[-1]
    return load(f"pg_{code}.json")


def write_problem_set(folder, fname, title, meta_lines, items):
    fname = unique(folder, fname)
    os.makedirs(folder, exist_ok=True)
    imgs = Images(folder)
    L = [f"# {title}", ""] + meta_lines + ["", "---", "", "## Questions", ""]
    for i, it in enumerate(items, 1):
        L += render_problem(i, len(items), it, pg_for(it), imgs)
        L += ["---", ""]
    L += ["## Topics covered", "", "<!-- TOPICS -->", ""]
    path = os.path.join(folder, fname)
    with open(path, "w") as f:
        f.write("\n".join(L))
    return path


def strip_prefix(title, subj):
    p = subj.get("title_prefix")
    return title.replace(p, "") if p else title


def main():
    written = []
    qdir = os.path.join(OUT, "quizzes")
    cdir = os.path.join(OUT, "contests")
    adir = os.path.join(OUT, "assignments")
    multi = len(CFG["subjects"]) > 1

    for subj in CFG["subjects"]:
        key, course, name, short = subj["key"], subj["course"], subj["name"], subj.get("short", subj["key"].upper())
        qprefix = f"{short}_Quiz" if multi and subj is not CFG["subjects"][0] else "Quiz"

        # Revision quizzes (portal list is newest first -> number oldest first)
        if has(f"list_{key}_quiz.json"):
            for n, a in enumerate(reversed(load(f"list_{key}_quiz.json")), 1):
                if not has(f"quiz_{a['hash']}.json"):
                    print("missing quiz data:", a["hash"], a.get("title")); continue
                data = load(f"quiz_{a['hash']}.json")
                url = f"{BASE}/course/{course}/assessment/{a['hash']}"
                tags = ", ".join(t.get("title", t) if isinstance(t, dict) else t for t in (a.get("topics") or []))
                meta = [
                    f"- **Subject:** {name}",
                    "- **Type:** Lecture revision quiz",
                    f"- **Date:** {fmt_date(a.get('start_timestamp'))}",
                    f"- **Questions:** {len(data['questions'])}",
                    f"- **Original link:** {url}",
                    f"- **Quiz list page:** {BASE}/course/{SEM}/details?tab=course&subTab=Quiz&subject={course}",
                ]
                if tags:
                    meta.append(f"- **Portal topic tags:** {tags}")
                title_short = re.sub(r"\s*\.\.\.\s*-\s*Revision$", "", a["title"]).split(",")[0]
                written.append(write_quiz(qdir, f"{qprefix}_{n:02d}_{slug(title_short)}.md", meta, data))

        # Quiz contests
        if has(f"list_{key}_quizcontest.json"):
            for a in reversed(load(f"list_{key}_quizcontest.json")):
                if not has(f"quiz_{a['hash']}.json"):
                    print("missing contest data:", a["hash"], a.get("title")); continue
                data = load(f"quiz_{a['hash']}.json")
                url = f"{BASE}/course/{course}/assessment/{a['hash']}"
                meta = [
                    f"- **Subject:** {name}",
                    "- **Type:** Quiz contest",
                    f"- **Date:** {fmt_date(a.get('start_timestamp'))}",
                    f"- **Questions:** {len(data['questions'])}",
                    f"- **Original link:** {url}",
                    f"- **Contest list page:** {BASE}/course/{SEM}/details?tab=course&subTab=Contest&subject={course}&contest-tab=quiz",
                ]
                written.append(write_quiz(cdir, f"{slug(strip_prefix(a['title'], subj))}.md", meta, data))

        # Assignment contests (coding + subjective)
        if has(f"rows_{key}_contest_assign.json"):
            for title, h, items in group_items(load(f"rows_{key}_contest_assign.json")):
                meta = [
                    f"- **Subject:** {name}",
                    "- **Type:** Assignment contest (coding / subjective)",
                    f"- **Questions:** {len(items)}",
                    f"- **Contest list page:** {BASE}/course/{SEM}/details?tab=course&subTab=Contest&subject={course}",
                    "- Each question below has its own original link.",
                ]
                written.append(write_problem_set(cdir, f"{slug(strip_prefix(title, subj))}.md", title, meta, items))

        # Assignments
        if has(f"rows_{key}_assign.json"):
            groups = list(reversed(group_items(load(f"rows_{key}_assign.json"))))  # oldest first
            seen = {}
            for n, (title, h, items) in enumerate(groups, 1):
                base = re.sub(r"\s*\.\.\.\s*", " ", title).replace(" - In Class", "")
                k = slug(base, 50)
                seen[k] = seen.get(k, 0) + 1
                suffix = f"_part{seen[k]}" if seen[k] > 1 else ""
                meta = [
                    f"- **Subject:** {name}",
                    "- **Type:** Assignment (" + ("In Class" if "In Class" in title else "Post Class") + ")",
                    f"- **Questions:** {len(items)}",
                    f"- **Assignments list page:** {BASE}/course/{SEM}/details?tab=course&subTab=Assignments&subject={course}",
                    "- Each question below has its own original link.",
                ]
                written.append(write_problem_set(adir, f"{short}_{n:02d}_{k}{suffix}.md", title, meta, items))

    for p in written:
        print(os.path.relpath(p, OUT))


if __name__ == "__main__":
    main()
