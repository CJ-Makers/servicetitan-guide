# Custom Reporting Webinar 8-29-17

- **Link:** https://www.youtube.com/watch?v=-fLsmj0Wuk4
- **Uploaded:** 2017-08-30 · **Length:** 33:45 · **Views:** 209
- **Category:** Webinar (product roadmap and demo: custom reports and dashboards) · **Rank:** #487 · **Tier:** P3
- **Speakers (as stated):** **Bella** (product marketing team, moderator) and **Armin** (group product manager, captioned "Armand" and "Armin"; two years at ServiceTitan; led the project).
- **How I watched it:** full transcript only (triage said MIXED, with cue times from 0:17 to 21:02 for the demo; frames could not be downloaded, so the report-building steps follow his narration and no screens were checked).
- **Age warning:** **August 2017,** an **open-beta announcement.** All dates (mid-September beta, Q4 releases, Q1 2018 budgeting) are historical, and the product has since changed (see the later "Reports 2.0," dashboards and release videos).
- **Caption quality:** machine-generated, some garbles ("lead gem" for lead gen, "Bella… Armin" name swaps).

## Summary

ServiceTitan's product manager explains how **custom reporting** was built (infrastructure first, then **data sets** released in chunks), demonstrates building a **"leads created by technician"** report from the **jobs data set,** previews **custom dashboards,** and lays out the **phased timeline** (open beta mid-September 2017; technician and business-unit data sets and dashboards early Q4; scheduling and charts mid Q4). The Q&A reveals priorities such as **technician-entered data,** **job costing** and **scheduled reports.**

## What to take from it

- **Why and approach (1:31 to 4:08).** The goal was to show how the **engine** works, not to train. Feedback from **focus groups, calls, surveys** and success teams fell into **three buckets:** **discrepancies** (inconsistent calculations and KPI labels across reports and the dashboard, thin documentation, no tooltips), **usability** (static reports; people wanted **search, filter, sort,** rearrange and resize columns, and **drill down** instead of pulling several reports) and **customizability** (change existing reports, build custom ones, customize the dashboard). There were **130+ canned reports** plus the dashboard, so the work was split into pieces.
- **Three pieces (4:08 to 6:42).** (1) **Custom reporting infrastructure** (create and save reports, a new UI, tooltips, drill-down, permissions and sharing), (2) **custom dashboard infrastructure,** and (3) **data sets:** curated sets of **fields and KPIs** (for example the jobs data set), released in **small chunks** so you get them sooner and they can collect feedback. Once released, a data set is **automatically available in both custom reports and dashboards,** with **consistent KPI names, calculations, tooltips and drill-downs** everywhere ("you literally do not have to ask us to add KPIs").
- **Status (6:42 to 10:40).** **Done:** reporting infrastructure (filter, sort, group, resize and rearrange columns, in-app tooltips, drill-down), **permissions at the data-set level** (control which data sets each role can see or build from) and **sharing** (view-only or edit, "like Google Docs"). **Live in beta:** **jobs** and **invoices** data sets. **In progress:** **technician performance** and **business unit performance** (the two biggest: **200+ pages** of requirements and **five engineers;** QA then release **early Q4**), plus custom dashboards. **Remaining:** more data sets "every few weeks," all by **year-end** (office performance is KPI-heavy; payroll items and timesheets are harder). Surveys embedded in the **Reports 2.0** tab would help prioritize.
- **Demo (10:40 to 16:23, from narration).** *Reports > Reports 2.0 > Create report > jobs data set:* the **date filter is now a dropdown** (invoice date versus completion date, removing a source of **discrepancies,** since jobs are typically invoiced two or three days after completion) and you can **multi-select business units** (previously one or all). To make a **lead-generation report:** edit report, keep **job number, job type, campaign, business unit;** drop invoice number, total, completion date, customer and address; add **lead created** (the lead job's number), **lead created by** (the technician who generated it) and **sales from leads created** (the subtotal of estimates sold on the new lead job). Filter out jobs with no lead, **move and resize columns,** **group by technician** (and multiple levels), **zoom in** to see the estimates behind a total, and **export to PDF or Excel.**
- **Dashboards (16:23 to 17:39).** Create **many dashboards,** each with **panels embedding your custom reports** so you surface your KPIs ("versus us deciding for you"), with new data sets appearing automatically; **charts and graphs** mid Q4. Before this, adding even one KPI meant redesigning the dashboard.
- **Timeline (17:39 to 18:32).** **Phase 1, mid-September 2017:** open beta (custom reporting with **jobs and invoices** data sets, a limited technician data set, **sharing and permissions**). **Phase 2, early Q4:** **technician and business-unit data sets** and **custom dashboards.** **Mid Q4:** **report scheduling, charts and graphs, more data sets.**
- **Further ideas (18:32 to 20:27).** A redesigned reporting tab (**search and favorites,** since most people use five to ten reports), **report previews** (see KPIs without running it), a **reporting community** to share custom reports across companies, and **budgeting** (set and track budgets against KPIs, a Q1 2018 initiative).
- **Beta logistics (20:27 to 21:19).** Not yet available; ServiceTitan would **email invitations** to all attendees; the deck and recording would follow.
- **Q&A (21:55 to 27:01).** **Saved reports** keep their formatting so you only change the date range; **technician-entered data** (such as the task list used in an invoice summary) was the **most-requested** addition and could start next week, **early Q4;** **membership data combined with equipment age** is planned for **mid Q4;** **job costing** gets heavy Q4 investment and will tie to **expense accounts** (first version mid Q4); **scheduled reports** (including **"last X days" lagging ranges,** the most requested) are phase 2; **campaign categories** can be reported using jobs and invoices data; the **technician data set** includes the different **average** calculations (and conversions such as a sale generating a lead or membership); data sets pull from **many areas (equipment, customer, job, invoice)** into one.

## Timestamped walkthrough

- **1:31 Approach and pain points** · **4:08 Three pieces and data sets** · **6:42 Done, in progress, remaining** · **10:40 Demo** · **16:23 Dashboards** · **17:39 Timeline** · **18:32 Future ideas** · **21:55 Q&A**

## Numbers (speaker's)

- **130+** canned reports; **200+ pages** of requirements for the technician and business-unit data sets, **5** engineers; beta mid-September 2017, phase 2 early Q4; budgeting Q1 2018.

## Tools and features mentioned

**Custom reports (Reports 2.0),** **data sets** (jobs, invoices, technician performance, business unit performance), **filters, grouping, drill-down, tooltips,** **permissions and sharing,** **export to PDF and Excel,** **custom dashboards,** **scheduled reports.**

## Action checklist

1. Read this as **history,** not setup instructions.
2. **Date filter choice** (invoice versus completion) remains a key source of mismatched numbers.
3. **Check which data sets and permissions** your roles have in the current reports.
4. **Share reports** with view-only or edit access deliberately.

## Caveats

- Very dated roadmap talk; the screens weren't checked; promised dates were targets; many features have since changed names and capabilities.

## Topic tags

servicetitan, webinar, custom-reporting, dashboards, data-sets, roadmap, reports-2-0, kpis, permissions, 2017

## Value rating

**2 / 5.** Useful as product history and as an explanation of the data-set model behind later reports, but dated and with no current setup guidance.
