#!/usr/bin/env python3
"""find.py KEYWORD [KEYWORD ...] [--in guides|videos|help|all] [--limit N]

Search this skill's local knowledge by keyword (all keywords must match, case-insensitive; if nothing matches all,
it falls back to lines matching any keyword). Help-center rows are shown once per article, not once per industry section:
  guides : references/guides/*.md and references/release-timeline.md (matching lines, with file and line number)
  videos : data/video-catalog.tsv  (video id, date, rating, title, guide topics, write-up path)
  help   : data/help-center-map.tsv (official help-center article titles and URLs)
Default is all three. Python standard library only; run from anywhere.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse(argv):
    where, limit, kws = "all", 25, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--in":
            where = argv[i + 1]
            i += 2
        elif a == "--limit":
            limit = int(argv[i + 1])
            i += 2
        else:
            kws.append(a.lower())
            i += 1
    return where, limit, kws


MODE = {"any": False}


def match(text, kws):
    t = text.lower()
    if MODE["any"]:
        return any(k in t for k in kws)
    return all(k in t for k in kws)


def search_guides(kws, limit):
    n = 0
    hits = 0
    print("## guides")
    for p in sorted(glob.glob(os.path.join(ROOT, "references", "guides", "*.md"))) + [os.path.join(ROOT, "references", "release-timeline.md")]:
        if not os.path.exists(p):
            continue
        for ln, line in enumerate(open(p, encoding="utf-8"), 1):
            if match(line, kws):
                print(f"{os.path.relpath(p, ROOT)}:{ln}: {line.strip()[:220]}")
                n += 1
                if n >= limit:
                    return n
    return n


def search_tsv(path, kws, limit, label, cols=None):
    print(f"## {label}")
    if not os.path.exists(path):
        print("(missing)")
        return 0
    n, seen = 0, {}
    for line in open(path, encoding="utf-8"):
        if not match(line, kws):
            continue
        parts = line.rstrip("\n").split("\t")
        if label == "help center" and len(parts) >= 3:
            # the same article often exists once per industry section; show it once
            slug = parts[2].rsplit("/", 1)[-1]
            key = (parts[1].lower(), slug)
            if key in seen:
                continue
            seen[key] = True
        print(line.rstrip("\n")[:300])
        n += 1
        if n >= limit:
            break
    return n


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    where, limit, kws = parse(argv)

    def run():
        total = 0
        if where in ("guides", "all"):
            total += search_guides(kws, limit) or 0
        if where in ("videos", "all"):
            total += search_tsv(os.path.join(ROOT, "data", "video-catalog.tsv"), kws, limit, "videos")
        if where in ("help", "all"):
            total += search_tsv(os.path.join(ROOT, "data", "help-center-map.tsv"), kws, limit, "help center")
        return total

    if run() == 0 and len(kws) > 1:
        print("(no line has all the keywords; showing lines with any of them)")
        MODE["any"] = True
        run()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
