# Maximizing and Implementing Dispatch Pro | Podcast Ep. 112 | Mastering ServiceTitan

- **Link:** https://www.youtube.com/watch?v=AEss1EzOpbU
- **Uploaded:** 2026-11-06 · **Length:** 18:00 · **Views:** 229
- **Category:** Podcast, Mastering ServiceTitan (recorded at Pantheon 2026; Dispatch Pro and ServiceTitan MAX implementation story) · **Rank:** #93 · **Tier:** P1
- **Speakers (as stated):** host (name omitted); guest (name omitted), Service Operations Manager at Bill Joplin's Air Conditioning and Heating (McKinney, Texas)
- **How I watched it:** whole transcript (auto-captions, English); noisy conference-booth audio. No frames reviewed (audio conversation).
- **Age warning:** Pantheon 2026 recording (published November 2026). Recent features such as the prioritization setting and the console on the job tray are as described at that time.

## Summary

A dispatch operations manager who first said "we don't need Dispatch Pro" explains how her HVAC company (family owned since 1978, about 35 service and install trucks plus 15 new construction) joined **ServiceTitan MAX** (signed in February, live in March; she says they were roughly customer number 51), had **Dispatch Pro running in a couple of days and fully automated in a week**, and uses **technician-specific tags and skills**, **console rules** and a newer **prioritization setting** to handle preferred technicians, do-not-send customers and maintenance versus service technicians.

## What to take from it

- **Context (1:47 to 5:11):** residential and commercial service, install, maintenance and new construction; one dispatcher dispatches **27 service and maintenance technicians**. They already had most Pro products; the only impactful onboarding for MAX was **Dispatch Pro**. Reasons for MAX: bundled contract plus a "higher level" support relationship (one person with the answer).
- **Why implementation was fast (4:46 to 7:19):** job types were already clean, **adaptive capacity** was already dialed in, and an onboarder (Stacy) tweaked a few things. Steps: set **console rules**, run **assist mode for about a week**, then switch to automatic ("do it, let's go"). Advice: **if job types are too granular it will still work, just not as well**; slim them down and **add skills to job types** to match the right technician to the right job. They had to **add commercial-specific job types** because their voice agent (named Karen) could not distinguish a residential no-cool from a commercial no-cool with a different dispatch fee.
- **How they run it (5:36 to 7:19):** Dispatch Pro as a "dispatch assistant," not a replacement; some job types (replacement parts jobs) are excluded because not dialed in. Their tuning leans to **routing over profit** because of a large service area; the setting runs from routing to profit "and all the spots in between." It runs **every minute**, continuously reshuffling, and **pulls up jobs 90 days out** so the dispatcher does not chase a filter for jobs booked by CSRs, the virtual agent or Scheduling Pro.
- **Preferred technicians and do-not-send (8:36 to 10:44):**
  - They created a **technician-specific tag** (his truck number, for example "122") and a **skill based on that tag**, held only by that technician. The **customer location carries the tag**, so every new job picks it up and Dispatch Pro sends it only to him.
  - A **do-not-send tag** triggers a **console rule**; the dispatcher marks the job technician-specific to someone else, then resolves the rule.
  - In **Dispatch Pro settings** there is an area to **associate tags and skills with technicians** without opening each technician profile.
- **The console (10:44 to 13:24):** rules conditional on job properties. Example: every job booked by the virtual agent gets an agent tag and lands in the console for review (tags, windows, recurring service link). It also surfaces late technicians, Dispatch Pro enabled jobs that failed to pull up, conflicts and "tons" of prebuilt rules plus custom ones; it acts like a dashboard, now also on the **job tray in the new dispatch design** and a side navigation button. If a technician is running late, **drag the job bigger past the blue line** and Dispatch Pro will catch up in a minute and move the next job. "Don't touch it; trust the process."
- **Dispatcher buy-in (13:24 to 15:07):** the dispatcher is "100% on board," less stressed and more efficient; she attended onboarding and support meetings. Replacement parts jobs she still pulls up manually.
- **New prioritization setting (13:50 to 15:07):** previously they had to push maintenance jobs onto maintenance technicians manually; with an adaptive capacity rule that limits service technicians to about 25% capacity once maintenance technicians fill, they had to make jobs technician specific. Now you can **raise or lower a job type's value for certain technicians** (their PM job type: maintenance technicians **plus five**, master technicians **minus five**).
- **Her brain date and lessons (15:07 to 17:39):** the biggest convincer was the **console**, the ability to surface things she feared would be missed. Others at her table were struggling with technician-specific handling; her advice: **get adaptive capacity, skills and job types in good shape before turning on Dispatch Pro**; it is doable with none of it, but takes longer than a week.

## Timestamped walkthrough

- **0:27 Skeptic turned fan.**
- **1:24 Company background; why MAX.**
- **4:21 Implementation: a week to fully automated.**
- **5:36 What Dispatch Pro is; settings; every-minute run.**
- **7:41 Job types, adaptive capacity, skill tags.**
- **9:01 Technician-specific tags and skills; do-not-send rule.**
- **11:12 The console and common hurdles.**
- **13:50 Prioritization setting.**
- **15:07 Brain date takeaways.**

## Numbers (speaker's)

- Company since 1978; about 35 service/maintenance/install trucks, 15 in new construction; one dispatcher for 27 service and maintenance technicians.
- MAX: signed February, live March, about customer number 51; Dispatch Pro up in days, automated in about a week; assist mode about a week; runs every minute; pulls jobs up 90 days out.
- Prioritization example: plus five for maintenance technicians, minus five for master technicians; 25% capacity rule for service technicians.

## Tools and features mentioned

Dispatch Pro (assist mode, console, rules, tag and skill association, prioritization setting), adaptive capacity (ad cap), skills and tags, job types, new dispatch design job tray, virtual agent (Karen), Scheduling Pro, ServiceTitan MAX, Torch Network (linked in description).

## Action checklist

1. Clean up job types, adaptive capacity and skills before enabling Dispatch Pro.
2. Run assist mode for about a week before going automatic.
3. For preferred technicians create a technician tag, matching skill, and put the tag on the location.
4. Create a do-not-send tag and a console rule to catch it.
5. Build console rules to review jobs booked by the virtual agent or other automations.
6. Use the job type value (prioritization) setting to steer maintenance versus service technicians.
7. Keep dispatchers hands-off and drag jobs past the blue line when a technician is late.

## Caveats

- One company's experience; MAX numbers (customer 51) are her recollection.
- Captions garble the guest's first name ("Randy") and some phrases amid booth noise.
- The prioritization setting and console job tray placement are described as recent releases.
- Description mentions a second episode on AI virtual agents (not covered here).

## Topic tags

dispatch-pro, servicetitan-max, implementation, console, console-rules, assist-mode, technician-specific-jobs, skills, tags, adaptive-capacity, job-types, prioritization, preferred-technician, do-not-send, virtual-agent, pantheon-2026, 2026

## Value rating

**4 / 5.** Short and concrete: a real setup path (assist mode, tags and skills for preferred technicians, console rules) with exact tuning numbers; one company, noisy audio.
