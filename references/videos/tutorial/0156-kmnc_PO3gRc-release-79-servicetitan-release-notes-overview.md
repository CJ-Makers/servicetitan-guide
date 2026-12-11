# Release #79 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=kmnc_PO3gRc
- **Uploaded:** 2026-07-27 · **Length:** 15:35 · **Views:** 1,495
- **Category:** Tutorial, release notes overview (Release 79) · **Rank:** #156 · **Tier:** P2
- **Speakers (as stated):** **Richard the Plumber Nerd** (ServiceTitan's regular release-notes presenter)
- **How I watched it:** full transcript only. The triage called it mixed (about 4 pointing phrases per 10 minutes); the narration describes each feature in words, so I relied on speech and could not view the screens.
- **Age warning:** July 2026, recent. Some features are gated or permission-based, as noted.

## Summary

Release 79 is the first after an **announced change in cadence**: **ServiceTitan is going back to monthly major releases** (from quarterly). The highlights: **company-wide custom jobs-tray tabs** on the new dispatch board, **payment terms in Titan Exchange** for Enterprise Hub, a **"exclude estimated cost from invoice" checkbox** to stop double-counting costs, **Affirm** financing generally available, **Requisitions 2.0** (mandatory), **findings on the job screen**, **AP approval workflows**, **import existing roofing measurements**, **linked CRM opportunities on service agreements**, and **voicemail follow-ups in Contact Center Pro**, plus a lightning round.

## What to take from it

- **Cadence change (0:02 to 0:32).** Major releases were four a year (one per season); they will now be **monthly**, as they were four or five years ago.
- **Dispatching: company-wide jobs-tray tabs (1:34 to 3:14).** For the **new dispatch board only** (not legacy). Last release let dispatchers rearrange and create their own tabs; now **an admin can build a set of company-wide custom tabs once** from the **Manage tabs** button, and every dispatcher sees them after refreshing. Permission **"manage configurable jobs tray system tabs"** is on for owner and admin roles by default. **Dispatchers can still hide a tab or tweak it**; their personal version **sticks even if the admin updates the company one**, unless they click **Use company version**. You can also now **filter a tab by more than one value** at a time.
- **Enterprise Hub: push and lock payment terms (3:14 to 4:11).** **Titan Exchange** already standardized forms, job types, business units and price book items across tenants; **payment terms** are now a supported template type. Build (for example, **net 30 with a 2% early-pay discount**) once in the template tenant, **push to many tenants**, **lock** it so local tenants can't edit it, and when you update it later, tenants see it on their **update screen** to review and apply.
- **Estimates: control cost carryover (4:11 to 5:54).** When an estimate sells, the **cost of every line item carries to the invoice**, which **double counts** inventory you already bought on a **requisition or purchase order**, making margins look worse. New **"exclude estimated cost from invoice"** checkbox on **price book items** (materials, equipment, other direct costs): the **customer price carries as normal but the cost carries as zero**, so only the PO cost hits job cost. **Automatically available.** The **price book export has a new column** for the setting; account for it before re-importing an old exported file.
- **Financing (5:54).** **Affirm** (early access in Release 78) is **generally available**; it focuses on **lower-ticket financing**, so it fits service work. **US only**, mainly **residential**.
- **Inventory: Requisitions 2.0 (6:12 to 7:36), a mandatory change** for requisition users:
  - A **Sold estimates tab** at the front of the landing page shows everything needing procurement in one queue.
  - A **redesigned workflow** lets you build **multiple outcomes in one pass** (for example, several vendor POs plus a transfer to the job).
  - A **pre-confirmation review screen** shows which POs and vendors will be created before you commit.
  - Job and project details stay visible across statuses.
- **Job and project management: findings on the job screen (7:36 to 8:28).** Findings (a technician's note attached to a piece of equipment, for example a low capacitor reading) previously lived **only on the equipment record**. Now a **findings section on the job screen** shows **status, urgency and details in a side drawer**, and you can **add or edit** a finding without leaving the job.
- **Payables: AP approval workflows (8:28 to 9:34).** Set conditions on **bill total, vendor and business unit**; bills that don't match **auto-approve**, matching bills **route to an assigned approver** who approves or denies. Approved bills are marked **approved and reconciled in one step**, ready to export. Build under **Settings → Accounting → Bill approval workflow**; in-flight bills appear on a **pending approval tab**. **Back-end feature gates** apply, so ask support or your CSM.
- **Roofing and exteriors: import measurements (9:34 to 10:48).** If you already have a report (run earlier, by a supplier, or a prior contractor via EagleView), open the **measurements table** on the job or location and **Import**: pull from a **connected provider (GAF, QuickMeasure, EagleView or Hover)** or **upload from device** (**JSON, XML, PDF or sketch files**). Ordering fresh measurements works as before. **Separate permissions** for ordering and uploading, both on by default.
- **Service agreements: linked CRM opportunities (10:48 to 11:51).** Only for customers using **commercial service agreements and ServiceTitan CRM**. The follow-up screen gets an **Opportunity column** (after "created on") that opens the CRM opportunity **in a new tab**; **account manager** now **auto-fills** when creating an agreement from a customer or location; **duplicating an agreement keeps the link**. Automatic for eligible users.
- **Contact Center Pro: voicemail follow-ups (11:51 to 13:16).** Voicemails from **personal and group inboxes** appear under **urgent follow-ups in a voicemails table** with **status, assignee and playback**; managers assign them to CSRs, who play, call back and update status. Recordings are **stored in ServiceTitan** for long-term access. **Setup:** group inboxes in **routing workflows**, then assign people under **user management → assign voicemail inbox**; personal voicemails auto-assign. **Two new permissions (off by default): edit voicemail follow-ups, assign follow-ups to others.** **No transcription yet** (audio only).
- **Lightning round (13:16 to 14:56).**
  - **Dispatch board:** adjust an appointment's start and end **without triggering a full reschedule** (no customer notification or re-dispatch); **lock the timeline** so it stops auto-scrolling; **default saved view**; **hide equipment tags** without hiding other tags.
  - **Estimates:** material costs now include **vendor-specific tax**.
  - **Inventory:** **proximity-based fulfillment** checks the closest warehouse with stock first on install requisitions; a **next scheduled job column** on sold estimates.
  - **Service agreements:** agreements with **no visits** (subscription-style, such as remote monitoring); **add a visit from a template** to an active agreement; **remove a location** from an active agreement without rebuilding.
  - **Customer portal:** equipment gets a **details tab** with selectable custom fields; customize **portal invite email wording and sender**.
  - **Marketing Pro Autopilot:** campaigns **auto-detect template colors** with live preview.

## Timestamped walkthrough

- **0:02 Cadence change (monthly releases)** · **1:33 Dispatching** · **3:14 Enterprise Hub** · **4:15 Estimates** · **5:50 Financing** · **6:12 Inventory** · **7:36 Job and project management** · **8:28 Payables** · **9:34 Roofing and exteriors** · **10:48 Service agreements** · **11:51 Contact Center Pro** · **13:16 Lightning round**

## Numbers (speaker's)

- Release cadence: quarterly to monthly; example payment terms: net 30, 2% early-pay discount.
- Measurement file types: JSON, XML, PDF, sketch.

## Tools and features mentioned

New dispatch board and jobs tray custom tabs, **Titan Exchange** and **Enterprise Hub**, price book (exclude-cost checkbox), **Affirm**, **Requisitions 2.0**, **Findings**, **AP approval workflows**, roofing measurement import (GAF, QuickMeasure, EagleView, Hover), **service agreements and CRM**, **Contact Center Pro** voicemail follow-ups, customer portal, **Marketing Pro Autopilot**.

## Action checklist

1. Plan for **monthly releases**; watch the release notes more often.
2. Admins: build **company-wide jobs-tray tabs** (new dispatch board).
3. Tick **"exclude estimated cost from invoice"** on price book items you procure by PO or requisition.
4. If you use requisitions, learn **Requisitions 2.0** (mandatory).
5. Ask your CSM about **AP approval workflows**; set approval conditions.
6. In Contact Center Pro, **set up voicemail inboxes and enable the two permissions**.
7. Roofers: import existing **measurement reports** instead of re-keying.

## Caveats

- Narrated from audio only. Feature gating and permissions are as stated; some items need support or CSM enablement.
- The presenter's jokes are omitted; "GIF" in captions is GAF.

## Topic tags

tutorial, release-notes, release-79, monthly-releases, dispatch-board, jobs-tray, titan-exchange, enterprise-hub, payment-terms, estimates, job-costing, affirm, requisitions, inventory, findings, ap-approval, accounts-payable, roofing, measurements, service-agreements, crm, contact-center-pro, voicemail, customer-portal, marketing-pro, 2026

## Value rating

**3 / 5.** A solid reference for what changed in Release 79 (the cost double-count fix, AP approvals and voicemail follow-ups are the most actionable); release overviews are dated quickly.
