#!/usr/bin/env python3
"""check_updates.py [--json] [--mark-synced]

Has ServiceTitan changed since this skill was last built or updated? Python standard library only.

It makes four small, read-only requests to public pages (no login, nothing about you is sent):
  1. help.servicetitan.com Release Notes page  -> newest release number (ST-NN) and its last-updated time
  2. help.servicetitan.com Enhancements & Bug Fix Log page -> last-updated time (first few KB only)
  3. help.servicetitan.com llms.txt (help-center index) -> ETag only (HEAD request)
  4. ServiceTitan's public YouTube channel feed -> newest videos not yet in this skill's catalog
and one more about the skill itself:
  5. the skill's GitHub releases page -> is a newer version of this skill published?

and compares them with data/sync-state.json (what the skill knew when it was last updated).

Exit codes: 0 = up to date, 10 = updates available, 2 = could not check (offline or the sources changed shape).
--mark-synced : after you have applied an update, record the current values as the new baseline.
"""
import datetime
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "data", "sync-state.json")
CATALOG = os.path.join(ROOT, "data", "video-catalog.tsv")
VERSION_FILE = os.path.join(ROOT, "VERSION")
SKILL_REPO = "CJ-Makers/servicetitan-guide"
SKILL_RELEASES = f"https://github.com/{SKILL_REPO}/releases"
UA = "Mozilla/5.0 (compatible; servicetitan-guide-skill)"
HELP = "https://help.servicetitan.com"
CHANNEL_ID = "UCgwFAX01m1tT0XyqU19WGtw"
RSS = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"


def get(url, limit=None, method="GET", timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        if method == "HEAD":
            return dict(r.headers.items())
        data = r.read(limit) if limit else r.read()
        return data.decode("utf-8", "replace")


def ver_num(v):
    return tuple(int(x) for x in re.findall(r"\d+", v or "")[:3]) or (0,)


def local_version():
    try:
        return open(VERSION_FILE, encoding="utf-8").read().strip()
    except OSError:
        return None


def latest_skill_release():
    """Newest published version of this skill, from the redirect of /releases/latest (no API key, no rate limit)."""
    req = urllib.request.Request(f"{SKILL_RELEASES}/latest", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        m = re.search(r"/releases/tag/v?([0-9][0-9.]*)", r.geturl())
    return m.group(1) if m else None


def rel_num(tag):
    m = re.match(r"ST-(\d+)(?:\.(\d+))?", tag or "")
    return (int(m.group(1)), int(m.group(2) or 0)) if m else (0, 0)


def probe():
    now = {"errors": []}
    try:
        t = get(f"{HELP}/release-hub/docs/st-release-notes.md", limit=60000)
        m = re.search(r"^updated:\s*(\S+)", t, re.M)
        now["release_notes_updated"] = m.group(1) if m else None
        m = re.search(r"Latest Release:\*{0,2}\s*\*{0,2}(ST-\d+(?:\.\d+)?)", t)
        now["latest_release"] = m.group(1) if m else None
        now["releases_listed"] = sorted(set(re.findall(r"ST-\d+(?:\.\d+)?", t)), key=rel_num)
        m = re.search(r"Available in the NEXT environment\s*[—-]\s*([A-Za-z]+ \d+, \d{4})", t)
        now["next_environment_date"] = m.group(1) if m else None
        if not now["latest_release"]:
            now["errors"].append("release notes page: could not find 'Latest Release' (page layout may have changed)")
    except Exception as e:  # noqa: BLE001
        now["errors"].append(f"release notes page: {e}")
    try:
        t = get(f"{HELP}/release-hub/docs/st-bug-fix-log.md", limit=4000)
        m = re.search(r"^updated:\s*(\S+)", t, re.M)
        now["bug_fix_log_updated"] = m.group(1) if m else None
    except Exception as e:  # noqa: BLE001
        now["errors"].append(f"bug fix log: {e}")
    try:
        h = get(f"{HELP}/llms.txt", method="HEAD")
        now["help_index_etag"] = h.get("etag") or h.get("ETag")
    except Exception as e:  # noqa: BLE001
        now["errors"].append(f"help index: {e}")
    try:
        t = get(RSS)
        ns = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015"}
        vids = []
        for e in ET.fromstring(t).findall("a:entry", ns):
            vids.append({
                "id": e.find("y:videoId", ns).text,
                "published": e.find("a:published", ns).text[:10],
                "title": e.find("a:title", ns).text,
            })
        now["feed_videos"] = vids
    except Exception as e:  # noqa: BLE001
        now["errors"].append(f"YouTube channel feed: {e}")
    return now


def known_ids():
    ids = set()
    if os.path.exists(CATALOG):
        for i, line in enumerate(open(CATALOG, encoding="utf-8")):
            if i == 0:
                continue
            ids.add(line.split("\t", 1)[0])
    return ids


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    as_json = "--json" in argv
    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    now = probe()
    report = {
        "checked_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "skill_built": state.get("built"),
        "skill_latest_release": state.get("latest_release"),
        "errors": now["errors"],
        "updates": [],
        "new_releases": [],
        "new_videos": [],
    }
    ok_sources = 4 - len(now["errors"])
    if ok_sources == 0:
        report["status"] = "CHECK_FAILED"
    else:
        have = known_ids()
        for v in now.get("feed_videos", []):
            if v["id"] not in have:
                report["new_videos"].append(v)
        if now.get("latest_release") and rel_num(now["latest_release"]) > rel_num(state.get("latest_release")):
            report["new_releases"] = [r for r in now.get("releases_listed", [])
                                      if rel_num(r) > rel_num(state.get("latest_release"))]
            report["updates"].append(f"new release {now['latest_release']} (skill knows {state.get('latest_release')})")
        elif now.get("release_notes_updated") and now["release_notes_updated"] != state.get("release_notes_updated"):
            report["updates"].append("release notes page was edited since the skill was built")
        if now.get("bug_fix_log_updated") and now["bug_fix_log_updated"] != state.get("bug_fix_log_updated"):
            report["updates"].append(f"enhancements and bug fix log updated {now['bug_fix_log_updated']}")
        if now.get("help_index_etag") and now["help_index_etag"] != state.get("help_index_etag"):
            report["updates"].append("help-center article index changed (new or renamed articles)")
        if report["new_videos"]:
            report["updates"].append(f"{len(report['new_videos'])} new video(s) on the channel since the skill was built")
        report["status"] = "UPDATES_AVAILABLE" if report["updates"] else "UP_TO_DATE"
    report["current"] = {k: v for k, v in now.items() if k not in ("errors", "feed_videos")}

    # Is a newer version of the skill itself published? Optional: a failure here never fails the check.
    mine = local_version()
    report["skill_version"] = mine
    report["skill_update"] = None
    try:
        latest = latest_skill_release()
        if mine and latest and ver_num(latest) > ver_num(mine):
            report["skill_update"] = {"latest": latest, "installed": mine,
                                      "page": f"{SKILL_RELEASES}/latest"}
            report["updates"].append(f"a newer version of this skill is published: v{latest} (installed v{mine})")
            if report["status"] == "UP_TO_DATE":
                report["status"] = "UPDATES_AVAILABLE"
    except Exception as e:  # noqa: BLE001
        report["skill_version_check"] = f"could not check for a newer skill version: {e}"

    if "--mark-synced" in argv:
        if report["status"] == "CHECK_FAILED":
            print("Cannot mark synced: the check failed.", file=sys.stderr)
            return 2
        new_state = dict(state)
        for k in ("latest_release", "release_notes_updated", "bug_fix_log_updated", "help_index_etag", "next_environment_date"):
            if now.get(k):
                new_state[k] = now[k]
        new_state["last_synced"] = datetime.date.today().isoformat()
        with open(STATE, "w", encoding="utf-8") as fh:
            json.dump(new_state, fh, indent=2)
        print(f"sync-state.json updated ({new_state['last_synced']}).")
        return 0

    if as_json:
        print(json.dumps(report, indent=2))
    else:
        print(f"STATUS: {report['status']}  (checked {report['checked_at']})")
        print(f"Skill built {report['skill_built']}, knows release {report['skill_latest_release']}; "
              f"ServiceTitan's newest release is {now.get('latest_release')}.")
        for u in report["updates"]:
            print(f"  - {u}")
        for v in report["new_videos"]:
            print(f"  new video: {v['published']} {v['id']} {v['title'][:90]}")
        for e in report["errors"]:
            print(f"  could not check: {e}")
        if report["skill_update"]:
            print(f"  SKILL UPDATE: v{report['skill_update']['latest']} is published at {report['skill_update']['page']} "
                  f"(installed v{report['skill_update']['installed']}). See 'Newer version of this skill' in SKILL.md.")
    return {"UP_TO_DATE": 0, "UPDATES_AVAILABLE": 10, "CHECK_FAILED": 2}[report["status"]]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
