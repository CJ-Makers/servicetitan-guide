---
topic: memberships-agreements
title: Memberships and service agreements
last_verified: 2026-12-10
newest_video_source: 2026-10-01
help_articles_checked: 35
---
# Memberships and service agreements

## Quick answers

- **Membership or service agreement?** Memberships are the prebuilt, repeatable residential plan (quick sale, often in the field). Service agreements are the custom commercial contract (site walk, proposal, many pieces of equipment, sold from the office). Small commercial sites with one or two units can use a commercial membership. See "Decide first". [D][V:NAy2VJeSpK8]
- **Where do I build a membership?** **Settings > Invoicing > Membership Types**, then create a type with the wizard (Basics, Billing, Recurrences, Review). See "How to create a membership type". [D]
- **Deferred revenue or revenue at the point of sale?** Your accountant decides. Deferred needs account configuration from Support, liability and income GL accounts, and a plus and minus task pair on each recurring service invoice template. See "How to set up deferred revenue on a membership". [D][V:D2s-cbj65sU]
- **How does a membership get activated?** Adding the membership's sale task (a price book service item) to an estimate or invoice, or using **Sell Membership** on the customer or location record. See "How to sell a membership from the office" and "in the field". [D]
- **Which discount does a member get?** The greater of the membership type discount and the price book **Member Price**, never both. See "How to set member discounts". [D][V:D2s-cbj65sU]
- **How do the included visits get booked?** Recurring services create recurring service events (RSEs) on **Follow Up > Recurring Service Events**; the office calls the member and clicks **Book Job**. See "How to work recurring service events". [D]
- **How do I bill monthly members automatically?** **Accounting > Recurring Billing > Automatic Billing Rules**. See "How to set up automatic billing rules". [D]
- **Which card gets charged?** The preferred payment method on the membership; if none, the customer's primary card, then each stored card until one works. If a preferred card fails, the charge fails. See "How to fix failed or unattempted payments". [D]
- **How do I stop failed charges from expired cards?** Membership Renewal Protection (paid, set up through ServiceTitan Payments, no American Express). See "How to protect stored cards". [D][V:k1EeGyqt0y0]
- **How do I renew expiring memberships?** **Follow Up > Expiring Memberships**, build renewal estimates, call, then **Sold/Convert**. Ongoing memberships do not expire. See "How to renew memberships". [D]
- **Can I pause a membership?** Yes: set Status to **Suspended**. It leaves billing runs and stops the member benefits, but its recurring events stay bookable. See "How to suspend, cancel or delete a membership". [D]
- **What is Boost Membership Sales?** A Titan Advisor checklist (10 setup steps, 9 points) for getting memberships configured correctly and sold on non-member jobs. See "How to work the Boost Membership Sales checklist". [V:D2s-cbj65sU]
- **How do visit templates fit in?** A visit template is a reusable visit (window, job type, hours, services, materials). Link visit templates to a service agreement template and every new agreement starts with those visits. See "How to build visit templates and link them". [D]
- **How do I see if a service agreement makes money?** The agreement's **Profitability** tab (planned versus pull-through work, budget versus actual). See "How to track pull-through work and profitability". [D]
- **How do I report on memberships?** A custom report on the **Customer Memberships** template (custom reports need the Works package or a legacy plan). See "How to report on memberships". [D]

## Contents

1. What this covers and who it is for
2. Before you start (permissions, account configuration, decisions)
3. Procedures: memberships (types, price book items, deferred revenue, recurring services, discounts, selling, recurring events, billing, cards, renewals, status changes, permissions, reports, Titan Advisor checklist, reminders, voice agent rules)
4. Procedures: service agreements (templates, visit templates, building an agreement, status and cancel, billing, renewals and edits, pull-through and profitability)
5. Best practices and benchmarks
6. Troubleshooting and gotchas
7. Changed over time
8. Variants by business type
9. Related guides, official docs, sources, unverified items

## What this covers and who it is for

- **Memberships** (residential service and replacement mainly, any trade): plan setup, recurring services, member discounts, selling in the office and the field, billing, renewals, status changes, reporting. [D]
- **Service agreements** (commercial service and replacement mainly; also residential service and property care in newer articles): templates, visit templates, agreement building, billing, renewals, pull-through work, profitability. [D]
- **Who does it:** administrators set up types, templates and price book items; office staff and CSRs sell, bill and book recurring visits; accountants own GL accounts and billing runs; technicians sell in the Field Mobile App. [D]
- **Needs Support (Technical Support or your Customer Success Manager, CSM):** the membership pricing table, deferred revenue, selling from the office, renewing without a job, bulk renewal estimates, visit templates, deferred revenue and pull-through for service agreements, bulk renewal of agreements, and "required recurring event selection" on job types. [D] Membership Renewal Protection is a paid add-on set up through ServiceTitan Payments. [D]
- **Plan limits:** custom reports (including the Customer Memberships template) need the Works package or a legacy plan; Starter and Essentials accounts get built-in reports. [D] Visit-template linking on service agreement templates was announced as available with Core. [D]

## Before you start

**Decide first: membership or service agreement** [D]

| | Membership | Service agreement |
|---|---|---|
| Typical customer | Single home | Buildings, chains, campuses, schools, hospitals |
| Equipment | Usually 1 to 3 | Usually 3 to 100+ |
| Typical price | About $100 to $400 | About $1,000 to $100K |
| Sold by | Technician or CSR, no proposal | Office, after a site visit, with a proposal |
| Billing | Upfront, monthly, every other month, quarterly, bi-annual, annual | Same, plus **Time of Service** (invoice only after a visit) |
| Renewal | Fixed plans renew with a renewal task; ongoing plans do not expire | Auto-renew or expire on a date |
| Extras | Discounts, add-ons | Account manager, not-to-exceed limit, SLA notes, budget versus actual, custom PDF |

A practitioner's rule of thumb: use agreements for roughly 15 or more units; use a commercial membership for one or two residential-type units. [V:NAy2VJeSpK8] If unsure, ask your CSM. [D]

**Permissions** (names as they appear) [D]
- Employee permissions (**Settings > People > Employees > Edit > Permissions**, section "Memberships, Campaigns, & Follow Ups"): **Edit Membership type**; **Edit Recurring service type**; **Edit customer membership**; **Sell or renew a membership from customer or location**; **Access Dismiss button on Recurring service events page**.
- Technician permission (**Settings > People > Technician > Edit > Permissions**): **Mobile add on checkbox** (shows the APPLY MEMBERSHIP ADDON button).
- Role-level equivalents: **Settings > People > Role Permissions**.
- Service agreements: **Create/Edit Service Agreement Templates**, **Create/Edit Service Agreements**, **Edit service agreement status**, **Edit duration and billing schedule** (off for every role by default; an administrator must turn it on). [D]

**Have ready**
- Liability and income GL accounts (if deferred), mapped in your accounting system. [D]
- Business units, job types, tags, categories you will attach to recurring services and sale tasks. [D]
- A decision on first-visit timing and visit spacing (see Best practices). [V:NAy2VJeSpK8]
- For deferred revenue: your accountant's sign-off. The sources give ServiceTitan setup guidance, not accounting advice. [V:D2s-cbj65sU][V:DCiGo_VPlkQ]

## Step-by-step procedures: memberships

### How to create a membership type
1. Click **Settings** in the top toolbar, then **Invoicing > Membership Types**. [D]
2. Click **Create Membership Type** (some screens say **Add**). [D]
3. **Basics:** enter **Name** (shows on estimates and invoices) and optional **Display Name** (shows in the Customer Portal and in the invoice summary, for example "Gold Membership"). Click **Save & Next**. [D]
4. **Tags:** pick existing tags or **Create New Tag**. The tag lands on the customer and location while the membership is active, and technicians see it on the job in the mobile app. [D]
5. **Duration & Billing Options:** choose **Duration**: **Ongoing** (billed periodically, never expires) or **Fixed** (set **Expires After** in months). Choose **Billing Frequency**: monthly, every other month, quarterly, bi-annually or annually; fixed plans can also be paid upfront. [D]
6. Click **Add another option** to give one type several choices (for example ongoing monthly plus a fixed 12-month prepaid). The customer picks at the point of sale. Do not build separate "Gold monthly" and "Gold annual" types. [D][V:D2s-cbj65sU]
7. **Discounts:** see "How to set member discounts". [D]
8. **Locations:** apply to one service location (typical) or all of the customer's locations. [D]
9. **Billing:** under **Create Prices** choose **Yes** to use the membership pricing table (account configuration required), answer the billing and renewal questions, and enter prices for selling, billing and renewing each option. Choose **No** to set prices on the price book tasks yourself. [D]
10. **New Sale Task:** pick an existing sale task or **Create New Task**. [D]
11. **Renewal Task:** needed only if any option is fixed duration. [D]
12. **Billing Template:** needed only for recurring billing. If you use the pricing table, the billing item on the template must be priced at $0. [D][V:D2s-cbj65sU]
13. **Recurrences:** click **Add Existing Service** or **Create New Service**, then set **Event Offset** (weeks or months) for the first visit. [D]
14. **Revenue Recognition:** pick **Point of sale** or **Deferred** (deferred needs account configuration). [D]
15. Review the summary; use **Clone** to copy the type. [D]

What to expect: edits to a type do not change memberships already sold, except member discounts and deferred revenue recognition. [D] A membership type must exist before technicians can sell it. [D]

Tip from a Titan Advisor walkthrough: tag at least half of your types, give every type at least one duration and billing option, and make sure 90% of types have a sale task. [V:D2s-cbj65sU]

### How to create the price book items a membership needs
Create these in the wizard or at **Settings > Pricebook > Services** (all membership items live there). Only membership items are allowed on membership billing invoices. [D]

1. **New sale task:** Details tab: code, name, description, price (the membership price collected at sale), **General ledger account** (liability, if deferred), and the **Deferred revenue** checkbox if deferred. Commission tab: any sale bonus. No sold hours needed. Workflow tab fills in the membership automatically. [D]
2. **Renewal task:** same fields; the Workflow tab holds the renewal length in months. [D]
3. **Billing task** (ongoing plans): put it on the billing template. Price is what the member is charged each billing run (or $0 with the pricing table). Tick **Exclude from Pricebook Wizard**; liability GL account; **Deferred revenue** checkbox if deferred. Its Workflow tab must not start or renew a membership. [D][V:D2s-cbj65sU]
4. Give sale and renewal tasks a category, or technicians will not find them in the mobile pricebook; sold items show a "Membership Sale" tag in the mobile app. [V:D2s-cbj65sU][D]
5. Name sale, renewal and billing tasks so nobody confuses them. [V:D2s-cbj65sU]
6. To bundle add-ons (water heater, humidifier) onto a plan, use task workflows that add recurring services and update the billing template, so the customer gets one invoice and one payment. [V:ldzdEb8WJss]

### How to set up deferred revenue on a membership
Deferred means the sale sits in a liability account and moves to income as visits happen. Point of sale means revenue is recognized immediately. [D]

1. Ask Support to enable deferred revenue, then set **Revenue Recognition** to **Deferred** on the membership type (Recurrences step). [D]
2. On each recurring service's invoice template add two items: a **positive** item with an **income** GL account and a **negative** item with the **liability** GL account. Tick **Deferred revenue** on the negative item only, and **Exclude from Pricebook Wizard** on both. [D]
3. If your account has the auto-calculation enhancement, use $1 plus and $1 minus items; otherwise enter matching dollar amounts per template. [D] The customer's invoice nets to zero while the books move the money. [V:D2s-cbj65sU]
4. Map sale, renewal and billing tasks to the **liability** account. [D][V:D2s-cbj65sU]
5. On the recurring service, leave **First visit already complete** unchecked, or revenue recognition for the first visit can be skipped. [D][V:2E16gnl3rR4]
6. Avoid an ongoing duration on recurring services that have a fixed number of visits; deferred revenue then calculates incorrectly. [D]
7. Run the three audit reports from the help center and fix what they list: **Incorrect GL Setup for Recurring Services**, **Incorrect Location Recurring Services Marked as First Visit Complete**, and (per the video) an incorrect deferred revenue billing templates report. [D][V:D2s-cbj65sU]

Dismissing a deferred-revenue recurring event recognizes revenue according to the setting in **Settings > Membership types**. [D]

### How to create a recurring service type
1. **Settings > Invoicing > Recurring Service Types > Create Recurring Service Type**. [D]
2. Basics: **Name**, **Tags** (applied to the service location), **Invoice template** (usually totals $0.00 because the membership is billed separately), **Display Name**, **Estimated Labor Cost**. [D]
3. Job type details: **Business Unit**, **Job Type**, **Arrival Window** and **Job Start Time** (both may need account configuration), **Priority**, **Campaign**, **Job Summary**. Missing business unit, job type, campaign, arrival window or start time makes events "Not Bookable". [D]
4. Schedule: **Recurrence Type** (Weekly, Monthly, Seasonal, Daily) and **Recurrence Interval** (Monthly with interval 6 means every 6 months); for Seasonal pick **Recurrence Months** and set total visits equal to the number of months. **Duration Type**: continuous or a fixed **# of Total Visits**. [D]
5. **First visit already complete:** tick it only when a visit is actually done at purchase, and do not use it on deferred-revenue plans (see "How to set up deferred revenue on a membership"). **Auto-adjust events based on previous completion date** is for daily types only and cannot be edited later. [D]
6. Click **Save**. One type can be reused on several membership types. [D]

Notes: events show up to 12 months ahead by default (up to 36 is possible but not recommended for performance). [D] Recurring services and events live on the **location**, not the customer. [D]

### How to set member discounts
1. **Type-level:** in the wizard, **Basics > Discount**. Choose **All services**, **Business Units** or **Categories** (the most common) and enter percentages. [D]
2. Options: **Do not discount if percentage is set to 0%** (0% really means no discount and overrides a price book member price); **Allow proportional markup of standard price on $0 items** (enter $90 on a $0 item with a 10% discount and the invoice shows a $100 standard price and a $90 member price); **Show membership saves on customer facing invoices** (untick to hide savings). [D]
3. **Per item:** **Pricebook > Services** (or **Equipment**) > **More > View/Edit Item** > **Member Price**. Materials need Support to enable. You cannot enter $0 as a price (zero reads as blank); use the type discount for 100%. [D]
4. If both a type discount and a member price apply, ServiceTitan uses the greater discount. Example: task $100, member price $90, type discount 20% gives $80. With several memberships it picks the best. [D][V:D2s-cbj65sU]
5. Members see a **Member Discount** section on invoices and estimates; non-members see **Potential Savings**. Both can be switched off through Support. [D]

### How to sell a membership from the office
1. Open the estimate or invoice. Estimate: **+ Task**; invoice: **Add a task**. Search the membership **sale task** by code or keyword. [D]
2. Pick **Duration & Billing** if the type has several options. [D]
3. Click **Save**, **Save & Select Equipment**, or **Save & Apply Add-on**. [D]
4. Without a job: open the customer or location and click **Sell Membership** (needs the **Sell or renew a membership from customer or location** permission and account configuration). In **Create Membership Sale Invoice** choose **Business Unit**, **Membership Sale Task**, **Duration / Billing**, **Apply Membership Discount to** (all locations or one), and **Recurring services Location** (or **Don't add any service**), then **Create**. [D]

Gotchas: the membership activates immediately when the task is added, even if the job is later; deleting the sale task deletes the membership. [D]

### How to sell a membership in the field
1. Open the job (or work order for commercial) and tap **Estimates**, open the estimate, **Edit** the items, **Add Items**. [D]
2. Find the item with the **Membership Sale** tag, tap **Add**, pick **Duration & Billing** if offered, then **Add to Estimate**. The estimate shows member savings when presented. [D]
3. To sell on an invoice instead: job **Invoice** tab > **Add > Invoice Item** > the sale item > **Add to Invoice**. [D]
4. Add-ons, attached equipment and renewals are also sold from the app; the technician needs the **Mobile add on checkbox** permission for add-ons. [D]

A 2017 customer clip described the same idea: add the membership with one button and the customer sees the savings immediately. [V:d221GVRGByo]

### How to work recurring service events
1. **Follow Up > Recurring Service Events.** Filter by date range, recurring service type, Booking Availability (**Bookable** or **Not Bookable**), preferred technician, business unit, customer, zip, city, zone, membership status, tags. Exclude Canceled and Deleted to hide dead memberships. [D]
2. Open an event, use the phone or email, then **Book Job** (or **Actions > Book Event**). If you cannot reach the member, click **Log a follow-up**, add notes, tick **Successfully reached the customer** if true, and optionally change the event date. [D]
3. Bulk: select events, then **Dismiss Events** or **Book Events** (optional start date, technician, **Book with Confirmation** toggle). [D]
4. A booked event on a **Suspended** membership shows a warning first. [D]
5. To force CSRs to use the event: **Settings > Operations > Job Types > Edit**, tick **Make selecting a Recurring Service Event required when booking jobs if Recurring Service Events exist for the location**, **Save** (account configuration). On the Call screen click **Use Recurring Event**. [D] Titan Advisor wants this on at least 60% of recurring-service job types. [V:2E16gnl3rR4]
6. To attach an event to an already booked job, its invoice must be **Pending**. [D]
7. Extra items sold on a member visit are regular charges, not membership billing. [D]

Working method from practitioners: one owner; filter by due date to split calls between people, or by ZIP to cluster by geography. [V:NAy2VJeSpK8]

### How to run a manual billing run
1. **Accounting > Recurring Billing** (the help center's FAQ also writes **Accounting > Batch Export Transactions > Recurring Billing**). [D]
2. In **Create Run** enter start and end dates and click **Search Customers**. [D]
3. Review **Ready to Bill** and **Action Required**. Alerts: Primary Payment Method Missing Payment Processor, Primary Payment Method Invalid, No Billing Template, Business Unit Payment Error (the last needs Support). [D]
4. Select the rows (top checkbox, then **Select All** if needed), click **Generate And Charge Invoices**, name the run, confirm. A "Recurring billing run is complete" alert appears; click **View Result**. [D]
5. The run creates up to three **Pending** batches (Successful, Failed, Unattempted). Review and post them like any batch; the run does not post them. [D]

Cautions: once an invoice is generated the next billing date moves forward even if the invoice is unpaid, so unpaid ones will not reappear in your date range; use **Billing History**. [D] A very wide date range can double bill customers. [V:7ch4kRu4-Gc][V:WBx8KVwCFFw]

### How to set up automatic billing rules
1. **Accounting > Recurring Billing > Automatic Billing Rules > Create a Rule**. [D]
2. Fill in: the range of next-billing days (for example 1 to 14), **Automatically generate invoices on the _ of the month**, **Automatically bill invoices on the _ of the month** (same day unless you must review first), **Apply this rule to the following Membership types** (blank means all), and **Apply this rule to service agreement invoices** if it should include agreements. Click **Create**. [D]
3. Cover the whole calendar. For billing days after the 28th, create one rule for the 28th to the 31st (for example invoice day 30, bill day 30) so short months do not push members onto uncovered dates. [D]
4. Use **View Rules** to edit or delete. Deleting a rule after invoices were generated still bills them by the old date. New rules are not retroactive. [D]
5. Two approaches from the field: one rule per day of the month (28 to 30 rules) so each member is billed on their own day, or buckets (for example the 4th to the 15th) with fewer rules but later billing for some members. [V:WBx8KVwCFFw][V:7ch4kRu4-Gc] A single 1st-to-31st rule can charge a late-month sale immediately and again the next day. [V:7ch4kRu4-Gc]
6. For service agreements, a rule covers every agreement invoice that fits its dates; as of March 2026 you could not choose individual agreements. [V:7ch4kRu4-Gc]

Titan Advisor targets (video): at least 96% of billing transactions successful over a rolling 30 days earns two points, over 87% earns one; at least one service-agreement billing run in 30 days earns two points. [V:WBx8KVwCFFw][V:7ch4kRu4-Gc]

### How to fix failed or unattempted payments
1. On the **Recurring Billing** screen open **Billing History**. **Incomplete** shows runs with unpaid invoices; **Complete** shows finished ones. [D]
2. Open a run; use **Failed Payment**, **Unattempted Payment** and **Paid** tabs. Unattempted means no payment method or a non-automatic preferred method such as cash or check. [D]
3. Click the invoice number, **Add a payment**, enter it, **Save**; refresh and the invoice moves to **Paid**. [D]
4. Fix the cause: update the customer's stored method, then **Edit** the membership and choose **Preferred payment method**; add a **Billing Template** if missing. [D]
5. To stop automatic charging for a member, set cash or check as the preferred method and collect manually. [D][V:WBx8KVwCFFw]
6. Download a run as .XLSX with **Download**. [D]

Card order (see "Unverified or conflicting items"): preferred card only; otherwise the primary card, then each stored card until one succeeds. [D] For service agreements, only the payment method on the agreement is charged; if none, the invoice is still generated and lands in **Unattempted Payment**. [D]

Missed billings: **Create Run**, set the dates to today, **Search Customers**, click **Next Billing Dates Prior To**, then **Update Next Billing Date** (optionally with skipped invoice dates). [D]

### How to protect stored cards (Membership Renewal Protection)
1. Contact the ServiceTitan Payments team to enable it; it is account-configured and carries additional fees (price not stated in the sources). [D][V:k1EeGyqt0y0]
2. In Titan Advisor it appears under Business sections > Accounting > Optimization as "Prevent membership billing failures"; the setup item is "Enable membership renewal protection". [V:k1EeGyqt0y0]
3. What it does: on the first of each month ServiceTitan checks stored cards with the card brands and updates changed numbers and expirations; processing can take up to seven business days. [D]
4. It tries cards charged for a membership in the last 60 days. Visa, Mastercard and Discover are covered; American Express is not; not every bank cooperates, including lost or stolen cards unless a new card was issued. [D][V:k1EeGyqt0y0]
5. To see results, create a custom report on the **Updated Credit Cards** template and run it (columns: updated date, customer, card type, new last four, new expiration). [D] The video described a monthly emailed report instead. [V:k1EeGyqt0y0]

### How to renew memberships
**Bulk from Follow Up** [D]
1. **Follow Up > Expiring Memberships.** The default window is the next two weeks. Filters: Business Unit, Membership type, Start and End, **Opportunity Status** (Not Attempted, Unreachable, Contacted, Won, Dismissed), Membership Tags.
2. Build estimates first: select rows, **Bulk Edit > Build Estimates** (needs account configuration). **Bulk Edit > Set Renewal Membership** sets the renewal type and billing.
3. Click an **Opportunity Status**, then **Call the customer**. If they renew, open the renewal estimate, **Sold/Convert**, then **Add a payment** on the new invoice. If they decline, **Dismiss**. If you cannot reach them, **Log a follow-up**.

**Without a job** [D]
1. Open the customer record, click the membership, **Renew Membership**. Pick the **Membership Renewal Task** and **Duration / Billing**, then **Create**. The invoice summary reads, for example, "Gold Membership Renewal". Needs account configuration.

**In the field** [D]
1. Add the renewal task to the job's estimate or invoice. With several memberships, pick which one is renewing.

Notes: the **Renew Membership with** field on the customer membership sets the default renewal task. [D] The **Potential Membership Renewal** tag appears when you book a job for a member whose plan expires within about 3 months (configurable). Keep that tag name unchanged or tracking breaks. [D]

### How to suspend, cancel or delete a membership
1. Open the customer, click the membership, click **Edit**. [D]
2. **Status** options: **Active**, **Suspended**, **Expired**, **Canceled**, **Deleted**. [D]
3. **Suspended:** paused from billing (not in Charge Members or automatic runs), member does not receive benefits, related recurring services stay active and bookable. To resume, set the status back to **Active**. [D]
4. **Canceled:** pick a **Cancellation date** (blank means today). Discounts and recurring services stop on that date; events after it are canceled. Only Not Attempted or Dismissed events disappear; booked events or ones with logged follow-ups stay visible. The membership stays on file for reactivation, and a refund may be due. [D]
5. **Deleted:** permanent, removed from history and reports, cannot be restored. Use only for mistakes. Cancel instead. To stop staff deleting, remove **Edit customer membership**, which also removes their ability to edit active memberships. [D]
6. Tags set on the membership type disappear on expiry, cancel, delete or suspension; tags set on the sale or renewal task's Workflow tab stay. [D]

### How to set membership permissions
1. **Settings > People > Employees > Edit > Permissions**, section "Memberships, Campaigns, & Follow Ups"; tick or untick the five permissions listed under "Before you start". **Save Changes**. [D]
2. Technicians: **Settings > People > Technician > Edit > Permissions > Mobile add on checkbox**. [D]
3. Consider limiting who can dismiss recurring service events (new staff, outside answering services). [V:WvL4aMopZ1E]

### How to report on memberships
1. Create a custom report on the **Customer Memberships** template. Default columns include customer, membership type, status, activation method (New Sale, Renewal, Manual, Imported), sold by, from, to, next billing date and address. Add sections for dates, sales and renewals, recurring service job details and deferred revenue. [D]
2. Filters: Sold On range, From to To (active during any part), business units, type, status, **Status As Of Date** for history. For deferred revenue add **Deferred Revenue As of Date** and **Deferred Revenue Invoice Status** (choose **Exported** to match your accounting software; account configuration required). [D]
3. Create another report on the **Recurring Service Events** template to check that sold plans are actually getting visits scheduled (include job scheduled date). [V:dhlD4Al1xPM]
4. Schedule the reports so they arrive by email. [V:dhlD4Al1xPM]
5. Other help center reports: Membership Summary, Memberships Sold By, Recurring Services for Aging Equipment, Updated Credit Cards. [D]
6. Titan Exchange membership dashboard (video path): **Settings > Titan Exchange > Networks** (subscribe), **Library > Dashboards**, search "membership", tick it and **Pull**. It shows growth, retention, events completed, conversions and member value. [V:D2s-cbj65sU]

### How to work the Boost Membership Sales checklist in Titan Advisor
Path: rocket icon > Lead generation > Acceleration > **Boost Membership Sales** card (9 points; needed to leave the Launch stage). [V:D2s-cbj65sU] Ten steps, each with a success criterion:
1. **Tags** on at least 50% of active types (membership type > Basics > Tags).
2. **Duration and billing options** on every active type.
3. **Discounts** on every active type, or member pricing on price book service items.
4. **Sale task** on at least 90% of active types; liability GL account, a category, and a workflow that creates and activates the membership.
5. **Billing template** on every ongoing type; its task is the installment (often $0 with the pricing table) and must not sell or renew.
6. **Billing templates reviewed** for deferred revenue so billing tasks never restart a membership.
7. **Recurring services set for deferred revenue:** plus and minus items with GL accounts.
8. **Invoice templates checked:** plus hits income, minus hits liability.
9. **Sale and renewal tasks** mapped to the liability account.
10. **No recurring service marked "First visit already complete"** on deferred memberships.

Usage points: share of invoices carrying a membership sales task on jobs completed by non-members in the last 30 days; over 10% earns 2 points, over 20% earns 4. [V:D2s-cbj65sU]

Related Titan Advisor items: "Use recurring services to keep your revenue steady" (six setup criteria; utilization is the share of events in the last 90 days that are scheduled, in progress, completed or dismissed; over 31% earns 2 points, over 60% earns 4) [V:2E16gnl3rR4]; "Process recurring membership payments" (6 points; also needs at least 83% of recurring memberships with a stored or preferred method) [V:WBx8KVwCFFw]; "Get customized membership metric reports" (3 points; run or schedule Customer Memberships reports in over 10% of weeks in the past 60 days for 1 point, over 20% for 2, plus Recurring Service Events reports in over 10% of weeks for 1) [V:dhlD4Al1xPM]. Point values change; treat them as targets, not facts.

### How to automate recurring-service reminders
1. 2022 method: **Marketing > Create Campaign > SMS text messages: recurring service event follow-ups**; Chat must be on. Name it, choose a launch date (earliest tomorrow) and a tracking number, use the prebuilt "30-day recurring service reminder" audience, add your online booking link, pick a send time, optionally add a second text 10 days later, send a test, then **Schedule Text Message**. Replies land in Chat. [V:m87c2dUQMP8] Menus and package names may have changed; the help center has an article titled "Create Recurring Service Campaigns using SMS". [D]
2. Send to members in three or four waves, not all on one day, so the phones can cope. [V:SwiEIcyRNq0][V:0avqOANe5yg]
3. With Marketing Pro and Atlas, membership renewals and seasonal tune-ups are among the pre-built campaign types, targeted by service history and equipment age. [V:Fg8SCDwoF6Q][V:e-uYtIW7LKY]

### How to control when the voice agent books recurring services
1. **Settings > Voice Agent Settings > Skills and Capabilities > Recurring Service Scheduling.** [D]
2. Choose **Eligible From** (the service date is the earliest booking date) or **Eligible Until (Due By)** (the latest), and set a grace period in days before and after. USA and Canada only. [D]

## Step-by-step procedures: service agreements

### How to create a service agreement template
1. **Settings > Operations > Service Agreement Templates > Add** (needs **Create/Edit Service Agreement Templates**). Templates cannot be deleted, only deactivated; edits affect only future agreements. [D]
2. Enter **Name** (internal), optional **Display Name** (pre-fills the agreement name) and a **Tag** (shows when the agreement is Activated). [D]
3. **Channels** (required): **Office**, **Mobile**, or both. For Mobile choose **Payment Method Required** or **Not Required**, and review the Agreement, Payment and Renewal Authorization text (each required, up to 500 characters). [D]
4. **Revenue Recognition:** **Immediate Recognition** (income GL account plus the billing item), or **Deferred Recognition** with **Percent-complete** (recommended) or **Straight-line**. [D]
5. For deferred: pick the **Liability General Ledger Account**; choose how **Canceled Agreements** are handled (always, give the option (recommended), or never create a charge or refund invoice); for percent-complete pick the **Negative Liability** and **Positive Income** services; for straight-line pick the income account. A billing service is required. Deferred needs account configuration. [D]
6. Optional defaults: pricing rule, document template design, agreement summary, duration, **Visit Templates**, billing schedule, payment term (customer default, custom, or none), **Auto-renew** (Enabled or Disabled), start date logic, pricing logic (per-visit or agreement-level), material and labor markup percentages. [D]

Worked example (percent-complete): visit 1 estimated cost $300, visit 2 $100, agreement price $500. Visit 1 recognizes 75% ($375), visit 2 25% ($125). [D]

### How to build visit templates and link them
1. **Settings > Operations > Service Agreement Templates > Visit Templates tab > Add New Template.** Account configuration required. [D]
2. Visit details: **Visit Name**, **Visit Recurrence** (**Repeat** or **Do not repeat**), **Visit Window Length** (repeating only), **Visit Window** start and end (the year fills in from the agreement), **Visit Price** (used only with per-visit pricing). [D]
3. Job details: **Job Type**, **Business Unit**, **Marketing Campaign**, **Priority**, **Arrival Window**, **Job Start Time**, **Preferred Technician**. [D]
4. Cost estimates: **Labor Hours** (or **Use calculated hours**), **Labor Cost/Hour**, **Material Cost** (or **Use calculated cost**). Then add **Services**, **Materials** and covered **Equipment** types; optional **Task Summary** copies to the job summary. Click **Save**. [D]
5. Link to an agreement template: open it (**Settings > Operations > Service Agreement Templates**), select one or more active templates in **Visit Templates**, **Save**. New agreements from that template start with those visits in the **Scope of Work** step. [D]
6. To add one manually: in **Scope of Work** click **Add Visit** and pick an active template. Edit afterward as needed; edits to the template do not change past agreements. [D]
7. Optional minimum spacing between two visit templates is set on the **Visit Template Relationships** tab (account configuration). [D]

Example: a heating and cooling company links Spring Tune-Up and Fall Tune-Up templates to its maintenance agreement template so every new agreement has both visits. [D]

### How to build and activate an agreement
1. Open the customer's **Service Agreements** section (or the location) and create a new agreement; the wizard has seven steps: Summary and design, Locations and contacts, Equipment, Scope of work, Pricing, Billing schedule and payment terms, Preview and send. [D][V:DCiGo_VPlkQ]
2. Pick the template and business unit; this makes a proposal. Add summary text and a document design (PDF). [V:DCiGo_VPlkQ]
3. Scope of work: set duration, **auto renew** and start date; add or generate visits, each with a window, job type, estimated hours and material cost. Estimate only the planned work, not repairs. [V:DCiGo_VPlkQ]
4. Pricing: per-visit pricing or agreement-level pricing, with cost and markup; optionally attach a client-specific pricing rule that applies to all jobs at the location while the agreement is active. [D][V:DCiGo_VPlkQ]
5. Billing: frequency, payment terms (due on receipt, net 30, net 60), payment method, billing address. [V:DCiGo_VPlkQ]
6. Send the proposal (PDF or e-sign), then set status. [V:DCiGo_VPlkQ][D]

Status values: **Draft, Sent, Rejected, Accepted, Activated, Auto-renew**; **Canceled** is set from the header **Status**. Edit status from the **Service Agreement** list (needs **Create/Edit Service Agreements** and **Edit service agreement status**). [D] Only **Activated** agreements are billed. [V:7ch4kRu4-Gc]

### How to cancel or edit an active agreement
1. Cancel: open the agreement, click **Status**, choose **Canceled**, **Update Status**, then **Cancel Agreement**. It is immediate and cannot be undone or edited afterward; unscheduled visits are dismissed and deferred revenue is adjusted. If auto-renew had already generated the next cycle, that cycle becomes **Rejected**. [D]
2. Edit instead of rebuild: on an Activated agreement you can add covered locations (**Locations > Add Locations**), change the bill-to customer, and use **Edit Duration and Billing Schedule** from the three-dot or **More** menu. Needs the **Edit duration and billing schedule** permission; edits go to the **Audit Trail**. [D]
3. If the agreement is in **Auto-renew** status, the only change allowed is **Rejected**, to stop it activating. [D]

### How to bill service agreements
1. Activate the agreement with a recurring billing schedule (monthly, every other month, quarterly, every six months or annual; **Time of Service** bills after each visit). An upfront lump sum is not recurring billing. [D][V:7ch4kRu4-Gc]
2. Run **Accounting > Recurring Billing** exactly as for memberships. The billing day follows the agreement's start day of the month, so your date range must include it (an agreement started on the 1st will not appear in a 2nd to 31st search). [V:7ch4kRu4-Gc]
3. For commercial customers without cards, a manual run can generate invoices only, then you email them; many do this manually for the first months before adding rules that include service agreement invoices. [V:DCiGo_VPlkQ]
4. Make sure each agreement has a payment method; if not, the invoice is still created and the next billing date advances. [D]

### How to renew agreements and change prices in bulk
1. **Follow Up > Service Agreements > Service Agreements**, select agreements, **Actions > Renew Agreements**, confirm. Only **Activated** agreements renew; each renewal is created as **Draft**. Errors (deactivated business unit, customer or template; already renewed) are shown in **View Errors** with a **Re-run Renew Agreements** button. Needs account configuration. [D]
2. For price increases: select **Draft** or **Auto-renew** agreements, **Actions > Change Prices**, enter a dollar or percent increase (or bulk field changes such as account manager or business unit), apply, and review the summary of updates and skips. [D]
3. Set **Auto-renew** on the template or per agreement; the **Service Agreements Auto-Renewing This Month** report lists what is coming. [D]

### How to track pull-through work and profitability
1. Link jobs: on **Call Booking**, **Service Agreement > Attach Agreement**, choose the active agreement, **Attach to Job**, **Book job**. Or open the job, **Edit Job**, set **Service Agreement**, **Save**. [D]
2. Link estimates: **Edit Estimate**, **Service Agreement** dropdown, **Save**. Revenue and cost post when the estimate is sold and its job is completed. [D]
3. Rules: one agreement per job or estimate; a job is either an agreement visit or pull-through, never both. Needs account configuration. [D]
4. Read results on the agreement: **Pull-Through Work** (revenue from jobs, gross margin per job, pull-through gross margin, total cost, job and opportunity tables) and **Profitability** (Total, Planned and Pull-Through gross margin, pull-through revenue multiplier, budget versus actual, per-visit expense details). [D]
5. For clean numbers, book repairs found on a visit as separate jobs, not on the visit. [V:DCiGo_VPlkQ] Visits carry expected hours and costs, so you can compare against actuals and reprice at renewal. [V:gksjZyGOyGQ]
6. Built-in reports include Service Agreements Activated Last Month, Auto-Renewing This Month, Service Agreement Visits, and an exception dashboard; build custom reports on the service agreement and visit data sets. [D][V:DCiGo_VPlkQ]

## Best practices and benchmarks

- **Memberships are not the profit center.** A consultant said memberships exist to keep customers "in your circle" for repairs and replacements, so every extra minute of admin erodes margin (2024). [V:NAy2VJeSpK8]
- **Do not over-customize.** Letting customers cherry-pick or editing each sale for 20 minutes makes plans unmanageable. [V:NAy2VJeSpK8]
- **Build plans around the number of systems** ("one system", "two systems", tank versus tankless) so the plan tells the CSR the visit length and pre-fills the visit. [V:NAy2VJeSpK8]
- **Time the first visit.** The same consultant advised a first visit about 6 months after sale (second at 12) so members have "skin in the game" and visits stagger instead of piling into March and September; her example showed an immediate first visit on a $200 plan paid monthly leaving the shop roughly $90 negative. [V:NAy2VJeSpK8]
- **Outreach cadence:** contact, then every 2 weeks, three times, then dismiss (about 2.5 months); the event returns for expiration or another visit. [V:NAy2VJeSpK8]
- **One plan beats three weak tiers.** An HVAC and plumbing company replaced three leaky tiers (a 10% tier sometimes got the 15% tier's discount) with one plan in about three weeks and reported 28% membership conversion in May against 19% the year before (2024, self-reported). [V:kCk_viGmDTE] Another company reported service conversion rising from about 10% to 27% after a new membership plan (2024, self-reported). [V:qQkNVQPYvfY]
- **Member base target:** one trainer suggested 350 agreements per technician, so 10 HVAC technicians means at least 3,500 (2026). Everyone who can sell, CSRs and technicians, should. [V:4j0tgV6AZAY]
- **Daily huddle and a champion:** a 10-minute daily membership meeting took one HVAC company from 1,300 to 1,685 members in a year (2025, self-reported). [V:SwiEIcyRNq0]
- **Review billing monthly:** check failed runs, members with hand-changed dates, and active members who are not paid up but still getting visits; a dedicated membership coordinator is common in larger shops (2025). [V:0avqOANe5yg]
- **Benchmarks from a monitoring vendor (self-reported, 2025):** traditional take rate about 20%; target 40% or more sign-up and over 90% retention; day-one discounts as the only reason to join cause year-one churn. [V:cBkOnNZomsg] A 2026 vendor claim: roughly 80% of homeowners do not join memberships, and about 45% would pay $5 a month for a low-cost monitoring offer. [V:-tdv8xs13Q0][V:JnRgKvniyx0]
- **Why bother:** one trainer said members are about 2.5 times more likely to buy an install and worth about 5 times the lifetime value, with multi-trade benefits driving cross-sell (2026 reel, unverified). [V:PKzeQByGwVA] One owner launched a single four-trade membership, reached about 600 members quickly, and saw members become about 35% of business after two years (2026). [V:q2rBmu-suOQ]
- **Technician incentive:** one owner paid a residual spiff of $2 a month per $20-a-month membership to the technician who sold it (2020). [V:f97rHRdH1Ro]
- **Rentals:** memberships can run equipment rentals with a monthly rate, a maintenance event every 6 or 12 months and a billing rule that auto-charges cards (2024). [V:ai1ENet6hPY]
- **Commercial:** $1 of maintenance can produce $2 to $4 of repair and replacement work (2025). [V:QgaA3IhIfhU] Retention on commercial agreements is generally very high. [V:80sEY67O4yQ] Sell the cost of downtime: ask what a breakdown costs per hour. [V:9oeWlUiG7MQ] Treat agreements as a sales pipeline from prospecting, and capture equipment and site details in a site survey. [V:Ob67nzcBdR8]
- **Naming:** include scope and years in agreement names (for example "2025 to 2027") so the active one is obvious when a customer has several. [V:gksjZyGOyGQ]
- **Moving from memberships to agreements:** practice in a practice environment, deactivate the old membership to avoid double billing, and involve your CSM. [V:gksjZyGOyGQ]
- **Titan Advisor:** do big workflow changes in the off-season and judge the score by quarter, not by day. [V:kCk_viGmDTE]

## Troubleshooting and gotchas

- **Membership vanished after I sold it:** the sale or renewal task was deleted from the invoice, which deletes the membership. [D]
- **Membership started before the job date:** it activates the moment the task is on the invoice. [D]
- **Member price not showing:** the membership may not be Active. Discount missing: **Do not discount if percentage is set to 0%** may be ticked, or **Show membership saves on customer facing invoices** is off. [D]
- **Subcategories all discounted:** a discount on a main category flows to its subcategories. [D]
- **Event is "Not Bookable":** fill in the recurring service's business unit, job type, campaign, arrival window or job start time. [D]
- **Events remain after cancel:** booked events and ones with logged follow-ups stay; changing status will not remove them. Only deleting the membership deactivates all. [D]
- **Billing not running automatically:** the membership type is missing from every automatic rule. Check **View Rules** and use **Next Billing Dates Prior To** to catch missed dates. [D]
- **Billing rule on the 29th to 31st skips:** build one 28th-to-31st rule. [D]
- **Nobody paid but the date moved on:** use Billing History, not a new date search. [D]
- **Editing the type did not change existing members:** only discounts and deferred revenue recognition flow through. Changing a customer's membership **Type** updates billing but not their recurring services. [D]
- **Potential Member or Potential Membership Renewal tags missing:** they were renamed or deactivated; restore the exact names in **Settings > Operations > Tag Types** (colors and codes can change). [D]
- **Deferred revenue off by a lot:** check first-visit-complete flags, ongoing duration with fixed visits, and plus and minus items both hitting income or both hitting liability. [D][V:D2s-cbj65sU]
- **Cannot attach a visit to a job:** if the job is already linked as pull-through, it cannot also be a visit. [D]
- **Bulk renewal errors:** deactivated business unit, customer or template, or an existing renewal. [D]
- **Double billing risk:** avoid very wide date ranges and overlapping rules, and deactivate the old membership when converting to an agreement. [V:7ch4kRu4-Gc][V:gksjZyGOyGQ]
- **Texting members:** consent rules vary; confirm yours before copying a text campaign. [V:m87c2dUQMP8][V:SwiEIcyRNq0]

## Changed over time

- **2017:** renewals ran from a tracking page: **Upcoming Memberships**, a renewal task on each membership, **Renewals > Generate Quotes** or **Print Estimates**, emails sent one at a time, then **sold and convert**. [V:HwVjxZkgTt0][V:sGw8XaFRaYo] Today: **Follow Up > Expiring Memberships** with bulk Build Estimates and Set Renewal Membership. [D]
- **2020:** release notes added one membership type with multiple durations and billing options and a pricing table (first gated, then default), a permission to hide the recurring-event dismiss button, a separate permission to sell from the office, every-other-month billing, and renamed "scheduled events" to recurring service events. [V:WvL4aMopZ1E][V:JEhOCN_zjnw] Older setups may still have separate "monthly" and "annual" types.
- **2022:** SMS reminders for recurring events launched for Essential and above. [V:m87c2dUQMP8]
- **2023:** service agreements were office-only, proposals were PDF downloads, price was cost plus markup only, and visits had to be booked from Follow-Ups or the agreement page. [V:DCiGo_VPlkQ] By 2024 bulk equipment import and materials existed. [V:NAy2VJeSpK8]
- **2024 to 2026:** recurring visits and visit templates, per-visit pricing, billing a set amount per visit, mid-term edits, bulk renew and price changes, pull-through work, an audit trail, and linking visit templates to agreement templates (November 2026 release). [V:gksjZyGOyGQ][D]
- **Billing screen path:** videos say **Accounting > Batch/export transactions > Recurring billing**; the current main article says **Accounting > Recurring Billing**. [V:7ch4kRu4-Gc][D]
- **Card updater report:** the video said monthly email; the current article says run the **Updated Credit Cards** report. [V:k1EeGyqt0y0][D]

## Variants by business type

- **Residential:** memberships, sold in the field, discounts, upsell add-ons, Follow Up renewals. [D]
- **Commercial service:** service agreements with proposals, account manager, not-to-exceed limit, SLA notes, budget versus actual, Time of Service billing; light commercial can use commercial memberships. [D][V:NAy2VJeSpK8]
- **Property care, commercial construction:** the newer visit-template articles name these as users (for example pest or lawn programs). [D]
- **Roofing and construction:** the help center carries copies of the member-savings and visit-template articles; no separate procedures were found. [D]

## Related guides

product-map-and-glossary, setup-admin, pricebook-pricing, invoicing-payments-financing, accounting-integrations, booking-scheduling, dispatch, field-mobile-app, reporting-kpis, titan-advisor, marketing-pro, customer-communication, contact-center-csr, ai-atlas-agents, job-costing-profitability, commercial-construction, release-timeline

## Official docs

- Understand differences between memberships and service agreements - https://help.servicetitan.com/docs/understand-differences-memberships-service-agreements.md
- Memberships concepts - https://help.servicetitan.com/docs/memberships-concepts.md
- Create membership types - https://help.servicetitan.com/docs/create-membership-types.md
- Membership accounting options - https://help.servicetitan.com/docs/membership-accounting-options.md
- Quick Setup Guide: Membership with recurring billing, revenue is deferred - https://help.servicetitan.com/docs/quick-setup-guide-recurring-billing-revenue-is-deferred.md
- Quick Setup Guide: Membership with recurring billing, revenue realized at the point of sale - https://help.servicetitan.com/docs/quick-setup-guide-membership-with-recurring-billing-revenue.md
- Create and edit recurring service types - https://help.servicetitan.com/docs/create-and-edit-recurring-service-types.md
- Manage recurring service events - https://help.servicetitan.com/docs/manage-recurring-service-events.md
- Book recurring service events on the Call screen - https://help.servicetitan.com/docs/book-recurring-service-events-on-the-call-screen.md
- Apply membership discounts - https://help.servicetitan.com/docs/apply-membership-discounts.md
- Sell memberships from the office - https://help.servicetitan.com/docs/sell-memberships-from-the-office.md
- Sell memberships in the ServiceTitan Field Mobile App - https://help.servicetitan.com/docs/sell-memberships-in-fma.md
- Process recurring billing for memberships and service agreements - https://help.servicetitan.com/docs/recurring-billing-for-memberships-and-service-agreements.md
- Manage automatic membership and service agreements billing rules - https://help.servicetitan.com/docs/manage-automatic-membership-service-agreements-billing-rules.md
- Why isn't the recurring membership billing processing automatically? - https://help.servicetitan.com/docs/why-isnt-the-recurring-membership-billing-processing-auto.md
- Membership renewal protection - https://help.servicetitan.com/docs/membership-renewal-protection.md
- Follow up on expiring memberships - https://help.servicetitan.com/docs/follow-up-on-expiring-memberships.md
- Renew a membership - https://help.servicetitan.com/docs/renew-a-membership.md
- Edit customer memberships - https://help.servicetitan.com/docs/edit-customer-memberships.md
- Cancel and delete customer memberships - https://help.servicetitan.com/docs/cancel-and-delete-customer-memberships.md
- Set memberships permissions - https://help.servicetitan.com/docs/set-memberships-permissions.md
- Customer Memberships report template - https://help.servicetitan.com/docs/customer-memberships-report-template.md
- Add or edit a service agreement template - https://help.servicetitan.com/docs/add-or-edit-a-service-agreement-template.md
- Create or edit visit templates for service agreements - https://help.servicetitan.com/docs/create-or-edit-visit-templates.md
- Add visit templates to service agreements - https://help.servicetitan.com/docs/use-visit-templates-with-service-agreements.md
- Generate visits automatically by linking visit templates to service agreement templates (Release Hub) - https://help.servicetitan.com/release-hub/docs/generate-visits-automatically-linking-templates.md
- Set up deferred revenue for service agreements - https://help.servicetitan.com/docs/set-up-deferred-revenue-for-service-agreements.md
- Service agreement management: Overview - https://help.servicetitan.com/docs/service-agreement-management-overview.md
- Change the status of a service agreement - https://help.servicetitan.com/commercial/docs/change-a-service-agreement-status.md
- Cancel a service agreement - https://help.servicetitan.com/commercial/docs/cancel-a-service-agreement.md
- Link service agreements to jobs and estimates as pull-through work - https://help.servicetitan.com/docs/service-agreements-pull-through-work-1.md
- Report on service agreement profitability - https://help.servicetitan.com/commercial/docs/report-on-service-agreement-profitability.md
- Renew service agreements in bulk - https://help.servicetitan.com/docs/renew-service-agreements-in-bulk.md
- Apply price increases and edit renewals in bulk (Release Hub) - https://help.servicetitan.com/release-hub/docs/apply-price-increases-edit-renewals-bulk-service-agreement-renewals.md
- Make mid-term changes to active service agreements (Release Hub) - https://help.servicetitan.com/release-hub/docs/make-mid-term-changes-to-active-service-agreements-without-rebuilding-them.md
- Introducing Configurable Recurring Service Scheduling Rules (Release Hub) - https://help.servicetitan.com/release-hub/docs/introducing-configurable-recurring-service-scheduling-rules.md
- Also worth opening (titles seen, not read): Set preferred payment methods for membership billing - https://help.servicetitan.com/docs/set-preferred-payment-methods-for-membership-billing.md; Set up membership add-ons - https://help.servicetitan.com/docs/set-up-membership-add-ons.md; Create new sale and renewal tasks - https://help.servicetitan.com/docs/create-new-sale-and-renewal-tasks.md; Create a service agreement step 5: Pricing - https://help.servicetitan.com/docs/create-a-service-agreement-step-5-pricing.md; Attach service agreement visits to jobs from Call Booking and Bookings - https://help.servicetitan.com/commercial/docs/attach-service-agreement-visit-to-job-from-call-booking-and-bookings.md; Create Recurring Service Campaigns using SMS - https://help.servicetitan.com/docs/create-recurring-service-campaigns-using-sms.md

## Sources

- HwVjxZkgTt0 | 2017-03-17 | Renewing Memberships Part 1: Generating Renewal Estimates
- sGw8XaFRaYo | 2017-03-17 | Renewing Memberships Part 2: Renewing Expiring Memberships
- d221GVRGByo | 2017-12-13 | How Rescue Air Sells More Memberships with ServiceTitan
- WvL4aMopZ1E | 2020-06-17 | ST-44 Release Notes Overview
- f97rHRdH1Ro | 2020-09-18 | Contractor interview (club memberships, residual spiff)
- JEhOCN_zjnw | 2020-10-14 | ST-48 Release Notes Overview
- m87c2dUQMP8 | 2022-03-17 | How To Set Up Automatic Recurring Service Reminder Texts
- DCiGo_VPlkQ | 2023-10-26 | How To Set Up & Use Commercial HVAC Service Agreements
- qQkNVQPYvfY | 2024-02-06 | Keeping it Cool: Implementing Incremental Change (podcast)
- ai1ENet6hPY | 2024-06-04 | Optimizing Technology to Scale Effectively (memberships for rentals)
- kCk_viGmDTE | 2024-08-08 | Harnessing TitanAdvisor (membership overhaul)
- ldzdEb8WJss | 2024-09-25 | Pricebook Fundamentals: 10 Tips (task workflows)
- NAy2VJeSpK8 | 2024-10-17 | ServiceTitan Memberships vs Service Agreements
- SwiEIcyRNq0 | 2025-04-13 | Increase Tune-up Appointments Using Automated Text and Email Campaigns
- 0avqOANe5yg | 2025-06-13 | Streamlining Your ServiceTitan Data (membership billing review)
- QgaA3IhIfhU | 2025-08-12 | Fix Sales First: Growing Your Commercial Service Business
- cBkOnNZomsg | 2025-08-28 | The Future of Memberships (SmartAC podcast)
- 80sEY67O4yQ | 2025-08-31 | How to Grow Through Commercial Maintenance Agreements
- k1EeGyqt0y0 | 2025-09-29 | Prevent Billing Failures with Membership Renewal Protection
- dhlD4Al1xPM | 2025-12-10 | Get More Insights With Customized Membership Reports
- q2rBmu-suOQ | 2026-01-27 | From Customer to Owner (four-trade membership launch)
- 4j0tgV6AZAY | 2026-02-06 | Building Bulletproof Revenue: The Membership Strategy
- 2E16gnl3rR4 | 2026-03-20 | Maintain steady year-round revenue with Recurring Services
- D2s-cbj65sU | 2026-04-03 | Build recurring revenue with Boost Membership Sales
- WBx8KVwCFFw | 2026-04-10 | Automate Recurring Membership Payments
- gksjZyGOyGQ | 2026-04-23 | Service Agreements 101
- 7ch4kRu4-Gc | 2026-05-01 | Generate invoices for service agreements in bulk
- Ob67nzcBdR8 | 2026-05-18 | Service Agreements Are Sales Opportunities
- Fg8SCDwoF6Q | 2026-05-18 | The 5 Campaigns Atlas Runs for You Automatically
- e-uYtIW7LKY | 2026-06-11 | How To Unlock Hidden Revenue in Your Customer Data with AI
- PKzeQByGwVA | 2026-07-20 | How Memberships 5x Customer Lifetime Value
- 9oeWlUiG7MQ | 2026-08-30 | The Challenge of Selling Commercial Preventive Maintenance
- -tdv8xs13Q0 | 2026-09-29 | Capturing the 80% (SmartAC Gen-2 podcast)
- JnRgKvniyx0 | 2026-10-01 | How HVAC contractors win more homes with SmartAC Gen 2

## Unverified or conflicting items

- **Titan Advisor points and thresholds** (Boost Membership Sales 9 points and 10 steps, usage tiers of 10% and 20%, recurring-service utilization 31% and 60%, billing success 96% and 87%, 83% payment-method target, report-frequency points) come only from videos; the help center has no matching article. The point values may have changed since the recordings. The "Incorrect deferred revenue billing templates" report is named in a video but was not found in the help center titles.
- **Selling service agreements in the field:** the differences article says technicians cannot sell agreements from mobile, but the newer template article (updated December 2026) has a **Mobile** channel with payment method and disclosure settings. Check which applies to your account.
- **Which card is charged:** one video says preferred, then primary, then oldest first; the current article says a preferred card is the only one tried (a failure fails the charge), otherwise the primary card then each stored card. The article was followed here.
- **Booking agreement visits:** the 2023 video says visits must be booked from Follow-Ups or the agreement page, not the Call screen; the help center now has an article about attaching agreement visits from Call Booking, which was not read.
- **Billing rules for agreements:** the March 2026 video says you cannot select specific agreements in a rule; the article only says the rule includes every agreement invoice that fits the parameters. Newer controls may exist.
- **Membership Renewal Protection:** price not stated anywhere; report delivery differs (monthly email in the video versus a custom report in the article). The Titan Advisor wording says to email a payments setup address; the article says to contact the ServiceTitan Payments team.
- **Plan requirements:** apart from custom reports (Works package or legacy) and the 2022 SMS reminder tool (Essential or higher), the sources do not state which packages include memberships, agreements, visit templates or pull-through. The visit-template release note says "Available with Core".
- **Service agreement "on hold" status:** a video mentions draft or on hold; the help center lists Draft, Sent, Rejected, Accepted, Activated, Auto-renew and Canceled only.
- **Menu path variance:** the visit template article names both **Settings > Operations > Service Agreement Templates** and **Settings > Service Agreements > Service Agreement Templates**; the first is used here. The Company profile path for the commercial tag in Titan Advisor ("Settings, Accounts, Company profile") is video-only.
- **Consultant example numbers:** the "$200 plan paid monthly, about negative $90" first-visit example is ambiguous (monthly versus annual price) in the write-up; treat it as an illustration.
- **Not covered because not read:** membership add-on setup, price-per-visit pricing steps, document template designer and e-sign for agreements, minimum spacing setup, custom fields, bulk import of memberships, equipment attached to memberships, Field Mobile app visit workflows for agreements, contact center membership greeting, and the recurring billing FAQ. Titles are listed under Official docs where useful.
