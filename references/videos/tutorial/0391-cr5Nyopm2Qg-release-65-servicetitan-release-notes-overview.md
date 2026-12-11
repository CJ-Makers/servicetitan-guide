# Release #65 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=cr5Nyopm2Qg
- **Uploaded:** 2023-04-18 · **Length:** 19:27 · **Views:** 5,350
- **Category:** Tutorial, release overview (Release #65) · **Rank:** #391 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said MIXED; he narrates each screen but no frames were extracted). The steps below follow his narration.
- **Age warning:** **Dated: April 2023 release.** Several features (dynamic pricing rules, customer page layout, Second Chance Leads, Benchmark report) have been revised since.
- **Caption quality:** machine-generated, clean. Chapters from the uploader. In the video, "y'all" means a feature requested by Community members.

## Summary

A walk through the Release #65 highlights: **multi-rule weekend/holiday/after-hours pricing in dynamic pricing,** **teams and skills filters on the dispatch board,** a **customer and location page redesign (phase 2),** a **job-costing fix for liability GL accounts,** **required job summary on booking,** **Second Chance Leads (beta for Phones Pro),** a **Pay Deposit button in mobile,** **editable end time while booking,** **aggregate vs individual markup calculations,** and the **Benchmark report in Titan Advisor.**

## What to take from it

- **Weekend and holiday rules in dynamic pricing (0:18 to 3:07).** Instead of one if/then after-hours rule, you can now add **up to five named rules,** each with **multiple conditions (and/or).** Example rules: **weekday after hours** (6 pm to 6 am, Mon to Fri, +$100), **weekend** (Sat/Sun, +$125), **holiday** (federal holidays pre-loaded, +$250). An **after-hours priority** order stops compounding: the **first matching rule wins** (put holiday above weekend).
- **Dispatch board filters (3:07).** New **Teams** and **Skills** filters (in addition to business unit) reduce clutter for dispatchers who handle only certain teams.
- **Financing (3:47).** New **GoodLeap** financing integration.
- **Customer and location page redesign, phase 2 (3:55 to 6:45).** Distinct **customer vs location graphics and colors,** a **breadcrumb** back to the customer, a custom **photo** upload, a **right sidebar** (details and notes tabs; tags, contacts, additional info), a **customer summary** (lifetime revenue, balance, payment terms, days overdue, credit available), "customer since" year, a **collapsible left sidebar,** and a floating shrinking header. Action buttons: add payment method and location (customer) or book job, attach, add equipment (location). The call-booking pop-up uses the new design. A **"switch to old design"** option exists.
- **Job costing fix (6:45 to 7:55).** In **buy-down financing,** an adjustment invoice with a negative task tied to a **liability GL account** used to make job revenue show **$0.** Tasks mapped to **liability GL accounts no longer count toward or against revenue.**
- **Equipment (7:55 to 9:33).** New **SEER2 and EER2** fields (also in the bulk price book editor). Also, **installed equipment generated from serialized inventory** now creates **one equipment record per unit** (not one per line item).
- **Job summary required (8:29).** **Settings → Operations → Job Booking** checkbox makes the summary field required (a popular Community idea).
- **Second Chance Leads (9:33 to 10:37).** **Beta for Phones Pro:** machine learning analyzes **call transcripts** and flags calls that look like leads **even when the CSR marked them "not a lead"** so managers can recover them. Phones Pro only because it needs transcription. A beta sign-up link was in the description.
- **Accounting and payments (10:37 to 12:45).** An **automatic refund banner** links to the original invoice; **customer credit available** is a column on AR transaction reports; the **job audit trail includes payments;** you can **add a payment to a batch from the Edit Payment screen;** and mobile estimates now show a **"Pay Deposit"** button for the built-in **deposit workflow** (collect on the sold estimate, not the invoice).
- **Community and search (12:45 to 13:40).** **Idea posts are shareable by link** (as of March 3, 2023); **legacy search is sunset.**
- **Editable end time (13:40 to 15:01).** Job-type default durations can be adjusted while booking: **Settings → Operations → Job Booking → "edit end time."** Alternative to creating many job types (one-system, two-system maintenance).
- **Other (15:01 to 17:40).** A **warning when booking from a sold estimate on a project opportunity** (progress billing can't be done at the project level; new-construction relevant). **Price book:** separate **"Allow discounts"** and **"Allow membership discounts"** checkboxes. **Dynamic pricing markups: individual vs aggregate:** (example: three $50 materials; individual puts each in the 0 to $100 tier at 100% markup, aggregate sums to $150, which falls in the $100 to $500 tier at 50%). **Returns:** create a return for received items before the bill. **Scheduled reports** can use **year-to-date** and **previous year.**
- **Benchmark report in Titan Advisor (17:40 to 18:40).** Compares you to **similar companies** (size, area) using Titan Intelligence; **Titan Advisor admins** only, requires about **a year of data,** **not available** in Alaska or Puerto Rico, and not if you **opted out of publications** in data preferences.

## Timestamped walkthrough

- **0:18 Weekend and holiday dynamic pricing** · **3:07 Teams and skills filters** · **3:47 GoodLeap** · **3:55 Customer and location redesign** · **6:45 Job costing** · **7:55 SEER2/EER2** · **8:29 Required job summary** · **8:59 Multiple equipment records** · **9:33 Second Chance Leads** · **10:37 Refund banner** · **11:47 Pay Deposit button** · **13:40 Edit end time** · **15:52 Individual vs aggregate markups** · **17:40 Benchmark report**

## Numbers (speaker's)

- Up to **5** after-hours rules; examples **+$100 / +$125 / +$250;** markup tiers **0 to $100 at 100%** and **$100 to $500 at 50%;** an idea with **117 votes** (required job summary).

## Tools and features mentioned

**Dynamic pricing (after-hours priority, markups), dispatch board filters, GoodLeap, customer and location pages, job costing, equipment fields, call booking settings, Second Chance Leads (Phones Pro), payment collections, deposit workflow, Community ideas, price book discount flags, returns, scheduled reports, Titan Advisor Benchmark report.**

## Action checklist

1. **Rebuild after-hours pricing** as weekday, weekend and holiday rules with priority.
2. **Add Teams/Skills filters** to dispatcher boards.
3. **Require the job summary** on booking if CSRs leave it blank.
4. **Enable "edit end time"** instead of many near-duplicate job types.
5. **Train technicians** to use Pay Deposit on sold estimates.
6. **If on Phones Pro,** sign up for Second Chance Leads.
7. **Pull the Benchmark report** (Titan Advisor admin).

## Caveats

- April 2023 release; behaviors may have changed. His enthusiasm ("y'all" counts) reflects Community votes, not product priority.

## Topic tags

tutorial, release-notes, release-65, 2023, dynamic-pricing, dispatch-board, customer-page, job-costing, second-chance-leads, phones-pro, deposits, benchmark-report, richard-kohberger

## Value rating

**3 / 5.** A thorough, well-explained release roundup with concrete settings; dated by now, but dynamic pricing and booking settings are still relevant.
