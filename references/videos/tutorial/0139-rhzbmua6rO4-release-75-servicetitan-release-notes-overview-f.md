# Release #75 | ServiceTitan Release Notes Overview, Fall 2025

- **Link:** https://www.youtube.com/watch?v=rhzbmua6rO4
- **Uploaded:** 2025-10-10 · **Length:** 22:19 · **Views:** 3,206
- **Category:** Tutorial / release notes (quarterly "what's new" walkthrough) · **Rank:** #139 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd" at ServiceTitan")
- **How I watched it:** full transcript only. The triage rated it visual-led, but frames were unavailable: video download is not possible in this setup (only metadata and captions). He narrates every screen as he goes, so settings paths are reliable as spoken but not visually verified.
- **Age warning:** October 2025. Several items are gated, early access, or only with the new Field Mobile App. The **product renames** (Field Assistant to Atlas, Sales Pro to Field Pro Advanced) are the most important thing to carry forward.

## Summary

The Fall 2025 release in nineteen chapters. Highlights: **adaptive capacity reporting "simple mode,"** an **audit trail**, and a **day-of-week availability filter**; **Atlas** as the single name for ServiceTitan's AI assistant; a combined **dispatch activity center**; **crew scheduling** for construction; a **purchasing approval workflow** with PO tiers; **multi-template reports**; **meal break reminders**; **recurring visit templates** for service agreements; and **Field Pro** (with **Sales Pro folded into Field Pro Advanced**). Early access: a **redesigned dispatch board** he urges everyone to try.

## What to take from it

- **Adaptive capacity (0:22 to 3:46).** *Only if you use adaptive capacity.* **Schedule page, Capacity reporting tab** now has a **reporting mode toggle: Advanced** (the old way) **or Simple** (easier at a glance).
  - Simple mode shows **daily or weekly**, **by business unit or by job type**, and **open time or scheduled work**; a **legend** explains the icons (for example **labor supply** = the total pool of hours: his example **110 hours**, **95.25 open**, and per-slot totals such as **22.6 open in the 8 to 10 slot**).
  - **You cannot add or subtract hours from simple mode**; do that in advanced mode. Hover breakdowns help troubleshoot your setup.
  - **Audit trail:** in **Settings, adaptive capacity configuration**, a button to **download an audit trail export** of who changed what and when (a file export, not in the UI; may take weeks to appear).
  - **Call booking:** a **day-of-the-week filter** in the "get adaptive availability" menu.
- **Atlas (3:46 to 4:49).** **Atlas is the unified name for ServiceTitan's built-in AI assistant** across field, accounting and dispatching, still early. **Field Assistant in the mobile app is now Atlas** (technicians ask natural-language questions such as "when was the last technician here and what did they find?"), and the **help center's AI support bot** joins Atlas too.
- **Dispatching (4:49 to 8:35).**
  - **Dispatch activity center:** SMS messages **and** notifications (dispatched, arrived) are **combined**; the **bell icon is gone** and the message bubble shows both.
  - **Crew scheduling** (**gated, aimed at construction**): on the dispatch board, change **Daily** to **Crews**. It offers to **auto-create crews** from everyone with the **"lead technician actions"** permission. Create crews with a **lead**; tick **"link technicians to the selected crew"** for a **permanent crew** or leave unticked for a **floating** one; **technicians can be in multiple crews** (flagged on the board); click the crew name to add members, rename or delete; a setting toggles **weekends**.
  - **Edit skills permission split** into **"Edit skills"** (create skills and assign them to technicians and job types) and **"Edit skills on individual jobs"** (change a job's skills without affecting job type settings).
- **Enterprise Hub (8:35 to 9:10).** **Pull** a report or dashboard from a single tenant into Enterprise Hub, then **push** it to other tenants (rollup reporting, **Pulled and pushed** menu), rather than recreating it first.
- **Field Mobile App (9:10 to 10:00).** The old technician app is being **replaced**; the new app is **available to everyone now** (no need to wait for your migration date); he says his separate Field Mobile App video is "mandatory viewing."
- **Financing (10:00 to 11:36).** **Application management** (**Accounting, Financing, Application management**): a **2.0 report** of open financing applications, **only for applications run through integrated financing partners on the platform**; an **Actions** column lets you complete post-application steps (for example **create a sales slip**). The **financing waterfall** (first look then second look without repeat credit pulls) is now **one submission** with no extra taps.
- **Purchasing and inventory (11:36 to 14:21).**
  - **Purchasing approval workflow** (**Settings, Purchasing, Configuration**): create **tiers by PO total or subtotal** (example: **$0 to $499.99, $500 to $4,999.99, $5,000+**); **Bulk assign approval tiers** sets which tiers **auto-approve** per role and who can **approve** which tier. A PO needing approval shows **"Submit for approval"** instead of Create and appears in the **Request tab**; an approver clicks **Approve** to move it to pending.
  - **Units of measure** now work with **standalone purchasing** (buy refrigerant by the jug, consume by the pound).
- **Memberships (14:21 to 14:45).** The **recurring service events follow-up screen** gets modern **sorting, filtering (business unit, membership status), multi-select filters, and column choices**.
- **Payroll and timesheets (14:45 to 15:20).** **Meal break reminders** (optional, for compliance): reminds technicians when a break is due, they can **waive** it, and it is **recorded and reportable**. **Requires the new Field Mobile App and flexible timekeeping.** Enable in **Settings, People, Payroll, time settings**.
- **Reporting (15:20 to 16:32).** **Multi-template reports:** a **Join templates** button during report creation pulls in a second template (they must **share something** to map). He calls it a very long-requested "y'all" item and may make a video.
- **Search (16:32).** **Search tags** in global search to find related jobs, locations or customers.
- **Service agreements (16:45 to 18:10).** **Recurring visits on visit templates** (**Settings, Operations, Service agreement templates, Visit templates tab**): **repeat**, **offset the first visit** from the start date, **limit the total number of visits**. **Attach agreement visits to jobs from call booking** (available visits surface for the customer, like membership events) **or after the fact from the job page**. New **default values** on agreement templates (billing schedule, payment terms, auto-renew, start date logic).
- **Titan Advisor benchmark report (18:10).** The **Fall 2025 benchmark report** arrives in **November**: compare last quarter to similar businesses; download from the link under your Titan score.
- **Field Pro and the Sales Pro rename (18:27 to 20:15).**
  - **Atlas in the Field Mobile App (default):** answers questions about your ServiceTitan data (for example "has this customer been offered a UV light?"), plus tools like a **duct sizing calculator** and **superheat calculator**.
  - **Field Pro Standard:** adds **troubleshooting** and **equipment information** (spec sheets, installation guides).
  - **Field Pro Advanced:** everything above **plus what was Sales Pro** (recording technician-customer conversations for virtual ride-alongs and AI insights). **The "Sales Pro" name is retired**, though the product lives on inside Field Pro Advanced.
- **Marketing Pro (20:15).** **Autopilot** (one-click prebuilt campaigns) now supports **SMS campaigns** (Marketing Pro v2).
- **Scheduling Pro (20:28).** **Automated abandonment follow-up:** if someone starts the **booking widget** but doesn't finish, an **SMS AI agent contacts them 15 minutes later** and tries to book the job.
- **Early access: redesigned dispatch board (20:46 to 21:37).** Toggle it yourself at **Settings, Dispatch board, New and upcoming features** (shows once released in your account). He asks everyone to try it and give feedback because "that's going to be your day-to-day dispatch board."

## Timestamped walkthrough

- **0:00 Intro** · **0:22 Adaptive capacity** · **3:46 Atlas** · **4:49 Dispatching** · **8:35 Enterprise Hub** · **9:10 Field Mobile App** · **10:00 Financing** · **11:36 Purchasing and inventory** · **14:21 Memberships** · **14:45 Payroll and timesheets** · **15:20 Reporting** · **16:32 Search** · **16:45 Service agreements** · **18:10 Benchmark report** · **18:27 Field Pro** · **20:15 Marketing Pro** · **20:28 Scheduling Pro** · **20:46 Redesigned dispatch board (early access)** · **21:37 Outro**

## Numbers (speaker's)

- Capacity example: labor supply 110 hours, 95.25 open; Oct 3 totals 92.25 hours open.
- PO approval tiers example: $0 to $499.99, $500 to $4,999.99, $5,000+.
- Abandoned booking follow-up after 15 minutes.
- Benchmark report due November 2025.

## Tools and features mentioned

Adaptive capacity (reporting simple mode, audit trail, day-of-week filter), Atlas (Field Assistant, support bot), dispatch activity center, crew scheduling (lead technician actions), skills permissions, Enterprise Hub (pull and push), Field Mobile App, financing application management and waterfall, purchasing approval tiers, units of measure, recurring service events follow-up, meal break reminders (flexible timekeeping), multi-template reports, tag search, service agreement visit templates, Titan Advisor benchmark report, Field Pro (Standard and Advanced; Sales Pro), Marketing Pro autopilot, Scheduling Pro abandonment follow-up, redesigned dispatch board.

## Action checklist

1. Adaptive capacity users: try **simple mode**, turn on the **audit trail export** habit.
2. Turn on the **redesigned dispatch board** (early access) and give feedback.
3. Set up **PO approval tiers** and per-role auto-approval.
4. Review **meal break reminders** if you're on the new mobile app and flexible timekeeping.
5. Try **joined templates** in a custom report.
6. Add **recurring visits** to agreement templates; attach visits at booking.
7. Understand the **Field Pro** tiers and that **Sales Pro** is now Field Pro Advanced.

## Caveats

- Frames unavailable (triage rated the video visual-led); I rely on his narration. The financing waterfall's partner name is captioned "turns" and I did not guess it.
- Several features are gated, early access, or tied to the new Field Mobile App; check availability with your CSM.
- The product renames and the benchmark report date are as of October 2025.

## Topic tags

release-notes, release-75, adaptive-capacity, atlas, ai-assistant, dispatch-activity-center, crew-scheduling, skills-permissions, enterprise-hub, field-mobile-app, financing, purchasing-approvals, units-of-measure, memberships, meal-breaks, multi-template-reports, service-agreements, titan-advisor-benchmark, field-pro, sales-pro, marketing-pro, scheduling-pro, redesigned-dispatch-board, 2025

## Value rating

**3 / 5.** A dense, well-organized feature roundup with exact settings paths and the key product renames; as a release overview it is dated and not visually verified.
