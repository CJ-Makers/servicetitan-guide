# Real-Time Scheduling with Adaptive Capacity Planning | Podcast Ep. 71 | Mastering ServiceTitan

- **Link:** https://www.youtube.com/watch?v=dKjmJ1QWH5o
- **Uploaded:** 2026-01-15 · **Length:** 38:24 · **Views:** 816
- **Category:** Podcast, Mastering ServiceTitan (product) · **Rank:** #16 · **Tier:** P1
- **Speakers (as stated):** Josh (host); Zack Kay(s), ServiceTitan software consultant at Titan Wizards (a ServiceTitan certified provider in the Marketplace), former contact-center scheduler in Arizona
- **How I watched it:** whole transcript (auto-captions, English). Screen references were narrated ("you can't see the screen I'm looking at"); no frames reviewed. The digest's "MIXED" tag is from pointing phrases only.

## Summary

Zack explains **Adaptive Capacity Planning** (the real-time replacement for Adjustable Capacity Planning, "ACP"): what it does, prerequisites and permissions, simple versus advanced setup (one skill per job type), the new "Get Adaptive Availability" button and details panel, the three settings sections, **strategic rules** (do-not-service, fixed and relative date ranges), mistakes to avoid, and how it affects AI voice agents, reporting and the online scheduling widget.

## What to take from it

- **What changed:** adaptive capacity is real time and rule-based, where the old one was rigid. A core feature that works without Pro products; your CSM turns it on (1:43 to 2:34, 5:08).
- **Time saved:** a **Get Adaptive Availability** button on the call screen (a button, not the old blue link) shows next availability given job type, business unit and marketing campaign; Zack says it saves roughly 30 seconds per call versus checking the dispatch board (2:34 to 3:25, 9:48 to 10:15).
- **"Availability details"** shows why a date was chosen and who is available, which lets CSRs see "behind the curtain" and tell managers what to adjust (10:15 to 11:06).
- **Workflow change:** it works best when the CSR books a time slot and leaves the technician unassigned for Dispatch Pro or the dispatcher to assign. CSRs can still choose a technician from a **matched/unmatched** dropdown (11:06 to 12:23).
- **Permissions (six):** access Get Adaptive Availability filters; access and edit adaptive capacity settings; access and edit capacity rules; apply manual adjustments. The capacity manager gets all six; supervisors may only need access (5:08 to 5:33).
- **Prerequisites:** sensible business units, job types, technician shifts and arrival windows; much less granular than the old tool (4:16 to 4:42).
- **Simple versus advanced setup (7:14 to 9:23):**
  - *Simple:* by business unit (or business unit groups when a technician spans service and maintenance).
  - *Advanced (recommended):* run a report of all job types, create **one skill per job type**, assign skills to technicians, and turn off "default to include business units." Keep technician skills updated when they level up or are hired, or they will not appear. A new **job type groups** configuration (CSM-enabled) lets rules target groups of job types.
- **Basic settings (12:49 to 15:45):**
  - Put a **shift on everyone on the dispatch board**, even people you do not want counted; moving jobs from someone with a shift to someone without one throws off the real-time calculation.
  - Uncheck "default to include non-managed technicians"; optionally include on-call technicians (they fill the on-call orange bar); use the **technician exclusions** list (owner, installers) instead of removing shifts.
  - A new **audit trail** shows who changed settings.
- **Advanced settings (15:45 to 18:42):**
  - *Availability threshold* (e.g., 30 minutes between jobs). Adaptive capacity considers **job duration inside the arrival window** so a 2-hour job can start at 9:30 inside an 8 to 10 window while capacity is taken from the next window.
  - *Tag selections:* add tags you want to use in rules (do not service, no cool, high value). Tip: a newly added tag may not appear in the rule builder until you hard-refresh three or four times.
  - *Warning for exceeding natural capacity:* keep both toggles on so CSRs can overbook with a triangle warning after talking to dispatch, or turn off for rigid limits.
- **Strategic rules (18:42 to 24:16):**
  - **Do-not-service rule:** ongoing; Sunday to Saturday; condition "tag type is do not service, apply threshold of 0%" blocks a CSR from booking the customer and forces a manager conversation.
  - **Ongoing** rules can be toggled on and off. **Fixed date range:** e.g., Tucson's 110-degree season March 1 to October 31 to cap preventive maintenance and leave room for demand calls. **Relative date range:** rules for the next N days (e.g., 7 days of a heat or cold snap).
  - Examples: book PM only to 80% in busy season to hold 20% for demand; make the 8 to 10 window "anything" and later windows demand-only so commissioned technicians get a guaranteed first call then demand calls; show a retiring technician only 50% availability.
  - **Culture point:** outbound campaigns that fill the board in January and then require rescheduling in July wear out the team; plan for peak.
- **Not a set-and-forget "George Foreman grill":** hold a bi-weekly review in the first weeks, since many shops give up when it needs tuning (19:58 to 20:50). Seasonality varies by geography (Tucson versus Baltimore) (22:58 to 24:16).
- **Common mistakes (24:16 to 26:22):** missing shifts; using the old non-job-event "remove from capacity" checkbox (it only works for the old tool, so use a time sheet or the new non-job events). Also worth a look under dispatch settings: new communication center, new dispatch board without the "wavy lines," and new non-job events.
- **Who it fits:** service and demand shops with one-day jobs, and installs if rules are set; poor fit for multi-day new construction or large commercial projects (26:22 to 27:14).
- **Start small:** strategic rules are optional; shifts, job durations and arrival windows are enough, and you can still use gray non-job-event blocks (27:14 to 28:30).
- **AI voice agents:** ServiceTitan's native voice agents use adaptive capacity rules (also available with basic phones and standalone). Third-party agents still read the old adjustable capacity, so keep that turned on and replicate rules in their dashboards (28:56 to 30:39).
- **Reporting:** a new capacity reporting section (simple or advanced); setup hierarchy (business unit, skill, job type; teams optional); switch the display from business hours to **arrival windows**; be careful with mass-deleting technician shifts, filter by technician first (31:04 to 32:46).
- **Zones** can be a scheduling factor so technician availability considers when they will be in a zone (33:12).
- **Scheduling Pro widget:** after setup, switch the widget setting from adjustable to adaptive capacity; it carries to Local Services Ads and Google Business Profile book-online buttons (34:03).

## Timestamped walkthrough

- **0:26 Intro and Zack's role.**
- **1:43 What adaptive capacity is and benefits.**
- **4:16 Prerequisites and permissions.**
- **5:58 Three-day call board and capacity reporting.**
- **7:14 Simple versus advanced setup.**
- **9:48 New booking flow and availability details.**
- **12:49 Settings: basic, advanced, strategic rules.**
- **19:58 Tuning, activation periods, seasonality.**
- **24:16 Pitfalls; who should skip it.**
- **28:56 Voice agents, reporting, widget.**
- **34:54 About Titan Wizards.**

## Numbers (speaker's)

- About 30 seconds saved per booking call; 30 calls per day example.
- Example rules: PM at 80% in busy season; 50% availability for a retiring technician; do-not-service at 0%.
- Six permissions; three settings sections; Zack holds four certifications (coach, commercial, construction, inventory).

## Tools and features mentioned

Adaptive Capacity Planning (Get Adaptive Availability, availability details, strategic rules, audit trail, capacity reporting), Adjustable Capacity Planning, business unit groups, job type groups, technician skills and shifts, arrival windows, non-job events, Dispatch Pro, Scheduling Pro, AI voice agents (Contact Center Pro), third-party voice agents (as named: Broccoli, Evoka, Same Day, Zyro Talk), help center page on adaptive capacity, Titan Wizards, ServiceTitan Marketplace.

## Action checklist

1. Audit business units, job types, shifts, arrival windows and skills; ask your CSM to enable adaptive capacity and the six permissions.
2. Create one skill per job type and assign to technicians; turn off default business unit inclusion.
3. Put a shift on everyone on the board and list non-capacity people in technician exclusions.
4. Set an availability threshold and keep overbooking warnings on.
5. Build a do-not-service rule; add a fixed-date seasonal rule for your peak.
6. Retrain CSRs on Get Adaptive Availability and the details panel; decide who assigns technicians.
7. Review weekly or bi-weekly; switch your online widget to adaptive capacity.

## Caveats

- Third-party consultant view on a ServiceTitan podcast; a few behaviors (hard-refresh tag bug, non-job-event checkbox) were described as known issues in early 2026 and may be fixed.
- Names garbled in captions ("(name omitted)/Kays," third-party vendor names).

## Topic tags

capacity-planning, adaptive-capacity, scheduling, dispatch, skills, strategic-rules, voice-agents, seasonality, titan-wizards

## Value rating

**5 / 5.** The most specific setup guide in the first batch for ServiceTitan's capacity tooling, with concrete rules and pitfalls.
