# Release # 72 | Release Notes Overview Winter 2025

- **Link:** https://www.youtube.com/watch?v=IJPHQpfNcRU
- **Uploaded:** 2025-01-14 · **Length:** 20:22 · **Views:** 6,039
- **Category:** Tutorial / release notes (Winter 2025, ST-72) · **Rank:** #240 · **Tier:** P2
- **Speakers (as stated):** **(name omitted), "the Blue Collar Nerd"**, ServiceTitan product-education presenter. His running gag is a "**y'all hat**" he puts on for the biggest items ("y'all items").
- **How I watched it:** full transcript only (triage said VISUAL-LED; I could not pull frames, so interface details come from his narration). Chapters supplied by the uploader.
- **Age warning:** January 2025; several items were early access or "coming soon" then. The official notes are at help.servicetitan.com/release-notes/winter-2025-release-st-72.

## Summary

A walkthrough of the Winter 2025 release. The headline "y'all" items are the **weekly view of the dispatch board**, the **improved dispatch messaging experience** (generally available), a group of **Enterprise Hub** updates, **Second Chance Leads for basic phones**, a **payroll approval lock**, and **global search** reaching every user. He also covers small items (task management refresh, recurring service event follow-ups, mobile login, Wind Supply integration, Scheduling Pro cross-tenant routing) and four early-access features (adaptive capacity planning, a new contact management model, joined report templates, other direct costs in the price book).

## What to take from it

- **Weekly dispatch board (0:41 to 4:15).** The drop-down in the upper left of the board switches between **daily, weekly** (and map 2.0). The weekly view shows **seven days starting from the selected date**, teams that collapse and expand, per-technician summaries (for example "2 appointments, 3 total hours") even when collapsed, and a **slidable jobs tray** (with up/down buttons) for unassigned jobs; you can **assign technicians directly from the tray.** Filters cover business unit, team and skill; a search box narrows to specific technicians. The kebab menu on an appointment bubble allows confirm, assign, unassign, mark dispatched, cancel dispatch and reschedule.
- **Dispatch messaging (4:15 to 5:33).** Technician text replies no longer get buried in the alerts feed. A **text-bubble button** on the daily board opens a message center with unread filters, filters by team and business unit, a compose button, an option to **attach the message to the technician's current job**, attachments, and a link to mass text announcements.
- **Enterprise Hub (5:33 to 8:28).** For multi-tenant operators only: new **Enterprise Hub users and roles report templates**; the ability to **mark price book items as inventory** in the centralized price book (irreversible, requires an **asset account**, bulk-editable); **key rollup reports run 65% faster on average, the most complex up to 10 times faster** (jobs, invoice items, invoices, estimates, customers, locations, equipment, applied payment, master pay file); a **pending state for scheduled rollup reports** when a user is deactivated, so others can claim them; and **granular centralized price book permissions** (create and delete price books, edit item costs, edit general information; for example regional admins limited to their region).
- **Second Chance Leads for basic phones (8:28 to 9:56).** When a CSR ends a call without booking, **Titan Intelligence analyzes the transcript** and routes savable calls to a Second Chance Leads bucket, **even if the CSR marked the call "not a lead."** Managers can get **notifications**, see the **transcript plus an AI summary**, and call back. It is **no longer a Phones Pro exclusive** but is still a **paid add-on**, purchasable à la carte; a user whose profile position is **business owner or general manager** can buy it in the interface without a sales rep.
- **Task management visual refresh (9:56 to 10:12).** Interface only; the functionality is unchanged.
- **Recurring service event follow-ups (10:12 to 11:08).** Visual refresh plus a **business unit column and filter**, **membership ID and status**, **recurring service tags and location tags** (now available to everyone), and **multi-select filters** (they were single-select).
- **Mobile (11:08 to 11:31).** A new **login button and redirect page** in all ServiceTitan mobile apps. Functionally minor now; it lays the groundwork for **multi-factor authentication.**
- **Payroll approval lock (11:31 to 13:10).** A new **Locked tab** and four permissions: approve by manager, undo manager approval, **lock** manager-approved payroll, **unlock.** The design is a funnel: many people can approve, fewer can lock or undo approval, a "very select few" can unlock, which helps larger companies.
- **Global search (13:10 to 14:02).** Now available to **every user** (rolled out gradually, separate from the release cycle, because of back-end indexing): a **typo-tolerant search** in the top navigation, with the shortcut **Ctrl+/.** He expects it to become a central part of the product.
- **Supply chain (14:02 to 14:44).** **Wind Supply** is a new integrated procurement vendor (set up under Settings, Integrations, Vendors); POs go directly from ServiceTitan and you see live stock and your pricing. The first batch of **regional suppliers** going live with full procurement integration: **APR Supply, Famous Supply, Reese, Morco.**
- **Dispatch Pro, coming soon (14:44 to 15:17).** **Dispatch assist:** Dispatch Pro offers suggestions that you approve manually, an option for people new to it or who want more control.
- **Scheduling Pro (15:17 to 16:06).** **Cross-tenant routing** (route customers to the right tenant's scheduler from one website, for example by ZIP or postal code), **clickable links** in schedulers (for example terms and conditions), and more icon options.
- **Early access (16:06 to 19:45).** (1) **Adaptive capacity planning** will replace adjustable capacity planning: **if-then rules** that adjust capacity automatically (for example front-load maintenance early in the day during ramp-up), continuous or time-limited rules, and the option to drop business unit as a limitation for technicians who work across business units. (2) **Contact management:** contacts become **their own entity** tied to customers and locations (useful for property managers), with a **contact hub** and the ability to merge. (3) **Joining report templates** in rollup reporting (needs a shared ID between templates; Enterprise Hub only for now). (4) **Other direct costs** as a new price book entity for subcontractors, permits and similar, instead of "dummy materials."

## Timestamped walkthrough

- **0:41 Weekly dispatch board** · **4:15 Dispatch messaging** · **5:33 Enterprise Hub** · **8:28 Second Chance Leads for basic phones** · **9:56 Task management refresh** · **10:12 Recurring service follow-ups** · **11:08 Mobile** · **11:31 Payroll approval** · **13:10 Global search** · **14:02 Supply chain** · **14:44 Dispatch Pro** · **15:17 Scheduling Pro** · **16:06 Adaptive capacity planning (EA)** · **17:35 Contact management (EA)** · **18:18 Joined report templates (EA)** · **19:10 Other direct costs (EA)**

## Numbers (speaker's)

- Seven days in the weekly view; key rollup reports **65% faster on average**, the heaviest **10x faster**; Ctrl+/ for global search; Second Chance Leads is a paid add-on.

## Tools and features mentioned

**ServiceTitan:** dispatch board (daily, weekly), jobs tray, dispatch messaging and mass text, Enterprise Hub (centralized price book, rollup reporting), Second Chance Leads and Titan Intelligence, Phones Pro, task management, recurring service events follow-ups page, mobile login, payroll approval, global search, Wind Supply and regional supplier integrations, Dispatch Pro and dispatch assist, Scheduling Pro, adaptive capacity planning, contact management, other direct costs.

## Action checklist

1. **Try the weekly dispatch board** (daily/weekly drop-down, jobs tray assignment) and set filters per dispatcher.
2. **Move text conversations to the new dispatch messaging button.**
3. **If you have basic phones, evaluate Second Chance Leads**; set manager notifications.
4. **Review payroll approval and lock permissions** (approve, undo, lock, unlock) against who should hold them.
5. **Teach staff Ctrl+/ global search.**
6. **Sign up for early access** to adaptive capacity planning or contact management if relevant (links in the description).
7. **Multi-tenant shops:** review centralized price book permissions.

## Caveats

- Release notes from the vendor's own presenter, so selling tone. Early-access items may have changed or shipped since. The hat gags and "comment for my continued employment" are filler. Written from narration without seeing the screen.

## Topic tags

tutorial, release-notes, release-72, winter-2025, dispatch-board, weekly-view, dispatch-messaging, enterprise-hub, second-chance-leads, payroll-approval, global-search, scheduling-pro, dispatch-pro, adaptive-capacity, contact-management, other-direct-costs, 2025

## Value rating

**3 / 5.** A thorough, well-chaptered release overview with practical detail on the weekly dispatch board, payroll locks and Second Chance Leads; dated by nature, and half is Enterprise Hub or early access.
