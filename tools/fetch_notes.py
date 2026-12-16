"""Download lecture notes/whiteboards listed in <subj>_lectures.json into the vault's notes/ folder.

Usage: python3 -I fetch_notes.py <subject_dir> <SUBJ> <download_tmp_dir>
- Files are named Lecture_NN_<asset name>.pdf (NN = portal lecture number, oldest = 01),
  lab lectures Lab_Lecture_NN_..., whiteboards Lecture_NN_Whiteboard.pdf.
- If a download is byte-identical (md5) to a PDF already in notes/, the existing file is renamed
  to the portal name instead of keeping two copies.
- Writes portal/data/notes_manifest.json: lecture number, title, date, portal url, files.
"""
import hashlib, json, os, re, subprocess, sys

root, S, tmp = sys.argv[1], sys.argv[2], sys.argv[3]
notes = os.path.join(root, "portal", "notes")
cfg = json.load(open(os.path.join(root, "tools", "config.json")))
data = json.load(open(os.path.join(root, "portal", "data", f"{S.lower()}_lectures.json")))
os.makedirs(tmp, exist_ok=True)


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def split_ext(n):
    m = re.search(r"\.([A-Za-z0-9]{1,6})$", n)
    return (n[: m.start()], "." + m.group(1).lower()) if m else (n, ".pdf")


def clean(n):
    n = n.strip()
    n = re.sub(r"[^A-Za-z0-9]+", "_", n).strip("_")
    return n[:60] or "Notes"


existing = {}
for f in os.listdir(notes):
    if not f.startswith("."):
        existing.setdefault(md5(os.path.join(notes, f)), f)

manifest, renamed, new, skipped = [], [], [], []
portal = set()  # files already given a portal name in this run
for subj in cfg["subjects"]:
    course = subj["course"]
    prefix = "Lecture" if subj is cfg["subjects"][0] else "Lab_Lecture"
    lecs = sorted(data.get(course, []), key=lambda l: l["start_timestamp"])
    for n, l in enumerate(lecs, 1):
        det = l.get("details") or {}
        items, seen = [], set()
        for a in det.get("lecture_assets") or []:
            u = (a.get("user_upload") or {})
            if u.get("url") and u["url"] not in seen:
                seen.add(u["url"])
                nm = u.get("name") or "Notes.pdf"
                base, ext = split_ext(nm)
                if re.fullmatch(r"[0-9a-f]{32}", base):
                    is_wb = u["url"] == det.get("whiteboard_file") and ext == ".pdf"
                    nm = ("Whiteboard" if is_wb else "Notes") + ext
                items.append((u["url"], nm))
            elif a.get("link_url"):
                items.append((a["link_url"], None))
        wb = det.get("whiteboard_file")
        if isinstance(wb, str) and wb not in seen:
            wext = split_ext(wb.split("?")[0])[1]
            items.append((wb, ("Whiteboard" if wext == ".pdf" else "Notes") + wext))
        entry = {"n": n, "kind": prefix, "title": l["title"], "date": l["start_timestamp"][:10],
                 "url": f"https://my.newtonschool.co/course/{course}/lecture/{l['hash']}", "files": [], "links": []}
        for url, nm in items:
            if nm is None:
                entry["links"].append(url)
                continue
            base, ext = split_ext(nm)
            fname = f"{prefix}_{n:02d}_{clean(base)}{ext}"
            dest = os.path.join(notes, fname)
            if os.path.exists(dest):
                portal.add(fname)
                entry["files"].append(fname); skipped.append(fname); continue
            t = os.path.join(tmp, fname)
            r = subprocess.run(["curl", "-sSfL", "-o", t, url])
            if r.returncode != 0:
                print("FAILED", fname, url); continue
            h = md5(t)
            if h in existing and existing[h] in portal:
                # same deck attached to an earlier lecture: reuse that file
                os.remove(t)
                entry["files"].append(existing[h]); skipped.append(existing[h]); continue
            if h in existing and os.path.exists(os.path.join(notes, existing[h])):
                os.rename(os.path.join(notes, existing[h]), dest)
                renamed.append(f"{existing[h]} -> {fname}")
                os.remove(t)
            else:
                os.replace(t, dest)
                new.append(fname)
            existing[h] = fname
            portal.add(fname)
            entry["files"].append(fname)
        manifest.append(entry)

json.dump(manifest, open(os.path.join(root, "portal", "data", "notes_manifest.json"), "w"), indent=1)
print(f"new {len(new)}, renamed {len(renamed)}, already there {len(skipped)}")
for x in renamed:
    print("  renamed", x)
left = sorted(f for f in os.listdir(notes) if not f.startswith(("Lecture_", "Lab_Lecture_")))
print("  not matched to a portal lecture:", left)
