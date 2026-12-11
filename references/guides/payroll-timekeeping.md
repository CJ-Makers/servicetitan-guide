---
topic: payroll-timekeeping
title: Payroll, timesheets and technician pay
last_verified: 2026-12-10
newest_video_source: 2026-04-14
help_articles_checked: 38
---
# Payroll, timesheets and technician pay

## Quick answers
1. **Where do I enter a technician's hourly rate, overtime rule and commission?** **Settings > People > Technicians > Edit > Payroll** tab. New technicians are excluded from payroll until you tick **Include in Payroll**. See "How to set up a technician's pay". [D]
2. **What is the difference between Legacy and Flexible Timekeeping?** Legacy ties time to dispatch and arrive plus non-job events with timesheet codes. Flexible lets any entry carry a job, project or labor type, uses timesheet activities, and needs your Customer Success Manager (CSM). See "How to choose and turn on a timekeeping mode". [D]
3. **Which Field Mobile App time-tracking mode should technicians use?** Simple (clock in and out), Manual, Automatic (Dispatch and Arrive create timesheets) or Continuous (Automatic plus Meal Break, Review and Waiting quick actions). You can mix modes by role. [D]
4. **How do I stop paying the drive from home to the first job?** Use **First Drive Settings** and **Commute Time (minutes)** on the technician's Payroll tab. See "How to set first-drive and commute rules". [D]
5. **How are training, parts runs and PTO paid?** Legacy: timesheet codes (paid, unpaid or paid time off). Flexible: timesheet activities. See "How to set up non-job time". [D]
6. **How do I set overtime (including California rules)?** Pick an overtime profile per employee: Standard, Standard with Double Overtime, CA, CA with Double Overtime, 4 Day 10 Hour or 5 Day 8 Hour. See "How to set overtime". [D]
7. **How do I pay commission and spiffs?** Commission rate and Sold By rate on the technician, plus **Pays Commission**, **$ Bonus** or **% Bonus** on pricebook items. See "How to set up commission, sold-by pay and spiffs". [D]
8. **My pay plan is more complicated (sliding scale, split installer pay, pay per sold hour).** That is Configurable Payroll (pay profiles and rules). It is account-configured and the article says it is in the Works package. See "How to build a Configurable Payroll profile". [D][V:hrngH2FAhHA]
9. **How do employees sign off on their pay?** Managers release the pay period from the Payroll Dashboard. Technicians approve or dispute in the Field Mobile App; office staff use **Time Clock > View Payroll**. See "How to run a pay period". [D]
10. **I need to change pay after the employee approved.** Any change after sign-off resets their status to Pending. After manager approval you must click **Undo Approval** first. See "How to approve, lock and undo". [D]
11. **How do I get payroll to my payroll provider?** Run the **Master Pay File** report, refresh payroll data and export to XLSX, using earnings codes that match your provider. See "How to export payroll". [D]
12. **Is there a direct integration with a payroll company?** One 2025 customer used Miter (syncs timesheets and pay data from ServiceTitan). The help-center search found no article for any payroll-provider integration; ask your CSM. See "How to connect an outside payroll provider". [V:XH1H6CT3bvs]
13. **A technician is missing from the Payroll Dashboard or Master Pay File.** Check **Include in Payroll**, payroll frequency and the date and business unit filters. See Troubleshooting. [D]
14. **Commissions are not showing.** The invoice must be Posted or Exported, and the item must pay commission. See Troubleshooting. [D]
15. **What pay plans do owners recommend?** See "Best practices and benchmarks" (one shop's numbers, not norms). [V]

**Contents:** What this covers | Before you start | Procedures (1 technician pay, 2 managers and permissions, 3 timekeeping mode, 4 first drive, 5 idle time, 6 non-job time, 7 overtime, 8 commission and spiffs, 9 range bonuses, 10 Configurable Payroll, 11 splits and sold-by on a job, 12 edit timesheets, 13 adjustments, 14 earnings codes, 15 run a pay period, 16 approve, lock and undo, 17 export, 18 payroll provider, 19 weekly check-up) | Best practices | Troubleshooting | Changed over time | Variants | Related guides | Docs | Sources | Unverified items

## What this covers and who it is for
This guide covers payroll setup and pay rates, technician and office timesheets, Legacy versus Flexible Timekeeping, the payroll sign-off workflow, performance pay (commission, sold-by, spiffs, range bonuses, Configurable Payroll), payroll adjustments, payroll reports and export, and pay plans that sources recommend. It is written for owners, office managers, payroll administrators and accountants.

- The help articles describe ServiceTitan building gross pay (hours, commission, bonuses, adjustments) and exporting it to your payroll provider. They do not describe tax filing or direct deposit; a 2022 release note mentions a "Payroll Pro" option with pay stubs, but no current article was found. [D][V:B1kBdEw4VY4]
- "Timesheets and Performance Pay", Payroll Sign-off, Office Timesheets, pay frequency and several settings need **account configuration**: ask Technical Support or your CSM. [D]
- Legacy Timekeeping is available to all customers at no extra subscription. Flexible Timekeeping, Automatic and Continuous Timekeeping, and first/last drive settings need your CSM. [D]
- Configurable Payroll: the help articles say "available in the ServiceTitan Works package"; the 2021 video said the same. How that maps to today's package names is not stated in the sources. [D][V:hrngH2FAhHA]
- Roles: administrators and accountants set up pay; managers review their own team (the employees assigned to them); administrators see everyone. [D]

## Before you start
- **Plan the pay structure first**: hourly, commission, or both for each role; overtime rules for your state; whether the first drive is paid; which non-job time is paid. Check your regional labor board before changing overtime or paid idle time settings. [D]
- **Permissions** (Settings > People > Employees or Technicians > Edit > Permissions, **Payroll & Admin** section): **Can access global payroll settings**, **View and edit overtime module**, **View and edit paid idle time rule**, **View and edit configurable payroll module**, **Edit timesheet code**, **Edit technician timesheets**, **View employee time tracking and edit page**, **Edit payroll adjustment**, **View payroll adjustment**, **Delete payroll adjustment**, **View payroll approval dashboard**, **View and edit payroll codes**, **Can manually trigger payroll update**. [D]
- Flexible Timekeeping permissions: administrators need **Create timesheet activities** and **Allow to view and edit user timesheet activities**; everyone logging time needs **Employee can edit their own timesheet entries**. [D]
- Technician sign-off permissions (Settings > People > Technicians > Edit > Permissions): **Allow clock in and out**, **Allow meal breaks**, **Enable payroll approval module in mobile**, **Technician is able to dispute payroll**. [D]
- **Data to have ready**: payroll IDs, hourly rates, commute minutes, start dates, each person's manager, your provider's earnings codes, pricebook items that should pay commission or a spiff, and your pay periods. [D]
- Only **managed technicians** earn performance pay; bonus pay goes to managed technicians credited on the completed invoice. [D][V:kTTaEv1ocJk]
- Contact Technical Support or your CSM to enable: Payroll Sign-off, Office Timesheets, pay frequency, Flexible Timekeeping, Automatic and Continuous Timekeeping, Configurable Payroll, deducting job costs, tech-specific bonuses, marginal range bonuses, Flexible Overtime profiles. [D]

## Step-by-step procedures

### 1. How to set up a technician's pay
1. Click **Settings** (gear, top toolbar) > **People** > **Technicians**. [D]
2. Click **Edit** for the technician, then the **Payroll** tab. [D]
3. Tick **Include in Payroll** (new technicians are excluded by default). [D]
4. Under general pay details choose **Type**: **Hourly** (strictly hourly) or **Commission** (choose this if an hourly technician is also eligible for performance pay). [D]
5. Choose **Pay Type**: timesheet, performance or both. A 2025 walkthrough picks **Both** for a technician paid hourly plus commission. [D][V:kTTaEv1ocJk]
6. Set **Default Labor Type**, **Payroll ID** (useful for filtering the Master Pay File), **Role** and **Start Date** (add a Termination Date when someone leaves). [D]
7. In *Hourly Pay*, enter **Hourly Rate**, choose **Overtime**, **First Drive Settings** and **Commute Time (minutes)**. [D]
8. In *Performance Pay*, enter **Commission Rate**, **Sold By Rate**, **Default Adjustment Rate** (only on some configurations) and **Range Bonuses**. [D]
9. Click **Save Changes**. [D]

Tips:
- **Bulk edit**: **Settings > People > Payroll > Employee Payroll Settings** lets you set payroll settings for many people at once. A 2022 release note lists inline and bulk edits of manager, pay frequency, pay type and hourly rates. [D][V:B1kBdEw4VY4]
- For a custom hourly rate for one kind of work (for example training), use a paid timesheet code with a custom rate rather than changing the base rate. [D]
- Settings you see depend on your payroll setup: with Configurable Payroll the pricebook **Commission** tab is replaced by custom payroll fields. [D]

### 2. How to assign managers and payroll permissions
1. Technicians: **Settings > People > Technicians > Edit > Profile** tab > *Human Resources* > **Manager**, then **Save Changes**. [D]
2. Office employees: **Settings > People > Employees > Edit > Payroll** tab > *Hourly Pay* > **Manager**, then **Save Changes**. [D]
3. Only office employees can be managers. If you assign none, administrators review everyone; managers only see their own team. [D]
4. Set permissions in **People > Employees > Edit > Permissions** (office) and **People > Technicians > Edit > Permissions** (technicians), using the names in "Before you start". Click **Save Changes**. [D]
5. You can also set permissions by role. [D]

### 3. How to choose and turn on a timekeeping mode
**Which one am I on?** If technicians tap Dispatch and Arrive and your non-job time uses timesheet codes, you are on Legacy. If you log time against "timesheet activities", job numbers and labor types, you are on Flexible. [D]

| | Legacy Timekeeping | Flexible Timekeeping |
|---|---|---|
| Job time | Driving and Working from dispatch and arrive | Any entry with a job number; can tie to a project without a job |
| Non-job time | Non-job events with timesheet codes | Timesheet activities; non-job events exist only for scheduling |
| Idle time | System-generated | System-generated (Settings > People > Payroll > Idle Time) |
| Office time | One straightforward clock in/out | Same as technician time |
| Setup | Included for all customers | Account configuration via CSM |

Source for the table: [D].

**Legacy setup:**
1. Turn on **Include in Payroll** per person, or in bulk from **Settings > People > Payroll**. [D]
2. Technician and office permissions are on by default; optionally enable **Allow to edit timesheets** and **Enable payroll approval module in mobile**. [D]
3. Technicians clock in from mobile: tap the **Profile** icon, then **Clock in** or **Clock out**; for non-job events tap **Events**. Office staff can clock technicians in and out from the Dispatch Board. [D]
4. A technician who forgets is clocked out at 12:00 AM, with the clock-out time set to the end of the last completed appointment or paid non-job event. If at midnight they are on a job or paid event, they are clocked out at 11:59 PM and clocked in at 12:00 AM. [D]

**Flexible setup checklist (with your CSM):** define roles; define business units; set up labor types; set up earnings codes; set up employees and technicians; and turn on **Allow to use on timesheet activity** for each timesheet tag you want on timesheets. Enabling Flexible Timekeeping hides past timesheets from job records (data stays; use the Timesheet Detail Report and Master Pay File) and historical payroll stays locked. [D]

**Turn on Automatic Timekeeping** (needs Flexible; an owner-level role is required):
1. **Settings > People > Payroll**. [D]
2. In *Advanced Settings*, click **Edit** next to **Timesheet Connection**. [D]
3. Select **Automatically Create Timesheets** and click **Save**. [D]
4. What technicians get: **Dispatch** creates a Driving timesheet, **Arrive** ends it and creates Working, and a **Close Out** option (Pause, Hold and Reschedule, Schedule Another Appointment, or Complete) ends Working. [D]

**Turn on Continuous Timekeeping** (needs Flexible and Automatic):
1. **Settings > People > Payroll**; in *Time Settings* click **Edit** next to **Continuous Timekeeping Settings**. [D]
2. Click **Edit** next to *Continuous timekeeping options* and choose **Connect all**, **Connect some** (by technician role) or **Do not connect**. [D]
3. Click **Edit** next to **Mobile action mapping** and map each of the five actions to at least one timesheet activity: **Dispatch** (recommended: Driving), **Arrive** (Working or Onsite), **Meal Break** (only activities in the *Meal* category), **Review**, **Waiting on Next Job** (Commercial: **Waiting on Next Work Order**). Click **Save and Exit**. [D]
4. Per technician: **Settings > People > Technicians > Edit > Payroll** > **Connect Technician To Continuous Timekeeping** (greyed out until mapping is done). [D]
5. If the Mapping Status Per Role shows a red X, the activity is not visible to that role; pick another activity or change its Visibility. [D]

**Simple and Manual** (no office switch described in the articles I read): Simple = **Time > Current Activity** Clock In/Out with optional meal break. Manual = **Time > Add Timesheet**, fill in the entry form, **Add Entry**; office-scheduled non-job events (training, PTO) appear in the app for a one-tap start. [D]

Common scenarios (Automatic or Continuous): [D]
- A manual meal timesheet entered while Working ends the Working timesheet at the meal start. It does not restart; use **Close Out > Pause Appointment** for meals, then Dispatch and Arrive again.
- Dispatching while another timesheet is open ends the open one and starts Driving; make sure no timesheet is active before dispatching.
- Forgotten close-outs: depending on configuration the system closes long-running entries (the technician gets a push notification and must acknowledge in the app next time) or closes at midnight and starts a new entry at midnight.

### 4. How to set first-drive and commute rules
**Legacy** (technician Payroll tab, *Hourly Pay*): choose **First Drive Settings**: [D][V:vXXP3OmhYEc]
1. **Always Pay First Drive**: paid from dispatch to arrival at the first job.
2. **Pay first drive if the technician is clocked in**: paid only after the technician clocks into a paid timesheet code, begins a paid non-job appointment or arrives at the first job.
3. **Deduct commute time from first drive** with **Commute Time (minutes)**: paid only for the time beyond the normal commute. A technician whose drive is shorter than the commute is not docked, but accrues no paid first-drive time.

**Flexible** (Private Preview; your CSM must enable it and the related feature gate; USA): [D]
1. Enter **Commute Time (minutes)**: the one-way trip home to first job (90 minutes if it is 1 hour 30). Paid drive = total drive minus commute minutes.
2. **First Drive Settings**: **Always pay first drive**, or **Pay first drive if technician is clocked into event**.
3. Tick **Deduct commute time from first drive** and/or **Deduct commute time from last drive**; **Save Changes**.
4. A first-drive row may still show on the timesheet even if unpaid; check the Master Pay File for what was paid.

Before this 2026 release, all Flexible drive time, commute included, was paid unless the office edited timesheets by hand. [D]

### 5. How to set idle-time pay
Idle time is clocked-in time that is not dispatch, job work, a meal break or a custom event. [D]
1. **Settings > People > Payroll**, then **Edit** in the *Idle Time* section. [D]
2. Under *How much idle time should be paid*, choose **Pay up to** (a number of minutes) or **Pay for all idle time**. [D]
3. Under *Customization*, choose **only pay up to the threshold** or **do not pay at all** when idle time exceeds it. [D]
4. Click **Save Changes**. [D]

Illustration of the two options (derived from the article's definitions): with a 60-minute limit and a 90-minute gap, the first option pays 60 minutes and the second pays $0 for the whole gap. [D]

Rules: with **Simple Clock I/O** on, all idle time is paid regardless of these settings. Without it, idle time between clock in and the first paid event is not paid. To pay a long wait, schedule a paid non-job event with a paid timesheet code. [D]

### 6. How to set up non-job time (timesheet codes and activities)
**Legacy timesheet codes:**
1. **Settings > People > Payroll**; in *Timesheet Codes* click **Edit**, then **Add a Non-job Event Code**. [D]
2. Fill in **Timesheet Code** (8 characters max), optional **Description**, **Applies to** (technicians or office employees), and **Type**: **Unpaid**, **Paid** or **Paid Time Off** (PTO hours do not count toward overtime). [D]
3. For paid types choose **Pay hourly rate** (the person's own rate) or **Custom hourly rate** (one rate for everyone). [D]
4. Set **Technician Visibility**: **Always visible**, **Only visible when scheduled** or **Hidden from technicians**. [D]
5. Optional: **Exclude from reports if technician fails to clock in** (a technician who skips a scheduled paid training is not paid for it), **Deduct commute time**, and **Master Pay File Business Unit**. [D]
6. Click **Save**. Codes cannot be deleted, only deactivated (Edit > **Deactivate**). [D]
7. Typical paid codes: PTO, holiday, paid training, parts run, drive home. Typical unpaid: off the clock, personal appointments, unpaid leave. [D]

**Flexible timesheet activities** (primarily Commercial Service and Replacement; needs CSM):
1. **Settings > People > Payroll**; click **Edit** next to **Timesheet Activities**, then **Create Timesheet Activity**. [D]
2. Work through five sections: General Settings (category, code, icon, description, business unit), Visibility (which roles can log it), Associations (job, project, project label, labor type: Do Not Allow, Allow or Require), Additional information (tag, memo), and Pay. [D]
3. Once your company is live you can only archive an activity, not deactivate one that has time logged. [D]

Keep the list short. A controller using a payroll integration kept about nine types (clock in/out, driving, working, idle, PTO, unpaid time off, public holiday, meeting or shop time, training) and said it is easier to add than remove. [V:XH1H6CT3bvs]

Since January 2024, non-job events with no timesheet code also show on the technician's mobile app, so technicians see blocked time dispatchers schedule. [V:qPFYctOshVI]

### 7. How to set overtime
1. Technicians: **Settings > People > Technicians > Edit > Payroll** > *Hourly Pay* > **Overtime**. Office employees: **Settings > People > Employees > Edit > Payroll** > **Overtime** (Office Timesheets needs configuration). Click **Save Changes**. [D]
2. Default profiles: [D]
   - **Standard**: 1.5x after 40 hours a week.
   - **Standard with Double Overtime**: 1.5x from 40 to 48, 2x above 48.
   - **CA**: weekly 1.5x after 40; daily 1.5x after 8; 1.5x on all hours on the seventh straight day; the larger of weekly and daily overtime hours is used.
   - **CA with Double Overtime**: daily 1.5x from 8 to 12 and 2x above 12; seventh day 1.5x up to 8 hours and 2x above.
   - **4 Day 10 Hour Workday** and **5 Day 8 Hour Workday** profiles.
3. With **Flexible Overtime** (needs configuration) you can build custom overtime profiles. [D]

Worked example (article): a technician on CA with Double Overtime works 45 job hours at $30 and 5 training hours at $20 in one week. Hourly pay is $1,450 for 50 hours. Overtime premium = $1,450 / 50 x 0.5 = $14.50 an hour, so 8 overtime hours add $116; the double-overtime premium is $29 an hour, so 2 hours add $58. Total $1,624. [D]

Report: run **Timesheet Exception: Overtime Alert** to catch overtime early and spot time-clock mismanagement. A 2020 release made the daily timesheet report count hours up to the moment you run it, so you can watch overtime mid-day. [D][V:b4RePGiZsbM]

### 8. How to set up commission, sold-by pay and spiffs (standard performance pay)
Performance pay includes **sales commission** (paid to the person with Sold By credit), and **bonus pay**, also called a spiff, on invoice items. Pay is calculated from technician settings plus pricebook settings. [D]

1. On each technician's Payroll tab (procedure 1) set **Commission Rate** (percent of eligible items on jobs they are credited on) and **Sold By Rate** (percent paid to the person who sold the estimate, typical for comfort advisors and sales technicians). [D]
2. Open **Pricebook**, choose **Services**, **Materials** or **Equipment**, click **Actions** on the item, **View/Edit**, then the **Commission** tab. [D]
3. Set one or more of: **$ Bonus** (flat dollars), **% Bonus** (percent of item price), **Pay tech-specific bonus** (uses each technician's **Default Adjustment Rate**; needs configuration), **Pays Commission** (pays the technician's commission rate on that item). Click **Save**. [D]
4. Bulk option: export the pricebook XLSX, fill the **$ Bonus**, **% Bonus** and checkbox columns (1 = on, 0 = off) on the Services, Equipment and Materials sheets, then import it back. [D]
5. To protect margin, mark materials and equipment **Deduct as job cost** in the pricebook (needs configuration); the commissionable base is then invoice subtotal minus job costs. [D]
6. Optional business unit fees: **Settings > Operations > Business Units > Edit > Payroll** tab: **Seller % Fee**, **Flat Fee**, **Minimum Flat Fee**, **% Fee**, **Minimum % Fee**, **Cost Markup**. Fees reduce the commission base; they are not charged to the customer. [D]
7. Make sure invoices are **Posted** or **Exported**; pending invoices do not pay. [D]

Worked examples from the help center: [D]
- **Sold-by**: 5% Sold By Rate, $1,100 install with $100 of job costs: commissionable base $1,000, commission $50.
- **Item bonus with splits**: one item pays a flat $50, another ($1,000) pays 5%: total spiff $100; at a 60/40 split the technicians get $60 and $40.
- **Pays Commission**: $200 item, 50/50 split, commission rates 5% and 10%: $5 and $10.

Tips and cautions:
- **Bonuses stack.** If an item pays an item bonus and also pays commission, the technician gets both. Double-check pricebook and payroll settings. [D]
- Raise a temporary bonus on overstocked or featured products, and tick **Pays Commission** on high-margin add-ons to encourage upsells. [V:kTTaEv1ocJk]
- A 2025 walkthrough gives: 10% commission on a $500 item = $50; 5% sold-by on a $2,000 estimate = $100. [V:kTTaEv1ocJk] (The help article bases sold-by pay on the install job's commissionable base; see Unverified items.)
- TitanAdvisor points: the card "Motivate your technicians with performance pay" (Payroll and Admin, Acceleration tab, four points) needs one active technician with a commission or sold-by rate and one pricebook item with a bonus or commission. [V:kTTaEv1ocJk]

### 9. How to set range bonuses
A range bonus pays a percentage tied to the revenue a technician generates in a pay period. [D]
1. **Settings > People > Technicians > Edit > Payroll**; in *Performance Pay* click **Add range bonus**. [D]
2. Enter **From**, **To** and **Bonus % of** for the tier; add more tiers; **Save Changes**. [D]
3. Leave no gaps between tiers or the bonus may not calculate. Items must have **Pays Commission** ticked. [D]

Default range bonus applies one percentage to the whole commissionable amount: $150 with tiers of 0 to 100 at 10% and 100 to 200 at 20% pays 20%, $30. A **marginal** range bonus applies each percentage to its slice and needs your CSM. [D] Example from the performance pay article: tiers $1,001 to $5,000 at 3% and $5,001 to $9,999 at 4%; $4,000 of revenue earns $120 and $6,000 earns $240. [D] The range bonus option is hidden once Configurable Payroll is on. [D]

### 10. How to build a Configurable Payroll profile
Use this when standard performance pay cannot express your plan. Configurable Payroll is for **technicians and performance pay only** (not timesheet pay, not office staff). [D]
1. **Settings > People > Payroll**; under *Configurable Payroll*, in *Profiles*, click **Edit**, then **Create Payroll Profile**. [D]
2. Name the profile, add a description and a color, click **Next**. [D]
3. Assign technicians (one profile each; you can skip and assign later) and click **Next**. [D]
4. Click **Add pay rule** and pick a pay type: **Performance Bonus**, **Sales Commission on Invoice**, **TGL/Turnover Bonus Paid on Installation**, **TGL/Turnover Bonus Paid when lead is set**, **Sales Commission on Invoice Item**, or **Item Bonus**. Enter a **Display Name** (employees see it when approving pay). [D]
5. Add optional **job filters** (invoice subtotal, technician or invoice business unit, job type and more), then configure the **pay calculation**. [D]
6. Choose **Date to Pay On**: **Payroll Date** (next payroll date after job completion) or **Last Payment Date** (invoice paid in full). [D]
7. Click **Save pay rule**, add more rules, click **Next**, and use **Test Profile** to run the rules against past completed jobs without affecting payroll. [D]
8. A profile stays *In Progress* until every rule is valid. [D]

From the 2021 walkthrough (screens may have changed): [V:hrngH2FAhHA]
- A calculation looks at a base number and **multiplies**: 5% of invoice subtotal is base "flat dollar amount: invoice subtotal" times 5%.
- **Commissionable base** respects materials flagged "deduct as job cost" and purchase orders flagged to affect payroll; plain invoice subtotal ignores them.
- **Sliding scale**: percent on range of $0 to $3,000 at 5%, $3,000 to $5,000 at 6%, above at 8% (set the last range's top to the maximum value).
- **Installer pool with splits**: 10% of commissionable base times the technician's split rate: on $10,000 that is $1,000 split 60/40, $600 and $400.
- **Pay per sold hour**: base = invoice item sold hours times a dollar rate; per-technician rates (such as $15 and $25) come from a **custom payroll field** loaded with the CSV template.
- **Flat $100 lead bonus**: pay when the lead is set using one "dollar on range" from $0 to the maximum.

Cautions: [D]
- **Do not create overlapping rules** (for example $50 for $500 to $1,000 and $100 for $750 to $1,500). The system does not warn you and may pay twice.
- Pay profiles override standard performance pay settings; the default profile mirrors the old settings.
- It pays per invoice; the 2021 video says it cannot pay bonuses on weekly or monthly revenue. [V:hrngH2FAhHA]
- The **Payroll (Detail)** report is no longer available; use the **Master Pay File** (pay rule ID appears in the Activity column).
- The invoice must be Posted or Exported; the rule fires even if the invoice has no balance.
- Payroll adjustments under Configurable Payroll can only be **Direct**.

### 11. How to enter splits, sold-by and lead bonuses on a job
1. **Splits** (who gets credit for the work): open the invoice, click **Adjust splits**, change percentages, **Save**. By default 100% goes to the first technician assigned; splits are per job, not per appointment. [D]
2. **Sold By**: sold in the mobile app, the technician is credited automatically; sold from the office, a prompt asks who sold it, so enter it per your policy. To fix it later, open the job, click the pencil and fill **Sold By**. [D][V:kTTaEv1ocJk]
3. **Technician-generated leads (TGL)**, standard payroll: before payroll, run the **Sales Tracking Report by Detail** to see revenue from technician-generated leads, then on the invoice click **Add a payroll adjustment**: **Direct** for a flat bonus, **Commission-based** for commission at the technician's rate. If there was no estimate visit, give Sold By credit to the lead setter. [D]
4. Configurable Payroll offers two TGL rules (paid when the lead is set, or only on installation). [D]
5. The 2021 video suggests paying a lead bonus when the lead is set (for example $100) or 3% of the eventual install subtotal. [V:hrngH2FAhHA]

### 12. How to edit timesheets
Needs **View employee time tracking and edit page** (and **Edit technician timesheets**). [D]
- **Job time** (Legacy): open the job, **Timesheets** section > **View Timesheets**, then **Delete**, **Add New Record** or **Edit**; fix **Dispatched On**, **Arrived On**, **Canceled On** or **Done On**, pick the **Appointment**, click **Update**. A canceled appointment has no Done On; a completed one has no Canceled On. [D]
- **Non-job time**: **Dispatch** > click the technician > **Edit Timesheets**; set **From** and **To**; **Edit**, **Add** or **Delete**; choose **Type**, **Start**, **End**, **Memo**; **Save**. **Inactive Timesheets** shows deleted ones. [D]
- From the Payroll Dashboard: **View Actions > Edit Timesheets** reaches the same screen. [D]
- If a paid and an unpaid non-job event overlap, the paid one wins. [D]
- Edits after employee sign-off reset the status to Pending; after manager approval click **Undo Approval** first. [D]
- Job costing may need **Update Now** on the Payroll Dashboard after a timesheet edit. [D]
- Flexible: timesheets are accessed from Time Clock, the Dispatch Board or Job, with filters, break-up, an audit trail and bulk entry for groups, including in a closed pay period. [D]
- Delete-appointment tip (2022): you cannot delete an appointment if timesheets are attached. [V:B1kBdEw4VY4]

### 13. How to create payroll adjustments
Use adjustments for positive or negative corrections, to pay something by hand, or to add labor costs. Needs **Edit payroll adjustment**. [D]
1. From the Payroll Dashboard: **View Actions** for the employee > **Payroll Adjustments** tab > **Create**. [D]
2. Fill **Posted on**, **Code** (earnings code), **Adjustment Amount**, optional **Invoice** number, **Type**, optional **Business unit** and **Memo**; **Save**. [D]
3. From an invoice: click **Add a payroll adjustment**, then fill **Type**, **Code**, **Posted On**, **Rate** (negative to deduct), **Quantity** (usually 1), **Memo**; **Save**. [D]
4. Without an invoice: **Reports > Payroll (Detail)** > run for the technician > **Add Payroll Adjustment** in *Direct Payroll Adjustments*. These are not used in job costing. [D]
5. Types: **Direct** (paid as entered; the only type under Configurable Payroll), **Commission Base** (paid at the technician's commission rate, reduces the base for others on the invoice), **Labor** (contractor labor, counts as an invoice cost), **Advance** (paid early, deducted later) and **Sold Advance** (sold-by credit paid early). [D]
6. Use a **Posted On** date that has not already been processed in payroll or the adjustment is not recognized. [D]
7. Adjustments after employee sign-off reset the status to Pending. [D]
8. Bulk adjustments exist (see Official docs). [D]

Example: a $200 Commission Base adjustment for a technician at 10% pays $20. [D]

### 14. How to set up earnings codes (map pay to your provider)
1. **Settings > People > Payroll**; under *Global Settings*, **Earnings Codes** > **Edit** > **Add Earnings Code**. [D]
2. Enter **Earnings Code Name**, **Code** (match your provider exactly) and **Earning Category**: **Hourly** or **Non-Hourly** (bonus, commission, adjustments). Click the check icon. [D]
3. To retire a code, clear **Active** first. [D]
4. Assign codes to business units: **Settings > Operations > Business Units > Edit > Payroll**: REG, OT, DT, Idle Time REG, OT, DT, **Sold By Pay Code**, **Invoice Specific Bonus Pay Code**. [D]
5. Assign hourly codes to timesheet codes (**Settings > People > Payroll > Timesheet Codes > Edit**). The **ClockIO** code's earnings code covers office hourly pay. For office employees set **Payroll Business Unit** on the Payroll tab. [D]
6. Each payroll adjustment also takes a **Code**. [D]

### 15. How to run a pay period (review, sign-off, disputes)
Best practice: start two to three days before your processing deadline. [D]
1. Click the **Profile** icon > **Payroll** to open the **Payroll Dashboard**. Choose the **Payroll Period**; filter by **Manager** (administrators) or **Employee Business Unit**. [D]
2. Review each row: **Timesheet Pay**, **Performance Pay**, **Total Hours**, **Employee Status** (Not Received, Pending, Disputed, Approved, then Manager Approved). Investigate missing data. [D]
3. Click **View Actions** for detail. **Update Now** refreshes. Report links: **Run Payroll Report**, **Edit Timesheets**, **Run Activity Detail Report**, **Run Timesheet Report** (office employees only get the last two). The *Audit Trail* tab logs changes, approvals and disputes. [D]
4. Fix issues with timesheet edits (procedure 12) or payroll adjustments (procedure 13). [D]
5. Select employees and click **Send to Employees** (then **Confirm**). Status moves from Not Received to Pending. Managers can only release their own team. [D]
6. **Technician view** (Field Mobile App): tap **Review Reports** on the *Timesheets and Performance Pay* notification, then **View payroll** and the pay period (Legacy) or **More > Review pay rates** (Flexible), then **Approve** or **Dispute**. Only periods tagged **Needs Review** can be signed; you must be online. [D]
7. **Office employee view**: **Profile icon > Time Clock > View Payroll**, pick the **Time Period**, **Approve** (type your name as it appears in ServiceTitan) or edit your own timesheet. [D]
8. **Resolve disputes**: on the Dashboard filter **Employee Status** to Disputed, **View Actions**, read the **Audit Trail** tab (includes the employee's memo), edit non-job timesheets or add adjustments, click **Update**. Status returns to Pending for re-approval. [D]
9. No sign-off? Skip steps 5 to 8. [D]

Notes: [D]
- **Send to Employees** is disabled once more than a week has passed since the pay period ended; use the timesheet and payroll reports instead. Payroll cannot be emailed for approval.
- You cannot "un-release" a period sent by mistake. At week end click **Update Now** on the employee's row and tell them to approve.
- Employee advice from the help center: review your timesheet daily and include specific dates and reasons in disputes.
- The 2021 overview describes the same flow: the manager sees a filterable pay-period overview, employees see a banner, sign with legal terms or dispute, and the manager resends and finalizes. [V:vXXP3OmhYEc]
- Payroll legal terms (what employees agree to when signing) are among the payroll settings at **Settings > People > Payroll**. [D]

### 16. How to approve, lock and undo
1. On the Payroll Dashboard select employees whose status is **Approved**. [D]
2. Click the **Approve by Manager** dropdown: **Approve by Manager** (they move to the **Manager Approved** tab) or **Approve by Manager and Lock** (they move to **Locked**). [D]
3. To change anything later: select the employee > **Undo Approval** (back to Pending) and edit; then re-approve or click **Lock**. [D]
4. To unlock: **Locked** tab > select > **Unlock** (back to Pending). [D]
5. After manager approval, timesheet edits and adjustments do not move payroll back to Pending, so undo first or they will not be included. [D]

### 17. How to export payroll
1. Click **Reports** and open **Master Pay File** (search a few letters). [D]
2. Set **From - To** (a preset or custom range), **Technician Business Unit**, **Technicians**, **Employee Business Unit**, **Employees**, **Filter for only** (technicians or office employees). For multi-state or multi-business-unit payroll, run and export each group separately. [D]
3. Click **Refresh Payroll Data**, then **Run Report**. Use **Edit Report/Columns** to add columns. [D]
4. Check results: columns include Employee Name, Activity, Date, Paid Duration, Reg, OT and DT Hours, Gross Pay, customer and job location fields, Labor Type. The **Activity** column separates labor pay (driving, working, paid idle, paid non-job events), performance pay and adjustments. Drag **Employee Name** then **Date** above the table to group. [D]
5. Click **Export**, choose **Export to PDF** or **Export to XLSX** (optionally **Export only aggregated data**), then **Export**. Open it in Excel before uploading. [D]
6. Import into your provider. First time: work with the provider's support so fields and earnings codes map correctly. [D]
7. Scheduling: the Master Pay File can be scheduled to email each pay period; a 2025 tutorial suggests scheduling it weekly to your payroll manager. [D][V:kTTaEv1ocJk]

Things to know: bonus and commission lines appear only for Posted or Exported invoices; the report may hide $0 items on the office side; paid non-job events take the technician's business unit unless the timesheet code sets one. [D] A custom report can also be built on the Master Pay File template. [D]

### 18. How to connect an outside payroll provider
The help-center search found no article for a named payroll integration, so rely on your CSM. One 2025 customer story (Miter, a payroll company built for trades) describes the pattern: [V:XH1H6CT3bvs]
1. **Call your CSM first**; theirs met with the vendor several times.
2. **Keep time activity types minimal** (see procedure 6).
3. **Split duties**: ServiceTitan handles activities and downtime; the payroll system handles PTO, holidays and detailed overtime rules.
4. **Build a three-step approval**: manager review (checks clock-outs after each job), technician approval with a note if contesting, controller final approval; then the data goes to the payroll system automatically (that customer's ran at 5:30 each morning).
5. **Test the "sync employee data" action** before using it; it pushed recruited-but-not-onboarded people into accounting once.
6. Use **Fleet Pro** flags (a yellow warning triangle on payroll when a technician left a job but still shows on it) and payroll-overlap flags.
7. Result: days of double entry became a few hours, and accounting entries (with department and business line carried through) posted automatically. Remaining manual steps then were 401(k) and HSA/FSA funding. [V:XH1H6CT3bvs][V:ApnL5I1emwg]

### 19. How to run a weekly payroll check-up
An operator running bi-weekly payroll ran about eight reports before releasing it, for example: jobs not completed whose first appointment fell in the pay period (appointments can mark a job incomplete while paid work was done), and pricebook tasks carrying a flat-rate bonus to spot misuse. [V:zo7pzDvggYY] Add: **Timesheet Exception** reports (Early Clock In, Late Clock Out, Overtime Alert, Excessive Idle Time; titles exist, only Overtime Alert read), a Master Pay File with grouped employees, and Fleet Pro discrepancies. [D][V:XH1H6CT3bvs]

## Best practices and benchmarks
**Process**
- Review pay two to three days before the deadline and keep a checklist (everyone included, no missing time entries). [D]
- Have technicians review timesheets daily and use the sign-off so disputes surface before payroll is final. [D][V:vXXP3OmhYEc]
- Your payroll processor will not enforce state pay rules; what you enter is your liability (2021 back-office manager). [V:fId9E__hrRY]
- Show payroll cost in job costing: more accurate labor cost is a stated benefit of payroll in ServiceTitan (2021). [V:vXXP3OmhYEc]

**Pay plans sources describe** (one shop's numbers; none are benchmarks, and none cover the legal or tax side, so check with your accountant):
| Role | Structure | Numbers (year) |
|---|---|---|
| Technician switching to commission | Show each technician a month of hourly pay beside what commission would have paid | "nobody wants to go back"; expect some turnover (2020) [V:AlF5XVuJzP0] |
| Every role | Weekly or monthly bonus off a role dashboard, gated by minimum company net profit | about six KPIs, hit five to earn it (2020) [V:AlF5XVuJzP0] |
| CSR | Monthly conversion and talk-time tiers; first month of a membership; per-booked-call brackets | 90% and 95% tiers, 650 to 750 minutes, $20 to $25 membership bonus (2025) [V:l815_eNRz4s] |
| CSR | Per-hour performance score with a multiplier on jobs booked and a penalty for missed calls; bonus each pay period above a minimum | minimum score raised from about 9 to 10.5 (2025) [V:5GYjkqcAV0E] |
| Salesperson | Start near 10%, slide in 5% steps with discount; add 2% for selling two or three price-book categories; bonus for beating close rate | marketed leads close 20% to 30s, tech-generated leads 35% to 50s (2025) [V:l815_eNRz4s] |
| Technician | Commission on repairs and assisted sales; membership first-month bonus; quarterly trip | $25 to $50 per review (2025; check the review platforms' rules) [V:l815_eNRz4s] |
| Installer | Monthly revenue tier plus quality: callbacks deduct | $75,000 tier, about $2,500 team lead, minus $250 per callback, lost at three (2025) [V:l815_eNRz4s] |
| Technician (retention) | Residual spiff for membership sold | $2 a month per $20 membership, about $1,500 a month after three to four years (2020) [V:f97rHRdH1Ro] |
| Top-performer hiring | Heavy commission | 25% versus a typical 7% (2025) [V:vV6UgcxIS78] |
| Managers | Paid on department gross profit; GM and controller on company net profit; field on revenue targets or performance pay | (2022) [V:PkyDVnAoZ0s] |
| Office | Shared revenue bonus plus individual KPIs | a bell every $1M, cycle shortened over the year (2026) [V:4pqAO1XDUAM] |
| Office, AI adoption | Spiff for hitting an outbound-call metric | no figures (2026) [V:hztGzFWGJIE] |

- Size bonuses from the profit the behavior creates, and fund a role-specific plan from what a company-wide bonus now costs (2025). [V:l815_eNRz4s][V:5GYjkqcAV0E]
- Keep data accurate; staff find loopholes in metric-based spiffs (2025). [V:l815_eNRz4s]
- Labor targets one owner uses: about 9% of revenue, up to 12% off-season (2025). [V:l815_eNRz4s]
- Score-style bonuses: one owner wants a TitanAdvisor-like red, yellow, green score using Fleet Pro driving score, idle time and timesheet buckets (2024; a wish, not a feature). [V:YXv_plHJpPc]
- Use the "performance pay" TitanAdvisor card as a checklist (see procedure 8). [V:kTTaEv1ocJk]

## Troubleshooting and gotchas
- **Technician not on the Payroll Dashboard**: confirm **Include in Payroll** (Settings > People > Payroll > Employee Payroll Settings > **Excluded** tab > **Undo Exclusion**, or the technician profile), check the assigned payroll frequency, hard-refresh; changes can take minutes. [D]
- **Current-period timesheets or pay missing**: a manager approval locks the period; click **View Actions** and **Update Now** (undo approval first if on the Manager Approved tab). [D]
- **Employee missing from the Master Pay File**: check active time entries, full date range, business unit filter and Include in Payroll; click **Refresh Payroll Data**. [D]
- **Commissions not showing in reports or job costing**: invoice is Pending, not Posted or Exported. [D]
- **No commission on an item**: **Pays Commission** is unticked, the technician has no rate or is not in the job splits, or the technician is not a managed technician. [D][V:kTTaEv1ocJk]
- **Range bonus not calculating**: gaps between tiers, or Pays Commission off. [D]
- **Overpaying**: stacked bonuses; overlapping Configurable Payroll rules; a Commission Base adjustment shrinks others' share. [D]
- **Send to Employees greyed out**: more than a week since period end. [D]
- **Hourly paid but no first drive**: check First Drive Settings and Master Pay File; unpaid first drive may show $0 or not appear. [D]
- **Missed clock-outs**: the 2026 reliability update adds a push notification, a blocking acknowledgment screen and offline retry for clock actions. [D]
- **Overlap errors** when marking jobs done or batching invoices have separate help articles (titles only). [D]
- With a payroll or accounting integration, do not click **sync employee data** until you understand it; it once pushed recruited-but-not-onboarded people into accounting. [V:XH1H6CT3bvs]
- Under Flexible Timekeeping, non-job events are for scheduling only, so rules that depended on a timesheet code may not apply; see Unverified items. [D]

## Changed over time
- **2017**: tablet Arrive check-in gave payroll timestamps. [V:i8UHYoFAAsQ]
- **2020**: office time tracking (clock in and out, meal breaks) and payroll sign-off arrived in a product pack; timesheet reports began counting hours to the minute of the run. [V:npzAAaxK0r8][V:b4RePGiZsbM]
- **2021**: overview of time-based and performance-based pay with an approval panel (April); **Configurable Payroll** (August, release ST54), exclusive to the Works package. [V:vXXP3OmhYEc][V:hrngH2FAhHA]
- **2022**: global employee payroll settings page, and a **Payroll Pro** option to bulk download and email pay stubs; non-job technician forms triggered by timesheet codes. [V:B1kBdEw4VY4][V:ws4Lqh7d4Lw]
- **2024**: non-job events without a timesheet code show on technician mobile. [V:qPFYctOshVI]
- **2025 to 2026**: Flexible Timekeeping and the new Field Mobile App modes (Simple, Manual, Automatic, Continuous); Miter integration stories (fall 2025); April 2026 first/last drive in Flexible; July 2026 auto clock-out notices. [D][V:XH1H6CT3bvs]
- Legacy performance pay settings sit alongside Configurable Payroll; the **Payroll (Detail)** report disappears once Configurable Payroll is on. [D]

## Variants by business type
- **Commercial**: jobs are work orders in the app (**Waiting on Next Work Order**). Flexible Timekeeping and timesheet activities are described as primarily for Commercial Service and Replacement. Time can tie to projects. [D]
- **Residential, construction and roofing**: the commission, splits and spiff articles exist in each help section and match. Drive rules in Flexible were described by segment for Residential and Commercial Service and Replacement and both Construction types. [D]

## Related guides
field-mobile-app, job-costing-profitability, accounting-integrations, reporting-kpis, titan-advisor, setup-admin, pricebook-pricing, dispatch, memberships-agreements, contact-center-csr, commercial-construction, release-timeline, integrations-api

## Official docs
Read:
- Payroll and Timekeeping Home - https://help.servicetitan.com/docs/payroll-and-timekeeping.md
- Payroll features - https://help.servicetitan.com/docs/payroll-features.md
- Enter payroll settings - https://help.servicetitan.com/docs/enter-payroll-settings.md
- Manage payroll permissions - https://help.servicetitan.com/docs/manage-payroll-permissions.md
- Assign managers to technicians and office employees - https://help.servicetitan.com/docs/assign-managers-to-technicians-and-office-employees.md
- Legacy Timekeeping Home - https://help.servicetitan.com/docs/legacy-timekeeping.md
- Flexible timekeeping Home - https://help.servicetitan.com/docs/flexible-timekeeping.md
- Compare the different ways to use Flexible Timekeeping (Field Mobile App) - https://help.servicetitan.com/docs/compare-the-ways-to-use-flexible-timekeeping-in-fma.md
- Configure Automatic Timekeeping - https://help.servicetitan.com/docs/configure-automatic-timekeeping-in-fma.md
- Configure Continuous Timekeeping - https://help.servicetitan.com/docs/configure-continuous-timekeeping-in-fma.md
- Configure technician commute and drive settings in Flexible Timekeeping - https://help.servicetitan.com/docs/commute-time-in-flexible-timekeeping.md
- Configure drive time pay rules (Release Hub) - https://help.servicetitan.com/release-hub/docs/configure-drive-time-pay-rules-with-first-last-drive-configuration.md
- Timekeeping reliability improvements (Release Hub) - https://help.servicetitan.com/release-hub/docs/reduce-missed-clock-outs-payroll-corrections-timekeeping-reliability.md
- Manage technician idle time - https://help.servicetitan.com/docs/manage-technician-idle-time.md
- Set up timesheet codes - https://help.servicetitan.com/docs/set-up-timesheet-codes.md
- Create timesheet activities - https://help.servicetitan.com/docs/create-timesheet-activities.md
- Manage overtime settings - https://help.servicetitan.com/docs/manage-overtime-settings.md
- Edit technician timesheets - https://help.servicetitan.com/docs/edit-technician-timesheets.md
- Performance Pay overview - https://help.servicetitan.com/docs/performance-pay-overview.md
- Range Bonus overview - https://help.servicetitan.com/docs/range-bonus-overview.md
- Deduct job costs from a technician's commissionable base - https://help.servicetitan.com/docs/deduct-job-costs.md
- Enter technician commission, job splits, and spiffs - https://help.servicetitan.com/docs/enter-technician-commission-spiffs.md
- Configurable Payroll overview - https://help.servicetitan.com/docs/configurable-payroll-overview.md
- Set up and manage payroll profiles - https://help.servicetitan.com/docs/set-up-and-manage-payroll-profiles.md
- Create payroll adjustments - https://help.servicetitan.com/docs/create-payroll-adjustments.md
- Review payroll - https://help.servicetitan.com/docs/review-payroll.md
- Release payroll for employee sign-off - https://help.servicetitan.com/docs/release-payroll-for-employee-sign-off.md
- Resolve payroll disputes - https://help.servicetitan.com/docs/resolve-payroll-disputes.md
- Approve payroll for processing - https://help.servicetitan.com/docs/approve-payroll-for-processing.md
- Edit, review, and approve your individual payroll (office employees) - https://help.servicetitan.com/docs/review-your-individual-payroll.md
- Review, approve, or dispute your payroll in the Field Mobile App - https://help.servicetitan.com/docs/review-approve-or-dispute-your-payroll-in-fma.md
- Finalize payroll and export to your payroll provider - https://help.servicetitan.com/docs/finalize-payroll.md
- Master Pay File built-in report - https://help.servicetitan.com/docs/master-pay-file-built-in-report.md
- Create and edit earnings codes - https://help.servicetitan.com/docs/create-and-edit-earnings-codes.md
- Assign earnings codes - https://help.servicetitan.com/docs/assign-earnings-codes.md
- How do I handle accidentally released pay periods - https://help.servicetitan.com/docs/accidentally-released-pay-periods.md
- Technician not showing up on the payroll dashboard - https://help.servicetitan.com/docs/technician-not-showing-up-on-the-payroll-dashboard.md
- Timesheets not appearing in Payroll Approval - https://help.servicetitan.com/docs/timesheets-not-in-payroll-approval-for-current-pay-period.md

Worth opening next (not read): Create bulk payroll adjustments (https://help.servicetitan.com/docs/create-bulk-payroll-adjustments.md), Technician Timesheets overview (https://help.servicetitan.com/docs/technician-timesheets-overview.md), Manage employee payroll settings (https://help.servicetitan.com/docs/manage-employee-payroll-settings.md), Set up payroll for office employees (https://help.servicetitan.com/docs/set-up-payroll-for-office-employees.md), Edit payroll legal terms (https://help.servicetitan.com/docs/edit-payroll-legal-terms.md), Set up and manage custom payroll fields (https://help.servicetitan.com/docs/set-up-and-manage-custom-payroll-fields.md), Turn on Simple Clock I/O in Flexible Timekeeping (https://help.servicetitan.com/docs/turn-on-simple-clock-i-o-in-flexible-timekeeping.md), Set up GPS Timekeeping Integration (https://help.servicetitan.com/docs/set-up-gps-timekeeping-integration.md), Master Pay File report template (https://help.servicetitan.com/docs/master-pay-file-report-template.md), Timesheet Exception reports (Early Clock In, Late Clock Out, Overtime Alert, Excessive Idle Time), Use the Time Clock with Flexible Timekeeping (https://help.servicetitan.com/docs/use-the-time-clock-with-flexible-timekeeping.md), and the Release Hub note on the Job Site Visit Report for validating payroll.

ServiceTitan Academy courses named in the articles: Payroll Settings Basics, Payroll Sign-off, Configurable Payroll, Payroll Essentials.

## Sources
- vXXP3OmhYEc | 2021-04-28 | The Basics Of Payroll In ServiceTitan
- hrngH2FAhHA | 2021-08-13 | How To Setup Configurable Payroll
- kTTaEv1ocJk | 2025-12-01 | Keep Top Techs Motivated With Performance Pay (TAD Tune-Up)
- XH1H6CT3bvs | 2025-10-23 | Mastering the Miter-ServiceTitan Integration
- ApnL5I1emwg | 2025-08-21 | HR, Payroll and Performance That Scale (Miter interview)
- l815_eNRz4s | 2025-06-17 | Breaking Through the $5 Million Ceiling (KPIs and incentives)
- vV6UgcxIS78 | 2025-06-10 | Breaking Through $1 Million (commission recruiting)
- qPFYctOshVI | 2024-01-30 | Non-Job Events Without Timesheet Codes Show Up For Techs
- zo7pzDvggYY | 2025-02-27 | ServiceTitan Reporting: The Key to Operational Efficiency (payroll check-up)
- AlF5XVuJzP0 | 2020-12-23 | A CEO Who Has Seen It All in the Trades (commission pay, scorecards)
- YXv_plHJpPc | 2024-01-02 | Resilient Entrepreneur: Scaling a Contracting Business (bonus score idea)
- f97rHRdH1Ro | 2020-09-18 | Growing From Part-Time Technician to Owner (residual spiff)
- 5GYjkqcAV0E | 2025-01-21 | Why Lack of Process Optimization Hurts Growing Businesses (CSR score)
- PkyDVnAoZ0s | 2022-03-09 | Focus on What's Important, Automate Everything Else (aligned incentives)
- hztGzFWGJIE | 2026-02-13 | ServiceTitan AI Adoption: Turning Employee Resistance Into Revenue
- 4pqAO1XDUAM | 2026-04-14 | A $48 Million Mission to Make the Garage Door Industry Sexy (revenue bell)
- fId9E__hrRY | 2021-09-23 | Prepare for Everything: Back Office Management (payroll liability)
- ws4Lqh7d4Lw | 2022-05-18 | Collect Non Job Technician Forms
- B1kBdEw4VY4 | 2022-06-14 | Release #60 Release Notes Overview
- b4RePGiZsbM | 2020-12-17 | ST-50 Release Notes Overview
- npzAAaxK0r8 | 2020-04-28 | COVID Product Pack Release Overview
- i8UHYoFAAsQ | 2017-12-21 | Day 10 of the 12 Days of Features - Map Integration

## Unverified or conflicting items
1. **Plan and business-type availability.** The help center says Configurable Payroll is in the "Works package" (same as the 2021 video); the sources do not map this to current plan names. Flexible Timekeeping is "currently available for Commercial Service and Replacement" on its home page and in the timesheet activities article, yet Field Mobile App articles and the 2026 drive-pay note say "all business types". Ask your CSM what you can have.
2. **Payroll-provider integrations.** No help-center article was found for Miter, ADP, Gusto, Paychex or similar. The Miter details (5:30 a.m. send, sync button, approval chain) come from two 2025 videos about one customer and a vendor interview, which is partly a product pitch. Roadmap items said in 2025 (401k, HSA, labor cost posted back to ServiceTitan) are unconfirmed.
3. **Sold-by pay base.** A 2025 walkthrough says sold-by pays a percentage of the estimate subtotal (5% of $2,000 = $100). The performance pay article says it is paid on the install job's commissionable base. I followed the article for the mechanism.
4. **Configurable Payroll screens.** Job filters, pay calculations (base times multiplier, percent on range, dollar on range) and custom payroll field import come from a 2021 video; the filter and calculation articles were not read. Pay on date wording also differs: the video said "payroll date" is when the invoice posts, the article says the next payroll date after job completion.
5. **Non-job forms and timesheet codes under Flexible Timekeeping.** The 2022 video says forms can be triggered by non-job event timesheet codes; the Flexible docs say non-job events exist only for scheduling. Whether the trigger still works for Flexible accounts is unknown.
6. **Deduct as job cost in bulk.** The article tells you to use the **PaysCommission** column of the pricebook template to enable Deduct as job cost, which looks like a column-name mix-up; check the exported template.
7. **Payroll Pro pay stubs (2022)** from a release-notes video; no current article was found.
8. **Simple Timekeeping and Manual Timekeeping** office-side switches, Office Timesheets setup, Payroll legal terms, pay frequency and GPS timekeeping were not read; pay frequency requires Support.
9. **Payroll Dashboard adjustment fields** differ slightly between articles (Adjustment Amount versus Rate times Quantity); expect small screen differences.
10. **Pay-plan numbers** (conversion tiers, trips, review payments, commission percentages) are single-owner anecdotes from podcasts, not ServiceTitan guidance; legal, tax and review-platform rules are not covered by the sources.
