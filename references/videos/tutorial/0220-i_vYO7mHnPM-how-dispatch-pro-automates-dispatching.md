# How Dispatch Pro Automates Dispatching

- **Link:** https://www.youtube.com/watch?v=i_vYO7mHnPM
- **Uploaded:** 2024-04-04 · **Length:** 19:20 · **Views:** 8,916
- **Category:** Tutorial (ServiceTitan Dispatch Pro: how the algorithm decides, plus every settings tab) · **Rank:** #220 · **Tier:** P2
- **Speakers (as stated):** **(name omitted)**, "the Blue Nerd," ServiceTitan product educator cobre").
- **How I watched it:** full transcript only. Triage flagged it MIXED (screen recording); I could not pull frames, so screen details come from his narration, which is unusually explicit.
- **Age warning:** April 2024. The **Technician Ranking** tab was added with **release 69** (he says he recorded that part later). Defaults and options may have shifted since.

## Summary

The clearest explanation in this channel of **how Dispatch Pro chooses a technician**: it optimizes the board **every 10 minutes**, first **narrowing the candidates** (enabled, zone, skills, shifts) and then **predicting revenue per technician** from conversion rates and average tickets for both the *job itself* and a possible *lead turnover*, while weighing the **whole day's jobs** so top performers are saved for the highest-value calls. He then walks through the **settings tabs**: routing vs revenue, maximum drive time, locking jobs, priorities and tags, technician overrides, and technician ranking.

## What to take from it

- **Dispatch principles (0:43 to 2:45).** Dispatch Pro assumes **CSRs and dispatchers are separate roles, and it is one of your dispatchers.** The CSR books the job with an **arrival window** and **leaves the technician blank**; the job sits in the **jobs tray** and Dispatch Pro places it, moving it within the promised window as new jobs arrive. **Arrival windows are an optional ServiceTitan feature; enable them and set them up before using Dispatch Pro.**
- **Step 1, narrow the candidates (1:44 to 3:01).** (1) Is **Dispatch Pro enabled for the technician**; (2) **zone** (a tech with no zones is assumed to work anywhere); (3) **skills match** against the job type's required skills; (4) **shift availability** during the arrival window (no shifts set up means it falls back to business hours).
- **Step 2, predict revenue per candidate (3:01 to 6:50).** Two revenue paths: **converting the job** (the technician's *conversion rate* and *average ticket*) and **turning over a lead** (the technician's *lead conversion rate* and *lead average ticket*). Dispatch Pro creates a **job tech score** and a **lead tech score** (blended by your settings), then multiplies each by the **job value model** and **lead value model**, which are company-wide averages for that job type computed by an **AI model that keeps learning.** Worked example: HVAC tech Tim on a no-cool call: **$500 job value × 60% = $300**, plus **$10,000 lead value × 50% = $5,000**, for a **predicted $5,300.** A **report** shows the technician scores feeding the algorithm.
- **Recent vs long-term performance (6:50 to 8:08).** Scores are calculated over the **past 30 days and the past 12 months**, blended **50/50 by default**: a bad week is a small dent (he says about **25% of the recent half**), a bad month a noticeable one, and a past star isn't stuck on top forever.
- **It thinks in the context of the whole day (8:08 to 9:23).** It may *not* send the highest-revenue tech to a call if another job in the same window has an even higher predicted value; top technicians "can only run so many jobs," so they are **reserved for the jobs that could produce a lead worth, say, $25,000** rather than squeezing a little more from the worst call.
- **Routing tab (9:32 to 11:23).** A **slider from "more revenue" to "more routing"**; routing-heavy suits businesses like pest control. His advice: **lean to revenue but not all the way**, so routes stay reasonable; Dispatch Pro never fully ignores predicted revenue. **Maximum drive time** from **30 to 70 minutes**, with **recommendations from similar companies** (same trade and size); optional **per-zone exceptions** (for example 20 minutes in one zip cluster); and how much to care that the **last job ends near the technician's home.**
- **Locking jobs (11:23 to 13:51).** Two settings. (1) **Lock before the end of the arrival window** (0 to 60 minutes): with a noon to 4 p.m. window and 15 minutes set, the job is **frozen at 3:45** (at 0 it can still move until 4:00). (2) **Lock before the scheduled start** (notice to the next customer): with 20 minutes set and the job at 2:30, it locks at **2:10.** **Once a technician has dispatched, the job is locked no matter what.**
- **Prioritization tab (13:51 to 14:53).** You can **turn Dispatch Pro off per job type** (start with **service and maintenance**, add **sales** later), and set **priority levels 1 to 8** by drag and drop: a P1 is booked as early in its arrival window as possible, a P6 or P7 can land later (his made-up examples: filter change low, 12+ year-old system check high).
- **Tags as modifiers (14:53 to 15:48).** A tag can force the **highest** or **lowest** priority, or move it **up or down one level**; **moves are cumulative** (a "new client" tag plus a "potential member" tag moves it up two). Examples: **member demand call** automatically highest; **tenant** (not owner) down one.
- **Technician settings (15:48 to 16:13).** Disable Dispatch Pro for a tech or **override max drive time, routing weight and home-proximity** for specific technicians.
- **Technician ranking tab (16:13 to 18:47), new in release 69.** Choose how to weigh **short- vs long-term** performance (default **balanced 50/50**, or lean either way or use only one), which **metric** to track (conversion rate vs average ticket, default split), **how many jobs per job type** a tech needs before individual tracking starts (**3 to 10**; more jobs means stronger data but a longer wait), and the **default rank for techs without enough data** (**below average, average, or bottom of the bucket**), which matters for new hires and new job types.

## Timestamped walkthrough

- **0:43 Dispatch principles** · **2:45 How Dispatch Pro calculates revenue** · **6:50 Metrics (30 days vs 12 months)** · **9:32 Settings (routing)** · **10:45 Drive time exceptions** · **11:23 Locking jobs** · **13:51 Assigning priority** · **14:53 Assigning tags** · **16:13 Technician ranking**

## Numbers (speaker's)

- Optimization every 10 minutes; max drive time 30 to 70 minutes; lock thresholds 0 to 60 minutes; priorities 1 to 8; 50/50 recent vs long-term default; 30 days vs 12 months; 3 to 10 jobs to start tracking; example $500 × 60% + $10,000 × 50% = $5,300.

## Tools and features mentioned

**ServiceTitan Dispatch Pro** (routing tab, locking jobs, prioritization, technician settings, technician ranking), jobs tray, arrival windows, zones, skills, technician shifts, tags, the technician score report, release 69.

## Action checklist

1. **Turn on arrival windows**, set zones, skills and shifts so the candidate filter works.
2. **Start with the slider leaning to revenue** (not fully) and a sensible max drive time.
3. **Begin with service and maintenance job types**, then add sales.
4. **Set job-type priorities (1 to 8)** and tag modifiers (member demand, new client, tenant).
5. **Set lock thresholds** so customers are not shuffled late.
6. **Use per-technician overrides** for exceptions; set a **default rank and minimum job count** for new hires.
7. **Review the technician score report** to see what the algorithm sees.

## Caveats

- A vendor-produced explainer for a paid add-on; it explains the logic, not results. Written from audio, without seeing his screen; exact labels and option ranges are as he spoke them. The "25% of that half" figure for a bad week is his rough statement.

## Topic tags

tutorial, dispatch-pro, dispatching, ai-dispatch, predicted-revenue, technician-scores, arrival-windows, zones, skills, locking-jobs, priorities, tags, technician-ranking, drive-time, release-69, 2024

## Value rating

**5 / 5.** The definitive walkthrough of how Dispatch Pro decides and what each setting changes, with a worked example and sensible starting settings.
