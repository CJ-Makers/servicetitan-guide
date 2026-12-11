# The Emergency Outage Dispatch Report Has Been UPDATED

- **Link:** https://www.youtube.com/watch?v=wOWJWL6OCpI
- **Uploaded:** 2023-02-14 · **Length:** 3:02 · **Views:** 1,772
- **Category:** Tutorial (housekeeping update: a scheduled report that keeps dispatch running during an outage) · **Rank:** #546 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said MIXED with cue times 0:26 and 2:09; frames could not be downloaded, so the report screens follow his narration and no screens were checked). The uploader's chapters (0:00 intro, 0:21 previous issue, 1:20 updated report) match.
- **Age warning:** February 2023; KPI names and defaults may have changed. The description links a longer "Emergency Outage Plan" video that this clip supplements.
- **Caption quality:** machine-generated, clean.

## Summary

A short update to a **backup report designed for outages:** a **scheduled report (sent on a regular basis) listing upcoming jobs,** so you can **still dispatch technicians if you can't get into ServiceTitan.** The old version could **drop appointments** on multi-day jobs; a **new KPI** fixes it, and **already-scheduled copies were updated automatically.**

## What to take from it

- **What the report is for (0:02 to 0:21).** The **emergency outage dispatch report** is what ServiceTitan **recommends sending on a schedule** so you "know where to send" technicians if the platform is unavailable "for whatever reason."
- **The old bug (0:21 to 1:20).** The old setup **filtered by jobs with appointment date** and had a **default status filter set to "scheduled"** (to hide canceled jobs). The problem: the **status KPI reads the job's status, not the individual appointment's status.** Once **one appointment of a multi-day job** is done, the **job moves to "working,"** so its **remaining, not-yet-done appointments vanished** from the report even though technicians still needed to be dispatched.
- **The fix (1:20 to 1:46).** Working with the reporting team, a **new KPI,** **"jobs with next appointment start date,"** was built. The report **no longer filters the status column** and uses the new KPI as the **top-level filter.**
- **What you need to do (1:46 to 2:37).**
  - **If you already scheduled the report:** **nothing;** the scheduled copies were **updated for you.**
  - **If you never scheduled it:** it is **not scheduled automatically,** because **only you can say where it is sent.** The **instructions are in the report's description,** which was **updated** for the new settings.
  - The new version of his **emergency outage protocols** video walks through **step-by-step scheduling** and covers other outages too (**power, internet,** ServiceTitan).

## Timestamped walkthrough

- **0:02 What the report does** · **0:21 Old filter and the multi-day bug** · **1:20 The new "next appointment start date" KPI** · **1:46 Do you need to act?** · **2:11 Scheduling help video**

## Numbers (speaker's)

- None (one KPI swap; no figures).

## Tools and features mentioned

**Emergency outage dispatch report (scheduled report),** **job status vs. appointment status,** **new KPI "jobs with next appointment start date,"** **report description with setup steps.**

## Action checklist

1. **Confirm the report is scheduled** and goes to someone who can open it **outside** the platform (email and phone-friendly).
2. **Check it uses "jobs with next appointment start date"** as the top-level filter and **no status filter.**
3. **Re-check multi-day jobs** after a partial completion to be sure they still appear.
4. **Write an outage plan** for power and internet failures as well.

## Caveats

- 2023 interface; the exact report name, KPI location and scheduling steps are not shown in the transcript; transcript-only.

## Topic tags

servicetitan, tutorial, reporting, emergency-outage, dispatch, scheduled-reports, kpi, business-continuity, 2023

## Value rating

**3 / 5.** A small but useful business-continuity tip with a clear explanation of a subtle reporting bug; narrow and tied to a 2023 report.
