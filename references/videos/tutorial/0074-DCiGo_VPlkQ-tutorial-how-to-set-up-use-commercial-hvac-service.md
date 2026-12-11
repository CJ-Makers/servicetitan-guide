# Tutorial: How To Set Up & Use Commercial HVAC Service Agreements In ServiceTitan Software?

- **Link:** https://www.youtube.com/watch?v=DCiGo_VPlkQ
- **Uploaded:** 2023-10-26 · **Length:** 25:07 · **Views:** 10,782
- **Category:** Tutorial (service agreements: templates, deferred revenue, visits, billing, profitability reporting) · **Rank:** #74 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd" Cobre"); solo presenter, screen recording with a webcam inset
- **How I watched it:** whole transcript (auto-captions, English) plus one contact sheet of cue frames. The frames confirm a screen walkthrough (document template designer, the agreement's Profitability tab with a budget-versus-actual table and visit-level expense details). The sheet was too low resolution to read field values, so figures come from his narration.
- **Age warning:** October 2023. He says several things are "as of the time of recording": setup is **office-side only**, proposals are sent by **downloading the PDF** (no direct send yet), price can only be built from **cost plus markup and surcharge** (direct price entry "coming"), and visits cannot be booked from the normal call-booking screen. These may have changed since.

## Summary

A complete walkthrough of ServiceTitan **service agreements** (used mostly for commercial HVAC). He builds an agreement **template** that locks in **revenue recognition**, creates an agreement for a location (equipment, contacts, visits with windows and cost estimates, pricing, billing schedule and terms), generates a PDF proposal, activates it, then shows how to **book visits from Follow-Ups**, **bill on a recurring billing run**, use the agreement dashboard (account manager, not-to-exceed limit, service level agreement notes, financials, materials) and build **reports** that compare estimated versus actual costs to find unprofitable agreements.

## What to take from it

- **Template (0:02 to 5:09):** settings, Operations, service agreement templates. The template's main job is **revenue recognition**; everything else can be set per client. Name it for the method (for example "deferred revenue template"). A **tag** can be applied automatically to locations with the agreement.
  - **Immediate recognition:** all revenue at sale (simple, not best practice because you still owe the work).
  - **Deferred recognition:** money collected goes to a **liability GL account** and moves to revenue as visits are performed. He recommends working with an accountant for this part.
  - **Cancellation handling:** options are to **give the office the option** to create a charge or refund invoice (his recommendation), **always** create it, or **never** (an accountant handles it later).
  - **Three price book tasks are required for deferred revenue:** a **billing task** tied to the liability account (parks the money), a **negative liability task** and a **positive income task** (both populate when the promised work is performed). Same concept as deferred revenue memberships.
  - Default values are optional.
- **Create the agreement (5:09 to 8:37):** from the location page, create agreement, name it, pick the template and business unit (this creates a **proposal** that can be sold or not). Add an agreement summary and a **document design** (PDF) using the default or your own drag-and-drop template (copy the default from the kebab menu). He advises against keeping a separate document and doing duplicate entry. Add locations and contacts (billing, schedule, check-in), optionally select the **covered equipment**.
- **Scope of work (8:07 to 11:32):** choose duration (one year) and **auto renew** and the proposed start date. **Add visits** (for example a quarterly filter change and inspection): each has a **visit window** (when it appears on Follow-Ups), a **job type** that prefills at booking, **estimated labor and material cost** (his demo used 16 hours at $150 an hour and $650 materials; estimate only the planned work, not repairs found), a task summary that copies to the job summary, and covered equipment. **Copy visit** from the kebab menu to create the other quarters. Optional **extra travel cost** per visit for long drives. Service agreements do **not** use recurring services; they use a separate entity called **visits**.
- **Pricing (11:32 to 13:15):** two parts. **Service agreement pricing** is built from estimated labor and material cost plus **markup** and optional **surcharge**, giving total price, gross margin dollars and percent. Optionally attach a **client-specific pricing rate sheet**: it overrides any sheet already on the location and applies to **all jobs at that location while the agreement is active**, not just agreement visits.
- **Billing setup (13:15 to 14:06):** choose billing frequency (quarterly invoices), payment terms (due on receipt, net 30, net 60), payment method and billing address.
- **Send, status and activate (14:06 to 14:42):** download the PDF to send (office email); change status among draft, sent, rejected, accepted and **activated**.
- **Follow-Ups (14:42 to 16:12):** the Follow-Up page has **service agreements** (dashboard with filters) and **service agreement visits** (where the office schedules). Filter by date (for example next month), use actions, **book job**. Visits must be booked from here or from the agreement page, **not** the call booking screen, or the system will not spend the visit.
- **Recurring billing (16:12 to 17:06):** on the accounting page, **recurring billing**, create a billing run for a date range; for commercial customers without cards on file choose **only generate invoice**, then email invoices. He suggests doing this manually for the first months, then creating automatic billing rules (check **apply this rule to service agreement invoices**).
- **Agreement dashboard and details (17:06 to 18:46):** visits completed, scheduling notes, remaining visits, billing status and schedule. Details: download the PDF, assign an **account manager** (a filter on the follow-up visits screen), client-specific pricing, business unit, tags, summary, a **not-to-exceed limit** (for example anything over $500 must be approved by the billing manager; it copies into the job summary of every visit) and a **service level agreement** notes field (for example guaranteed same-day emergency calls).
- **Financials, profitability tab (18:46 to 20:04):** estimated versus actual cost, variance and visit-by-visit expense details. For accurate numbers, **book repairs found on a visit as separate jobs**; otherwise their labor and material count against the agreement visit and muddy the comparison.
- **Operations tabs (20:04 to 20:55):** visits, equipment, and **materials** (expected materials per visit; they prefill on the job as **non-chargeable materials** and feed a report to build purchase orders ahead of time).
- **Reporting (20:55 to 24:19):** two data sets, **service agreements** and **service agreement visits**; two prebuilt reports (service agreements overview, service agreement visit materials). Examples of custom reports: activated last month, auto-renewing this month, canceled last month, expiring this quarter. A **profitability report** shows estimated versus actual labor cost and hours, material and total cost variance and gross margin percent; filter, for example, gross margin under 0.4 (40%) or total cost variance at or above $5,000.

## Timestamped walkthrough

- **0:02 Create the template and revenue recognition settings.**
- **2:35 Cancellation handling and the three deferred revenue tasks.**
- **5:09 Create the agreement and proposal document.**
- **8:37 Add visits, cost estimates, copy visits.**
- **11:32 Pricing and client-specific rate sheet.**
- **13:15 Billing schedule and terms; PDF.**
- **14:42 Follow-Ups and booking visits.**
- **16:12 Recurring billing runs.**
- **17:06 Agreement dashboard and details.**
- **18:46 Financials and profitability tab.**
- **20:04 Materials and POs.**
- **20:55 Reports and profitability report.**

## Numbers (presenter's demo, made up)

- Demo visit estimate: **16 hours at $150/hour** labor and **$650** materials per visit; four quarterly visits; demo total price shown in a frame as roughly **$19,600** (low-res reading).
- Example not-to-exceed: **$500**. Example filters: gross margin **under 40%**, cost variance **$5,000 or more**.

## Tools and features mentioned

Service agreement templates, revenue recognition (immediate or deferred), liability GL account, price book tasks (billing, negative liability, positive income), cancellation charge and refund invoice, document templates (drag and drop designer), visits and visit windows, cost estimates, client-specific pricing rate sheets, Follow-Ups (service agreements and visits tabs), recurring billing runs and rules, account manager, not-to-exceed, service level agreement field, profitability tab, materials and purchase orders, reports data sets.

## Action checklist

1. Decide immediate versus deferred revenue (ask your accountant) and build the three price book tasks and liability GL account first.
2. Set cancellation behavior to give the office the option to create a charge or refund invoice.
3. Enter estimated labor and material cost on every visit so profitability reports work.
4. Book visits only from Follow-Ups or the agreement page.
5. Run recurring billing manually at first, then add automatic rules that include service agreement invoices.
6. Book repairs found during a visit as separate jobs.
7. Build a profitability report filtered on low margin or large variance and review monthly.

## Caveats

- Recorded October 2023; the limitations he lists (office-only, no direct send, markup-only pricing, booking path) may have been fixed.
- Demo numbers are made up. Frames were too low resolution to verify exact on-screen values.
- Captions garble names ("the presenter Cobre," "store books" for a fictional store).
- Accounting setup guidance is the presenter's; consult an accountant for deferred revenue.

## Topic tags

service-agreements, commercial-hvac, deferred-revenue, revenue-recognition, templates, visits, follow-ups, recurring-billing, client-specific-pricing, profitability, budget-vs-actual, not-to-exceed, reports, 2023

## Value rating

**5 / 5.** Complete, accurate walkthrough of the service agreement lifecycle including the accounting setup and a profitability report that most shops skip; only the "as of recording" limits are dated.
