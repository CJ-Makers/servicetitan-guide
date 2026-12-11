#!/usr/bin/env python3
"""refresh_help_map.py

Re-download ServiceTitan's public help-center index (https://help.servicetitan.com/llms.txt, about 3 MB) and rebuild
data/help-center-map.tsv (section, article title, article URL). Run it when check_updates.py reports that the
help-center index changed. Python standard library only. Needs write access to this skill's data folder.
"""
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.path.join(ROOT, "data", "help-center-map.tsv")
URL = "https://help.servicetitan.com/llms.txt"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; servicetitan-guide-skill)"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            text = r.read().decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        print(f"Could not download {URL}: {e}", file=sys.stderr)
        return 2
    sec, rows = "", []
    for line in text.splitlines():
        if line.startswith("## "):
            sec = line[3:].strip()
            continue
        m = re.match(r"- \[(.*?)\]\((https://help\.servicetitan\.com/[^)\s]+)\)", line)
        if m:
            rows.append((sec, m.group(1).replace("\t", " ").strip(), m.group(2)))
    if len(rows) < 1000:
        print(f"Only {len(rows)} articles parsed; the index format may have changed. Not writing.", file=sys.stderr)
        return 3
    tmp = DST + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write("section\ttitle\turl\n")
        for r in rows:
            fh.write("\t".join(r) + "\n")
    os.replace(tmp, DST)
    print(f"Wrote {len(rows)} articles to {DST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
