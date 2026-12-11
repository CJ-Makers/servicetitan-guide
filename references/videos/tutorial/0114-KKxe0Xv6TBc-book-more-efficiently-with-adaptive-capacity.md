# Book More Efficiently With Adaptive Capacity

- **Link:** https://www.youtube.com/watch?v=KKxe0Xv6TBc
- **Uploaded:** 2025-04-09 · **Length:** 22:51 · **Views:** 7,268
- **Category:** Tutorial (adaptive capacity planning: time-frame setup, capacity reporting, strategic rules, manual adjustments, settings) · **Rank:** #114 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd"
- **How I watched it:** full transcript only. Frames were unavailable: the YouTube download was blocked by a bot check, so I did not see the screen. His narration describes each screen closely, so the steps are reliable as spoken but not visually verified.
- **Age warning:** April 2025. He notes the **deep dive drawer** was "coming soon" at recording; settings and labels may have changed.

## Summary

The most complete walkthrough on the channel of **adaptive capacity planning**, the successor to **adjustable capacity planning**. It balances customer demand against technician availability so CSRs only see good booking options. New capabilities: **capacity reporting** by job type, business unit and technician, and **strategic rules** that automatically reduce capacity (for example **no maintenance bookings in the last two arrival windows** so afternoons stay open for emergency calls in summer). He also covers **manual adjustments** (including deliberate overbooking), the **availability threshold** (drive-time buffer) and the **business unit, zone and on-call settings**.

## What to take from it

- **Concept (0:01 to 1:12):** capacity planning helps CSRs and dispatchers schedule optimally and protect high-priority jobs. Rule example: from date X to date Y, **do not allow maintenance in the last two arrival windows**, keeping the second half of the day open for demand calls.
- **Time frame configuration (1:12 to 3:28):**
  - **Business hours** are the default when technician shifts and arrival windows are off (all techs are assumed available during all business hours).
  - **Technician shifts** (regular, on-call, overnight, time off) give precise availability. **If the shifts feature is on you must create shifts, or capacity shows zero.**
  - **Arrival windows** create structured slots; use them if you quote customers a time slot verbally. They can be combined with shifts.
  - Jobs **can span multiple arrival windows**; the system looks for **continuous time**, not slot boundaries (example: a one-hour job at 9 still leaves room for another to start at 9 and run to 12).
  - Optional **skills and zones** narrow who counts as available (for example a tech without the water heater install skill, or a tech assigned to Zone A is not available in Zone B).
- **What the CSR sees (3:28 to 4:44):** on the call screen choose job type and business unit, click **Get adaptive availability**, and a window shows availability considering shifts, jobs already booked, **strategic rules and manual adjustments**. A **skill filter** is applied automatically from the job type; you can filter by technician or zone. No flipping through the dispatch board.
- **Capacity reporting (4:44 to 7:19):** the **Schedule** tab (where technician shifts also live) has **daily and weekly** views and a configurable **hierarchy** (primary, secondary, tertiary), for example job type, then technician, or **business unit, then job type, then technician** (use the settings cog to rebuild levels). It shows available hours out of possible hours (28 of 30), and a **red line with a parenthetical number** marks a negative adjustment from a rule (his example removes 50%, two of four hours, for a membership cooling visit job type).
- **Strategic rules (7:19 to 13:45):** **Settings, adaptive capacity settings, strategic rules tab, create rule.**
  1. **Name** and **description** (recommended, so you remember what it does next year).
  2. **Ongoing** (you must turn it off) or a **date range** (automatic).
  3. **Conditions** joined with **AND**: date and time (weekday, arrival window contains last two, 2 to 4 and 4 to 6), business unit, job type, technician, zone.
  4. **Multiplier:** available hours times a decimal; **0** removes all capacity for that job type in those windows; **50%** of two hours leaves one hour, so a two-hour job could still start if nothing blocks it.
  - His result: tomorrow, **maintenance shows only 8 to 10 and 10 to 12**; a **no-cool call** still shows the last two windows.
  - **Overlapping rules: the most restrictive wins** (a 120% business unit rule and a 50% technician rule gives 50%).
  - He argues the board is "a pool of hours," not neat slices.
- **Manual adjustments (13:53 to 15:00):** only from the **daily view**, at the technician level per arrival window, with **plus and minus** buttons; changes roll up (for example 14 hours available out of 10). Use it to **intentionally overbook** on a very hot day.
- **Settings (15:00 to 21:20):**
  - **Availability threshold:** adds a **buffer (for example 30 minutes) to the end of each job in the calculation only** (the board still shows the real length) to account for drive time; a two-hour job then needs **2.5 hours of continuous space**, even for the **last job of the day**, so a tech may not appear for a 4 to 6 slot. Turn it off if arrival windows already cover drive time; he suggests trial and error.
  - **Calculation defaults:** include **non-managed technicians**, include **on-call shifts** (the only shift type this affects), include **zones** (filter prefilled from the technician's zone), include **business units**.
  - **Business unit switch:** a technician can belong to only one business unit. If technicians cross over, **turn the switch off** so availability depends on **skills (and zones)** only. Then **every job type needs skills** (a job type with none is assumed doable by any technician) and technicians need **all** of a job type's required skills; use technician-specific rules for who does what.
- **Coming soon (21:20 to 21:45):** the **deep dive drawer**, showing the inputs behind each capacity cell for troubleshooting.
- **Closing (21:45 to 22:51):** an advanced feature with a learning curve, worth it especially for **online booking**.

## Timestamped walkthrough

- **0:01 What adaptive capacity planning is.**
- **1:12 Time frame configurations (chapter).**
- **3:34 What the CSR sees (chapter).**
- **4:49 Capacity reporting (chapter).**
- **7:26 Strategic rules (chapter).**
- **13:53 Manual capacity adjustments (chapter).**
- **15:00 Settings (chapter).**
- **21:20 Deep dive drawer (coming soon).**

## Numbers (speaker's)

- Example: 28 of 30 hours available; 14 hours available out of 10 after adding four.
- Multiplier examples: 50% of 2 hours = 1 hour; 0 removes all.
- Availability threshold example: 30 minutes (2-hour job needs 2.5 hours).
- Rule example: last two arrival windows (2 to 4 and 4 to 6).

## Tools and features mentioned

Adaptive capacity planning (successor to adjustable capacity planning), technician shifts, arrival windows, business hours, skills and zones, Get adaptive availability on the call screen, capacity reporting (daily and weekly, hierarchy levels), strategic rules (conditions, multipliers, date ranges), manual adjustments, availability threshold, calculation defaults (non-managed technicians, on-call shifts, zones, business units), deep dive drawer (upcoming), dispatch board, online booking.

## Action checklist

1. Decide your time frame setup (business hours, shifts, arrival windows) and create shifts if the feature is on.
2. Give every job type the right skills; assign technician skills and zones.
3. Build a seasonal rule that reserves arrival windows for demand calls instead of maintenance.
4. Use the capacity report to verify rules; check rule overlap (most restrictive wins).
5. Add or remove capacity manually for unusual days.
6. Decide on an availability threshold; test and adjust.
7. If technicians cross business units, turn the business unit switch off and lean on skills.

## Caveats

- Frames unavailable (YouTube bot check blocked the download); all screens and clicks are as narrated, not seen.
- April 2025: the deep dive drawer and some labels may now differ; a caption typo renders "on call overnight" as "on call SL overnight."
- Advanced topic, and the speaker says capacity logic took him time to absorb.

## Topic tags

adaptive-capacity, capacity-planning, adjustable-capacity, strategic-rules, technician-shifts, arrival-windows, skills, zones, online-booking, csr, dispatch, capacity-reporting, availability-threshold, business-units, 2025

## Value rating

**5 / 5.** The clearest and most complete explanation of adaptive capacity planning, with rules, settings and pitfalls (shifts required, drive-time buffer, most restrictive rule wins); no visuals reviewed, and details may have shifted since April 2025.
