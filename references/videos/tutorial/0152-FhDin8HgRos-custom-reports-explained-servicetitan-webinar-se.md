# Custom Reports Explained | ServiceTitan Webinar Series

- **Link:** https://www.youtube.com/watch?v=FhDin8HgRos
- **Uploaded:** 2020-07-28 · **Length:** 58:16 · **Views:** 5,967
- **Category:** Tutorial, webinar (custom reports, dashboards, scheduling, live Q&A) · **Rank:** #152 · **Tier:** P2
- **Speakers (as stated):** **(name omitted)** (VP of customer experience) and **(name omitted)** (VP of customer success), both new to ServiceTitan after running it at **Lee's Air** (an HVAC company in California); **Inga**, product designer for custom reports; **(name omitted)** (product, on the partner portal question); a host named **(name omitted)** (surname not stated here).
- **How I watched it:** full transcript only. The triage flagged screen cues (about 10 "look here" phrases per 10 minutes), but I could not obtain video frames, so every UI detail below is from what the speaker said aloud.
- **Age warning:** July 2020. The reports UI, field names and "coming soon" items have likely changed; treat this as the concepts and workflows, not a current click path.

## Summary

A hands-on webinar on **ServiceTitan's custom reports engine**. the speaker demonstrates the workflow on a real tenant: choose a **data set (template)**, pick **columns and filters**, **group and drill down**, save, share and **schedule** it, then combine reports into **custom dashboards**. The tips that matter most: build **"data set" reference reports** so you can see what fields exist, keep reports **small (a few columns)**, and create **"safety net" (exception) reports** that surface bad data, such as a job type that says "recall" while the recall box is unchecked. The back half is **live Q&A** (labor cost percentage, estimates per technician, splits, customers with no future job, audit trail, partner portal).

## What to take from it

- **Why custom reports (4:48 to 6:03).** Legacy reports are ServiceTitan deciding what you see; custom reports let **you choose the metric or KPI** to track daily, weekly or monthly. The **Home** tab holds bookmarked reports, **All reports** lists what you can access, and **Scheduled reports** lists automations.
- **Data sets and the "reference report" trick (6:28 to 8:12).** Every new report starts from a **data set** (job costing, calls, business unit performance, and so on), and each holds different metrics. the speaker's tip: **create one report per data set and name it "... data set"** (for example, "business unit data set") and open **Edit columns** to see **every available field**, because there was no in-app field list. Inga said an **in-app field list was planned "within the next few months"** and a **knowledge-base document** sooner.
- **Keep reports narrow (7:45 to 8:12, 21:03 to 22:20).** Prefer **multiple reports with about five columns** (for example, one for the HVAC business unit, another for plumbing) over one with 20 or 30; they combine better on dashboards.
- **Drill-down and verification (8:37 to 9:56).** **Anything underlined can be drilled** (click once and again to see the underlying records); **blue hyperlinks** (job number, customer name) **open in a new tab** without losing your place. Use this to **spot-check** that the report counts the right jobs, business unit and close date. The **summation view** at the bottom shows subtotals and grand totals.
- **Filters and saving (9:56 to 11:40).** Filter at the top (for example, pick business units) or, preferably, **in the column header**, which is **saved with the report**. A **new "is one of / is not one of" multi-select** works like Excel. **Remember to save changes** after formatting.
- **Create, name, categorize and share (12:07 to 14:16).** Click **Create report**, choose the data set, **name** it, assign a **category** (where it shows in the list) and a **description** (a note to your future self). The **Sharing** tab sets **view or edit** access by person or role; edit access means others can change and save it, so be careful with reports you rely on.
- **Example: no-heat and no-cool tracker (14:16 to 17:15).** Jobs data set, **completed date month to date**, filter **job type contains "no cool" OR "no heat"**, **group by business unit**: **54 jobs, 14 commercial and 40 residential**. Screens paginate at about **100 rows**. **Export to Excel** (pivots, custom payroll math) or **PDF** (view-only for a partner).
- **Date field matters (17:40 to 19:22).** Switch the date filter between **created date** (when the CSR booked), **start date** (to see **future** jobs) and **completed date**. A job type filter plus **status not equal to cancelled** can hide what you expected; clearing filters first shows **what content exists**. In the example they found **196 jobs booked for the next two weeks**, including **prepaid tune-up job types** their company named "basic" (1 of 2, 2 of 2).
- **Custom dashboards (19:47 to 23:16).** A dashboard is **a compilation of custom reports built on the same template**, **not new charts**. Example: **"business unit performance"** with five tabs (service, plumbing, install, total business unit, business unit metrics) run **over one date range on one screen**; click a column header to **sort ascending or descending**.
- **Safety net (exception) reports (24:08 to 29:16).** "All the reporting comes down to workflow." Build reports with **deliberately conflicting filters** to expose outliers:
  - **Recall exceptions:** **job type contains "recall" AND the recall checkbox is not checked**. Last month's run found **eight examples**. Cause: a job booked as a no-cool becomes a callback after the technician arrives, and nobody ticks the box.
  - **Best practice:** when booking, **assume a repeat visit within your recall window (for example 14 or 30 days) is a recall first**, then change it if it isn't.
  - **Also check recalls with a total above zero** (upsells are possible, but worth a look).
  - **Schedule it** (daily, weekly or monthly) so exceptions find you.
- **Q&A highlights.**
  - **Labor cost as a percentage of sale (29:16 to 31:23, 47:53 to 49:15):** missing from the project job costing data set at first (it shows materials, equipment, POs and payroll costs). Inga confirmed **hourly pay as a percentage of sale, labor burden as a percentage of sale and the combination** went **live that day**, but you must have **payroll data persistence** configured; ask your success manager.
  - **Estimates per technician per job (31:23 to 35:19):** Jobs data set, columns **assigned technicians and estimates**, **group by dragging the technician column header above the grid** (sections expand and collapse), then filter (for example **fewer than three estimates** if your standard is three).
  - **Revenue by technician (35:44 to 37:02):** you need a **managed technician license** for revenue to attach to a person. Without it, you can list **assigned technicians and job totals**, but split revenue is not visible.
  - **Splits (37:02 to 39:13):** available via **drill-down in the technician business unit template** and in the **invoice items data set** (by technician); fields marked **split-adjusted** account for splits. A **static "splits" column** isn't planned because a job can have **five technicians** and the data wouldn't filter or export cleanly. Demand drives the roadmap, via the suggestion portals.
  - **Customers with no membership and no job in 30 days (39:38 to 45:21):** Customers data set, **membership status not equal to active**, **completed jobs equals zero** for the period; but there's **no "next scheduled job" field**, so the workaround is a **second report of jobs scheduled next month** and a **VLOOKUP in Excel** to exclude them. Inga said it's **open to the roadmap** with concrete requirements.
  - **Auto-assign splits by hours worked (45:21 to 46:11):** not committed; **a beta existed for a specific use case**; ask your success manager.
  - **Follow-up on unsold estimates (46:11 to 47:53):** **Estimates data set**, filter by **creation date or follow-up date**, **status = open**; each row is one estimate (a job can have several).
  - **CSR activity charts (49:15 to 50:56):** the new **office audit trail data set** (built around COVID working-from-home tracking) shows **who did which action and when**; export to Excel for charts. Real-time feeds aren't native.
  - **Partner portal users (50:56 to 52:12):** planned for the **next release** (name garbled). A live poll collected partner-portal users.
- **Scheduling (53:02 to 56:32).** The **calendar icon** schedules a report. Choose **Excel or PDF**, a **relative date range** (for example, **yesterday** for a daily send or **previous week**), optional **employee or action** filters, then **recipients by name or business unit**, and **cadence** (for example, **every one day at 5:00 AM**, **hourly**, or **weekly on chosen days**). Other list icons: **bookmark** a report, **duplicate** (to make variations), **edit**, **delete** (three-dot menu).
- **Wrap-up (57:24).** A recording and a **knowledge-base article** were promised to attendees.

## Timestamped walkthrough

- **0:03 Intro and speakers** · **4:48 Reports home** · **6:28 Data sets** · **8:37 Drill-down** · **9:56 Filters** · **11:40 Create a report** · **14:16 No-heat/no-cool example** · **19:47 Custom dashboards** · **24:08 Safety net: recall exceptions** · **29:16 Q&A: labor cost** · **31:23 Estimates per technician** · **35:44 Revenue and splits** · **39:38 Customers to exclude** · **46:11 Unsold-estimate follow-ups** · **49:15 Office audit trail** · **50:56 Partner portal** · **53:02 Scheduling** · **56:32 Deleting reports**

## Numbers (speaker's)

- No-heat/no-cool: 54 jobs (14 commercial, 40 residential); 196 jobs booked over two weeks; 8 recall exceptions in a month.
- About 100 rows per page; "a couple hundred" reports in the demo tenant.
- Schedule example: daily at 5:00 AM.

## Tools and features mentioned

ServiceTitan **Reports** (custom reports, data sets/templates, legacy reports), column and header filters (is one of / is not one of), grouping by dragging a header, summation view, drill-down, saved changes, sharing (view/edit), bookmarking, **custom dashboards**, **scheduled reports** (Excel/PDF), **Excel export**, **office audit trail**, **estimates, jobs, customers, invoice items and project job costing data sets**, managed technician licenses, payroll persistence, the partner portal.

## Action checklist

1. Create a **reference report for each data set** to see its fields; name it clearly.
2. Keep reports to **about five columns**; combine on a **dashboard**.
3. Drill down to **verify** a report before relying on it; **save** changes.
4. Build **exception reports** (recall mismatch, estimates per job below your standard) and **schedule** them.
5. Set **sharing** carefully (view vs edit).
6. Ask your success manager about **payroll persistence** for labor-percentage fields.
7. For "exclude" lists, run two reports and use a **VLOOKUP**.

## Caveats

- Six years old; UI, field names and roadmap items (in-app field list, next-release features) have probably changed.
- I could not view the screen; UI actions are as narrated. Some names (release codenames, "Lee's Air" spelling) are as heard.
- The host's surname isn't stated in this video.

## Topic tags

tutorial, webinar, servicetitan-reports, custom-reports, data-sets, dashboards, scheduled-reports, exception-reports, safety-net-reports, recall-tracking, drill-down, filters, excel-export, labor-cost, estimates, splits, managed-technician, office-audit-trail, partner-portal, 2020

## Value rating

**4 / 5.** A rich, practical tour of the custom-report workflow with transferable ideas (reference reports, safety-net exception reports, scheduling) and useful Q&A; dated (2020) and written from audio only.
