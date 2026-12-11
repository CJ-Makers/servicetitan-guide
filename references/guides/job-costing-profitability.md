---
topic: job-costing-profitability
title: Job costing and profitability
last_verified: 2026-12-10
newest_video_source: 2026-11-26
help_articles_checked: 30
---
# Job costing and profitability

## Quick answers

1. **Where do I see profit on one job?** Open the invoice and use **Job Costing** in the invoice menu; for a project use **Financials > View Project Costing**. See "How to read the Job Costing tool". [D]
2. **Which report shows profit on many jobs?** The built-in **Job Costing Summary** report (Reports > All Reports). Custom job and project versions use the **Jobs** and **Project Job Costing** templates. See "How to run job costing reports". [D]
3. **What goes in a technician's burden rate?** If your account already pulls payroll costs into job costing, only overhead (payroll taxes, fuel, insurance, benefits, meals, training). If it does not, overhead plus pay. See "How to set technician burden rates". [D]
4. **Who turns on payroll costs and payroll history persistence?** ServiceTitan, on request: Technical Support or your Customer Success Manager (CSM). The sources describe no self-serve switch. See "How to confirm what your account is costing". [D][V:ODcyu7YFbXg]
5. **How do I find price book items with no cost?** In **Pricebook > Materials**, filter cost minimum $0 and maximum $0. See "How to put costs on materials and equipment". [V:ODcyu7YFbXg]
6. **Why do my margins look worse than the real job?** Often the same cost is counted twice (estimate cost plus purchase order, or PO items copied to the invoice). See "How to keep invoice costs from double counting". [D]
7. **Why is labor cost $0.00 or labor burden missing?** The technician has no hourly rate, was not in payroll when the job completed, or payroll data needs a refresh. See Troubleshooting. [D]
8. **I edited a timesheet and job costing did not change.** Run **Payroll Approval > Update now** for that technician and period. See Troubleshooting. [D]
9. **Can I stop underpriced estimates from being sold?** Yes. Sales Margin Control can now hard-block selling and emailing below a minimum margin, with a separate warning level. See "How to set minimum margins on estimates". [D][V:r2sr0yiFqAA]
10. **Can technicians see an estimate's gross margin?** Only with the **Display Gross Margin for Estimates** permission (off by default), in Field Mobile App 26.0. See "How to show estimate margin to technicians". [D][V:rUTlUMUFJa8]
11. **How often should I revisit prices?** At least quarterly; a drift from about 62% to the 50s total gross margin was one consultant's trigger. See "How to use the numbers to price and coach". [V:1ELbzK7S9Dk]
12. **What does TitanAdvisor want for job costing?** Burden rates on at least 25% of active technicians, costs on at least 75% of materials and equipment, costed items on invoices over $250, and regular job costing reports. See "How to complete the TitanAdvisor job costing feature". [V:ODcyu7YFbXg]
13. **Commercial or construction: how do I see spent versus billed?** Budget vs Actual on the project, plus the commercial job costing dashboard. See "How to follow project and agreement profitability". [D][V:-PkTdah2_UY]

## Contents

- What this covers and who it is for
- Before you start
- Step-by-step procedures (12 procedures)
- Best practices and benchmarks
- Troubleshooting and gotchas
- Changed over time
- Variants by business type
- Related guides, Official docs, Sources, Unverified items

## What this covers and who it is for

This guide covers turning on and reading job costing (labor, materials, equipment, purchase orders, returns), technician burden rates, payroll cost inputs, price book costs, costs on invoices, the job costing reports, margin control on estimates, and the TitanAdvisor feature built around them. [D]

Job costing applies to all business types and trades. Accountants and administrators can use the Job Costing tool by default; other office employees need the **View Job Costing** permission. [D] Pulling payroll (labor pay, performance pay) into job costing needs account configuration by ServiceTitan, which the sources say to request from Technical Support or your CSM. [D][V:ODcyu7YFbXg]

Custom reports ("Create report") are only for contractors on the Works package or legacy, non-packaged accounts; Starter and Essentials accounts use the built-in reports. [D] A gated variant called GL-Based Costing changes where job cost numbers come from (see Variants). [D]

## Before you start

- **Permissions** (Settings > People > Role Permissions, or per employee):
  - **View Job Costing** to open the Job Costing tool; **View labor costing details** (in the *Costing* section) to see payroll adjustments, performance pay and labor pay. [D]
  - **Edit margin thresholds** to set margin rules; **Display Gross Margin for Estimates** to let technicians see margin; **View material costs** for cost and price details in the Field Mobile App. [D]
  - **View or update payroll tab on technician edit** to refresh payroll data. [D]
  - **TitanAdvisor Admin** to open the admin view of TitanAdvisor. [D]
- **Data to have ready:** a full year of overhead costs, payroll costs and hours worked per technician (for burden); vendor cost lists (ask each supplier for what you bought in the last 3, 6 or 9 months); a decision on who owns purchasing and receiving. [D][V:1ELbzK7S9Dk]
- **Setup that job costing leans on:** price book items mapped to income GL accounts (otherwise revenue reads low), technicians flagged **Include in Payroll**, and sold estimates for the work you want percent-of-sales columns on. [D]
- **A rule of thumb from the sources:** the price book drives estimates, purchasing, accounting and job costing, so fix it before chasing report errors. [V:1ELbzK7S9Dk][V:2TWyvYhioT8]

## Step-by-step procedures

### How to confirm what your account is costing
1. Open any posted invoice and click **Job Costing** in the invoice menu. [D]
2. Look for **Performance Pay** and **Labor Pay** sections. If both appear, your account already includes actual payroll costs; if not, it does not. [D]
3. If you want payroll in job costing, contact Technical Support or your CSM and ask for two things: payroll costs displayed in job costing, and payroll history persistence enabled. [D][V:ODcyu7YFbXg]
4. Ask whether your account uses **GL-Based Costing**, because the screens and troubleshooting differ. [D]
5. Ask about **historic burden rate tracking** (burden recorded weekly so old jobs use the rate in effect then). It also needs account configuration. [D]

What to expect: changing the payroll configuration does not change past jobs that already include labor and burden. [D]

### How to set technician burden rates
1. Calculate each technician's rate from a full year: `[yearly overhead + yearly payroll] / hours worked`, or just `yearly overhead / hours worked` if payroll costs already flow into job costing. [D]
2. Worked example from the help center: $30,000 overhead plus $70,000 payroll over 2,000 hours is $50 per hour. [D]
3. Go to **Settings > People > Technicians** and click **Edit** next to the technician. [D]
4. Enter the number in the **Burden Rate** field in the *Revenue & Cost* section and click **Save**. [D]
5. Repeat for every technician. TitanAdvisor only needs 25% of active technicians, but more is better. [V:ODcyu7YFbXg]

Details that matter:
- Overhead means payroll taxes, fuel, insurance, benefits and related items such as meals and training. [D]
- Do not put the hourly rate in burden when payroll costs are already in job costing, or pay is counted twice. [D][V:ODcyu7YFbXg]
- A consultant's version: with payroll on, keep the normal rate on the employee and enter only the burden amount (his example was $15 on top of $20 pay). Without payroll, enter a fully burdened hourly rate. [V:1ELbzK7S9Dk]
- Pay for the drive to the first job of the day depends on **Settings > People > Technicians > Edit > Payroll tab > Hourly Pay > First Drive Settings**: **Always pay first drive**, or **Pay first drive if technician is clocked into event**. Later drives and on-site time always count under Labor Pay (one hour of dispatch plus three on site shows 4h 0m). [D]
- Labor cost of $0.00 usually means the technician has no hourly rate. [D]

### How to put costs on materials and equipment
1. Go to **Pricebook > Materials** (or **Equipment**), click **Actions > View/Edit** on an item. [D]
2. In the vendor section, use **Show/Hide Inactive Vendors**, then enter each active vendor's part number and cost. You can have several active vendors but only one primary vendor. The primary vendor's cost is what standard costing uses. [D]
3. To find gaps, use **Filters** with cost minimum $0 and maximum $0. In one demo this cut a list from 10 pages to 33 materials. [V:ODcyu7YFbXg]
4. Aim for costs on at least 75% of materials and equipment (services do not count for TitanAdvisor). [V:ODcyu7YFbXg]
5. Start simple. A few generic items (capacitors, filters) are enough to begin; for a generic, enter the highest cost you would pay, because paying less just earns a better margin. [V:1ELbzK7S9Dk]
6. For permits, subcontractors and surprise costs, use a generic material on a PO and edit its **Unit Cost** (needs account configuration). [D]
7. Commercial and construction: **Pricebook > Other Direct Costs > + Add Other Direct Cost** keeps rentals, permits and subcontractors out of the materials line. It is an Early Access feature, so ask Technical Support or your CSM. Pick a **Cost Type** (video examples: permit, rental, subcontractor). [D][V:rb-bY-THR3k]

Keeping costs current:
- ServiceTitan does not push bill costs into the price book by itself. Turn off **Automatically Create Bill when PO is Received** (purchasing settings), receive the PO, use **Create Bill** from the receipt, turn on **Update Pricebook**, enter the real cost and confirm. [D][V:ZV9dC1F61-M]
- High PO volume: **weighted average costing** uses the average cost on bills from the last 30 days. It needs the Inventory module and account configuration, and is chosen in **Settings > Inventory > Configuration**. [D]
- A cost change updates the price book, but existing estimates and invoices keep their original price. [V:2TWyvYhioT8]

### How to keep invoice costs from double counting
1. Know the mechanics: when an estimate is sold, each line item's cost carries to the invoice. If you also buy that item on a requisition or PO, the cost appears twice. [V:kmnc_PO3gRc]
2. On price book items bought through POs or requisitions, tick **Exclude Estimated Cost from Invoice**. The price carries, the cost carries as zero, and only the PO cost reaches job costing. It is off by default and exists on materials, equipment and other direct costs. [D]
3. When you attach a PO to a job (**Job Actions > Purchase Order**), answer **No** if asked to copy items to the invoice. The prompt only shows when **Option to add inventory items to invoices** is on under **Settings > Inventory > Configuration**. Remove already duplicated invoice items with the small X. [D]
4. If a pop-up asks about syncing purchase orders with rate sheets when you receive a PO: Yes adds items to the invoice at $0 cost with a markup, and job cost is not affected. [D]
5. Construction using Application for Payment: do not sell chargeable materials on the project estimate. Hold the revenue in service tasks instead, or both cost and revenue are double counted. [D]
6. Receive POs promptly. If the invoice is already posted and exported, a late receive cannot update it and you need an adjustment invoice. [V:1ELbzK7S9Dk]

### How to read the Job Costing tool
1. Invoice: open it and click **Job Costing** in the invoice menu. Project: open it, then **Financials > View Project Costing**. [D]
2. Read the sections: Invoices, Payments, Performance Pay, Labor Pay, Payroll Adjustments, Labor Burden, Materials, Purchase Orders, Equipment, Committed Costs, Actual Costs, Returns, Profit. Each cost section shows its percent of revenue. [D]
3. Profit: Total Revenue is the invoice subtotal, Total Cost is all cost sections added up, **Gross Margin** is revenue minus cost, **% Gross Margin** is gross margin divided by revenue times 100. [D]
4. Use the printer, mail or **Export as .xls** controls (each section is a separate tab). [D]

Limits: it is per invoice, not per appointment; payroll adjustments do not show once the invoice is posted and exported; performance pay shows only after invoices are posted; technicians cannot see job costing in the mobile app. [D]

### How to run job costing reports
Built-in report for many jobs:
1. Click **Reports > All Reports > Jobs Costing Summary Report** (the article title is Job Costing Summary report). [D]
2. Choose **Filter by**: Invoice Date, Job Completion Date, Job Creation Date, Job Start Date, Last Paid On Date, First Dispatch, or Jobs with Appt Date. Set the date range and business units. [D]
3. Click **Include Adjustment Invoices** if you want them, then **Run Report**. [D]
4. Read Jobs Gross Margin % plus material, PO, equipment, labor pay, labor burden and total cost as percent of sales. Click any cost to drill down. [D]
5. Schedule it from the report so it arrives by email. [D]

Custom report (Works package or legacy only):
1. Use **Create report** and pick the **Jobs** template (jobs) or **Project Job Costing** template (projects); in the video the search term was "Job costing and payroll". [D][V:ODcyu7YFbXg]
2. Add columns from *Cost Totals* (Material Costs, Equipment Costs, PO/Bill Costs, Payroll Adjustments, Performance Pay, Labor Pay, Labor Burden, Total Costs) and *Summary* (Total Revenue, Gross Margin, Gross Margin %). [D]
3. The project template's date type is **Job Start/Completed** or **Estimate Sold On**. [D]
4. Schedule with the calendar icon; click the question mark on a report to see its template, category and data source. [V:ODcyu7YFbXg]

Older option: **Reports > Legacy Reports > Job Costing** (by completion date; filters for technician, job type, open jobs). ServiceTitan recommends the Summary report instead. [D]

Reading note: cost percent columns divide by the sold-estimate subtotal, but Gross Margin % divides by total revenue (invoice items on income GL accounts). The two denominators can differ. [D]

### How to refresh payroll data so job costing catches up
1. After editing a past timesheet, click the **Profile** icon > **Payroll Approval**. [D]
2. Pick the date range covering the job, find the technician, **View actions > Update now**, then refresh the job costing screen. [D]
3. For missing labor burden: confirm **Include in Payroll** on **Settings > People > Technicians > Edit > Payroll**; click **Update** for that technician and period (Payroll tab or **Master Pay File** report); if still missing, set **Pay Type** to **Both** and refresh in Master Pay File. [D]
4. If a technician was not in payroll when the job completed, burden cannot be added later. [D]

### How to set minimum margins on estimates
1. Go to **Settings > Estimates > Estimate Revenue Protection > Estimate Margin Control**. You need the **Edit margin thresholds** permission. [D]
2. Enter **Global Minimum Margin %** (hard block) and **Global Warning Threshold %** (soft warning, must be higher). **Save**. [D]
3. For exceptions click **+ Add Rule** and choose Role (Employee or Technician), Business Unit and Job Type in any combination. Set **Minimum Margin %**, **Acceptable Margin %**, or **No Limit**. [D]
4. Rules resolve by specificity (role, then business unit, then job type); the most specific match wins. **No Limit** disables all enforcement for matching estimates, including the global defaults. [D]
5. Below the minimum, the estimate cannot be emailed or sold (printing still works) and a message shows the dollar shortfall. Between minimum and warning, a banner shows but the sale can proceed. [D]
6. Examples from the help center: a $10,000 estimate at 18% against a 25% minimum is blocked; a 30% minimum for a commercial unit and 20% for residential. [D]

Rules also run in the mobile app and are saved on the device so they work offline. [V:r2sr0yiFqAA] Do not use **No Limit** except for trusted roles or work such as insurance jobs. [D][V:r2sr0yiFqAA]

### How to show estimate margin to technicians
1. An administrator turns on **Display Gross Margin for Estimates** for each technician who should see it. It is off by default and works for managed, non-managed and managed installer technicians. [D]
2. In the Field Mobile App (26.0), open the job > **Estimates** > estimate details and tap **View** on the **Gross margin** row. [D][V:rUTlUMUFJa8]
3. The banner shows current and threshold percentages when below limits; margin recalculates live and needs an internet connection. [D]
4. Margin limits are not required to see it. [D]

### How to follow project and agreement profitability
1. Project: **Financials** shows **Budget vs Actual** (needs Project Management and account configuration). Columns include Original Budget, Change Order, Costs Adjustment, Committed Costs, Actual, Variance, Balance to Finish, plus Margin $ and Margin %. [D]
2. Forecasting (construction on GL-based costing): turn on the forecasting toggle, enter cost to finish as dollars or a percent, and watch margin change; save named forecasts. [D][V:Krz6VS0Y8-o]
3. Committed costs on the older flyouts are enabled by Support on request. [D]
4. A work breakdown of phase, then cost code, then cost type lets a plumbing contractor see margin at every stage and by manager. [V:nEFGOzx-4u0] Assigning each job in a project to a cost code is the step another contractor called a big win. [V:aVv1Rr-50qM]
5. Commercial dashboard signal: when expenses are well along but nothing has been invoiced (an example: $400,000 bid, $292,500 estimated expenses, about 30% spent), it is time to invoice or submit a pay application. [V:-PkTdah2_UY]
6. Service agreements: open the agreement's **Profitability** tab for Budget vs. Actual and per-visit cost. [D] Link related jobs so pull-through work counts. [V:gksjZyGOyGQ]

### How to complete the TitanAdvisor job costing feature
1. Click **TitanAdvisor** in the top toolbar (rocket icon). The video found "Track profitability with job costing" under the Accounting business section, Optimization tab; or use **Customize plan** to add it. [D][V:ODcyu7YFbXg]
2. Setup: CSM configures payroll costs in job costing and payroll history persistence. You set burden rates (25% of active technicians) and material and equipment costs (75%). [V:ODcyu7YFbXg]
3. Usage: share of job invoices over $250 in the last 30 days with costed PO materials or equipment (over 50% earns 1 point, over 74% earns 3). Job costing or project costing reports run or scheduled in 30 days (over 40% earns 2 points). [V:ODcyu7YFbXg]
4. You cannot earn usage points until all setup checkpoints are done, and usage points are rolling, so they can drop. [D]

### How to use the numbers to price and coach
1. Each month run the Job Costing Summary by business unit and job type. Compare Jobs Gross Margin % to your own targets. [D]
2. Separate install from service; targets and labor and material percentages differ. [V:Z_OL8CqATHY]
3. If total gross margin falls (62% into the 50s in one example), check material, equipment and labor percentages and adjust dynamic pricing. [V:1ELbzK7S9Dk]
4. Link materials even to fixed-price specials so you see their real margin. One company found $105 of materials on a $99 tune-up. [V:2TWyvYhioT8]
5. Spot-check odd jobs: priced at $10,000 with $8,000 spent leaves $2,000, or 20%, which prompted "something is wrong". [V:sqY1i91aR_k]
6. Compare PO price with bill price to catch supplier increases and tell sales. [V:1ELbzK7S9Dk]
7. Coach discounting: set margin rules, then show margin to the technicians who sell. [D]
8. Daily option: one operator keeps a spreadsheet of revenue, inventory returns, the job costing report and the timesheet summary report by division. [V:aISk3pkqgtM]

## Best practices and benchmarks

- **Staged path (consultant, 2025):** generic materials, then burdened labor, then linked materials with dynamic pricing, then POs and receiving, then inventory last. Inventory needs an owner and a cost case; he suggested weighing a 1 to 2 point margin gain against its cost. [V:1ELbzK7S9Dk]
- **Technicians must record materials.** Start with paper slips keyed by the office if needed, then mobile, then barcode scanning. [V:1ELbzK7S9Dk]
- **Material cost benchmark:** 18 to 20% of sales for service work (one consultant, 2025). [V:1ELbzK7S9Dk]
- **HVAC group benchmarks (2024):** gross margin about 55% (50% in fierce markets) and about 15% net. [V:Mh7IYO1xIws]
- **Roofing owner (2024):** with 40% gross profit and a 20% net goal, overhead must be 20% or less. [V:0jDplJd7Qwg]
- **Compare like for like:** use industry numbers only when measured the same way; otherwise compare to your history (a fractional CFO, 2025). [V:Z_OL8CqATHY]
- **Profit over volume (2025):** chasing volume leaves you exposed; find your most profitable jobs, teams and equipment. [V:TBVi_Ipd6EQ][V:ucdivATkjPU] A roofing owner learned top revenue sellers had the lowest gross profit. [V:6X8BEGUlvTY]
- **Price from cost:** work out the price you need to be profitable and do not let a low-ball competitor set it. [V:unE66Io4CZY] Price for where you are growing to. [V:ecPZtZ7tCvU]
- **Commercial (vendor claims, 2025):** industry project margin at or below 19% versus a target near 25%; poorly managed change orders can cost up to 10 points. [V:dLjnhjQ-SLo]
- **Real-time habits:** log time as work happens; check budget versus actual weekly. [V:tUNfq8aTPBI][V:Ivhi10SPnl4]
- **Match bill, PO and receipt** before paying. [V:Rx7LIm3sekQ] Keep all job expenses in ServiceTitan; PO is committed, invoice is actual. [V:8DBuA93wsW8]
- **Use vendor competition:** ask suppliers to match each other on common materials. [V:zz7Dde6Gtz8]
- **Review on a calendar:** margins monthly, prices at least quarterly. [V:1ELbzK7S9Dk]

## Troubleshooting and gotchas

| Symptom | Likely cause and fix |
| --- | --- |
| Labor shows $0.00 | Technician has no hourly rate, or payroll costs are not configured. [D] |
| Burden missing for some technicians | Not in payroll then; update payroll for the period; Pay Type **Both**. [D] |
| Payroll counted twice | Burden includes pay while payroll is already in job costing. Use overhead only. [D] |
| Timesheet edit not reflected | **Payroll Approval > Update now**. [D] |
| Revenue too low | Price book item not on an income GL account. Check the **Invoice Item Detail with Pricebook Information** report. [D] |
| Costs inflated | PO items copied to the invoice, or estimate cost carryover. [D][V:kmnc_PO3gRc] |
| Payroll adjustment missing | Invoice already posted and exported. [D] |
| Adjustment-invoice materials missing from export | Use Job Costing Summary drilldown on **Materials + Equipment + PO Costs**. [D] |
| Committed costs missing | Support enables it on legacy accounts; GL-Based accounts differ. [D] |
| Price book cost stale | Auto bill creation hides the **Update Pricebook** toggle. [D] |
| Percentages odd | Cost % uses sold estimates; margin % uses revenue. [D] |

Also:
- Estimates with an estimated labor cost are not real job costing in residential: it is manual and does not touch payroll. [V:PRk6Fzy8XiQ]
- Job costing is only as good as the data: a price book that links materials to services makes it possible. [V:2TWyvYhioT8]
- On GL-Based Costing accounts, non-inventory materials produce cost only when tied to a PO with a receipt or bill. [D]
- If you sell on invoices with no estimate, close rate and job costing both suffer; one operator showed $800,000 revenue with $0 in sales. [V:52ClMI17fsg]

## Changed over time

- **2020:** job costing tool added labor hours and gross profit percent; "Profit" renamed "gross margin" (October 2020); job costing columns added to the jobs template; unit costs allowed up to 10 decimals. [V:I28LKNdZV2w][V:JEhOCN_zjnw][V:0UEKi-TpToE]
- **2021:** viewing job costing needed both view-job-costing and show-cost-details permissions; today the permissions are **View Job Costing** and **View labor costing details**. [V:nfusi-Pww9A][D] Weighted average costing arrived (December); items added to a PO could auto-add to the invoice at $0. [V:JnFIPNIZUW0][V:jccivtOJjYw]
- **2022:** copying invoice items to a PO zeroes invoice item costs. [V:B1kBdEw4VY4]
- **2023:** liability GL accounts stopped counting as revenue (April); burden uses paid working time from payroll (October). [V:cr5Nyopm2Qg][V:Mot6AO6VfYw]
- **2024:** a Costing permission arrived (January); Price Book Pro item choice on mobile (May). [V:ZTVZWwrtRFw][V:csYrd3YGfCI]
- **2025:** Other Direct Costs in early access (March). [V:rb-bY-THR3k]
- **2026 margin control:** January: alerts only; August: hard minimum plus warning threshold with rules by role, business unit and job type; November: technician gross margin display. [V:xsi1AAMZJVI][V:r2sr0yiFqAA][V:rUTlUMUFJa8]
- **2026 other:** **Exclude Estimated Cost from Invoice** (July); BVA forecasting (June); Ramp card purchases in job costing while the job is open (October). [V:kmnc_PO3gRc][V:Krz6VS0Y8-o][V:BGaWU9Tg7YY]
- **Older screens:** the Legacy Job Costing Report is replaced by Job Costing Summary; GL-Based Costing replaces the job costing flyouts with Job Financials. [D]
- **TitanAdvisor points** change: one 2025 video says dynamic pricing points no longer apply as of January 2026. [V:uhS2OYmqp5c]

## Variants by business type

- **Residential service and replacement:** Sales Margin Control and technician gross margin display are aimed here. [D]
- **Commercial service:** Budget vs Actual on service agreements, Other Direct Costs, GL-Based Costing. [D]
- **Commercial and residential construction:** Project Job Costing template, Budget vs Actual, forecasting, cost codes and phases, Applications for Payment. [D][V:nEFGOzx-4u0]
- **Roofing:** margin rules by job type; insurance jobs can be No Limit. [D] One contractor tracked labor and vehicle arrival times in one system. [V:bWklfV-B0TE]
- **GL-Based Costing (gated):** Job Financials replaces the flyout; needs **View Job Financials** and related permissions. [D]

## Related guides

pricebook-pricing, inventory-purchasing, payroll-timekeeping, reporting-kpis, titan-advisor, accounting-integrations, estimates-proposals, commercial-construction, roofing-exteriors, memberships-agreements, field-mobile-app

## Official docs

- Run the Job Costing tool - https://help.servicetitan.com/docs/run-the-job-costing-tool.md
- Calculate technician burden rates - https://help.servicetitan.com/docs/calculate-technician-burden-rates.md
- Run job costing reports - https://help.servicetitan.com/docs/run-job-costing-reports.md
- Job Costing Summary report - https://help.servicetitan.com/docs/job-costing-summary-report.md
- Project Job Costing report template - https://help.servicetitan.com/docs/project-job-costing-report-template.md
- Job Costing Legacy Report - https://help.servicetitan.com/docs/legacy-job-costing-report-guide.md
- Dispatch time in job costing - https://help.servicetitan.com/docs/how-technician-dispatch-time-calculated-in-job-costing.md
- Committed costs not showing - https://help.servicetitan.com/docs/enable-committed-costs-in-job-costing.md
- Job costing report shows incorrect costs or revenue - https://help.servicetitan.com/docs/resolve-gl-account-discrepancies-in-job-costing-reports.md
- Job costing still wrong after editing a timesheet - https://help.servicetitan.com/docs/how-to-fix-job-costing-issues-when-timesheets-are-edited.md
- Labor burden not reporting accurately - https://help.servicetitan.com/commercial/docs/labor-burden-not-reporting-accurately-in-job-costing.md
- Materials missing from a job costing export - https://help.servicetitan.com/docs/unable-to-download-materials-when-exporting-job-costing.md
- Syncing POs with rate sheets pop-up - https://help.servicetitan.com/docs/pop-up-message-syncing-pos-with-rate-sheets-mean.md
- Use Other Direct Costs in pricebook - https://help.servicetitan.com/docs/use-other-direct-costs-in-pricebook.md
- Add materials to your pricebook - https://help.servicetitan.com/docs/add-materials-to-pricebook.md
- Use generic materials to record miscellaneous costs - https://help.servicetitan.com/docs/use-generic-materials-to-record-miscellaneous-costs.md
- Material cost doesn't update from a PO receipt bill - https://help.servicetitan.com/docs/update-cost-of-materials-when-creating-bill-from-po-receipt.md
- Set an inventory costing method - https://help.servicetitan.com/docs/set-an-inventory-costing-method.md
- Deduct job costs from a technician's commissionable base - https://help.servicetitan.com/docs/deduct-job-costs.md
- Manage double costing from chargeable materials - https://help.servicetitan.com/docs/manage-double-costing-from-chargeable-materials.md
- Set up and use Sales Margin Control - https://help.servicetitan.com/docs/set-up-and-use-sales-margin-control.md
- Margin Granular Rules (Release Hub) - https://help.servicetitan.com/release-hub/docs/protect-job-profitability-with-margin-granular-rules-block-underpriced-estimates.md
- Margin Enforcement, first version (Release Hub) - https://help.servicetitan.com/release-hub/docs/enforce-minimum-margins-margin-enforcement-feature-protect-profitability.md
- Gross margin in the Field Mobile App (Release Hub) - https://help.servicetitan.com/release-hub/docs/see-an-estimate-s-gross-margin-percentage-in-the-field-mobile-app.md
- View material and equipment cost in the Field Mobile App - https://help.servicetitan.com/docs/view-material-and-equipment-cost-and-price-details-in-fma.md
- Understand Budget vs Actual - https://help.servicetitan.com/docs/understand-budget-vs-actual.md
- Understand GL-Based Costing for external accounting platforms - https://help.servicetitan.com/docs/understand-gl-based-costing-for-external-accounting-platforms.md
- Report on service agreement profitability - https://help.servicetitan.com/docs/report-on-service-agreement-profitability.md
- TitanAdvisor scoring and stages - https://help.servicetitan.com/docs/titanadvisor-scoring-and-stages-1.md
- TitanAdvisor administrator overview - https://help.servicetitan.com/docs/titanadvisor-administrator-overview-1.md

## Sources

- ODcyu7YFbXg | 2026-01-12 | TAD Tune-Up: job costing reports
- 1ELbzK7S9Dk | 2025-08-07 | Job Costing Masterclass
- rb-bY-THR3k | 2025-03-23 | Other Direct Costs
- -PkTdah2_UY | 2026-08-21 | Commercial job costing dashboard
- 8DBuA93wsW8 | 2026-03-09 | Accounts Payable and job costing
- aVv1Rr-50qM | 2026-10-26 | Cost codes in construction
- bWklfV-B0TE | 2026-03-11 | Roofing job costing clip
- gksjZyGOyGQ | 2026-04-23 | Service Agreements 101
- TBVi_Ipd6EQ | 2025-12-16 | HARDI profit insights
- ucdivATkjPU | 2025-12-16 | Volume to value
- unE66Io4CZY | 2025-08-28 | Price commercial services
- dLjnhjQ-SLo | 2025-09-29 | Commercial keynote
- 0jDplJd7Qwg | 2024-10-08 | Roofing founder podcast
- ecPZtZ7tCvU | 2025-10-21 | Pantheon 2025 pricing
- aISk3pkqgtM | 2026-01-08 | Daily gross margin routine
- Ivhi10SPnl4 | 2026-08-10 | Full backlogs lose money
- tUNfq8aTPBI | 2026-07-31 | Real-time project data
- Rx7LIm3sekQ | 2026-05-10 | Vendor overcharges
- xsi1AAMZJVI | 2026-01-08 | Release 76
- r2sr0yiFqAA | 2026-08-31 | Release 80
- rUTlUMUFJa8 | 2026-11-25 | Release 83
- kmnc_PO3gRc | 2026-07-27 | Release 79
- BGaWU9Tg7YY | 2026-10-27 | Release 82
- Krz6VS0Y8-o | 2026-06-24 | Release 78
- PRk6Fzy8XiQ | 2024-07-10 | Release 70
- ZTVZWwrtRFw | 2024-01-10 | Release 68
- Mot6AO6VfYw | 2023-10-05 | Release 67
- cr5Nyopm2Qg | 2023-04-18 | Release 65
- B1kBdEw4VY4 | 2022-06-14 | Release 60
- JnFIPNIZUW0 | 2021-12-14 | Release 57
- jccivtOJjYw | 2021-08-13 | ST-54
- nfusi-Pww9A | 2021-06-24 | ST-53
- JEhOCN_zjnw | 2020-10-14 | ST-48
- 0UEKi-TpToE | 2020-09-22 | ST-47
- I28LKNdZV2w | 2020-08-19 | ST-46
- csYrd3YGfCI | 2024-05-06 | Mobile features, Price Book Pro choice
- ZV9dC1F61-M | 2022-05-26 | Update price book from bills
- 2TWyvYhioT8 | 2025-12-11 | Dynamic and client-specific pricing
- uhS2OYmqp5c | 2025-09-22 | Dynamic pricing TAD Tune-Up
- sqY1i91aR_k | 2026-02-19 | Accounts Payable
- nEFGOzx-4u0 | 2026-03-26 | Construction workflows
- 52ClMI17fsg | 2026-05-21 | ServiceTitan vocabulary
- Z_OL8CqATHY | 2025-12-30 | Fractional CFO blueprint
- Mh7IYO1xIws | 2024-12-03 | KPI tracking
- 6X8BEGUlvTY | 2026-09-21 | Roofing gross profit
- zz7Dde6Gtz8 | 2025-11-14 | Vendor pricing negotiation

## Unverified or conflicting items

- **TitanAdvisor points:** the January 2026 video says four setup pieces at "2 points each (4 total)", which does not add up. The thresholds are a snapshot, and no help article lists this feature's checkpoints. Check your TitanAdvisor screen. [V:ODcyu7YFbXg][V:uhS2OYmqp5c]
- **Payroll history persistence:** no standalone help article. Official troubleshooting only refers to "persisted payroll data" and per-period updates. Who enables it (Support or CSM) is stated both ways. [D][V:ODcyu7YFbXg]
- **Margin control:** January 2026 is alert-only, August 2026 blocks. Industry scope also differs between articles. Check **Settings > Estimates** to see which version you have. [D][V:xsi1AAMZJVI][V:r2sr0yiFqAA]
- **Weighted average costing:** a 2021 video says it hides material cost from technicians; current help does not say. [V:JnFIPNIZUW0][D]
- **Other Direct Costs:** early access in both sources; general availability not confirmed. [D][V:rb-bY-THR3k]
- **Benchmarks** (18 to 20%, 55% and 15%, 40% and 20%, 62%) are single speakers' views, not ServiceTitan data. [V:1ELbzK7S9Dk][V:Mh7IYO1xIws][V:0jDplJd7Qwg]
- **Accounts Payable "core, no extra cost":** from a podcast, not checked in help. [V:sqY1i91aR_k]
- **Commercial dashboard** screens in the 2026 clips were described, not seen. [V:-PkTdah2_UY][V:tUNfq8aTPBI]
- **Report availability by package:** official says Starter and Essentials use built-in reports; whether Job Costing Summary is on every package was not confirmed. [D]
