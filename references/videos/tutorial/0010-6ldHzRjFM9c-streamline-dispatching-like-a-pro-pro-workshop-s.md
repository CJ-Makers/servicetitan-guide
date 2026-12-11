# Streamline Dispatching Like a Pro | Pro Workshop Series 7/26/24

- **Link:** https://www.youtube.com/watch?v=6ldHzRjFM9c
- **Uploaded:** 2024-11-07 (recorded July 26, 2024) · **Length:** 58:28 · **Views:** 884
- **Category:** Tutorial, Pro Workshop Series · **Rank:** #10 · **Tier:** P1
- **Speakers (as stated):** Anya (surname not caught), product manager for Dispatch Pro and ServiceTitan's dispatching tools; a colleague "Luc" who will take over Dispatch Pro; contractor attendees asking questions live (names garbled)
- **How I watched it:** whole transcript (auto-captions, English). The speaker narrates every settings page aloud, so the transcript carries the content; I did not review the screen share frame by frame (exact on-screen labels such as question numbers 2.1 and 2.2 come from her narration).

## Summary

A product-manager-led workshop on **Dispatch Pro**, ServiceTitan's automated dispatching. Anya explains why automation is needed, the results ServiceTitan claims, how Dispatch Pro decides who gets a job (hard constraints, soft constraints, technician performance), a live walkthrough of the settings, and the setup work that really takes the time: job types, skills, CSR booking habits and technician discipline. The Q&A covers drive time, capacity planning, locking jobs, on-call technicians and run frequency.

## What to take from it

- **Why automate (survey claims):** 55% of dispatchers said they handle 10 to 15 technicians or fewer, so growth means more dispatchers; 63% of owners said hiring takes 4 to 6 months and 52% said training takes another 4 to 6, so 8 to 12 months before a dispatcher is fully effective; technicians averaged **20 idle hours per month** in the first half of 2024 (4:11 to 6:22).
- **Claimed results (relative to non-Dispatch Pro customers):** revenue growing 1.5x faster, average ticket growing 1.75x faster (2x for shops under 20 technicians), dispatcher efficiency up 2x, 1.3x higher sold-lead-ratio growth (6:22 to 7:39).
- **How a job is assigned, in three layers (7:39 to 10:14):**
  1. **Hard constraints** (black and white): promised arrival windows, whether the technician has a Dispatch Pro license, whether the job type is Dispatch Pro enabled, zone or business unit, required skills (all of them), shift availability and maximum drive time.
  2. **Soft constraints** (the trade-offs you set): routing versus revenue, priority, conversion rate versus average ticket.
  3. **Technician performance:** repair and turnover conversion rate and average ticket per job type, ranked per job type into a "batting order."
- **"One-track mind":** even when optimizing routing, it tries to make the most money; it will reshuffle the board if that helps (10:14 to 10:40).
- **The pool shrinks fast.** Eligible technicians must be enabled, in the right zone or business unit, have every skill, have a shift, and be within maximum drive time. Balance: make the pool big enough to avoid "no capacity" alerts and unassignments, small enough to keep the wrong people off good jobs (11:05 to 12:49).
- **Setup is mostly pre-configured.** There are default recommendations; you can go live quickly, then tune. Settings sit on five themed tabs (14:20 to 19:44).
- **Setup Check** (from the Dispatch Pro button) runs a recommendation algorithm over your configuration: missing starting location, technicians with no shift (Dispatch Pro never sees them), job types without skills or duration. Orange = stronger recommendation; yellow = optional; you can dismiss (15:35 to 19:16).
- **Technician start and end locations:** filled in, they anchor the first and last job of the day nearer to home or shop; Anya calls it a retention tool in large coverage areas (17:32 to 18:51).
- **Most important setting: mostly revenue versus mostly routing.** ServiceTitan starts everyone on revenue, which assigns the best technician even at longer drive time; routing assigns the closest and crams more jobs. Even at full revenue, maximum drive time is respected (19:44 to 21:26).
- **Maximum drive time:** about 60 minutes as a starting point; override by zone (lower in dense areas, higher in rural) or per technician; raise it if you see many max-drive-time alerts after go-live (21:26 to 22:16).
- **End-of-day location:** set it to neutral, very important or not important (22:16 to 23:08). Zones (a technician can be in several) versus business units (more definitive); if no one is assigned, everyone is assumed eligible (23:08 to 25:16).
- **Locking and stability:** Dispatch Pro runs every 10 minutes by default (configurable 5 to 60 minutes, changed by ServiceTitan support, not self-serve). Question 2.1 cuts up to 60 minutes off the arrival window; 2.2 locks jobs a set number of minutes before start (e.g., 10 minutes, so you can call the customer). On-demand suggestions are being built, expected early 2025 (23:44 to 27:25, 34:22, 53:42 to 54:53).
- **Prioritization page:** every enabled job type needs a skill (otherwise anyone can do it) and a duration; keep Priority 1 scarce; tags can bump priority (a member tag turns a P2 drain job into P1) (25:16 to 27:00).
- **Technician settings page:** only managed technicians show; verify address; assign zones and skills; per-technician overrides for maximum drive time, routing, and end location; bulk-apply "mostly routing" to maintenance technicians and "mostly revenue" to comfort advisors or sales; assign skills to **tags** so a tag on a location or job brings in a special skill (e.g., a commercial certification) (27:56 to 31:22).
- **Technician ranking:** short-term versus long-term performance, average ticket versus conversion rate versus a mix, and how to treat technicians without enough data (set the job-count threshold and whether they start below average or average). The Technician Performance Report may already be available even without Dispatch Pro (31:22 to 32:39).
- **Expect the real work to be internal alignment:** owners are often revenue-minded and dispatchers routing-minded; settle your "dispatching philosophy" first, so technicians who ask "why am I not getting jobs" get a clear answer, such as rank 7 of 10 on that job type (33:04 to 33:56, 46:41 to 47:06).
- **Job type design (biggest time sink):** do not create a job type for every minor task (outlet, bulb, fixture); pooled data gets thin. Split out your **best opportunities** so revenue predictions stay accurate, and bundle similar low-value work. A feature to factor in tags alongside job type was due that week (35:24 to 38:01).
- **Use age to split job types, then train CSRs to ask:** equipment-age trades (no cool under 10 vs 10 plus; garage door under 10 vs 10 plus); home-age trades (pipe leak under 25 vs 25 plus, a possible repipe; electrical partial power under 20 vs 20 plus, a possible rewire). Thresholds are examples; tune to your market (38:27 to 41:03).
- **Skills: keep broad.** Small, single trade: maintenance, service, sales, install. 20+ technicians: add levels (maintenance 1, 2, 3). Mixed trade: trade plus level (plumbing maintenance level 1). Use specific skills only for rare cases (boiler, tankless, backflow testing, troubleshooting) or special abilities (Spanish, ladder in the truck) (41:29 to 44:28).
- **Prep for AI (basic):** right job types, zones for large areas, technician skills, regular shifts, arrival windows (even one all-day window; a narrow window like 8:00 to 8:01 tells Dispatch Pro the job must start at 8 sharp). Dispatch Pro never exceeds an arrival window (44:57 to 46:16).
- **Technician discipline:** dispatch, arrive and close jobs on time, since Dispatch Pro only knows what the app shows; undispatched jobs can be moved. Link estimates and leads to the original calls so technicians get turnover credit (48:24 to 49:15).
- **How to tell it works:** lightning-bolt icons on assigned jobs; your key metrics (average ticket and revenue if revenue-focused; idle and drive time if routing-focused); **Technician Performance Report** and **Dispatch Pro Utilization Report** (49:41 to 50:43).
- **Capacity and overbooking:** capacity planning has an *availability threshold* (30/45/60 minutes) that blocks off drive time; ServiceTitan can include drive time in job duration; use technician shifts for both capacity planning and Dispatch Pro; shifts that extend past the arrival window inflate capacity for Dispatch Pro but are hidden from CSR capacity view; a new capacity planning tool was expected about a month later at Pantheon (50:43 to 53:42).
- **On-call technicians:** Dispatch Pro only reads available shifts, so create availability shifts for on-call after-hours; on-call shift support was on the roadmap for early next year (54:53).

## Timestamped walkthrough

- **0:00 Waiting room; trades and states in the chat.**
- **2:28 Agenda, six pre-planned questions.**
- **4:11 Why dispatch automation; survey claims; results.**
- **7:39 How Dispatch Pro decides: hard and soft constraints, performance.**
- **13:49 Live demo: Setup Check; settings tabs.**
- **23:44 Locking jobs and run frequency.**
- **25:16 Prioritization (job types, priorities, tags).**
- **27:56 Technician settings and ranking.**
- **35:00 Setup recommendations: job types and skills.**
- **44:57 Prepare-for-AI checklist and how to tell it works.**
- **50:43 Q&A: capacity planning, shifts, locking, on-call.**

## Numbers and claims (ServiceTitan's)

- 55% (dispatchers), 63% and 52% (hire and train times), 8 to 12 months to a full dispatcher; 20 idle hours per technician per month (H1 2024).
- Revenue 1.5x, average ticket 1.75x (2x under 20 technicians), dispatcher efficiency 2x, sold-lead ratio 1.3x; all relative growth rates versus non-users.
- Defaults and suggestions: run every 10 minutes (range 5 to 60), maximum drive time about 60 minutes, locking up to 60 minutes, Priority 1 kept small.

## Strategies and frameworks

- **Hard constraints, then soft constraints, then performance ranking** as the mental model.
- **Revenue-first default** with per-group overrides for maintenance (routing) and sales (revenue).
- **Broad skills, granular only for rare capabilities.**
- **Split job types by opportunity value** and ask CSRs for equipment or home age.
- **Agree a written dispatching philosophy** before go-live.

## Tools and features mentioned

Dispatch Pro, Setup Check, technician performance report, Dispatch Pro utilization report, technician shifts, zones and business units, skills and tag-based skills, arrival windows, locking jobs, capacity planning (availability threshold; new tool at Pantheon), Pantheon, CSM.

## Action checklist

1. Run Setup Check; fix missing shifts, starting locations, skills and durations.
2. Decide revenue versus routing with owners and dispatchers; write the philosophy down.
3. Set maximum drive time (about 60 minutes); override by zone and technician.
4. Re-cut job types so best opportunities are separate; add age-based splits; train CSRs to ask.
5. Create broad skills; assign to both job types and technicians.
6. Create arrival windows (an all-day window at minimum) and technician shifts.
7. Make sure technicians dispatch, arrive and close out on time; link estimates to calls.
8. After go-live, review the Technician Performance and Utilization reports and your own metrics.

## Caveats

- ServiceTitan's own product manager; the improvement figures are relative growth and not independently verified.
- A July 2024 recording; the capacity planning tool, on-demand run and on-call shifts were roadmap items at the time. Thresholds (60 minutes, age cutoffs) are rules of thumb.
- Captions garbled some words ("Susana," "Dispatch Pro" appears as "dispatch Pro / fetch Pro"); the screen share was not reviewed.

## Topic tags

dispatch-pro, dispatching, ai, job-types, skills, technician-ranking, arrival-windows, capacity-planning, setup-check, change-management

## Value rating

**5 / 5.** The clearest explanation of how Dispatch Pro makes decisions, with concrete setup rules (drive time, skills, job-type splitting) and honest limits.
