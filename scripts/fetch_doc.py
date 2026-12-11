#!/usr/bin/env python3
"""fetch_doc.py URL [--max-chars N]

Fetch one ServiceTitan help-center article (public, plain HTTP) and print it as clean text.
Accepts a help.servicetitan.com URL with or without the .md suffix. Python standard library only.
Exit codes: 0 ok, 2 network or HTTP error, 3 not a help.servicetitan.com URL.
"""
import html
import re
import sys
import urllib.error
import urllib.request

UA = "Mozilla/5.0 (compatible; servicetitan-guide-skill)"


def fetch(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def clean(md):
    """Strip front matter, scripts, styles and HTML tags; keep headings, list items and text."""
    updated = ""
    m = re.match(r"---\n(.*?)\n---\n", md, re.S)
    if m:
        fm = m.group(1)
        mu = re.search(r"^updated:\s*(\S+)", fm, re.M)
        if mu:
            updated = mu.group(1)
        md = md[m.end():]
    md = re.sub(r"(?s)<(style|script|svg)\b.*?</\1>", "", md)
    md = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h[1-6]|section|details|summary)>", "\n", md)
    md = re.sub(r"(?i)<(li)\b[^>]*>", "\n- ", md)
    md = re.sub(r"(?i)<(h[1-6])\b[^>]*>", "\n## ", md)
    md = re.sub(r"<[^>]+>", " ", md)
    md = html.unescape(md)
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in md.splitlines()]
    out, blank = [], False
    for l in lines:
        if l.startswith("> ## Documentation Index") or l.startswith("> Fetch the complete") or l.startswith("> Use this file"):
            continue
        if not l:
            if not blank:
                out.append("")
            blank = True
            continue
        blank = False
        out.append(l)
    return updated, "\n".join(out).strip()


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    url = argv[0]
    maxc = 60000
    if "--max-chars" in argv:
        maxc = int(argv[argv.index("--max-chars") + 1])
    if not re.match(r"https://help\.servicetitan\.com/", url):
        print("Only https://help.servicetitan.com/ pages are supported.", file=sys.stderr)
        return 3
    if not url.endswith(".md"):
        url = url.split("#")[0].rstrip("/") + ".md"
    try:
        raw = fetch(url)
    except (urllib.error.URLError, OSError) as e:
        print(f"Could not fetch {url}: {e}", file=sys.stderr)
        return 2
    updated, text = clean(raw)
    print(f"SOURCE: {url}")
    if updated:
        print(f"UPDATED: {updated}")
    print()
    print(text[:maxc])
    if len(text) > maxc:
        print(f"\n[truncated at {maxc} characters]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
