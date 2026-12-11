# Updating the ServiceTitan Guide skill

Do this when `python3 -I scripts/check_updates.py` reports `UPDATES_AVAILABLE`. It needs a shell, web access and a writable skill folder. If the folder is read-only, do steps 1 to 3 only in your head (read the new material, use it to answer) and tell the user a newer copy of the skill should be downloaded.

The checker compares what ServiceTitan publishes now with `data/sync-state.json` (what this skill knew when it was last updated). Four things can have changed: a new release, the bug-fix log, the help-center index, and new videos. Handle each that the report lists.

## 1. New release(s) (the report says "new release ST-NN")

If `references/release-timeline.md` already has a section for that release (search it: `python3 -I scripts/find.py "ST-NN" --in guides`), skip to step 5.

1. Open the Release Hub index: `python3 -I scripts/fetch_doc.py https://help.servicetitan.com/release-hub/docs/st-release-notes`. It lists the newest release and links every item with its area (Core Operations, Pricebook and Agreements, Field and Mobile, Marketing and so on) and type (New, Enhancement, Fix).
2. For each new release ST-NN (and each point release such as ST-NN.1) find its hub and industry pages: `python3 -I scripts/find.py "ST-NN" --in help`. Read the hub page and the industry notes that apply (residential service and replacement, commercial, construction, roofing and exteriors, property care). Read each item's article for the exact setup path, permission names and who must enable it.
3. Add a section to `references/release-timeline.md` directly under its "## Index" list (above the newest period), in the same format as the existing release sections (`### ST-NN (Month Year)`), and add a line for it to the Index: release id, date (the index page shows the updated date and the NEXT-environment date), headline items grouped by product area, for each: what changed, who can use it, what Support or the CSM must enable, new permission names, the article link, and the guides it affects (slugs).
4. For each affected guide in `references/guides/`: update the procedure so it matches the article (tag it `[D]`), or, if the change is large, add a dated "Update ST-NN" note near the top of the guide's Quick answers and fix the procedure later. Set `last_verified` in the front matter to today's date.

## 2. Bug-fix log changed

Open `https://help.servicetitan.com/release-hub/docs/st-bug-fix-log.md` (large; use `fetch_doc.py ... --max-chars 20000`). Skim the entries dated after `bug_fix_log_updated` in `data/sync-state.json`. Only add items that change how an owner should do something (for example a refund that was blocked and now works); put them in `references/release-timeline.md` under a "Maintenance log" subsection for that month.

## 3. Help-center index changed

```bash
python3 -I scripts/refresh_help_map.py
```

This rebuilds `data/help-center-map.tsv`. Then compare titles for the guides' "Official docs" lists: if a listed article was renamed or removed, `find.py` for its new title and fix the link.

## 4. New videos on the channel (the report lists id, date, title)

1. Append a row for each to `data/video-catalog.tsv` (columns: video_id, date, rank blank, category, subcategory, rating blank, minutes, title, guide_topics, tags, writeup path). Use the guide topic slugs from `SKILL.md`.
2. If `yt-dlp` is installed, fetch captions and write a short write-up in `references/videos/<category>/` (title, link, date, what it covers, the steps and numbers, the product areas): `yt-dlp --skip-download --write-auto-subs --sub-langs "en.*" --sub-format vtt -o "%(id)s" https://www.youtube.com/watch?v=ID`. Otherwise record only the catalog row and the title, and open the video's description page through the link when a user asks about it.
3. If a video is a "Release #NN" overview or a how-to on a feature already in a guide, fold any new detail into that guide (tag `[V:id]`).

## 5. Record the new baseline

```bash
python3 -I scripts/check_updates.py --mark-synced
```

Then add an entry to `references/update-log.md`: date, what changed (releases, videos, help articles), which guides were edited. Run `python3 -I scripts/check_updates.py` once more; it should now report UP_TO_DATE.

## 6. Publishing a new version (maintainer only)

Only the person who publishes the skill does this; installed copies update themselves with steps 1 to 5 and learn about new published versions from `check_updates.py`.

1. Raise the number in `VERSION` (for example 1.0.0 to 1.1.0 for new releases or guides, 1.0.1 for fixes).
2. From the folder that contains this skill folder, rebuild the zip: `zip -rq -X servicetitan-guide.zip servicetitan-guide -x '*.DS_Store' 'servicetitan-guide/.git*'`.
3. Commit and push, then publish the release: `gh release create vX.Y.Z servicetitan-guide.zip --title "vX.Y.Z" --notes "<what changed>"`.

## Rules for edits

- Official articles beat videos for exact steps. Videos beat nothing; keep their tips and numbers (with the year).
- Never delete old material just because it is old: move superseded procedures to the guide's "Changed over time" section with the year, so owners on older setups recognize them.
- No personal names of speakers, customers or employees in anything you write. No promo or registration links.
- Do not copy long passages from help articles; paraphrase and link.
