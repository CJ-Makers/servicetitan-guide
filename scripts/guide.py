#!/usr/bin/env python3
"""guide.py outline GUIDE            list a guide's headings with line numbers
guide.py read GUIDE words...         print the section(s) whose heading contains all the words (## or ###), with its sub-headings
guide.py read GUIDE words... --grep term...   same, but only the lines that mention a term (e.g. read release-timeline ST-83 --grep "contact center")
guide.py quick GUIDE                 print the front matter and the Quick answers section
guide.py list                        list the guides, with title and last_verified date

GUIDE is the file name without .md, e.g. estimates-proposals (release-timeline also works). Guides are long (5,000 to 10,000 words): use
quick first, then outline, then read only the section you need. Python standard library only.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GD = os.path.join(ROOT, "references", "guides")


def load(name):
    fn = name if name.endswith(".md") else name + ".md"
    p = os.path.join(GD, fn)
    if not os.path.exists(p):
        p = os.path.join(ROOT, "references", fn)   # e.g. release-timeline
    if not os.path.exists(p):
        print(f"No such guide: {name}. Try: python3 -I scripts/guide.py list", file=sys.stderr)
        sys.exit(2)
    return open(p, encoding="utf-8").read().splitlines()


def headings(lines):
    out = []
    for i, l in enumerate(lines):
        m = re.match(r"^(#{1,4}) (.*)", l)
        if m:
            out.append((i, len(m.group(1)), m.group(2).strip()))
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[0]
    if cmd == "list":
        for p in sorted(glob.glob(os.path.join(GD, "*.md"))):
            t = open(p, encoding="utf-8").read(1500)
            title = (re.search(r"^title:\s*(.*)", t, re.M) or [None, ""])[1]
            lv = (re.search(r"^last_verified:\s*(.*)", t, re.M) or [None, ""])[1]
            print(f"{os.path.basename(p)[:-3]:36s} {lv:11s} {title}")
        return 0
    if len(argv) < 2:
        print(__doc__)
        return 2
    lines = load(argv[1])
    hs = headings(lines)
    if cmd == "outline":
        for i, lvl, text in hs:
            if lvl >= 2:
                print(f"{i + 1:5d} {'  ' * (lvl - 2)}{text}")
        print("\nRead one section with: python3 -I scripts/guide.py read " + argv[1] + " <words from its heading>")
        return 0
    if cmd == "quick":
        end = len(lines)
        start = 0
        for i, lvl, text in hs:
            if lvl == 2 and text.lower().startswith("quick answers"):
                start = i
                for j, l2, t2 in hs:
                    if j > i and l2 == 2:
                        end = j
                        break
                break
        print("\n".join(lines[:8]))
        print("\n".join(lines[start:end]))
        return 0
    if cmd == "read":
        rest = argv[2:]
        grep = []
        if "--grep" in rest:
            k = rest.index("--grep")
            grep = [w.lower() for w in rest[k + 1:]]
            rest = rest[:k]
        words = [w.lower() for w in rest]
        printed = 0
        for k, (i, lvl, text) in enumerate(hs):
            if lvl >= 2 and all(w in text.lower() for w in words):
                end = len(lines)
                for j, l2, t2 in hs[k + 1:]:
                    if l2 <= lvl:
                        end = j
                        break
                chunk = lines[i:end]
                if grep:
                    chunk = [chunk[0]] + [l for l in chunk[1:] if any(w in l.lower() for w in grep)]
                print("\n".join(chunk))
                print()
                printed += 1
        if not printed:
            print("No heading matches; try: guide.py outline " + argv[1], file=sys.stderr)
            return 1
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
