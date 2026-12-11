# Release #78 | ServiceTitan Release Notes Overview, Summer 2026

- **Link:** https://www.youtube.com/watch?v=Krz6VS0Y8-o
- **Uploaded:** 2026-06-24 · **Length:** 18:24 · **Views:** 1,468
- **Category:** Tutorial / release notes (quarterly "what's new" walkthrough) · **Rank:** #126 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd" at ServiceTitan Kobelka")
- **How I watched it:** full transcript only. Frames were unavailable: video download is not possible in this setup (only metadata and captions). Screens he refers to (the new dispatch board, the jobs tray) are as narrated, not seen.
- **Age warning:** June 2026. Release notes age fast; several items are pilots, early access, off by default, or behind a permission.

## Summary

A narrated tour of **Release 78 (Summer 2026)** in eleven chapters. The headline items are: **project forecasting inside the budget versus actuals (BVA) table** (construction); **flexible timekeeping on the new daily dispatch board**; **customizable tabs in the jobs tray**; a **rebuilt skills management screen**; **multiple financing rate sheets per business unit**; **RFI pins on drawings**; **mid-term edits to active commercial service agreements**; **Dispatch Pro optimizing up to 2 years out**; and **Speed to Lead**, an AI that texts new leads within seconds and books them. Early access: **Affirm financing**. Several of these ship **off by default** or need a **permission** turned on.

## What to take from it

- **Accounting: forecasting in the BVA table (0:28 to 2:09).** **Construction only** (commercial and residential new construction on GL-based job costing). Turn on a **forecasting toggle** for a sandbox view with **balance to finish, forecasted cost to complete, forecasted cost at complete, and an over/under cost column**. Enter the expected cost to finish as a **dollar amount or a percentage** and see the **margin impact in real time**. Create a **cost adjustment from the line item** without going to the estimate screen. Save a **named forecast with a note**; ServiceTitan keeps a **running history** so you can compare forecasts to reality.
- **Dispatching: flexible timekeeping on the new daily dispatch board (2:09 to 5:10).**
  - **Prerequisites:** you use **flexible timekeeping** (clocking into activities such as lunch, training, PTO, parts run) and the **new daily dispatch board** (the one with the slidable jobs tray). Enable the new board under **Settings, Dispatching, New and upcoming features**.
  - Before, the new board only knew job events. Now a technician clocking into an activity **updates their status on the board in real time**, no refresh.
  - **Three display options** (dispatcher preferences, cog icon, view options): **technician status**, **timesheet activity codes**, **clocked-in hours**. You can hover to see all three.
  - A toggle shows or hides **technician activity history** (the thin lines for dispatched, driving, arrived, working); non-job activity is **color-coded** (training versus meals) and clickable.
  - You can **start and complete non-job events from the board**; **PTO blocks itself off**; each event has an **audit trail**; **payroll corrections reconcile** with the board automatically.
- **Dispatching: customizable jobs tray tabs (5:10 to 6:25).** New **customize icon** at the top right of the tray: name a tab, set filters, save it. One-click shortcut with a **live job count**; rename, drag to reorder, **hide default system tabs**. **Up to 20 custom tabs** next to **13 default system tabs**. **Personal per dispatcher**, not system-wide. Long-requested.
- **Rebuilt skills management (6:25 to 8:57).** **Not on by default**; enable under **Settings, Dispatch board, New and upcoming features**. One screen with **four tabs: skills, technicians, job types, cost codes** (cost codes only for construction companies).
  - Create a skill and assign it to technicians and job types **from the same modal**; each skill shows **counts** of linked technicians, job types and cost codes, so a skill with **zero** of either is easy to spot. **Bulk assign** to a crew (his example: 12 people just certified).
  - **Changing a job type's required skill is applied to already booked future jobs** of that type immediately (his example: a ladder skill removed after a van swap flags existing ladder jobs).
  - A **separate skills assignment permission** lets a service manager or lead dispatcher manage skills without full employee-record access.
- **Financing: multiple rate sheets per business unit (8:57 to 10:03).** Before, one active rate sheet per lender per business unit. Now **up to three merchant IDs per business unit**, each **named** (for example HVAC program, plumbing program), with **custom rules** pointing business units to rate sheets. The technician sees the rate sheets as **separate tabs**, primary first. Setup: **Settings, Integrations, Financing providers and accounts**. **Wells Fargo and Synchrony only; US only.**
- **Forms and media: RFI pins on drawings (10:03 to 11:15).** For **construction document management**. Drop an **RFI pin** on the exact spot on a drawing, then **create a new RFI or link an existing one**; the pin and the RFI link **both ways**. A **task panel** in the annotation view lists every pin task with search and filter. Removing a pin **unlinks** it but keeps the RFI.
- **Service agreements: mid-term changes (11:15 to 12:35).** **Commercial service agreements**, not residential memberships. **Feature is on by default, but the edit permission is off by default**; an admin must enable the **"edit duration and billing schedule" permission** for the roles that need it. Authorized users can change **term and billing cadence in one model**, **add or remove covered locations**, update contracts and change the **bill-to customer** without canceling and rebuilding. Changes are **audit-logged**; future invoices and revenue recognition follow the new settings.
- **Dispatch Pro: optimization window up to 2 years (12:35 to 13:46).** Was **10 days max**. A **background service** now optimizes future jobs (maintenance visits, seasonal tune-ups, pre-scheduled commercial contracts) up to **2 years ahead**, re-optimizing as the date nears. A new setting under **Dispatch Pro modes** picks **light or full solving** for extended-day runs. Caution: **only as good as your data**, so keep **technician skills and zones current**.
- **Speed to Lead (13:46 to 15:30).** For **Max and virtual agent customers**; **US and Canada**; **not available with the ServiceTitan CRM feature**; requires **adaptive capacity** to be set up. New leads (Angi, Facebook, Thumbtack, web form) get a **personalized text within seconds**; an **AI agent** converses, shows **real-time availability from adaptive capacity**, confirms the job type and **books it on the dispatch board with a job summary**, with **no CSR involvement**. If there is no reply it **follows up on a cadence you set** and can **place an outbound voice call**. **Campaigns by lead source**, an **insights dashboard** (response, conversion, revenue), and a human can **take over any conversation**. He calls it **early days, rolling out as a pilot**.
- **Early access: Affirm (15:30 to 16:09).** Aimed at **small tickets (under $1,000)**. Once enabled, set an **estimate range** where it shows by default (example $100 to $3,000); the online estimate shows an "as low as X per month" blurb, the customer **pre-qualifies** from the link, and the **invoice is paid through Affirm in the customer portal**.
- **Enhancements and fixes (16:09 to 17:42).**
  - Dispatch: a job started early **jumps to its actual start** and keeps its scheduled length; auto-adjusted appointments **no longer stretch past midnight**.
  - Teams management: **drag and drop** to reorder teams and technicians and move technicians between teams.
  - Global search: find installed equipment by **asset number**.
  - Service agreements: change the **business unit** on an active agreement, **one at a time or in bulk** (future jobs and billing follow; past stays). A **service agreement document editor** for last-minute edits before signature is **off by default** (talk to your CSM). **Messaging inside a service agreement** is in early access.
  - Dispatch Pro: new toggle **keep Dispatch Pro on when reassigned** (locking job settings), so a manual reassignment doesn't pull the job out of the optimization pool.

## Timestamped walkthrough

- **0:00 Intro** · **0:28 Accounting (BVA forecasting)** · **2:13 Dispatching (flexible timekeeping, jobs tray tabs, skills)** · **8:59 Financing** · **10:03 Forms and Media (RFI pins)** · **11:15 Service Agreements** · **12:35 Dispatch Pro** · **13:46 Speed to Lead** · **15:30 Early Access (Affirm)** · **16:09 Enhancements and Fixes** · **17:42 Outro**

## Numbers (speaker's)

- Jobs tray: up to 20 custom tabs plus 13 default tabs.
- Financing: up to 3 merchant IDs per business unit.
- Dispatch Pro window: from 10 days to up to 2 years.
- Affirm example range: $100 to $3,000; Affirm fits tickets under about $1,000.
- Speed to Lead: text within seconds; he cites the "about 5 minutes" lead-response stat.

## Tools and features mentioned

Budget versus actuals (BVA) table and forecasting, GL-based job costing, new daily dispatch board (jobs tray, technician activity history), flexible timekeeping and timesheet activities, skills management (skills, technicians, job types, cost codes), financing providers (Wells Fargo, Synchrony, Affirm), RFI module and drawing annotation, commercial service agreements (edit permission, bulk business unit change, document editor, in-agreement messaging), Dispatch Pro (modes, locking job settings), adaptive capacity, Speed to Lead (Max and virtual agent), global search, teams management.

## Action checklist

1. If you use flexible timekeeping, switch to the new daily dispatch board and pick your display option.
2. Build personal jobs tray tabs for your common buckets (for example unassigned maintenance visits).
3. Try the rebuilt skills screen (it is off by default) and clean up skills with zero technicians or job types.
4. Admins: turn on the **edit duration and billing schedule** permission for commercial agreement managers.
5. If you run Dispatch Pro, review the new extended-window mode and keep skills and zones accurate.
6. Construction users: try forecasting in BVA and RFI pins.
7. Ask your CSM about Speed to Lead (pilot) and the agreement document editor.

## Caveats

- Frames unavailable; the screens are as narrated.
- Several features are pilots, early access, US-only, or off by default; details can change. Treat as a June 2026 snapshot.
- The name "Kobelka" in the captions is a garble of the presenter's name; I used the spelling consistent with his other videos. The "Engagement Begging" chapter is his joke label for the like-and-subscribe outro.

## Topic tags

release-notes, release-78, budget-vs-actuals, project-forecasting, construction, dispatch-board, flexible-timekeeping, jobs-tray, skills-management, financing, affirm, rfi, drawings, service-agreements, dispatch-pro, speed-to-lead, adaptive-capacity, ai-agent, 2026

## Value rating

**3 / 5.** A thorough, well-organized feature roundup with exact settings paths, permissions and limits; as a release overview it is dated and mostly useful as a checklist of what to turn on.
