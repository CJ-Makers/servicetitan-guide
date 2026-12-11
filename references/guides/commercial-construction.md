---
topic: commercial-construction
title: Commercial service and construction workflows
last_verified: 2026-12-10
newest_video_source: 2026-11-25
help_articles_checked: 42
---
# Commercial service and construction workflows

## Quick answers

1. **What is a Not-to-Exceed (NTE) limit and how do I turn it on?** It is the most you can bill on a work order without the customer's approval. ServiceTitan now has a real NTE field with a spend card and alerts. It is in Private Preview: ask your Customer Success Manager (CSM) and Technical Support to enable it. See "How to set up NTE limits". [D][V:rUTlUMUFJa8]
2. **My CMMS work order has an NTE in it. Does ServiceTitan copy it into the NTE field?** No. NTE text from ServiceChannel or other CMMS work orders lands in the job summary only, and the ServiceChannel preference sends it to a job custom field instead. Enter the limit yourself or set a customer or location default. See "How to receive CMMS work orders". [D]
3. **How do CMMS work orders get into ServiceTitan?** ServiceChannel through its own integration; other CMMS and EAM platforms through the Makini work order integration. Both arrive as bookings. See "How to receive CMMS work orders". [D]
4. **Why does my screen say Work Order, Customer and Items & Pricing?** A commercial wording setting (Settings > Your Account > Company Profile). It changes labels only, not data. See "How to switch on commercial wording". [D]
5. **How do I set up a property management company with many tenant sites?** Make the property manager the customer, put each site under it as a location, and set the Bill To per job. See "How to set up multi-site and Bill To billing". [D]
6. **How do I bill someone else for a job already created?** Edit **Bill To** on the job or project. You cannot change it after a payment is applied or in a closed accounting period. See "How to change the Bill To". [D]
7. **How do I split one invoice between owner and tenant?** Enable Multi-Party Billing, assign a Tenant on the location, then move invoice items to an adjustment invoice. See "How to split an invoice". [D]
8. **Membership or service agreement?** Memberships are the residential product; service agreements are for commercial sites with equipment, custom visits, NTE and SLA fields. See "How to build visit templates and agreements". [D]
9. **When does a job become a project?** Permit, multiple days, multiple trades, more than one invoice, or any need for budget versus actual. See "How to decide job versus project and create a project". [D][V:mJZrcY43vs0]
10. **How do I see budget versus actual?** On the project, **Financials > Budget vs Actual**. It fills when you sell an estimate on the project, so build and sell the estimate first. See "How to build the budget". [D]
11. **How do I run progress billing?** Set up retainage first (before the second application), then **Actions > Add Application for Payment** on the project and work the Continuation Sheet. See "How to bill progress". [D]
12. **How do I handle a scope change?** Never edit the sold estimate. Add a new estimate on the project and mark it as a change order when sold. See "How to handle change orders, RFIs and change order requests". [D]
13. **How is the money accounted for?** Pick Percentage of Completion in Project Settings to get the WIP reports, then book over and under billing with journal entries in your accounting system each month. See "How to close the month on WIP projects". [D]
14. **What do technicians see in the field?** An NTE card with a request-increase button, daily logs on projects, and service agreement visit workflows in the Field Mobile App. See "Field workflows". [D]

## Contents

- What this covers and who it is for
- Before you start
- Step-by-step procedures
  - Commercial service: NTE limits, CMMS work orders, work orders, wording, customer hierarchy, Bill To, multi-party billing, client-specific pricing, service agreements and visit templates
  - Construction and projects: job versus project, bids and estimates, budget setup, budget versus actual and forecasting, progress billing, change orders and RFIs, WIP and month-end, dashboards
  - Field workflows
- Best practices and benchmarks; Troubleshooting; Changed over time; Variants (residential versus commercial)
- Related guides, Official docs, Sources, Unverified items

## What this covers and who it is for

This guide covers commercial service (work orders from facility customers and CMMS platforms, NTE limits, bill-to and multi-site customers, service agreements) and construction work (projects, bids, budget versus actual, progress billing, change orders, WIP accounting), plus the technician side and how all of it differs from residential. [D]

It is written for owners, office managers, project managers and accountants at Commercial Service and Replacement, Commercial Construction and Residential Construction companies. Many of these features need **account configuration**, which means asking Technical Support or your CSM. NTE limits are in Private Preview. [D] Project management and Budget vs Actual are described as available only in certain packages. [D] The Pantheon 2026 keynote described "Max for commercial" as the foundation workflows plus the advanced capabilities (formerly the Pro products) plus an agent automation layer, with limited registration. [V:fK27rsLog38]

## Before you start

- **NTE permissions** (Settings > People > Employees or Role Permissions, in the Job Booking & Dispatching > Jobs section): **View NTE**, **Edit NTE**, **View NTE Settings**. When NTE is added, roles with View job get View NTE and roles with Edit job get Edit NTE. [D]
- **Technician NTE permissions** in the Field Mobile App: **Request NTE Increase** and **View NTE Dollar Amounts**. The app needs release 26.0. [D][V:rUTlUMUFJa8]
- **Service agreements:** the **Create/Edit Service Agreements** permission. [D]
- **Client-specific pricing permissions:** Create / Edit Pricing Rate, View Pricing Rates, Edit Customer & Location Rate Sheets, Edit Invoice/Estimate/Project Rate Sheets, Calculate Prices. [D]
- **Cost codes:** the permissions *View and edit Cost Codes settings* and *View and edit an individual Project Cost Codes settings* (Owners and Admins have them). [D]
- **Construction hygiene before the first project** (Settings > Operations > Project Settings and related): use a separate business unit for construction; set revenue recognition to Percentage of Completion; give technicians hourly rates as well as burden rates; make a job type for each phase; keep cost and revenue on separate items. [D]
- **Data to have ready:** a list of customers and sites with their NTE amounts and who to call to approve overruns; the retainage percentage in each contract; a Retainage Receivable account in your accounting system; your phase and cost code list (decide it on a whiteboard first). [D][V:nEFGOzx-4u0]
- **Roles who approve overruns** need Edit NTE and should keep NTE notifications on. [D]

## Step-by-step procedures

### How to set up NTE limits (commercial service)
1. Ask your CSM and Technical Support to enable NTE limits and any prerequisites (Private Preview). [D]
2. Go to **Settings > People > Employees** or **Role Permissions**, click **Edit**, and in *Job Booking & Dispatching > Jobs* choose View NTE, Edit NTE and View NTE Settings. Click **Save Changes**. [D]
3. Add escalation contacts to the customer and location records first. NTE escalation contacts can only use phone numbers or emails already on the record. [D]
4. Set defaults on one record: open the customer or location, click **Edit**, and in *Payment Details > Not-to-Exceed Limit* choose **Dollar amount**, enter the limit and pick *External Escalation Contacts*. **Save**. [D]
5. For many customers use **Settings > Operations > Not-to-Exceed Limit Settings**: search by name or choose **Missing NTE limit**; turn on **Edit Mode** to edit rows inline; or click **Bulk Edit**, select rows, **Continue**, set values and **Apply** (up to 1,000 customers and 1,000 locations per update). [D]
6. To load from a spreadsheet, click **Export**, edit the .csv, then **Import > Review Changes > Import**. A blank customer row means no limit, a blank location row uses its customer's limit, and the word None gives a location no limit. [D]
7. Book work as usual. In *Job Details > Not-to-Exceed Limit* choose **Dollar amount** (it is pre-filled from the location default, then the customer default), pick escalation contacts, and click **Book Job**. [D]

What you should see: the job shows a *Not-to-Exceed Limit* card with the limit, a progress bar, percent used and spend. The bar turns yellow at 75% and red at 90%, and shows Limit Reached or Limit Exceeded at 100%. Dispatchers see the same data in the Dispatch Board flyout and hover. [D] Current spend is invoice items plus labor so far plus tax; labor is the billable value of technician time on your rate sheet and is not counted twice. [D]

Tips: a location default overrides its customer's default; changing a customer default asks whether to apply it to locations that already have their own. A service agreement's NTE field is only text added to the job summary and never fills the job's NTE. NTE values already typed in summaries, tags or custom fields are not moved. [D]

### How to review and approve NTE increases (office)
1. Watch for the banner at the top of any job record or *Review Pending* on the card. [D]
2. Click **Review**, then read the requester, current spend, reason and notes. [D]
3. Choose **Approve with new limit** (must be higher than the current limit) or **Deny the request** (a denial reason is required and the technician sees it). Click **Approve** or **Deny Request**. [D]
4. To edit the limit yourself, click **Edit** on the job and use *Payment Details*. Raising the limit on an in-progress job asks for a reason; you cannot change the limit while a request waits for review. [D]
5. To log a request for a technician who phoned in, click the pencil on the card, enter the *New NTE Limit Dollar Amount* and a *Reason*, then **Save and Update**. Someone still has to approve it. [D]
6. Control alerts in **Settings > Communications > My Notifications**. NTE alerts are on by default for Web and Email and go to profiles with Edit NTE; the Mobile toggle does not apply. [D] The office is alerted at 75, 90 and 100%. [D][V:rUTlUMUFJa8]

If the full-page Edit Job screen opens instead of a flyout, ask your CSM to enable the Edit Job flyout; it is required for editing NTE. [D]

### How to receive CMMS work orders (ServiceChannel and others)
**ServiceChannel**
1. Have a ServiceChannel administrator create a dedicated ServiceTitan API user and an API client key and secret. [D]
2. In ServiceTitan go to **Settings > Integrations > Marketing Integrations**, select the **ServiceChannel** card and click **Configure**. You need an Administrator or Owner role to accept the API Data Authorization. Complete Step 1 (agree), Step 2 (API access with your ServiceChannel credentials) and Step 3 (review settings). [D]
3. Keep the auto-created *ServiceChannel* campaign active. If it is deactivated, work orders stop syncing. [D]
4. Accept or decline work orders from the ServiceTitan Booking screen or Dispatch Board, and convert bookings to jobs. After the first conversion for a subscriber and location pair, later work orders for that pair can arrive as jobs. [D]

What syncs: status updates, technician check-in and check-out, notes (under five minutes), attachments (once, after the job is marked done) and invoice status (hourly). [D]

**Other CMMS or EAM platforms (Makini)**
1. Go to **Settings > Integrations > Marketing Integrations**, find your customer's platform under *Work Orders* and click **Configure**. [D]
2. Step 1: **Connect** and sign in. Step 2: **Enable API Access**, select *Computerized Maintenance Management System (CMMS) Integrations by Makini*, and accept the API Data Authorization (Administrator or Owner). Step 3: **Review** settings. [D]
3. In the review step choose note sync (One-Way, Two-Way or Off), the invoice-sync trigger (Exported or Sent) and customer and location matching by Name or Address. Set a default repair code if the platform requires one at check-out. [D]

Only work orders created after the integration is active sync. Quote management for work orders over the NTE is not supported. [D] Each CMMS account connects to one ServiceTitan account. [D]

### How to create a work order manually
1. On the *Call Booking* screen answer the call, or click **Manual work order** if the request came by email or in person, and find the customer. [D]
2. Check for an existing lead; if none, enter the details in the *Overview* section and click **Create work order**. [D]
3. To repeat multi-day work use **Work Order Actions > Duplicate Work Order** (account configuration needed). [D]

Notes: you cannot create work orders from the Dispatch Board. A sales visit is a work order with one appointment; the installs that result are separate work orders inside a project. For clean daily accounting, create one work order per day and complete it that day. [D] To attach equipment, turn on *Attach Equipment to Work Order* in **Settings > Operations > Work Order Creation**. [D]

### How to switch on commercial wording
1. Go to **Settings > Your Account > Company Profile**. [D]
2. Click **Edit** next to **Business Focus** and choose **Commercial Service** (add others if you do that work); add every trade under **Trade**; under **Terminology & Navigation** choose **Commercial** and check the menu preview. Save each. [D]
3. Technicians choose their own wording in the Field Mobile App under **Menu > Settings**. [D]

This changes labels and menus only, for the whole account: Pricebook becomes Items & Pricing, Homeowner becomes Customer, Inventory becomes Procurement. Data and steps do not change. It is in Private Preview. [D]

### How to set up multi-site and Bill To billing
1. Create the property management company as the **Customer** and add each tenant site as a **Location** under it. This gives one place to see every location, job, invoice, recurring service and piece of equipment. [D]
2. If the customer record is wrongly residential, open it, click **Edit**, and in *Customer Type* click **Commercial**. [D]
3. If the property manager pays, mark them as Bill To. If tenants pay, set a different Bill To per job or location. When a tenant leaves, update the Bill To; service history stays with the location. [D]
4. Use **Collect Payments** in Accounting to apply one payment across many invoices, and statements or the Customer Portal for the property manager. [D]

Gotcha: two jobs open at one location need manual clock-in and clock-out on each job. [D]

### How to change the Bill To
1. On a job, find **Bill To**, click **Edit**, select the customer and **Save**. On a project, use *Project Details > Bill To > Edit*. [D]
2. If a payment is applied, unapply it first (you cannot reapply the original payment because the Bill To no longer matches). The accounting period must be open. [D]
3. If the invoice is already exported, create an adjustment invoice that reverses the tasks as negative quantities with positive unit prices and reverses payments, then either rebook a new job with the right Bill To or add a second adjustment invoice with the right Bill To. [D]

### How to split an invoice (multi-party billing and property management billing)
1. **Settings > Invoicing > Configurable Billing**, then turn on **Enable Multi-Party Billing** (admin; account configuration needed). [D]
2. On the location click **More > Edit Location** and set the **Tenant** (one tenant per location). Save. [D]
3. On the invoice select the items, click **Move invoice items**, and choose a new or existing adjustment invoice. The tenant becomes its Bill To. [D]
4. For invoices that always go to a property owner without changing the job's customer, turn on **Enable Property Management Billing** in the same screen and set the **Property Owner** on each location. The Bill To updates when the job completes and can still be edited by hand. A yellow icon means the Bill To differs from the job customer. [D]

### How to price time-and-materials work with client-specific pricing
1. Set the five pricing permissions above. [D]
2. Create one labor service per labor rate in the pricebook (**Add Service**, tick **Labor Service**, leave **Price** empty). [D]
3. Create labor types at **Settings > People > Payroll > Labor Types > Create Labor Type** and link each to a labor service. [D]
4. Build the rate sheet rules (markups or discounts, exceptions, labor rates) and assign it to a customer, location, estimate, invoice or project. [D] A 2022 walkthrough described a sliding-scale markup by cost band, billing in 15- or 30-minute increments that always round up, optional drive time, and an included first hour on a service fee. [V:znVEgcJ6NzM]

Client-specific pricing overrides Dynamic Pricing. [D] Residential flat-rate shops should stay on Dynamic Pricing. [V:znVEgcJ6NzM]

### How to build visit templates and agreements (commercial service agreements)
1. Go to **Settings > Operations > Service Agreement Templates > Visit Templates** tab and click **Add New Template** (account configuration needed). [D]
2. Fill in Visit Name, Visit Recurrence (Repeat or Do not repeat), visit window, Job Type, Business Unit, priority, arrival window, preferred technician, cost estimates (labor hours, labor cost per hour, material cost), services, materials, covered equipment and a task summary. **Save**. [D]
3. Edits affect only new agreements, and templates can only be deactivated, not deleted. [D]
4. To auto-create visits, edit the service agreement template at **Settings > Operations > Service Agreement Templates** and pick active **Visit Templates**. You can also click **Add Visit** in the *Scope of Work* step. [D][V:rUTlUMUFJa8]
5. Create the agreement from the customer or location record (**Create Agreement**), complete Step 1 (name, template, business unit, optional account manager, sold by, tags, document design, summary) and continue through the steps. [D]
6. After activation you can change duration, billing schedule, covered locations and Bill To without rebuilding: open the agreement, **More > Edit Duration and Billing Schedule**, or **Locations > Add Locations**. Changes are audit-logged. [D][V:Krz6VS0Y8-o]

How agreements differ: they can carry an Account Manager, an NTE text and an SLA note that copy to the job summary on every visit; price from labor and material cost; be tied to chosen locations; and track budget versus actual. Memberships cannot. [D] Estimate each visit's labor and material so the **Profitability** tab works, and book repairs found on a visit as separate jobs. [V:DCiGo_VPlkQ] Link related jobs so pull-through work counts toward profitability. [V:gksjZyGOyGQ] Full agreement setup, deferred revenue and billing are in the memberships-agreements guide.

### How to decide job versus project and create a project
1. Use a plain job for same-day work. Use a project when there is a permit, multiple days, visits or trades, more than one invoice (such as progress billing), different job types per phase (Rough In, Trim, Finish), or you want budget versus actual. [D][V:mJZrcY43vs0]
2. Create the project before booking jobs. From a customer record: **Projects > Create Project**, pick the location, **Next**, name it. From a location record use **Create Project**. From a sold estimate use **Actions > Add to Project > Create a new project**. From a job use **Job Actions > Create project**. [D]
3. Book further jobs from the project page, not from the sold estimate, to avoid double costing. [D]
4. Add sub-statuses at **Settings > Operations > Project Statuses > Add Substatus**. Default statuses are fixed; sub-statuses are yours. [D][V:PLlpxMVViTI]
5. Choose a project management setup: *core* (low effort: budgeted and actual contract value plus Labor, Materials, Equipment) or *phased* (intermediate: budget by phase such as Rough-in, Trim-out, Start-up, and supports progress billing). Both can run in one account. [D]

A standard project holds related jobs; a *project management project* adds Budget vs Actual, retainage, continuation sheets and scheduled values. To check you have it, look for the *Budget vs Actual* table in **Financials**, or the Project Settings and Application for Payment settings pages. [D]

### How to build bids and estimates
1. For a site visit first, schedule a sales job and use **Job Actions > Add an Estimate**; otherwise open the location and use **Opportunities and Estimates > Build Estimate**. [D]
2. Choose the method. A **line item estimate** uses exact pricebook services, materials and equipment (equipment change-outs, short projects, track homes). A **rough project estimate** uses generic summary tasks for revenue and cost (large or long contracts). A **lump-sum bid** uses one generic pricebook task with the bid in *Unit Price* plus a project label for the total. [D]
3. Keep revenue and cost on separate items. If you bill with Application for Payment, do not put chargeable materials on the sold estimate; hold that revenue on service tasks. [D]
4. Reuse work: **Actions > Export as Template** (XLSX), clear Column A, then **Actions > Import from Template** on a new estimate. Labels use semicolons for hierarchy; prices and costs allow two decimals. [D]
5. Click **Sold / Convert** and choose the seller. Only sold estimates, including change orders, feed the budget. [D]

### How to build the budget (project labels or budget codes)
**Budget codes (cost codes, cost types, phases)**
1. Go to **Settings > Operations > Cost Codes**. Cost Code and Cost Type are required; Phase is off until enabled on the **Budget Code** tab. Drag segments to set order. Existing projects do not change. [D]
2. Add codes by hand (**Create Segment**, **Create Cost Code**) or **Download Template**, fill it, **Import**. Child cost codes are one level deep and named "Parent code-Child code" in the import. Codes and descriptions must be unique. [D]
3. Give every cost type a Cost Category: None, Material, Labor, Equipment, Subcontract, Overhead or Other. [D]
4. Assign a budget code to pricebook items using the **Budget Code** dropdown. As a fallback assign a cost type to a GL account at **Settings > Accounting > General Ledger Accounts > Action > Edit**. [D]
5. On a project, edit **Project Budget Code Structure**, set codes on estimate line items (**Budget Code** column) and on jobs (**Edit Job**). In **Project Plan**, **Import from budget** brings in labor-based codes and optionally labor lines as tasks. [D]

A plumbing contractor's structure: phase (rough-in, top-out), then cost code (water, vent, gas lines), then cost type (labor, material, subcontractor). Phases can be project-specific for a multi-building contract. Design it around what you want to report and start with labor and material if needed. [V:nEFGOzx-4u0]

**Project labels (the earlier approach)**
1. **Settings > Operations > Project Settings > Add Label**; pick colors and drag the order that shows in Budget vs Actual. [D]
2. Under **Default Labels** set defaults for pricebook item types and technician labor. Assign labels to job types (**Settings > Operations > Job Types**) and technicians (**Settings > People > Technicians**). Anything unlabeled shows as *Uncategorized*. [D]

### How to read Budget vs Actual and forecast
1. Open the project and click **Financials**; scroll to *Budget vs Actual*. Refresh to update. [D]
2. Read the columns: Original Budget, Change Order, Costs Adjustment, Total Budget, Committed Costs (open purchase orders; account configuration), Actual, Variance, % of Budget Used, Balance to Finish. Technician actual cost is hourly rate times paid hours. [D]
3. Choose how actuals are calculated at **Settings > Accounting > Costing > Calculation Source**: Purchase Orders, Receipts (the default) or Vendor Bills. [D]
4. For a forecast click **Forecasting and Adjustments > Create Forecast**, click the edit icon on *Forecasted Cost to Complete* for each leaf row, enter dollars or a percent (negatives allowed), and **Apply**. Save as a draft or finalize; past forecasts stay in *Forecast Records*. You get Forecasted Cost at Complete, Over/Under Cost and forecasted margin. [D][V:Krz6VS0Y8-o]
5. Cost adjustments (an estimate that adds only cost) can be created from the table and accept negative amounts. [D][V:Krz6VS0Y8-o]

Example: a project has $200 of budgeted rough-in materials. A cost adjustment estimate adds a $2,000 non-chargeable, labeled material and the table shows $2,200 for that line. [D]

### How to bill progress (Application for Payment, schedule of values, retainage)
1. Confirm the contract allows progress billing and that your account is configured. A job must be part of a project. [D]
2. Set retainage first. Create a Retainage Receivable account in your accounting system, then at **Settings > Operations > Application for Payment** enter the retainage service code, name, description, GL account and payment term. [D]
3. On the project click the edit icon, turn on **Enable Retainage** and set the percentage. You cannot turn retainage on after the second application, and a project-wide method cannot be switched to item-level later. [D]
4. Click **Actions > Add Application for Payment**. On the first one choose how the *Description of Work* is built: **Use project label** or **Use estimate description** (a budget-code option exists in Private Preview). [D]
5. In the Continuation Sheet (the schedule of values) set *Period To*, *Application Date* and retainage percent. Click a row's edit icon and enter *This Period* work and *Materials Presently Stored*, by quantity or, with **Enable Edit Using Price**, by dollars. Estimate this period's work, since the application is done before the period ends. [D]
6. Use **Bulk Actions** (Bill for Remaining Balance, Bill for Remaining Balance Including Retainage, Bulk Apply). Fix rounding warnings on the **Price (USD)** tab with **Edit by Price > Adjust Price**. [D]
7. Click **Review Application for Payment** to print or email it (email text is set at **Settings > Invoicing > Email > Application for Payment**), then **Finish and Generate Invoice**. [D]
8. Generate the invoice after the customer approves. If you generate earlier, do not post or export it. You cannot delete an application, only clear its items. [D]
9. Retainage is collected when the item reaches 100% (column K), or earlier if you enable *Allow retainage to be collected without 100% work complete*. [D]

Continuation Sheet columns follow the standard form: A Item No., B Description of Work, C Scheduled Value, D Previous Application, E This Period, F Materials Presently Stored, G Total Completed and Stored, H Balance To Finish, I Retainage, J Retainage %, K Collect Retainage. [D]

A Private Preview feature recommends a billing amount from costs, labor hours and prior applications (default due date the 15th, shown five days earlier) and needs budget codes on estimate items. [D] A garage-door company used the same flow for deposits: "50% down" through an application, then billing the remainder, with a sub-status "Ready for AR" so accounting knows when to bill. [V:PLlpxMVViTI]

### How to handle change orders, RFIs and change order requests
1. Create a change order project label first. [D]
2. On the project click **Actions > Build Estimate > Create New Opportunity**, pick the business unit, **+ Build Estimate**, and build it with labels. [D]
3. When it is Sold, turn on the **Change Order** toggle on the estimate. In an Application for Payment it becomes one scheduled value named after the estimate. [D]
4. To hold an approved change order off the next billing, use **Hide on Print & Invoice** (Early Access). It still counts in Budget vs Actual. [D]
5. For RFIs use the project's **RFIs** tab and **Add RFI** (subject, due date, priority, schedule and cost impact, question). Statuses are Draft, Sent, Responded, Closed. Use **More > Create Change Order** to raise a change order request. Requests live under **Change Orders > Add COR**. These tabs appear only if the project type enables them. [D]

Example: contract $100,000; unforeseen work adds $15,000 of cost; the help article prices a $16,500 change order at "10% margin" (that is cost plus 10%; a 10% margin on price would be about $16,667). [D]

### How to close the month on WIP projects
1. In **Project Settings** choose *Percentage of Completion* revenue recognition. The other three methods (Sales Basis, Completed Contract, Cash Basis) have no WIP reporting. [D]
2. Make sure each project has a start date; a project shows on the WIP report when its completion date is blank or after the *As of* date. [D]
3. Run **Work in Progress (WIP)** or **WIP Active Projects**. Review the *Over billing* and *Under billing* columns. [D]
4. Overbilled: journal entry moving the excess from revenue to an unearned revenue or overbilling liability. Underbilled: record the extra revenue and a receivable. Do this in your accounting system, then reconcile. [D]
5. Remember that % of work completed is actual expense divided by total budgeted expense, and earned revenue is that percent times contract value. [D]

### How to see commercial and construction dashboards
1. **Dashboard > Modular Dashboard dropdown > Commercial Dashboard** shows revenue, financials, contract opportunities, marketing and technician performance. **Construction Dashboard** adds Project Information, Project Job Status Gauge, Project Labor Hours and Working Hours By Project (create a standalone construction business unit first; account configuration needed). [D]
2. **Project Portfolio > Financials** rolls up revenue, expenses and margin across projects. It needs the Journal Entry workflow configuration and a financial dashboard permission. [D]
3. Presenters in 2026 showed a commercial job costing dashboard comparing original bid and estimated expenses with spend and invoices: costs well along with nothing invoiced is the signal to bill. [V:-PkTdah2_UY] Field time appears as soon as it is logged. [V:tUNxYGVN9M]

## Field workflows (commercial technicians)

- **NTE:** open the work order, read the *Not-to-Exceed Limit* card (percentage only without View NTE Dollar Amounts), and tap **Request Increase** at about 75%. Choose a reason, hours, optional notes and equipment. At 100% pick Request Increase, Continue Past Limit or Continue with Job Closure; each choice is logged. Without permission, tap **Call Office**. Sending needs internet. [D]
- **Service agreement visits:** dispatch, arrive, add notes and media, track equipment tasks. Close out with **Close Out > Mark myself as done**, **Complete Appointment** or **Complete Work Order**. Do not complete the work order while other appointments or technicians remain. [D]
- **Daily logs:** open the work order, tap the project link, and expand **Daily Logs**. Enter Project Health (On Track, At Risk, Off Track), notes, issues, materials, equipment, safety, weather, attachments and signature. You must be online; approved logs lock. [D]
- **Time:** technicians clocking into the wrong job or forgetting to clock out were the main early issues one construction contractor named. [V:OZAwQfyfEFE]
- **Other direct costs** (Early Access): **Price Book > Other Direct Costs** keeps subcontractors, rentals and permits out of materials. [D][V:rb-bY-THR3k]
- **Crews:** the Crew Scheduling board (**Dispatch > daily dropdown > Crews**) was early access in 2025. [V:78gvl6uIZVY]

## Best practices and benchmarks

- **Roll out in layers.** One contractor's order: right project and clocking first, then cost codes on jobs, then project planning. Another did not change timekeeping, the mobile app and the construction module together, slipped go-live a couple of weeks with about 3,000 schedule lines and 60 to 70 active jobs, and advised against holiday go-lives (2026). [V:OZAwQfyfEFE][V:nEFGOzx-4u0]
- **Governance.** Name one project coordinator who changes statuses, keep sub-statuses few, use task templates, and schedule an audit (a residential contractor used a quarterly permit audit, 2026). [V:mJZrcY43vs0]
- **Build safety nets.** Status-driven billing fails when nobody moves the status, so add reports and a final-check routine up front (2026). [V:PLlpxMVViTI]
- **NTE habits.** Set defaults before booking, keep escalation contacts current, and give approvers Edit NTE. Ask for more room at 75%, not 100%. [D]
- **Live cost beats month-end.** A commercial HVAC company moved from timesheets keyed two to three weeks late to daily data and said revenue rose (2026). [V:eGibmIU6MwQ] A presenter cited an industry report that 41% of contractors have a large backlog, so margin is decided in execution (2026). [V:Ivhi10SPnl4]
- **Vendor claims from the 2025 Pantheon keynote (not independent):** industry gross margin at or below 19% versus about 25% possible; poorly managed change orders can cost up to 10 points; project managers spend about 40% of time on communication; pay applications take 200+ hours a month; three-way match clears 80 to 90% of bills. [V:dLjnhjQ-SLo] In 2026 one early adopter reported invoice prep falling from 30 to 5 minutes and payment inside 5 days. [V:fK27rsLog38]
- **Agreements.** Bill an even amount per quarter but judge profit on expected cost per visit; name agreements with detail and year so the active one is obvious (2026). [V:gksjZyGOyGQ]
- **Change management beats features.** A multi-trade controls contractor went live everywhere in mid-summer, took about a year to settle, and now starts from the top problem and presents features to department managers first (2026). [V:le6l0wwilrg] An enterprise onboarding runs about 12 to 16 weeks (2025). [V:KgWTLeX2_i4]

## Troubleshooting and gotchas

- **NTE not on the job:** CMMS amounts do not copy; set the field or the customer or location default. [D]
- **Cannot edit NTE:** the Edit Job flyout may not be enabled, a request may be pending review, or you lack Edit NTE. [D]
- **ServiceChannel "ACTION REQUIRED" note email:** the status did not advance, so update the work order in ServiceChannel. Avoid accepting or declining in ServiceChannel after integration. [D]
- **Bill To will not change:** unapply payments and open the accounting period; if exported, use adjustment invoices. [D]
- **Margins look doubled:** double costing happens when you book from a sold estimate instead of the project page, when chargeable materials are billed on an application and added through invoice closeout, and when you progress bill and add an application in the same project. [D]
- **Budget vs Actual shows Uncategorized:** items, technicians or job types lack labels or codes. [D]
- **Cannot turn on retainage:** it must be set before the second application. [D]
- **Financials tab or Review button missing:** the help center has articles for a missing Financials tab and a grayed-out Review Application for Payment button (not read here). [D]
- **Wrong customer type:** an account may classify sites as residential; switch it on the customer record. [D][V:FJU8cEZFym0]
- **Technician loses access:** completing a work order while others still work removes their access. [D]

## Changed over time

- **NTE:** before Release 83 (late 2026) the limit was text in the summary and overruns were found when invoices were rejected. Now it is a field with alerts and approvals. [D][V:rUTlUMUFJa8]
- **Service agreements:** 2023 setups copied visits one by one with limited pricing; 2026 adds recurring visits, per-visit billing, visit templates linked to agreement templates and mid-term edits instead of cancel and rebuild. [V:DCiGo_VPlkQ][V:gksjZyGOyGQ][D]
- **Cost structure:** the Cost Codes screen was called Work Breakdown Structure; project labels came earlier than budget codes. [D]
- **Forecasting** in the Budget vs Actual table arrived in 2026 (Release 78). [V:Krz6VS0Y8-o]
- **Client-specific pricing:** a 2022 walkthrough used a Pricing Builder path; current articles are titled "client specific pricing" and use Items & Pricing wording on commercial accounts. [V:znVEgcJ6NzM][D]
- **Pause, hold, appointments and projects** guidance (2022): pause for same-day trips, hold for long waits, appointments for multi-day jobs, projects to group jobs. [V:Myuc6Bz3Xu8]
- **Project business units and tasks** were added in 2023. [V:Mot6AO6VfYw]

## Variants by business type

- **Residential service:** memberships, flat-rate Dynamic Pricing, field-sold, same-day jobs. Residential contractors can still use projects for permits and multi-stage installs. [D][V:mJZrcY43vs0]
- **Commercial service:** work orders and CMMS, NTE, SLAs, service agreements with equipment and per-site visits, client-specific pricing, multiple Bill To, office-sold proposals, often pay-at-service or quarterly billing. [D][V:NAy2VJeSpK8]
- **Commercial and residential construction:** projects, Budget vs Actual, AFP, retainage (called holdback in Canada), change orders, RFIs and WIP accounting. [D]
- **Mixed shops:** a deposit in residential equals an application for payment in commercial; one account can run both. [V:PLlpxMVViTI]
- **Skills do not transfer automatically:** commercial work has specifications and rules, a different risk profile and often different hires. [V:0NDEV9isEFg][V:vYhQKgbduFo]
- **Roofing:** see roofing-exteriors.

## Related guides

memberships-agreements, job-costing-profitability, estimates-proposals, pricebook-pricing, invoicing-payments-financing, accounting-integrations, field-mobile-app, dispatch, booking-scheduling, inventory-purchasing, reporting-kpis, crm-leads-sales, integrations-api, ai-atlas-agents, setup-admin, pro-products, release-timeline, payroll-timekeeping, roofing-exteriors, product-map-and-glossary

## Official docs

- Set up and use Not-to-Exceed (NTE) limits on jobs - https://help.servicetitan.com/commercial/docs/set-up-and-use-not-to-exceed-nte-limits-on-jobs.md
- Track a work order's spending limit in the Field Mobile App - https://help.servicetitan.com/commercial/docs/track-a-work-orders-spending-limit-in-the-field-mobile-app.md
- Catch work order overruns early with NTE limits (Release Hub) - https://help.servicetitan.com/release-hub/docs/catch-work-order-overruns-early-with-not-to-exceed-nte-limits.md
- ServiceTitan integration with ServiceChannel - https://help.servicetitan.com/commercial/docs/servicetitan-integration-with-servicechannel.md
- Set up ServiceChannel Integration - https://help.servicetitan.com/commercial/docs/set-up-servicechannel-integration-1.md
- Connect and manage the Makini Work Order Integration - https://help.servicetitan.com/commercial/docs/connect-and-manage-the-makini-work-order-integration.md
- Create a work order - https://help.servicetitan.com/commercial/docs/create-a-work-order.md
- Commercial service - FAQ - https://help.servicetitan.com/commercial/docs/commercial-service-faq.md
- Commercial Personalization Platform - FAQ - https://help.servicetitan.com/commercial/docs/commercial-personalization-platform-faq.md
- Manage property management customers - https://help.servicetitan.com/commercial/docs/manage-property-management-customers.md
- Understand Multi-Party Billing - https://help.servicetitan.com/commercial/docs/understand-multi-party-billing.md
- Understand Property Management Billing - https://help.servicetitan.com/commercial/docs/understand-property-management-billing.md
- Change Bill To customer on job or project - https://help.servicetitan.com/commercial/docs/change-bill-to-customer-on-job-or-project.md
- How do I switch the customer type from Residential to Commercial? - https://help.servicetitan.com/commercial/docs/how-do-i-switch-the-customer-type-from-residential-to-commercial.md
- Client specific pricing: overview and setup - https://help.servicetitan.com/commercial/docs/client-specific-pricing-overview-and-setup.md
- Understand differences between memberships and service agreements - https://help.servicetitan.com/commercial/docs/understand-differences-between-memberships-and-service-agreements.md
- Create or edit visit templates for service agreements - https://help.servicetitan.com/commercial/docs/create-or-edit-visit-templates.md
- Add visit templates to service agreements - https://help.servicetitan.com/commercial/docs/use-visit-templates-with-service-agreements.md
- Create a service agreement step 1: Summary and design - https://help.servicetitan.com/commercial/docs/create-a-service-agreement-step-1-summary-and-design.md
- Make mid-term changes to active service agreements (Release Hub) - https://help.servicetitan.com/release-hub/docs/make-mid-term-changes-to-active-service-agreements-without-rebuilding-them.md
- Complete a Service Agreement visit in the Field Mobile App - https://help.servicetitan.com/commercial/docs/complete-a-service-agreement-visit-in-the-servicetitan-field-mobile-app.md
- Use Other Direct Costs in pricebook - https://help.servicetitan.com/commercial/docs/use-other-direct-costs-in-pricebook.md
- Commercial Dashboard Overview - https://help.servicetitan.com/commercial/docs/commercial-dashboard-overview.md
- Contracted Service Home - https://help.servicetitan.com/commercial/docs/contracted-service-service-agreements.md
- Understand differences between projects and project management projects - https://help.servicetitan.com/construction/docs/understand-differences-between-projects-and-project-management-projects.md
- Overview of project management setups and workflows - https://help.servicetitan.com/construction/docs/overview-of-project-management-setups-and-workflows.md
- End-to-end guide to project management - https://help.servicetitan.com/construction/docs/end-to-end-guide-to-project-management.md
- Create a project - https://help.servicetitan.com/construction/docs/create-a-project.md
- Set up a bid by total project - https://help.servicetitan.com/construction/docs/set-up-a-bid-by-total-project.md
- Budget Codes overview - https://help.servicetitan.com/construction/docs/budget-codes-overview.md
- Manage project financials using budget codes - https://help.servicetitan.com/construction/docs/manage-project-financials-using-budget-codes.md
- Understand Budget vs Actual - https://help.servicetitan.com/construction/docs/understand-budget-vs-actual.md
- Forecast project costs - https://help.servicetitan.com/construction/docs/forecast-project-costs.md
- Progress billing overview and setup - https://help.servicetitan.com/construction/docs/progress-billing-overview-and-setup.md
- Complete Application for Payment and Continuation Sheet - https://help.servicetitan.com/construction/docs/complete-application-for-payment-and-continuation-sheet.md
- Manage how the schedule of values appears on Applications for Payment - https://help.servicetitan.com/construction/docs/manage-how-the-schedule-of-values-appears-on-applications-for-payment.md
- View and apply Application for Payment recommendations - https://help.servicetitan.com/construction/docs/view-and-apply-application-for-payment-recommendations.md
- Set up retainage based on Application for Payment - https://help.servicetitan.com/construction/docs/set-up-retainage-based-on-application-for-payment.md
- Create a change order - https://help.servicetitan.com/construction/docs/create-a-change-order.md
- RFIs and Change Order Requests overview - https://help.servicetitan.com/construction/docs/rfis-and-change-order-requests-overview.md
- Manage month-end for work-in-progress projects - https://help.servicetitan.com/construction/docs/manage-month-end-for-work-in-progress-projects.md
- Construction dashboard project information - https://help.servicetitan.com/construction/docs/construction-dashboard-project-information.md
- Use Financials in Project Portfolio (Release Hub) - https://help.servicetitan.com/release-hub/docs/use-financials-in-project-portfolio-to-see-project-profit-at-a-glance.md
- Use daily logs in the Field Mobile App - https://help.servicetitan.com/commercial/docs/use-daily-logs-to-document-your-activity-on-projects-in-servicetitan-field-mobil.md
- Not read but useful: Work in Progress (WIP) report (https://help.servicetitan.com/construction/docs/work-in-progress-wip-report.md), Project Job Costing report template (https://help.servicetitan.com/construction/docs/project-job-costing-report-template.md), Create a progress invoice based on Application for Payment (https://help.servicetitan.com/construction/docs/create-a-progress-invoice-based-on-application-for-payment.md), Bill for retainage based on Application for Payment (https://help.servicetitan.com/construction/docs/bill-for-retainage-based-on-application-for-payment.md), Manage double counting revenue from combining progress billing with Applications for Payment (https://help.servicetitan.com/construction/docs/manage-double-counting-revenue-from-combining-progress-billing.md), Create and manage submittals (https://help.servicetitan.com/construction/docs/create-and-manage-submittals.md), End-to-end guide to Project Plan (https://help.servicetitan.com/construction/docs/project-plan-overview.md)

## Sources

- PLlpxMVViTI | 2026-03-05 | How ServiceTitan Projects revamped our workflows (commercial growth, application for payment)
- mJZrcY43vs0 | 2026-02-26 | Using Projects for permits and multi-stage jobs
- OZAwQfyfEFE | 2026-10-22 | Construction workflows: job level to project planning
- nEFGOzx-4u0 | 2026-03-26 | Construction workflows: lessons from the front lines
- rUTlUMUFJa8 | 2026-11-25 | Release 83 notes overview
- Krz6VS0Y8-o | 2026-06-24 | Release 78 notes overview
- DCiGo_VPlkQ | 2023-10-26 | Tutorial: commercial HVAC service agreements
- gksjZyGOyGQ | 2026-04-23 | Service Agreements 101
- NAy2VJeSpK8 | 2024-10-17 | Memberships vs service agreements
- znVEgcJ6NzM | 2022-10-05 | Client specific pricing for time and materials
- Myuc6Bz3Xu8 | 2022-01-05 | Hold, pause, appointments, jobs and projects
- rb-bY-THR3k | 2025-03-23 | Other Direct Costs
- 78gvl6uIZVY | 2025-08-19 | Crew Scheduling board
- dLjnhjQ-SLo | 2025-09-29 | Pantheon 2025 commercial service and construction keynote
- fK27rsLog38 | 2026-10-16 | Pantheon 2026 commercial contracting keynote
- -PkTdah2_UY | 2026-08-21 | Job costing: expensed versus billed
- tUNfq8aTPBI | 2026-07-31 | Real-time project data from the field
- Ivhi10SPnl4 | 2026-08-10 | Full backlogs still lose money
- aVv1Rr-50qM | 2026-10-26 | What to add after job costing
- eGibmIU6MwQ | 2026-04-07 | Commercial HVAC operations with real-time tech
- le6l0wwilrg | 2026-10-20 | Running service calls to million-dollar projects
- FJU8cEZFym0 | 2025-11-13 | CSM relationship and re-onboarding for projects
- KgWTLeX2_i4 | 2025-08-14 | Enterprise onboarding walk-through
- Mot6AO6VfYw | 2023-10-05 | Release 67 notes overview
- 0NDEV9isEFg | 2023-01-31 | Project management playbook (podcast)
- vYhQKgbduFo | 2025-05-09 | Residential to commercial
- TngSs1ogubs | 2026-07-13 | Stakeholders across opportunities (read, not relied on)
- 6JjE5fddvHM | 2026-10-21 | Residential versus commercial workflows (read, not relied on)

## Unverified or conflicting items

- **Commercial job costing dashboard:** the 2026 short videos show a dashboard with original bid, estimated expenses, spend and invoices. No help article by that name was found; the closest are the Construction Dashboard, Project Portfolio Financials and the Project Job Costing report template. Check on screen. [V:-PkTdah2_UY]
- **NTE availability and permissions:** the help article and Release Hub say Private Preview and ask for CSM and Support enablement; the Release 83 video treats it as released. The article says Edit NTE users still need View NTE to see the card, while the Release Hub note says Edit NTE does not require View NTE. [D][V:rUTlUMUFJa8]
- **NTE alert thresholds:** the video says technician push at 75, 90, 99 and 100%; the Field Mobile App article only confirms a banner at 75% and above and pushes at the limit and on decisions. [D][V:rUTlUMUFJa8]
- **Application for Payment settings path:** retainage and project articles say **Settings > Operations > Application for Payment**; the progress billing and budget code articles say **Settings > Accounting > Application for Payment**. [D]
- **Which words change under commercial wording:** the FAQ confirms three terms; other commercial articles say Work Order appears instead of Job. [D]
- **Budget codes availability:** Budget Codes overview says account configuration; the budget-code financials article says Private Preview. Forecasting is described in a video as construction on GL-based costing only; the article just says account configuration. [D][V:Krz6VS0Y8-o]
- **Mid-term service agreement edits:** the video says the edit-duration-and-billing permission is off by default; the Release Hub note only says authorized users. [V:Krz6VS0Y8-o]
- **Not covered by sources:** which CMMS platforms Makini supports (Corrigo appears only as an example); the commercial CRM (opportunity contact lists, plays) beyond marketing material; Project Plan and Gantt scheduling details; submittals steps; GL-based costing and Intacct progressive billing exports; permissions for project, job and external communications settings. [V:TngSs1ogubs][V:dLjnhjQ-SLo][V:fK27rsLog38]
- **Older tutorial detail:** the 2023 agreement walkthrough's limits (booking path, markup-only pricing) and the 2022 pricing steps may no longer match. [V:DCiGo_VPlkQ][V:znVEgcJ6NzM]
