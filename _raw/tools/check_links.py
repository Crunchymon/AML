"""Check every Obsidian wikilink in a vault resolves.

Usage: python3 -I check_links.py <vault_dir> [file.md ...]
With no files, checks every .md in the vault. Reports:
  - [[target]] whose file does not exist (by vault-relative path or unique basename)
  - [[note#Heading]] whose heading text does not exactly match a heading in that note
  - leftover HTML tags (<a id=...>, <span>) and relative markdown links [x](y.md) that Obsidian may not follow
Exit code 1 if anything is wrong.
"""
import os
import re
import sys

vault = os.path.abspath(sys.argv[1])
files = [os.path.abspath(f) for f in sys.argv[2:]] or [
    os.path.join(r, f) for r, _, fs in os.walk(vault) if "/." not in r for f in fs if f.endswith(".md")]

all_files = [os.path.relpath(os.path.join(r, f), vault) for r, _, fs in os.walk(vault) if "/." not in r for f in fs]
by_base = {}
for p in all_files:
    by_base.setdefault(os.path.basename(p), []).append(p)
    if p.endswith(".md"):
        by_base.setdefault(os.path.basename(p)[:-3], []).append(p)


def resolve(target):
    t = target.strip()
    for cand in (t, t + ".md"):
        if cand in all_files:
            return cand
    hits = by_base.get(os.path.basename(t)) or []
    return hits[0] if len(hits) == 1 else None


def headings(rel):
    with open(os.path.join(vault, rel)) as f:
        return {re.sub(r"^#+\s*", "", l).strip() for l in f if re.match(r"^#{1,6}\s", l)}


problems, count = [], 0
for path in files:
    rel = os.path.relpath(path, vault)
    text = open(path).read()
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    for m in re.finditer(r"!?\[\[([^\]]+)\]\]", body):
        count += 1
        inner = m.group(1).replace("\\|", "|").split("|")[0]
        target, _, head = inner.partition("#")
        tf = resolve(target) if target else rel
        if not tf:
            problems.append(f"{rel}: missing file [[{inner}]]")
        elif head and tf.endswith(".md") and head.strip() not in headings(tf):
            problems.append(f"{rel}: no heading '{head}' in {tf}")
    for m in re.finditer(r"<(a|span)\b[^>]*>", body):
        problems.append(f"{rel}: HTML tag {m.group(0)[:40]}")
    for m in re.finditer(r"(?<!!)\[[^\]]*\]\((?!https?:)([^)]+\.md[^)]*)\)", body):
        problems.append(f"{rel}: markdown link to {m.group(1)} (use a wikilink)")

print(f"wikilinks checked: {count}  problems: {len(problems)}")
for p in problems:
    print("  " + p)
sys.exit(1 if problems else 0)
