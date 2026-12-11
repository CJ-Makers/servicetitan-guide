---
topic: reporting-kpis
title: Reports, dashboards and KPIs
last_verified: 2026-12-10
newest_video_source: 2026-11-22
help_articles_checked: 31
---
# Reports, dashboards and KPIs

## Quick answers

1. **Where are my reports?** Click **Reports** in the navigation bar, then **All Reports**. Reports sit on cards by category. Use the search bar or the **Categories**, **Templates** and **Created By** dropdowns. See "How to find, run, filter and export a report". [D]
2. **I do not see a Create Report button.** Building custom reports needs the Works package (or a Legacy/Non-Packaged account) plus edit permission on the template. Ask your CSM about the package. See "Before you start". [D]
3. **Can I combine two data sets in one report?** Yes, with a multi-template report: **Join Template** while creating the report. Two templates maximum, and they must share an ID column such as Customer ID or Business Unit ID. Account configuration through Technical Support is required. See "How to build a multi-template report". [D]
4. **How do I get a report emailed to me or my team every week?** Click the calendar icon on the report, choose Simple or Flexible, pick recipients and a cadence. Review it later under **Reports > Scheduled**. See "How to schedule a report". [D]
5. **What does a number on the dashboard actually mean?** Click the **Information** icon at the top of a scorecard or module. It lists the matching report template and column, a definition, the calculation and notes. See "How to read the Modular Dashboard". [D]
6. **Dashboard and report numbers do not match.** Nearly always a date filter. Sales KPIs use Estimate Sold On date, revenue KPIs use Job Completion Date. Match the report's filters to the dashboard's. See "How to reconcile a dashboard number with a report". [D]
7. **My technician scorecard is empty.** Map each business unit (BU) to a division with **Change BU Mapping** on the dashboard. See "How to set up and use technician scorecards". [D]
8. **What is the Titan Score?** An adoption score shown in TitanAdvisor (1 to 5 points per feature, earned by setup and usage checkpoints). It measures how much of ServiceTitan you use, not how profitable you are. See "Titan Score and the Benchmark Report". [D]
9. **How do I see how I compare with similar businesses?** Open TitanAdvisor, then **View your Benchmark Report** in the TitanScore section (quarterly PDF with percentile ranks). Multi-company owners may get Benchmark+ in Enterprise Hub. See "Titan Score and the Benchmark Report". [D]
10. **Which KPIs should an owner watch?** Call booking rate, close rate, conversion rate, opportunity job average (average ticket), gross margin and labor percentage by department, membership conversions, cancellations, customer satisfaction and receivables. See "Essential KPIs and the targets sources give".
11. **What is a good call booking rate?** Sources disagree because they measure different things: about 90 percent or more of answered lead calls (2021 and 2024 speakers) versus 40 to 45 percent industry average (a 2025 speaker citing a study). See "Best practices and benchmarks".
12. **How do I roll up reports across several locations?** Enterprise Hub Rollup Reporting and Rollup Dashboards. Needs at least two tenants, account configuration and role permissions. See "How to use Enterprise Hub rollup reporting and dashboards". [D]
13. **Where do I analyze calls and CSRs?** The dashboard's Call Metrics and CSR Agent Scorecards, the Calls report template, the Unbooked and Abandoned Calls report and (with Voice Intelligence) call analysis reports. See "How to analyze calls and CSR performance". [D]
14. **How do I run a weekly numbers review?** One dashboard view, one set of scheduled reports, a short fixed agenda and a "should be zero" list. See "How to run a weekly numbers review".
15. **My setup is right but the KPIs look wrong.** Check data entry first: sales must be estimates, job types need sold thresholds and abandoned calls must be classified. See "Before you start" and "Troubleshooting and gotchas". [D][V:52ClMI17fsg]

## Contents

- What this covers and who it is for
- Before you start
- Step-by-step procedures (reports; dashboards and scorecards; Titan Score and benchmarks; Enterprise Hub; calls; weekly review)
- Essential KPIs and the targets sources give
- Best practices and benchmarks
- Troubleshooting and gotchas
- Changed over time
- Variants by business type
- Related guides, official docs, sources, unverified items

## What this covers and who it is for

This guide covers Reports (the current report builder, sometimes still called Reports 2.0), the Modular Dashboard and custom dashboards, technician and CSR scorecards, TitanAdvisor's Titan Score and Benchmark Report, Enterprise Hub rollup reporting, call reports, and the KPIs and routines owners use to run the business on numbers.

- **Plans:** built-in reports are available on every package. Custom reports need the Works package or a Legacy/Non-Packaged account. Custom dashboards are available on Essentials and Works; KPI modules need Works. [D]
- **Needs Support or your CSM:** multi-template reports, column totals (aggregation), technician scorecard configuration, Rollup Reporting, Rollup Dashboards, Benchmark Reports access, Benchmark+ (closed Private Preview). [D]
- **Roles:** administrators set permissions; owners, general managers, service and office managers use dashboards and scheduled reports; office staff run reports they have been given. [D]
- **Industries:** applies to residential, commercial, construction and roofing; a few prebuilt dashboards are industry-specific (see "Variants by business type"). [D]

## Before you start

**Packages and access**
- Custom report building: Works or Legacy/Non-Packaged. Starter and Essentials accounts use built-in reports. [D]
- Dashboard setup needs Google Chrome version 86 or newer. [D]
- Dashboard setup requires the permission **Allow view, share, and edit all reports and dashboards**. To change dashboard permissions you need **Allow editing of reporting permissions** (on by default for administrators). [D]

**Report permissions (administrator task)**
1. Go to **Settings > Operations > Reporting Settings** and open the **Reporting Permissions** tab. [D]
2. Click **Edit** for a role (or switch to individual employees), then tick **View** and **Edit** per report template. **View** lets someone see and run a report; **Edit** lets them edit and save it. [D]
3. To apply to people already in the role, tick **Update existing employees' reporting permissions**, then **Save**. [D]
4. A bulk version exists ("Bulk set reporting permissions"), and the creator of a custom report always keeps access to it. [D]

**Data that must be right or every KPI is wrong**
- **Business units, trades and divisions.** Create divisions (the help center recommends the names Install, Maintenance, Service and Sales) and map every BU to exactly one division. A technician scorecard is created for each active division. [D]
- **Price book.** Add sold hours to items and link income items to an income general ledger (GL) account. Only invoice items tied to an income GL account count as revenue on the dashboard. [D]
- **Job types with a sold threshold.** The sold threshold is the minimum invoice or estimate amount that counts as converted or closed. Example: a $300 toilet-install threshold means a $300+ sold estimate is a closed opportunity and a $300+ invoice subtotal is a converted job. [D]
- **Call reasons and marketing campaigns.** Needed for call booking rates and campaign metrics. [D]
- **Job completion surveys.** Technician scorecards take customer satisfaction from survey responses. [D]
- **Everything sold goes through an estimate.** Items added straight to an invoice never show in sales on the dashboard. One operator saw about $800,000 of revenue and $0 of sales for months; another saw a technician with about $100,000 of sales and $500,000 of revenue. [D][V:52ClMI17fsg][V:Bmjjrl3DkyQ]
- **Classify every abandoned call.** Unclassified abandoned calls over about a minute count as leads and drag the booking rate down (one shop's looked like 17 percent). [V:52ClMI17fsg]
- **Pick no-charge job types deliberately.** Recalls and warranty visits marked "no charge by default" cannot lower a technician's close or conversion rate. [D][V:52ClMI17fsg]

## Step-by-step procedures

### How to find, run, filter and export a report
1. Click **Reports** in the navigation bar. The **All Reports** screen opens with cards. [D]
2. Type a few letters of the name in the search bar, or use the **Categories**, **Templates** or **Created By** dropdowns. [D]
3. To see what is in a report before running it, click the card: the details screen shows the description, creator, template, KPIs included and who has access. [D]
4. Click the report name, then set the filters (date range, business unit, technician and so on). Each report has its own filters. [D]
5. Click **Save Changes** if you want those filters pre-selected next time. [D]
6. Click **Run Report**. Results appear as a table. [D]
7. Hover a column header to read how filters apply to that KPI. A date filter can mean job completion date for one column and invoice date for another. [D]
8. To drill down, click an underlined value (for example in **Completed Revenue**), then click **Expand**. Click a job or invoice number to open it in a new tab. [D]
9. To change columns, click **Edit Report**, tick or untick columns, click **Apply**, **Save Changes**, then **Run Report**. [D]
10. To group, drag a column header onto the bar above the table. To reorder, drag the header. Click a header to sort; click again to reverse. Not every column type can be grouped. [D][V:9NiLvwaC0kQ]
11. To export, use the export options in the report (PDF or Excel are the usual choices). The Technician Scorecard drill-down exports to XLSX only when the date range is under 31 days. [V:zo7pzDvggYY][D]
12. To keep a report handy, bookmark it (a "Bookmark reports" article exists) and it appears under Bookmarks. [V:9NiLvwaC0kQ]

What to expect: if a report contains too many results it may fail or be slow; narrow the date range or add filters. [D]

Tip from practitioners: duplicate a report before editing it, name test copies clearly, and delete them quarterly. Duplicate also lets you keep a "reference" version of a template with every column visible. [V:zo7pzDvggYY][V:FhDin8HgRos]

### How to build a custom report
1. Click **Reports**, then **Create Report**. [D]
2. On the **Report Builder** screen, choose a report type (for example **Marketing**) or **All** to see every template. [D]
3. Under **Select a report template**, click a template. Click the question-mark icon next to the template name for a description. [D]
4. Under **Columns to be displayed in the report**, tick the columns you want. Search by typing in the search bar. Hover the info icon on a column for a short definition. [D]
5. If you do not know which column holds a metric, look it up in the Reporting Dictionary (see next procedure). [D]
6. Click **Next**. Enter a **Name**, choose a **Category** and optionally a **Description**. [D]
7. Set sharing (see below) or click **Save**. [D]
8. Run it: pick the date field and range in the filters. Choose the date field carefully. A "job completion date" filter hides jobs that are not completed; use job creation or job start date to see everything. Save work often because closing the tab can lose unsaved changes. [V:9NiLvwaC0kQ][V:_sc3JpbGXiI]

Sharing settings, on the same screen: [D]
1. Open the **View Only** dropdown and pick the office employees who may run it.
2. Open **View and Edit** to pick who may change it (they are added to View Only automatically).
3. Untick **Share this report for view/edit with all other users whose permissions allow them to view/edit this type of report** if you do not want everyone with matching permissions to see it.
4. Click **Save**. An employee who is missing from the list probably lacks reporting permissions.

Useful habits: keep each report small (about five columns) and build more of them; add "exception" reports that deliberately conflict (for example job type contains "recall" but the recall box is not ticked). [V:FhDin8HgRos]

### How to look up a data field (Reporting Dictionary)
1. In the main menu open **Reports**, then the dictionary (the 2025 release video calls it **Template Dictionary**; the help article calls it the Reporting Dictionary). [V:mzyvNUqR1TQ][D]
2. Use the **search data fields** banner. Smart search reads descriptions and calculations and ranks matches with confidence scores, so "average sale" style searches work even when you do not know the field name. [V:mzyvNUqR1TQ]
3. Click **Learn more in dictionary** for the definition, how filters affect it, the calculation, an example and drill-down details. [V:mzyvNUqR1TQ]
4. Click **create report** to start a custom report with that field already included. [V:mzyvNUqR1TQ]

### How to build a multi-template report
Use this to see, for example, job costs next to invoice status (Jobs + Invoices) or technician results by business unit (Technician Performance + Business Unit Performance). [D]

1. Make sure your account is configured for multi-template reports (ask Technical Support) and you are on Works or Legacy/Non-Packaged. [D]
2. Click **Reports > Create Report**, choose a report type and a first template, then tick its columns. [D]
3. Click **Join Template**. [D]
4. On **Join New Template**, open the **Available templates** dropdown and pick the second template, then tick its columns. [D]
5. Click **Next**. On **Set Details**, enter a name, a category and optionally a description. Click **Save**. [D]
6. Open the report. Filters appear at two levels: common filters (present in both templates, such as date and business unit) and template-specific filters (apply only to that template). Turn on **Independent Filters** to filter each template separately, for example Jobs by Job Completion Date and Invoices by Invoice Date. [D]
7. Click **Run Report**. [D]

Limits to know: [D]
- Only two templates can be combined today.
- Legacy reports and extended ("EXT") reports cannot be used.
- Templates must share a join entity (Business Unit ID, Customer ID, Export ID, Invoice ID, Location ID, Payroll ID or Job ID). For example Jobs and Master Pay File cannot join on Business Unit ID but can join on Location ID.
- **Join Template** is greyed out when the template has no joinable column.
- Customers and Customer Memberships are very large and may not run when joined.
- If a join column is 1-to-1 in one template and 1-to-many in the other, results can be wrong; change the join entity when editing columns.

### How to schedule a report
1. Click **Reports > All Reports**. Click the calendar icon on the report card, or open the report and click **More > Schedule**. [D]
2. Choose **Simple Report** or **Flexible Report**. [D]
   - **Simple:** cannot be customized, but can send each recipient only their own data (tick **I want recipients to see their own data only**). Example: a weekly performance report to each technician.
   - **Flexible:** you set columns and filters first, and every recipient gets the same results. Example: a monthly sales report to field managers.
3. On **Add details**, enter the **Email Subject**, **Attach report as** (PDF for reading or printing, XLSX for spreadsheets), **Date Range**, **Business Unit** and any extra filters. [D]
4. Date range choices include Today, Yesterday, Tomorrow, Next 7 Days, Trailing 7 Days, Week to Date, This week, Previous Week, Month To Date, Trailing 30 Days, Previous Month, Quarter to Date, Year to Date and Previous Year. [D]
5. Click **Next**. In **Search and add recipients**, pick employees, technicians or business units. Adding a business unit also adds its people (and new technicians in that BU start receiving it). [D][V:zo7pzDvggYY]
6. Click **Next**. Under **Send report every**, enter a number and unit (for example 2 weeks), choose the time in the **at** dropdown, and use **Add another day** for several deliveries. Click **Schedule** (for a flexible report, click **Next** to arrange columns and filters first, then **Schedule**). [D]
7. To review, go to **Reports > Scheduled**. From there you can open, **Edit**, **Deactivate** or **Duplicate** (duplicating saves time for similar reports). [D]

Things to know: [D]
- Recipients need an email address on their profile.
- If you remove the employee or technician name column from a simple report, it goes to everyone unfiltered.
- A too-wide scope returns an error; shorten the date range or add filters.
- Changing filters inside the schedule does not change the original report. [V:9NiLvwaC0kQ]
- Set filters on the original report page if you want them to stick. [V:_sc3JpbGXiI]

Worked examples from operators (one garage door company, 2025): a late-job report at 10 a.m. listing morning-window jobs still in "scheduled" status so dispatch can call customers before they call angry; a daily morning report to each technician of yesterday's materials used from their truck; a weekly early-morning report of checks and cash each technician must turn in; and a payroll check-up set of about eight reports run each pay period. The advice: find the question your team asks most and turn the answer into a scheduled report. [V:zo7pzDvggYY]

### How to build exception ("should be zero") reports
1. List things that should never exist: duplicate customers or locations, maintenance visits due this week or missed last week, jobs scheduled in the past that are still open, completed jobs with empty invoices or blank summaries, sold estimates never booked. [V:0avqOANe5yg][V:dh71g8SkmnY][D]
2. Build each as a report, with filters that surface only the problem rows. [V:FhDin8HgRos]
3. Schedule each to its department owner, so any line means something to fix. A senior leader can combine them on a dashboard. [V:0avqOANe5yg]
4. Built-in options named in the help center for daily email: Jobs without Payments, Jobs with Empty Invoices and Export Error (for accounting sync errors). [D]

### How to read the Modular Dashboard
Open **Dashboard** in the navigation bar. By default it shows today for all business units. [D]

1. **Filter by date:** click the date field, choose a calendar range or a preset (Today, Yesterday, This Week, Week to Date, Last 7/14/30 Days, Month to Date, Last Month, Last 90 Days, This Quarter, Last Quarter, Quarter to Date, Year to Date, Last 365 Days, Last Year), then **Apply**. [D]
2. **Filter by business unit:** open **Business Units**, select, **Apply**. BU filters only change job-based KPIs in the call and CSR sections. [D]
3. Filters are not saved: a browser refresh returns today and all BUs. [D]
4. Click **Refresh** for the latest data. For a wall monitor, click **Expand** next to it and pick an auto-refresh option; the help center's Max reporting guide names 10, 30 or 60 minute intervals. [D]
5. Click the **Information** icon at the top of any module for each KPI's definition, matching report template and column, calculation and notes. Hover a table column header for a short definition. [D]

**Revenue meter and trends.** The meter shows **Total Revenue** and **Missed** revenue (estimated from unbooked calls, unconverted jobs and canceled jobs, using booking rates and job invoice averages from the last 30 days). Trends show the last 18 months by default (hover a month to compare with the same month a year earlier) or click **Week Trend** for 26 weeks. [D]

**Company metrics.** [D]

| KPI | What it means | Date filter |
|---|---|---|
| Total Revenue | Completed + Non-Job + Adjustment revenue | A mix of the three rows below |
| Completed Revenue | Income items on completed job invoices | Job Completion Date |
| Non-job Revenue | Invoices not tied to a job (membership billing, counter sales, progress billing) | Invoice Date |
| Adj. Revenue | Adjustment invoices added to jobs | Adjustment invoice date |
| Total Sales | Subtotal of sold estimates (job and non-job) | Estimate Sold On Date |
| Closed Avg. Sale | Total of sold estimates divided by closed opportunities (not by estimates) | Estimate Sold On Date |
| Opportunity Job Avg. | Average revenue per job opportunity; ServiceTitan's primary "average ticket" | Job Completion Date |
| Call Booking Rate | Percent of call leads booked into jobs; a lead is a call of 60+ seconds or one marked Is Lead | Call date |
| Total Conversion Rate | Percent of completed jobs whose invoice subtotal meets the job type sold threshold | Job Completion Date |
| Customer Satisfaction | Average survey score on a five-point scale | Survey completion date |
| Total Cancellations | Count of canceled jobs | Cancellation date |
| Memberships Converted | Membership opportunities that ended in a sale or renewal | n/a |

Key definitions: [D]
- **Opportunity job:** a completed job not marked No Charge, or No Charge with an invoice subtotal at or above the sold threshold. A **no charge** job can raise but never lower close or conversion rates.
- **Close rate** = closed opportunities / sales opportunities (estimates). **Conversion rate** = converted opportunities / job opportunities (invoices).
- Averages: **Opportunity job average** (opportunity jobs only), **Total job average** (all jobs including no charge), **Converted job average** (converted jobs only), **Closed average sale**, and **Average sale from opportunity** (closed plus open).
- Basic KPIs (except Call Booking Rate) match columns of the **Business Unit Performance** report template, so you can build a report that always matches and drill into it.

Judge salespeople on close rate and technicians on conversion rate. A salesperson on free estimates has $0 invoices, so conversion rate looks terrible; select the Sales division on their scorecard. [V:QKcNTDk_9TU]

**Heat map.** Color-coded ZIP-code map of revenue or job counts. Click the **Jobs** or **Revenue** tab, hover a zone for totals, click a zone for the job list, click a job to open it. A job appears only if it is completed, the location is verified and the invoice meets the job type sold threshold. Dates use job completion date. [D]

### How to set Modular Dashboard options and module access
1. Click **Settings > Operations > Dashboards**, then the **Modular** tab. [D]
2. Under **Modular Dashboard Settings** (all off by default) turn on what you need: [D]
   - Exclude inactive divisions from the technician scorecard dropdown.
   - Hide inactive BUs from the BU filter (also applies to custom dashboards).
   - Hide inactive campaigns from marketing scorecards.
   - Use adjustment invoices in revenue calculations on technician scorecards (dates then follow the adjustment invoice date).
   - Use all invoice items in billable efficiency (otherwise only income items; also changes reports and custom dashboards).
3. Under **Modular Dashboard Access**, click **Edit** for a module, tick or untick **View** per role. For individuals, click **Manage by role > Manage individual users**. [D]
4. Click **Save Changes**, tick **Apply changes to existing users** if needed, then **Save**. [D]

### How to set up and use technician scorecards
1. Map BUs to divisions: click **Dashboard**, then **Change BU Mapping**, click **Edit** on a BU, choose a **Division**, click the check mark, and close. A BU maps to one division. [D]
2. Use **All Divisions** to switch scorecards. Each line is a technician and the bottom row totals or averages the division. Click a header to sort. [D]
3. Tabs: [D]
   - **Sales scorecard:** All, Tech Leads (technician-generated leads, set with Lead Generated By) and Marketing Leads.
   - **Install scorecard:** Overview, Productivity (efficiency and recalls), Sales.
   - **All other scorecards:** Overview, Lead Generation (use **Replacements** to see only replacement opportunities), Memberships, Productivity, Sales.
4. Click a technician's KPI (or the satisfaction emoji) to open the individual scorecard, which keeps your filters. Switch Revenue and Sales with the toggle at the top. It shows revenue by division and job type, total conversion, opportunity conversion and close rate. [D]
5. Scorecards are driven by the business unit of each completed invoice item, not the technician's own BU. A technician selling on a non-sales job shows up in the Sales tab of that job's division. [D]
6. By default scorecards exclude adjustment invoices; see the adjustment toggle above. [D]

If you see "Looks like your scorecards need some setting up," no BUs are mapped. If you see "No data available due to selected filters," widen the dates or BUs. [D]

### How to use CSR Agent Scorecards and Call Metrics
1. On the Modular Dashboard scroll to **CSR Metrics** and open **Agent Scorecards**. Each office employee who answered calls in the range gets a row: Calls, Leads, Booked, Percent Booked, Booked from Total, Excused Calls and Average Inbound Call Time. [D]
2. Click an employee for their individual scorecard. Click **View Job** or a call to play, download, tag (for example for coaching) or reclassify it. **Correct** confirms the classification. [D]
3. Use the **Chart** tab to compare Booking Rate, Booked Calls, Average Call Time and Total Call Time across agents. [D]
4. In **Call Metrics**, read the Inbound Call Booking Rate chart and the chronological table of unbooked and abandoned calls. [D]
5. Calls not clicked on the green call bubble count as abandoned. Manual jobs (no phone call) show under **Manual**. Outbound calls are not in agent scorecards. [D]

### How to build a custom dashboard
1. Click **Dashboard**, open the **Modular Dashboard** dropdown and choose **Create Dashboard**. Name it and click **Create**. [D]
2. Click **Add Module** and pick a **Module Type**: Modular Dashboard modules, KPI, report or visualization. [D]
3. For a **KPI** module, choose a report template, tick up to six KPIs, click **Next**, name the module, drag to reorder, and set the aggregation (Count, CountDistinct, Sum, Average, Minimum, Maximum). Click **Add**. [D]
4. For a **report** module you can now use single-template or multi-template reports. [D]
5. Use **Add Section** to group modules. Click **Save**. Click the bookmark icon beside the dashboard name to make it your default. [D]
6. To edit: open the dashboard, click **Edit Dashboard**, drag modules to move, drag the lower corner to resize, **Delete** to remove, **Save**. [D]
7. To share: click **Share Dashboard**, tick **View** by role (or **Manage individual users**), **Save Changes**, **Save**. People need global **View Dashboards** (and **Edit Dashboards** to edit); modules they lack template permission for stay hidden. [D]
8. To set who can view, edit and export drill-downs globally: **Settings > Operations > Dashboards > Permissions** tab, with **View Dashboards**, **Edit Dashboards** and **Export Modular Dashboard Drilldown**. Edit and export cannot be ticked without View. [D]

Tip: if every number in a KPI or chart shows 1, you used Count on a one-row-per-technician template; switch to Sum. Edits in a dashboard report module do not change the underlying report. [V:dh71g8SkmnY]

### How to reconcile a dashboard number with a report
1. Read the dashboard KPI's Information entry to find its report template and column. [D]
2. In the report, set the same date range, the same business units and the same date field. [D]
3. Run it and compare the column total. Example: Last 365 Days, all BUs, dashboard Completed Revenue $24,291; the report showed $24,291.32 (the dashboard hides cents). [D]
4. If Total Sales does not equal Completed Revenue, that is expected: a sold estimate's install may finish outside the range, revenue may not come from an estimate, items may not map to an income GL account, or invoice items changed. Build a report for detail. [D]
5. If you use adjustment invoices, turn on the adjustment setting and date the adjustment invoice inside the range. Average ticket KPIs generally exclude adjustment revenue. [D][V:9gOQl5ggNEA]

### Titan Score and the Benchmark Report
**Titan Score (TitanAdvisor).** [D]
1. Click **TitanAdvisor** (rocket icon) in the top toolbar to open the Overview. Your TitanScore and stage appear on the right.
2. Each feature is worth 1 to 5 points. Setup checkpoints (often no points) come first; usage checkpoints measure real use, such as runs in the last 30 days. Usage points cannot be earned until setup is done.
3. Usage points are time-dependent: if your usage drops, points and your total drop.
4. Stages are Launch, Acceleration, Optimization and Mastery. You advance by earning enough points from that stage's features and getting OK, Great or Completed on features tagged Required. One Poor checkpoint makes the whole feature Poor.
5. TitanAdvisor is optional and does not gate any feature.

Reporting-related features in TitanAdvisor (videos; point values were updated in January 2026 and may differ today): [V:9NiLvwaC0kQ][V:svr3pkFJECs][V:dhlD4Al1xPM][V:ODcyu7YFbXg][V:SchGGKdugd8]
- **Maximize your reporting** (Nov 2025): needs trades and divisions assigned to BUs, BU mapping on technician scorecards and reporting permissions. Scores the share of administrators and managers who ran or received a scheduled report in the last 14 days (over 50 percent earned 2 points, over 90 percent earned 4) and custom reports created in 90 days.
- **Run purchasing reports** (Dec 2025, 3 points): over four runs or schedules of an inventory-template report in a rolling 30 days; needs the purchasing module.
- **Customized membership reports** (Dec 2025, 3 points): save a Recurring Service Events report, then run or schedule Customer Memberships and Recurring Service Events reports in enough weeks of the last 60 days.
- **Job costing** (Jan 2026): burden rates on at least 25 percent of technicians, costs on at least 75 percent of materials and equipment, and costs on materials or equipment for most invoices over $250.
- **Job hold and cancel reports** (Jan 2026, 4 points): at least three active hold reasons and three cancel reasons, then run the Cancel Jobs and Jobs on Hold reports with the reason columns.

A reminder from users: scheduled reports count as runs, so scheduling is the easiest way to keep usage points. [V:svr3pkFJECs][V:dhlD4Al1xPM] A customer said a Titan Score contest got customer service and dispatch checking the software daily and learning to use it, which mattered more than winning (2026). [V:uunrlmauKdo]

**Benchmark Report (quarterly PDF, powered by Titan Intelligence).** [D]
1. Ask Technical Support to configure your account and confirm your role has **Access Benchmark Reports** (on by default for administrators).
2. Opt in: **Settings > Titan Intelligence > Data Preferences**, click **Industry Publications**, **Save**. Opting out removes the report and the TitanAdvisor link.
3. You need at least 100 completed jobs in the period reviewed. New or recently live accounts may not see a report.
4. Open **TitanAdvisor**, find the **TitanScore** section and click **View your Benchmark Report - powered by TI**. The PDF opens in a new tab.
5. For past reports go to **Reports > Benchmark Reports**. You can download one, several or all and filter by date, quarter or type (Commercial or Residential).

How to read it (ServiceTitan staff, 2025): page one tells market stories, page two shows your revenue and average tickets against peers with a percentile rank. Peers are matched on primary trade, residential-commercial mix, size and regional climate. Treat the percentile as a proxy for market share: rising percentile with flat revenue means you are gaining share, a falling percentile despite growth means you are losing it. Your booking rate can rise while your percentile stays flat because the whole market improved. Use it as a diagnostic, not to set exact prices. [V:-0OnjYWTR7o][V:60nNkL3rds8]

**Benchmark+ (Enterprise Hub, Max, US, closed Private Preview as of Sept 2026).** For multi-company owners: filter by company, date, trade, region, size and type; the **4-Quadrant View** plots each company's revenue change against percentile change; **Quadrant Details** show drivers such as booking rate, revenue per technician and install-to-service mix; **Tenant Details** compares monthly metrics with the peer 20th to 80th percentile band; you can build custom comparison groups. Ask Support or your CSM to enable it. [D]

### How to use Enterprise Hub rollup reporting and dashboards
**Set up** [D]
1. Confirm you have at least two tenants, then ask your CSM or Onboarder for an Enterprise Hub account; Technical Support configures Rollup Reporting.
2. In Enterprise Hub, an administrator grants roles via **Manage users in Enterprise Hub**. Rollup Reporting permissions include View Rollup Reporting, View, Edit and Delete Scheduled Report, View All Scheduled Reports, View/Edit All Newly Added Datasets and View and Share All Reports.
3. Then set which report templates each role can use (Rollup Reports template permissions).
4. For Rollup Dashboards, set View, Edit, See Settings, Export and View and Share All permissions.

**Create a rollup report (example: roles audit)** [V:VPVveD7mMEw]
1. In Enterprise Hub open **Rollup Reporting > Create Report**.
2. Pick a report type, then a template (for example **EH Users** or **EH Roles**), then columns. Roles defaults to role ID, role name and assigned users.
3. Name it, pick a category, set sharing on **Members and Access**, **Save**.
4. Filter by network and tenant and **Run Report**. Click a count to see which users hold a role.
You need view or edit permission on the EH user and role templates. [V:VPVveD7mMEw]

For multi-location versions of Scheduling Pro funnel and ROI reports, add Tenant ID, Tenant Name and Brand Name as columns, choose tenants in the **Network / Tenant** dropdown and set a date range. [D]

**Other rollup facts** [D]
- Legacy reports are not available in Rollup Reporting.
- Rollup Dashboards use the Enterprise Hub user's time zone, so figures can differ slightly from a single tenant's dashboard.
- Multi-template reports can be used in rollup reports and custom Rollup Dashboards.
- Reports and dashboards can be pulled from a single tenant into Enterprise Hub and pushed to others instead of rebuilt (Spring and Fall 2025 releases). [V:oOFBpi-OoTQ][V:rhzbmua6rO4]
- Voice Intelligence call data can be exported and scheduled from Rollup Reporting. [D]

### How to analyze calls and CSR performance
1. **Daily:** open **Unbooked and Abandoned Calls** (built-in report) or the Call Metrics table. Listen to a sample for objection patterns ("too expensive," "I'll call back," "can't come today"). [D]
2. **Weekly:** run **Office Performance** (CSR booking rates and call counts). A CSR consistently 15 or more points below the team average booking rate is a coaching priority. [D]
3. **Build your own:** create a custom report on the **Calls** template. Default columns are ID, Call Date, Name (last employee on the call), Call Campaign, Direction and Call Length. Add job details or customer information. Under **Filter By** choose Call Date, Job Completion Date, Job Creation Date or Job Scheduled Date. [D]
4. **Contact Center Pro:** Queue Monitoring (live queue depth and hold times), Agent Performance (calls, talk time, hold, transfers, wrap-up) and Call Journey for a single call. The dashboard counts calls with the 60-second "lead" rule while Contact Center counts every interaction handled, so use the dashboard for booking coaching and Contact Center for operational efficiency. [D]
5. **Voice Intelligence:** a Call Analysis report (one row per analyzed call with classification, outcome, scorecard, reviewer and date reviewed) can be built in Rollup Reporting and scheduled weekly, filtered per supervisor's team. Phones Pro calls are labeled Neutral, Positive, Negative or Attention by sentiment. [D]
6. **Fix the inputs:** classify every abandoned call so the end-of-day count is zero, mark non-leads (spam, vendor, out of area) as not a lead, and keep lost-on-price calls as leads. [V:52ClMI17fsg]
7. Marketing credit needs a unique tracking number per campaign; manual calls are not counted in marketing analytics. [D]

### How to run a weekly numbers review
This agenda is assembled from the cadence in the help center's Max reporting guide and practitioner accounts; it is not an official ServiceTitan procedure.

**Prepare (once)**
1. Schedule these to arrive before the meeting (Simple for per-person data, Flexible for department views): Office Performance, Technician Dashboard - Revenue, Business Unit Dashboard - Revenue, Campaign Summary, AR Transactions, your "should be zero" reports. [D]
2. Create one custom dashboard with the revenue meter, company metrics, CSR agent scorecards and tech scorecards, and open it with the same filter every week (for example Week to Date, or Last 7 Days). [D]
3. Agree on the 3 to 5 KPIs you will track and the targets (see the KPI table). Start with a baseline before setting goals. [V:V3a39QAwN2k][V:Bmjjrl3DkyQ]

**Agenda (30 to 45 minutes, same order every week)**
1. **Money:** Completed Revenue, Total Sales and the 26-week trend against your plan. Month-to-date pacing is one owner's favorite daily number. [D][V:f2LetHEuASU]
2. **Calls:** Call Booking Rate, unbooked and abandoned count, agent scorecards. Play two recordings. [D]
3. **Field:** technician scorecards by division: opportunity job average, conversion or close rate, options per opportunity, technician-generated leads, satisfaction and recalls. Compare to your own department average. [D][V:Mh7IYO1xIws]
4. **Marketing:** Campaign Summary by revenue per lead. Check that every campaign has its own tracking number. [D]
5. **Dispatch and capacity:** Dispatch Pro utilization (published minimum 50 percent) and technician performance if you use Dispatch Pro. [D]
6. **Cash:** AR Transactions aging buckets (a growing bucket points to the collections process), Jobs without Payments, Jobs with Empty Invoices. [D]
7. **Should-be-zero list:** every non-zero line gets an owner and a date. [V:0avqOANe5yg]
8. **Decide:** for each miss ask "people or process?" People problems show up in daily KPIs by technician or CSR; process problems need a follow-up report. Assign one action per miss and review last week's actions first. [V:NDXEVVFrHlE]

**Monthly and quarterly add-ons** [D]
- Monthly: YOY Trends and Month-over-Month Analysis, Job Costing Summary, Membership Summary, Customer Memberships, Recurring Services for Aging Equipment, Scheduling ROI.
- Quarterly: the Benchmark Report review in TitanAdvisor and team coaching plans.

Practitioner notes: daily huddles on the owner's priority numbers keep them in front of people (2024); one roofing owner gets a 6 a.m. daily text of install bookings, yesterday's sales and revenue, booking rate on new calls, month-to-date pacing, leaderboards and outstanding balances by division (2026); another group sends a daily KPI report and a weekly management scorecard (2025). [V:Mh7IYO1xIws][V:f2LetHEuASU][V:NDXEVVFrHlE]

## Essential KPIs and the targets sources give

Targets below are rules of thumb from named speakers, mostly for HVAC and mostly from 2020 and 2021. Treat your own peer benchmark (Benchmark Report) as the source of truth; ServiceTitan's own guide says the right number depends on trade, size and region. [D]

| KPI | Where to see it | Target and source |
|---|---|---|
| Call booking rate | Dashboard Call Metrics; Office Performance | About 90% or more of answered lead calls (industry advisor, 2021; large multi-location group, 2024); 40 to 45% industry average per a study cited in 2025 [V:rOvGc6S84m4][V:Mh7IYO1xIws][V:60nNkL3rds8] |
| Total booking rate (incl. missed calls) | Dashboard, custom report | Track separately from answered-call rate (2024) [V:Mh7IYO1xIws] |
| Lead to opportunity | Computed from leads and opportunities | One operator ran about 45%; about 20% of calls were leads (2026, one shop, not a benchmark) [V:52ClMI17fsg] |
| Close rate (sales) | Tech scorecards, Sales tab | HVAC salespeople about 50%; technician-generated leads 75%+; marketed leads 35%+ (2020) [V:Dm0QiaBM7Nk]; 70 to 80% depending on department (2024) [V:Mh7IYO1xIws] |
| Service technician close (above sold threshold) | Tech scorecards | 85%+ (2021) [V:V3a39QAwN2k] |
| Opportunity job average (average ticket) | Dashboard, tech scorecards | HVAC service $350+ per visit (2021) [V:V3a39QAwN2k]; always pair with conversion rate |
| Options per opportunity | ServiceTitan KPI (location not stated) | About 4 to 6 (2024) [V:Mh7IYO1xIws] |
| Technician-generated leads | Tech scorecards, Lead Generation | 10%+ of service calls (2021) [V:V3a39QAwN2k]; about 1 replacement lead per 10 service calls (2021) [V:hxg8JPgtyB8] |
| Five-star reviews | Reviews template | 40%+ of visits (2021) [V:V3a39QAwN2k] |
| Recalls and warranty | Tech scorecards, Productivity | 1% or less service and maintenance; install warranty 2% or less (2021) [V:V3a39QAwN2k][V:XkkP2I5huvE][V:KSQzoagqIsc] |
| Membership conversion | Dashboard, Memberships tab | No number given; credited with keeping work in the off-season (2021) [V:rOvGc6S84m4] |
| Gross margin (company) | Job Costing Summary, accounting | About 55% (50% where competitive), net profit about 15% (2024) [V:Mh7IYO1xIws] |
| Service department | Department P&L | Labor 20% or less, parts 18% or less, margin about 62%, service about 25% of sales for a typical residential add-on and replacement company (2021) [V:hxg8JPgtyB8] |
| Install department | Department P&L | Labor 9% of total sales or less, equipment and materials 35% or less (best about 25%), margin 45%+ after fees and financing, install 60%+ of sales (2021) [V:KSQzoagqIsc] |
| Maintenance department | Department P&L | Labor 18% or less, materials 10% or less, margin 60%+, 18 or fewer calls per replacement lead, about 15% of revenue (2021) [V:XkkP2I5huvE] |
| Dispatch Pro utilization | Dispatch Pro Utilization template | 50% minimum (ServiceTitan published target) [D] |
| Cancellation rate | Dashboard, Cancel Jobs report | 15 to 20% in peak season, one dispatcher's opinion (2025) [V:-LIADgvdeUc] |
| Revenue per coworker | Compute: revenue / all employees | No usable benchmark (caption unclear) [V:JCLao40ijSc] |
| Accounts receivable | AR Transactions | Watch the 30/60/90/120+ buckets [D] |

How to compute: average ticket by department = total income / total jobs; per technician = opportunity jobs only, excluding warranty calls and recalls. [V:geyU2XBeRU0]

## Best practices and benchmarks

- **Start with one metric.** A plumbing VP found his believed 70 percent booking rate was really about 90 percent after cleaning the data, then moved to conversion and splits (2024). [V:Bmjjrl3DkyQ]
- **Pair metrics.** Raising average ticket alone can lower technician-generated lead rate; judge ticket together with conversion (2021, 2024). [V:V3a39QAwN2k][V:Bmjjrl3DkyQ]
- **Set a sold threshold on every job type** so a low service fee is not counted as a converted opportunity. One operator used about $100 (2024); another set it just above each fixed fee, for example $80 on a $79 diagnostic and $0 on part-installed jobs (2026). [V:Bmjjrl3DkyQ][V:52ClMI17fsg]
- **Market on opportunities, not calls.** A 2026 COO moved marketing goals from calls to leads to opportunities (illustratively 10,000 calls, about 500 leads, about 200 opportunities). [V:52ClMI17fsg]
- **Manage to the average.** Coach people below the department average on how they talk to customers, and break each target into its sub-steps rather than telling people to "sell more" (2024). [V:Mh7IYO1xIws]
- **Share the numbers.** One group's daily KPI report let teams see each other's close rates, which made ambitious targets believable (2025). Raise targets when met. [V:N9mDmioQPRI]
- **Pick people or process.** A plumbing group sends a daily KPI report to find people problems and follow-up reports for process problems (2025). [V:NDXEVVFrHlE]
- **Do not trust performance pay to bad data.** Audit entries before paying bonuses from dashboards (2024). [V:Bmjjrl3DkyQ]
- **Own the data.** Assign a manager to audits and retraining, document SOPs, train many people (not one champion) and carry each change through monitoring (2025). [V:0avqOANe5yg]
- **Evaluate software with before-and-after data.** One group compared average ticket before and after Dispatch Pro and reported windshield time down 35 percent (self-reported, 2024). [V:Mh7IYO1xIws]
- **Market perspective (2025, ServiceTitan staff):** the market was described as a barbell, with many low-ticket repairs and a high-end replacement group while the middle is squeezed; look at booking rate and average ticket against peers rather than raw revenue. [V:60nNkL3rds8]
- **A vendor claim to treat carefully:** customers with higher Titan Scores had 27 percent more revenue per office coworker (2021, no method given). [V:JCLao40ijSc]

## Troubleshooting and gotchas

- **No Create Report button:** package not Works or Legacy/Non-Packaged, or no edit permission on templates. [D]
- **Cannot find a report:** you need view permission on the template (and, per some articles, the category). [D]
- **Reports fail with "Object reference not set to an instance of an object":** check template permissions, clear the browser cache, narrow the scope with filters. [D]
- **"Action cancelled, Unauthorized access" on drill-down:** an administrator opens **Settings > People > Employees**, clicks **Edit** for the person, opens the **Permissions** tab, ticks **Allow view, share, and edit all reports and dashboards**, saves, and the person logs out and back in. [D]
- **Column has no Total at the bottom:** column aggregation is a gated feature; contact Technical Support. [D]
- **Report shows too few jobs:** you chose job completion date. Switch to job creation or start date. [V:9NiLvwaC0kQ]
- **Dashboard revenue seems low:** only invoice items mapped to income GL accounts count. [D]
- **Membership sales missing on the dashboard:** the membership must be sold or renewed on an invoice and the membership type needs sale and renewal tasks in the price book. [D]
- **Sales scorecard missing a sale:** the sale was on a non-sales job and sits on that job BU's Sales tab. A "Sold estimate is missing from a technician's scorecard" article exists. [D]
- **Heat map empty:** job not completed, location unverified or invoice below the sold threshold. [D]
- **Campaign missing from marketing scorecards:** an article covers this; also check the "hide inactive campaigns" setting. [D]
- **Agent scorecard misses a booked job:** outbound or manual calls are excluded; detach and reclassify the call per the CSR metrics article. [D]
- **Dashboard filters reset:** by design; filters are not saved across refreshes. [D]
- **Rollup figures differ slightly from a tenant:** time zone of the Enterprise Hub user. [D]
- **Joined report gives odd numbers:** a 1-to-many versus 1-to-1 join column; change the join entity. [D]
- **First Call Arrival Time Variance KPI is 0 percent** in the Technician Performance Board report: a dedicated article exists. [D]
- **Benchmark Report link missing:** fewer than 100 jobs, opted out of Industry Publications, no permission or region not supported. [D]
- **Scheduled report goes to everyone:** you removed the name column that drives "filtered by recipient." [D]
- **Business units shared across divisions:** a BU can only map to one division. [D]

## Changed over time

- **2015 to 2017:** legacy, fixed reports and early webinars on custom reporting, sales tracking and marketing scorecards exist (titles only: custom reporting webinar 2017, sales tracking report 2017, marketing scorecard "12 Days of Features" 2017). Their screens no longer match. [V:-fLsmj0Wuk4][V:XTi5O_TITpg]
- **2020:** custom reports began with a "data set" per report. Users made reference reports to see every field because there was no in-app list. Dashboards were compilations of custom reports. A November 2020 release video lists a new dashboard. [V:FhDin8HgRos][V:bY1CeTOHc8w]
- **2021 (release 54):** new custom dashboards with Starter (prebuilt only), Essentials (report modules only) and Works (all modules) rules, prebuilt dashboards you duplicate rather than edit, and KPI, report and visualization modules. Current help articles still tie KPI modules to Works. [V:dh71g8SkmnY][D]
- **2023:** legacy reports were described as opaque and users were urged to rebuild them as "Reports 2.0" reports (now simply Reports). The adjustment-invoice setting was clarified as something you toggle yourself under the dashboard's Modular settings. [V:9gOQl5ggNEA][D]
- **Fall 2024 (release 71):** Reporting Library in Early Access (find which template holds a KPI); a Financing dashboard. [V:7wMuBo0YAjg]
- **Spring 2025 (release 73):** Reporting Dictionary generally available; Enterprise Hub push and pull of reports and dashboards; multi-template reports in early access, limited to two templates. [V:oOFBpi-OoTQ]
- **Fall 2025 (release 75):** multi-template reports with a **Join Template** button; Enterprise Hub pull and push menu; Fall 2025 Benchmark Report in November. [V:rhzbmua6rO4]
- **November 2025:** a presenter said reporting permissions were being revamped; button names may change. [V:9NiLvwaC0kQ]
- **January 2026:** TitanAdvisor point values were updated, so older videos quote outdated scores. [V:_sc3JpbGXiI][V:SchGGKdugd8]
- **2026:** multi-template reports can be dashboard report modules and custom Rollup Dashboard modules (July 2026 release note); Benchmark+ in Enterprise Hub (September 2026, Private Preview); a roofing sales funnel (lead, appointment, inspection, estimate, sold) is being added to roofing dashboards (August 2026 preview); ServiceTitan previewed AI in the Command Center that points to the one area to focus on (November 2026 preview). [D][V:UJfT6qP1jlE][V:UCKH-UNCwBM]
- **Menu path:** a 2023 video says **Settings > Dashboards**; today it is **Settings > Operations > Dashboards**. [V:9gOQl5ggNEA][D]

## Variants by business type

- **Residential service and replacement:** membership, replacement-opportunity and technician-generated-lead KPIs matter most; replacement opportunities need equipment types and opportunity tags in the price book. [D]
- **Commercial:** a prebuilt **Commercial Dashboard** shows sales, revenue, financials and contracts. [D]
- **Construction:** a prebuilt **Construction Dashboard** shows project information, and the Project Job Costing and Project Financial Details report templates apply. [D]
- **Roofing:** a prebuilt **Business Status Dashboard** tracks roofing jobs through key stages to find bottlenecks; roofing sales funnel reporting was previewed in 2026. [D][V:UJfT6qP1jlE]
- **HVAC benchmarks:** the 2020 and 2021 target sets are HVAC-specific; other trades should build their own baselines. [V:V3a39QAwN2k]

## Related guides

titan-advisor, product-map-and-glossary, setup-admin, job-costing-profitability, call-tracking-attribution, contact-center-csr, marketing-pro, memberships-agreements, dispatch, estimates-proposals, pricebook-pricing, crm-leads-sales, commercial-construction, roofing-exteriors, pro-products, ai-atlas-agents, release-timeline

## Official docs

Read:
- Reports Home - https://help.servicetitan.com/docs/reports.md
- Run, filter, and export reports - https://help.servicetitan.com/docs/run-report.md
- Create custom reports - https://help.servicetitan.com/docs/create-custom-reports.md
- Create and run multi-template reports - https://help.servicetitan.com/docs/create-and-run-multi-template-reports.md
- Schedule reports - https://help.servicetitan.com/docs/schedule-reports.md
- Set reporting permissions - https://help.servicetitan.com/docs/set-reporting-permissions.md
- Calls report template - https://help.servicetitan.com/docs/calls-report-template.md
- Reporting guide: Key reports by role and workflow in ServiceTitan Max - https://help.servicetitan.com/docs/reporting-guide-key-reports-by-role-and-workflow-in-servicetitan-max.md
- What is causing the mismatches between my reports and modular dashboard metrics? - https://help.servicetitan.com/docs/mismatches-between-my-reports-and-modular-dashboard-metrics.md
- Dashboards and Scorecards Home - https://help.servicetitan.com/docs/dashboards-home.md
- Set up your account for the Modular Dashboard - https://help.servicetitan.com/docs/modular-dashboard-setup.md
- Dashboard business metrics - https://help.servicetitan.com/docs/dashboard-business-metrics.md
- Dashboard call metrics - https://help.servicetitan.com/docs/dashboard-call-metrics.md
- Dashboard CSR metrics - https://help.servicetitan.com/docs/dashboard-csr-metrics.md
- Dashboard heat map - https://help.servicetitan.com/docs/dashboard-heat-map.md
- Filter dashboards - https://help.servicetitan.com/docs/filter-dashboards-1.md
- Manage Modular Dashboard settings - https://help.servicetitan.com/docs/manage-modular-dashboard-settings.md
- Manage global dashboard permissions - https://help.servicetitan.com/docs/manage-global-dashboard-permissions.md
- Technician Scorecards - https://help.servicetitan.com/docs/technician-scorecards.md
- Map business units to Technician Scorecards - https://help.servicetitan.com/docs/map-business-units-to-technician-scorecards.md
- Create and edit custom dashboards - https://help.servicetitan.com/docs/create-and-edit-custom-dashboards.md
- Create and edit KPI modules for custom dashboards - https://help.servicetitan.com/docs/create-and-edit-kpi-modules-for-custom-dashboards.md
- Share custom dashboards - https://help.servicetitan.com/docs/share-custom-dashboards.md
- Add Multi-Template Reports to custom dashboards (Release Hub) - https://help.servicetitan.com/release-hub/docs/add-multi-template-reports-to-custom-dashboards.md
- Analyze CSR performance - https://help.servicetitan.com/docs/analyze-csr-performance.md
- TitanAdvisor scoring and stages - https://help.servicetitan.com/docs/titanadvisor-scoring-and-stages-1.md
- Access Benchmark Reports - https://help.servicetitan.com/docs/access-benchmark-reports.md
- Compare your performance against industry peers with Benchmark+ (Release Hub) - https://help.servicetitan.com/release-hub/docs/compare-your-performance-against-industry-peers-with-benchmark.md
- Enterprise Hub Home - https://help.servicetitan.com/docs/enterprise-hub.md
- Rollup Reporting Home - https://help.servicetitan.com/docs/rollup-reporting-landing-page.md
- Rollup Dashboards Home - https://help.servicetitan.com/docs/rollup-dashboards.md

Not read, worth opening:
- Learn about report data fields in the Reporting Dictionary - https://help.servicetitan.com/docs/reporting-dictionary.md
- Edit custom reports - https://help.servicetitan.com/docs/edit-custom-reports.md
- Aggregate report data - https://help.servicetitan.com/docs/aggregate-report-data.md
- Bookmark reports - https://help.servicetitan.com/docs/bookmark-reports.md
- Bulk set reporting permissions - https://help.servicetitan.com/docs/bulk-set-reporting-permissions.md
- Set reports-related permissions for office employees - https://help.servicetitan.com/docs/set-reports-related-permissions.md
- Business Unit Performance report template - https://help.servicetitan.com/docs/business-unit-performance-report-template.md
- Office Performance report template - https://help.servicetitan.com/docs/office-performance-report-template.md
- Unbooked and Abandoned Calls report - https://help.servicetitan.com/docs/unbooked-and-abandoned-calls-report.md
- Schedule Rollup reports - https://help.servicetitan.com/docs/schedule-rollup-reports.md
- Run, filter, and export Rollup reports - https://help.servicetitan.com/docs/run-filter-and-export-rollup-reports.md
- Access Benchmark Reports in Rollup Reporting - https://help.servicetitan.com/docs/access-benchmark-reports-in-rollup-reporting.md
- Custom Rollup Dashboards - https://help.servicetitan.com/docs/custom-rollup-dashboards.md
- Marketing Scorecards - https://help.servicetitan.com/docs/marketing-scorecards.md
- Use the mobile scorecard in the ServiceTitan Field Mobile App - https://help.servicetitan.com/docs/use-the-mobile-scorecard-in-fma.md
- Monitor call performance with Voice Intelligence in ServiceTitan - https://help.servicetitan.com/docs/monitor-call-performance-with-voice-intelligence-in-servicetitan.md
- Set up custom scorecards, components, and rules in Voice Intelligence - https://help.servicetitan.com/docs/how-to-set-up-custom-scorecards-voice-intelligence-md.md
- Export and schedule Voice Intelligence call data in Rollup Reporting - https://help.servicetitan.com/docs/export-and-schedule-voice-intelligence-call-data-in-rollup-reporting.md
- View report and KPI matching in KPI Matrix - https://help.servicetitan.com/docs/title.md
- Commercial Dashboard Overview - https://help.servicetitan.com/docs/commercial-dashboard-overview.md
- Business Status Dashboard - https://help.servicetitan.com/docs/business-status-dashboard-overview.md
- ServiceTitan Max 90-Day ROI Review Template and Benchmark Guide - https://help.servicetitan.com/docs/servicetitan-max-90-day-roi-review-template-and-benchmark-guide.md
- Technician Performance report template - https://help.servicetitan.com/docs/technician-performance-report-template.md

## Sources

- 9NiLvwaC0kQ | 2025-11-24 | Get Tailored Insights With Custom Reporting (TAD Tune-Up)
- zo7pzDvggYY | 2025-02-27 | ServiceTitan Reporting: The Key to Operational Efficiency (podcast)
- svr3pkFJECs | 2025-12-29 | Optimize Your Procurement Strategy With Powerful Reporting (TAD Tune-Up)
- 52ClMI17fsg | 2026-05-21 | ServiceTitan Vocabulary: The Foundation of Accurate Reporting
- mzyvNUqR1TQ | 2025-05-29 | Understand your data better with Reporting Dictionary
- VPVveD7mMEw | 2025-03-23 | Gain Total Control with Enterprise Hub User Role Reports
- Bmjjrl3DkyQ | 2024-09-05 | ServiceTitan Dashboards: Get Your Data in Order
- 0avqOANe5yg | 2025-06-13 | Streamlining Your ServiceTitan Data
- -0OnjYWTR7o | 2025-04-18 | ServiceTitan's 2025 Benchmark Report
- 60nNkL3rds8 | 2025-11-27 | Turning the Repair Backlog into Opportunity: Fall 2025 Benchmark Report
- Mh7IYO1xIws | 2024-12-03 | How KPI Tracking Can Transform a Business's Profitability
- NDXEVVFrHlE | 2025-04-25 | The Eco Plumbers' KPI Strategy
- dhlD4Al1xPM | 2025-12-10 | Get More Insights With Customized Membership Reports (TAD Tune-Up)
- rOvGc6S84m4 | 2021-02-19 | What KPIs Should I Use In My Home Services Business?
- V3a39QAwN2k | 2021-04-09 | HVAC Service Technician KPIs
- hxg8JPgtyB8 | 2021-02-26 | HVAC Service Department KPIs
- KSQzoagqIsc | 2021-03-26 | HVAC Install KPIs
- XkkP2I5huvE | 2021-03-12 | HVAC Maintenance Department KPIs
- -LIADgvdeUc | 2025-09-27 | Dispatcher KPIs (CSR / Dispatcher Lunch and Learn)
- 9gOQl5ggNEA | 2023-02-06 | Super Tech Support Ep.1: Solving Reporting Confusion
- QKcNTDk_9TU | 2021-11-19 | Close Rate VS Conversion Rate
- Dm0QiaBM7Nk | 2020-10-29 | Closing Percentage (KPI Highlight)
- N9mDmioQPRI | 2025-07-12 | How Daily Metrics Transformed This HVAC Company
- UJfT6qP1jlE | 2026-08-30 | The New Reporting Tools Built for Roofing Sales Teams
- vaNnizxFpSM | 2026-05-21 | Why Most Contractors Don't Trust Their Numbers
- uunrlmauKdo | 2026-06-10 | How to Grow Faster with the Titan Score Challenge
- ODcyu7YFbXg | 2026-01-12 | Automate Profitability Calculations With Job Costing Reports (TAD Tune-Up)
- SchGGKdugd8 | 2026-01-26 | Turn Lost Jobs Into Actionable Data (TAD Tune-Up)
- _sc3JpbGXiI | 2025-04-01 | Reduce Lost Revenue with Job Hold and Cancel Reasons (TAD Tune-Up)
- dh71g8SkmnY | 2021-08-13 | How To Use The Powerful NEW Custom Dashboards
- FhDin8HgRos | 2020-07-28 | Custom Reports Explained (webinar)
- rhzbmua6rO4 | 2025-10-10 | Release #75 Release Notes Overview, Fall 2025
- oOFBpi-OoTQ | 2025-04-15 | Release #73 Release Notes Overview, Spring 2025
- 7wMuBo0YAjg | 2024-10-21 | Release #71 Release Notes Overview, Fall 2024
- UCKH-UNCwBM | 2026-11-22 | What ServiceTitan's New Command Center AI Is Built to Answer
- aISk3pkqgtM | 2026-01-08 | How to Monitor Gross Profit Margins in Real-Time Using ServiceTitan
- yV4ho57vaBE | 2026-06-11 | 8 Years With ServiceTitan: How a Garage Door Company Tracks Goals in Real Time
- f2LetHEuASU | 2026-06-24 | How a Roofing Founder Tracks Sales, Bookings, and Cash
- JCLao40ijSc | 2021-04-02 | What Is Revenue Per Coworker?
- geyU2XBeRU0 | 2020-09-28 | How To Win With Average Ticket
- y0GFmPccV_A | 2024-05-08 | New Forms Submissions Report Has Endless Possibilities
- bY1CeTOHc8w | 2020-11-18 | ST-49 Release Notes Overview (title only)
- -fLsmj0Wuk4 | 2017-08-30 | Custom Reporting Webinar 8-29-17 (title only)
- XTi5O_TITpg | 2017-12-18 | Day 6 of the 12 Days of Features: Marketing Scorecard (title only)

## Unverified or conflicting items

1. **Category permissions for reports.** Create custom reports and Reports Home say a person needs view permission on both the template and the category. Set reporting permissions says category permissions are only needed for Legacy reports, not Reports 2.0 reports. Check a user's actual access before relying on either.
2. **Adjustment invoices on technician scorecards.** The Technician Scorecards article says to contact Technical Support to include adjustment invoices, but Manage Modular Dashboard settings lists a toggle you can turn on yourself (and a 2023 video agrees). The settings article is more specific, but confirm on screen.
3. **Titan Score point values and thresholds.** Everything numeric in the video section (14 days, 50 and 90 percent, 30 and 60 day windows, point totals) is a snapshot from late 2025 or January 2026; TitanAdvisor changed point values in January 2026. Check the feature's checkpoints in TitanAdvisor. The official scoring article gives the 1 to 5 point range and rules but no per-feature values.
4. **Booking rate targets conflict.** About 90 percent (answered lead calls) versus 40 to 45 percent industry average (a recalled 2025 study) versus one operator's 17 percent before cleaning abandoned-call classification. The definitions of what counts as a lead or an answered call differ; no source reconciles them.
5. **KPI targets are rules of thumb.** The 2020 and 2021 department benchmarks are unsourced, HVAC-only and come from vendor staff; captions were rough (percent signs missing in one video; the replacement-lead wording and revenue-per-coworker benchmark were unclear). The 2024 numbers come from one large group and are self-reported.
6. **Reporting Dictionary menu label.** A 2025 video says **Reports > Template Dictionary**, the spring 2025 release video says a **Templates Library** tab on the Reporting page, and a 2024 early-access video says Reporting Library. The Reporting Dictionary help article was not read; look at your Reports screen.
7. **Auto-refresh.** The Filter dashboards article says to click **Expand** and pick an option but lists no intervals. The 10, 30 and 60 minute intervals come only from the Max reporting guide, and I did not see which control or package they apply to.
8. **Benchmark+.** Closed Private Preview as of the September 2026 release note; the text I read was cut off in the "how to prepare" section, so prerequisites beyond Support or CSM enablement and Titan Intelligence opt-in may exist.
9. **Rollup steps not read.** Running, filtering, exporting and scheduling Rollup reports, push and pull steps, the Rollup Benchmark Reports article and Custom Rollup Dashboards were not read; the Rollup Dashboards article says export was not available during beta and that may have changed.
10. **Not covered by the sources I used.** Detailed steps for Marketing Scorecards, the mobile (Field) scorecard, Field Pro scorecards, Voice Intelligence custom scorecards, the TitanAdvisor Features and Checkpoints report templates, the KPI Matrix and the Financing dashboard are listed by title only. The Command Center AI is a roadmap preview with no release date. Custom dashboard filter management (custom master filters) is described only in a 2021 video.
11. **Export options.** The exact export button labels were not captured from an official article (PDF and Excel come from video descriptions).
12. **"Options per opportunity"** is described as a visible ServiceTitan KPI (2024) but the source did not say which screen shows it.
