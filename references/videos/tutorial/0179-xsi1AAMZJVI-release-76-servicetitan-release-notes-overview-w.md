# Release #76 | ServiceTitan Release Notes Overview, Winter 2026

- **Link:** https://www.youtube.com/watch?v=xsi1AAMZJVI
- **Uploaded:** 2026-01-08 · **Length:** 17:22 · **Views:** 2,759
- **Category:** Tutorial, release notes overview (Release 76, Winter 2026) · **Rank:** #179 · **Tier:** P2
- **Speakers (as stated):** **Richard**, ServiceTitan's release-notes presenter, "the blue-collar nerd" (surname garbled as "Cover" in captions)
- **How I watched it:** full transcript only. Triage rated this **visual-led** (12 "look here" phrases per 10 minutes), but I could not obtain video frames, so UI details are as the presenter described them aloud.
- **Age warning:** January 2026. Several items are early access or permission-gated. Release 79 (rank 156) and the Winter 2026 highlights podcast (rank 158) cover what came next.

## Summary

The first release notes of 2026, covering **adaptive capacity with Atlas**, a **redesigned customer portal**, **dispatch board upgrades** (audit trail for non-job events in early access, custom jobs-tray columns, a hover popover), **margin enforcement** on estimates, a large batch of **Field Mobile App** additions (technician work logs, three estimates side by side, a projects tab), **financing pre-qualification links**, **document commenting**, mandatory **MFA for administrators**, **RFI and change-order management**, **service agreement bulk actions and pull-through tracking**, and a set of **voice agent, Field Pro and Scheduling Pro** improvements.

## What to take from it

- **Adaptive capacity (0:25 to 1:31).** **Atlas builds capacity rules from plain language** (for example, "reduce my HVAC capacity by 20% just for July"). Also, when a CSR clicks **get adaptive availability**, they now see **technician drive times**; this is the **schedule assistant interface built into adaptive capacity**, so adaptive-capacity users get its features too.
- **Customer portal (1:31 to 2:22).** **Completely redesigned**: customers can see **past and upcoming work, service agreements, estimates, invoices and equipment history**, with updated **online estimate and payment links**. After upgrading, configure it at **Settings → Communications → Customer portal → Feature control**.
- **Dispatching (2:22 to 4:23).**
  - **Audit trails for non-job events** (**early access**; enable under **Settings → Dispatch board → New and upcoming features**): a flyout with an **audit trail tab** and **expand audit trail** showing **field, before, after, who and when**.
  - **Customize jobs-tray columns:** **dispatch preferences (cog) → Jobs tray columns**; check, uncheck and drag to reorder.
  - **Job detail popover** on hover over a job bubble (service location, technician, arrival time), in **horizontal and vertical views**; it restores the "quick glance" of the old board.
- **Enterprise Hub (4:23).** **Global search across all tenants** (customers, jobs, invoices and more).
- **Estimates: margin enforcement (4:39 to 5:59).** **Estimates → Sales margin control**: set a **global minimum margin** and/or **role-specific** rules (**role-specific wins**). For example, a sales technician's floor of **40%**: if a discount drops it below, they get an **alert**, whether building in the office or the **Field Mobile App**. **Important:** for now it only **alerts, it doesn't block** the sale; approval workflows are an aspiration, "not a promise."
- **Field Mobile App (5:59 to 8:45).**
  - Coming over from the old app: the **content portal** (post documents and notices to technicians), **deposits on estimates**, and **collecting payments**.
  - **Technician work logs** (mostly for **commercial multi-day service**): each technician adds a **work performed log** (name and timestamp added automatically); other team members see them in order; **administrators can require all logs be completed at closeout**; **Titan Intelligence combines them into one clean work summary** that feeds the **work order document**.
  - **Present up to three estimates side by side on a tablet** (scroll horizontally for more).
  - **Projects tab and search** (five most recent projects; search by name, location, address, customer or status), mostly for construction.
  - **Edit estimates from the Opportunities tab** with a new **audit trail tab**.
- **Financing (8:45 to 9:19).** **Pre-qualification links** can be inserted into **customer notifications** and **Marketing Pro emails**. Set the rules under **Settings → Integrations → Financing**; in notifications, drag in the link; in Marketing Pro it's a **merge tag**.
- **Forms and media (9:19).** **Document annotation and commenting**: tag employees (they're notified) and hold **threaded discussions** on PDFs from a project's documents, forms and media attachments.
- **Global navigation (9:47).** The **side navigation finishes rolling out**; the option to revert to the top bar is **going away**. Collapse or expand it; hover over an item to jump to subpages.
- **Identity (10:24).** **Multi-factor authentication is now enforced for administrator roles** that haven't enabled it.
- **Job and project management (10:52 to 11:56).** **RFI and change order request management** on construction projects: project managers manage them on desktop, **foremen submit RFIs from mobile web**; tabs with statuses, menus and **PDF export**.
- **Search (11:56).** **Global search now finds custom field data.**
- **Service agreements (12:09 to 13:26).**
  - **Bulk renew and status change** on the service agreements follow-up screen (filter expiring agreements, multi-select), with an **error drawer** for failures and new filters and columns (**auto-renew status, creation method, agreement ID**).
  - **Pull-through work** for profitability tracking: tie **jobs and estimates to agreements**, filter by **covered equipment**, see **planned and pull-through** work.
  - **Task-specific forms on agreement visits**: link a required form to a price book service so it carries through to the job and invoice.
- **Voice agents, Phones Pro (13:26 to 15:16).** Control **how the agent explains dispatch fees** (which job types have them, credited back, waived for promotions or agreement customers); **job type descriptions** so it understands internal codes; **membership recognition and recurring service booking**; **knowledge-base Q&A** (upload price sheets, membership brochures, service lists, FAQs); configurable **follow-up questions** for better diagnostic intake.
- **Field Pro (15:16 to 15:59).** **Per-technician recording permissions** (previously technicians could pause, stop or delete recordings); Atlas's **replacement part finder** can now **add parts from your price book** to an invoice or estimate by mapping Bluon recommendations to your materials.
- **Scheduling Pro (15:59).** A **step counter/progress bar** in the scheduler, simpler forward and back buttons, and the **last four digits of a saved card** shown to returning customers.

## Timestamped walkthrough

- **0:25 Adaptive capacity** · **1:31 Customer portal** · **2:22 Dispatching** · **4:23 Enterprise Hub** · **4:39 Estimates (margin enforcement)** · **5:59 Field Mobile App** · **8:45 Financing** · **9:19 Forms and media** · **9:47 Global navigation** · **10:24 Identity (MFA)** · **10:52 Job and project management** · **11:56 Search** · **12:09 Service agreements** · **13:26 Virtual voice agent** · **15:16 Field Pro** · **15:59 Scheduling Pro**

## Numbers (speaker's)

- Example capacity prompt: reduce HVAC capacity 20% for July; example margin floor: 40% for a sales technician; up to 3 estimates side by side on a tablet; 5 recent projects.

## Tools and features mentioned

**Atlas**, **Adaptive Capacity** and Schedule Assistant, **customer portal**, **dispatch board** (non-job event audit trail, jobs tray, hover popover), **Enterprise Hub**, **margin enforcement**, **Field Mobile App** (work logs, side-by-side estimates, projects tab), financing pre-qualification, Marketing Pro, document commenting, side navigation, MFA, **RFIs and change orders**, **service agreements** (bulk actions, pull-through work, task forms), **Phones Pro voice agent**, **Field Pro**, **Scheduling Pro**.

## Action checklist

1. Try **Atlas** for capacity rules and check **drive times** in adaptive availability.
2. Configure the new **customer portal** (Feature control tab).
3. Set **margin rules** knowing they currently **alert only**.
4. Enable **MFA** for admins before it's enforced.
5. Use **bulk renewals** and the pull-through tracking in service agreements.
6. For voice agents, **add job type descriptions and upload a knowledge base**.
7. Commercial teams: pilot **technician work logs**.

## Caveats

- Narrated from audio only; no frames. Early-access items (non-job event audit trail) need to be toggled on.
- Margin enforcement does **not** block sales yet.
- The presenter's jokes are omitted.

## Topic tags

tutorial, release-notes, release-76, winter-2026, adaptive-capacity, atlas, customer-portal, dispatch-board, audit-trail, jobs-tray, margin-enforcement, field-mobile-app, work-logs, financing-prequalification, document-commenting, mfa, rfi, change-orders, service-agreements, voice-agent, field-pro, scheduling-pro, 2026

## Value rating

**3 / 5.** A thorough reference of what shipped in Release 76; useful for spotting features to switch on (margin alerts, work logs, voice-agent knowledge base), but release overviews date quickly and the screen was not viewable.
