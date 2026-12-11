---
topic: crm-leads-sales
title: CRM, leads, opportunities and sales follow-up
last_verified: 2026-12-10
newest_video_source: 2026-12-02
help_articles_checked: 43
---
# CRM, leads, opportunities and sales follow-up

## Quick answers
1. **What is the difference between a call, a lead, a job and an opportunity?** A call is anything inbound; a lead is a call asking for service (calls over 60 seconds count as leads unless a call reason says "not a lead"); a job is a booked lead; an opportunity is a job where something can be sold, and an unsold estimate creates an open opportunity. See "Before you start". [D][V:52ClMI17fsg]
2. **A caller did not book. How do we keep them from being lost?** On the call bubble use **Close and classify**, pick a call reason marked **Is Lead**, choose a campaign, **Log a Follow Up** with a date, then work it from **Follow Up > Leads**. See "How to capture a lead". [D]
3. **The Leads item under Follow Up is missing.** It needs account configuration by Technical Support ("Create leads from Unbooked calls and bookings"), then at least one lead call reason. See "How to set up leads". [D]
4. **Where do unsold estimates live?** **Follow Up > Unsold Estimates**. All estimates from one job (good, better, best) form one opportunity with a status of Not Attempted, Unreachable, Contacted, Won or Dismissed. See "How to work unsold estimates". [D]
5. **Do we dismiss the other options after one sells?** No. A sold estimate at or above the job type's sold threshold turns the opportunity to Won on its own; dismiss only when the customer says no. [D][V:hTTiUspdlIs]
6. **How do we know when a customer opens an estimate?** Add the alert **Customer Viewed Online Estimate** under **Settings > Integrations > Alerts**; the estimate email must carry the online estimate link. See "How to time the follow-up call". [D]
7. **Can estimate follow-up be automated?** Yes: email auto-resend, a Marketing Pro SMS campaign, or the Virtual Agent unsold-estimate goal. Do not run the last two for the same customers. See "How to automate unsold-estimate follow-up". [D]
8. **What is Second Chance Leads?** AI review of unbooked calls that flags ones a quick call-back could save. Included with Phones Pro, a paid add-on for Basic Phones; defaults are 5 minutes after-call time and 7 days until a lead goes cold. See "How to set up and use Second Chance Leads". [D]
9. **How fast should we answer a new online lead?** Within minutes at the very most. ServiceTitan's Speed to Lead texts new leads within 30 seconds, for Max or Virtual Agent accounts only. See "How to set up Speed to Lead". [D]
10. **What is ServiceTitan CRM and do I have it?** A commercial sales pipeline (leads, opportunities, stages, tasks) still in private preview. Most residential and roofing shops work leads and opportunities from the Follow Up screen instead. See "How to run the ServiceTitan CRM". [D]
11. **Is Sales Pro still sold?** Sales Pro became Field Pro, and Field Pro v2 now runs inside the Field Mobile App. Existing Sales Pro customers migrate through a form from the account team. See "How to use Field Pro". [D]
12. **Why does my close rate look wrong?** Usually a job type's sold threshold is $0 or too low, or non-selling jobs are not flagged No Charge/Unconvertible. See "How to set sold thresholds". [D]
13. **Which report shows follow-up discipline?** **Reports > Opportunity and Estimate Follow Up** (estimate age, number of follow-ups, last follow-up date, status). See "How to report on leads and opportunities". [D]
14. **What can a technician do from the phone?** With **Access follow ups** and **Edit estimates in follow up**, call, text or email the customer, set reminders, log follow-ups and edit estimates from the opportunity. See "How technicians follow up". [D]
15. **Which lead marketplaces connect?** Angi, Thumbtack, Reserve with Google and others arrive in the **Booking** tab of the Call Booking screen. See "Before you start". [D]

### Contents
Before you start; Procedures (set up leads, capture a lead, work leads, work unsold estimates, book sold estimates, technician follow-up, view alert and estimate email, automate follow-up, Second Chance Leads, Speed to Lead, replacement tags, technician sales tools, sold thresholds, reporting, outbound campaigns, Field Pro, CRM); Best practices; Troubleshooting; Changed over time; Variants; Related guides; Official docs; Sources; Unverified items.

## What this covers and who it is for
This guide covers capturing and recovering leads, working opportunities (unsold estimates) to a sale, the tools that speed up or automate that work, sales coaching with Field Pro (formerly Sales Pro), the commercial ServiceTitan CRM, and the numbers that show whether it is working. It is written for owners, sales managers, CSR leads and office managers.

What needs enabling: the **Follow Up screen** is Core but permission-based, and **Leads** under it needs account configuration from Technical Support. [D] **Second Chance Leads** is included with Phones Pro and purchasable for Basic Phones. [D] **Speed to Lead** and Virtual Agent unsold-estimate recovery need Virtual Agents or Max and are enabled through your Pro account manager or Customer Success Manager (CSM). [D] **Field Pro**, **Marketing Pro** and **Scheduling Pro** are Pro products. **ServiceTitan CRM** is private preview for commercial service and construction; Custom Staging needs the Commercial "The Works" or Enterprise Plus package. [D]

Estimate building, e-signature and deposits are in **estimates-proposals**; call booking and call reasons in **booking-scheduling** and **contact-center-csr**; roofing detail in **roofing-exteriors**.

## Before you start
**Vocabulary that drives your reports.**
- **Call** (anything inbound), **lead** (a call requesting service), **job** (a booked lead), **opportunity** (a job where something can be sold). [V:52ClMI17fsg]
- An **opportunity** is also the record that groups the estimates from one job: three good-better-best estimates are one opportunity. [D][V:hTTiUspdlIs]
- **Sold threshold**: the subtotal at which a job or estimate counts as converted or closed. **Close rate** = closed opportunities / sales opportunities. **Conversion rate** = converted opportunities / job opportunities. [D]
- Do not confuse "opportunity jobs" (job types where selling is expected) with "opportunities" (the estimate-grouping record). [V:hTTiUspdlIs]

**Permissions (names as in the help center).** An administrator grants these under **Settings > People > Role Permissions** or **Employees > Permissions**.
- Office follow-up: **View Follow Ups** and **Edit Estimates in Follow Ups**. [D]
- Technician mobile follow-up: **Access follow ups**, **Edit estimates in follow up**, **View Forms**; editing sold estimates also needs **Allow editing Sold estimates**. [D]
- Second Chance Leads: **View Second Chance Leads** (automatic for administrators). [D]
- Speed to Lead: **View Customer Chats** (Interactions page) and **Send Message** (takeover). [D]
- Field Pro: **View Field Pro**, **Enable job briefs**, **View Insights**. [D]

**Data to have ready.** Call reasons with **Is Lead** set correctly; job types with a sold threshold at least $1 above the dispatch fee; an estimate email template with the online estimate link; a tracking number per marketing source; business units for filtering. [D]

**Where leads arrive.** Phone leads are classified on the Call Booking screen. Online lead integrations (Angi, Thumbtack, Reserve with Google, Trane/American Standard, Home Depot Home Services and others) land in the **Booking** tab of the Call Booking screen. Abandoned online-scheduler sessions can go to Bookings or to **Follow Up > Leads**. [D] The help center has no single screen called a "lead inbox"; see Unverified items.

## Step-by-step procedures

### How to set up leads (administrator)
1. Ask Technical Support to configure **Create leads from Unbooked calls and bookings** (and "Asking for the reason when dismissing a booking"). If configured, an administrator can check it in **Settings > Your Account > Feature Configurations**. [D]
2. Confirm **Follow Up** now shows **Leads**; refresh or sign out and in, as there can be a delay. [D]
3. Go to **Settings > Operations > Call Reasons** and click **Add**. Name each reason clearly and tick **Is Lead?** for real sales chances (price shopping, "no one available", saw an ad). Leave it unticked for wrong numbers, vendors, personal calls, out of area. Reasons can be deactivated, not deleted. [D]
4. Set recall, warranty and lead job booking guides so technician-generated leads are credited correctly. [D]
5. For a line used only by employees or vendors, create a tracking number and set its **default call type** to **not a lead**, so staff stop reclassifying those calls. [V:KnetY8kJsjQ] A tracking number set to **Lead** marks every inbound call over 60 seconds on it as a lead. [D]
6. Teach CSRs that a call lost on the dispatch fee, price or "I need to talk to my spouse" is still a lead, while hang-ups, spam, vendors and out-of-area calls are not. [V:52ClMI17fsg]

What you should see: unbooked calls with a lead reason count against the CSR's booking rate; **Excused** calls do not. [D]

### How to capture a lead (CSR)
1. On **Calls** (or **Job Booking**) answer the call and collect what you can. [D]
2. If details do not fill in, search the caller and check the **Customer** and **Lead** tabs first so you do not create a duplicate. The Lead tab shows leads created or modified in the last 180 days. [D]
3. If a lead exists, open it, add notes and change the follow-up date, or **Convert Lead** if they are ready. [D]
4. If the caller is not ready, click **Close and classify**. [D]
5. Pick a lead **Call Reason**, pick the **Marketing Campaign**, and **Log a Follow Up**. [D]
6. Enter a **Start Date** (it becomes the follow-up date) and as much detail as you can, at least name, phone and city. Use **Copy to customer notes** if it is linked to a customer. [D]
7. Click **Submit & Close**. A customer or location record is not needed to capture a lead, but is needed to convert it. [D]
8. Tip: for a lost-on-the-dispatch-fee call, a next-day follow-up fits, because the caller likely called a competitor too. [V:M9yJ8201keI]

Mistake to avoid: without a logged follow-up the lead is created already **Dismissed** and will not appear in Follow Up > Leads. [D]

### How to work the Leads list
1. Click **Follow Up** in the navigation bar, then **Leads**. [D]
2. Filter by **Business Unit**, **Campaign**, **Follow Up Start Date**, **Follow Up End Date**; sort by clicking headers. [D]
3. Open a lead: contact details are in **Call Summary**, notes at the bottom. [D]
4. Click the phone number to call; add, edit, pin or remove notes. [D]
5. Choose one action: **Convert Lead** (jumps to Call Booking), **Schedule Follow-Up** (new date; check back that day) or **Dismiss Lead** (give a reason such as "went with another company"). [D]
6. Statuses: **Open** (no job booked from it), **Converted**, **Dismissed**. Find dismissed or converted ones with **Search > Lead**; **Restore Lead** reopens. [D]
7. Daily rule: nothing in the list should carry a follow-up date before today. [V:M9yJ8201keI]

### How to work unsold estimates (office)
1. Click **Follow Up**; **Unsold Estimates** is the first tab. Filter by job type, technician, date range, business unit and opportunity status; sort by value to chase the largest first. [D]
2. Open an opportunity, click **Call the customer**, then **OK**. [D]
3. Based on the answer choose **Log a follow-up**, **Sold/Convert**, edit an estimate, add an estimate (**View Invoice > Add an estimate**), or dismiss. [D]
4. To log a follow-up: **Log a follow-up**, pick a **Log Templates** entry or type notes, set the next date in **Change appointment date**, tick **Successfully reached the customer** only if you spoke to them, tick **Copy to Customer Notes** or **Copy to Location Notes** if useful, **Save**. [D]
5. To sell: **Sold/Convert**, choose who gets credit (default: the estimate's creator), confirm, then **Book new job** or book later from **Sold Estimates**. [D]
6. To close out: **Dismiss** beside one estimate if the customer rules out that option, or **Dismiss** at the top if they want no more contact; **Reopen** later by filtering status Dismissed. There is no bulk dismiss. [D]
7. To change the next follow-up date directly, edit the estimate, open **Price Details**, edit **Follow Up On**. [D]
8. After dismissing or updating items, click **Refresh Table**. [D]

Status rules: **Not Attempted** is the default. Logging with a template or comment but without "Successfully reached" sets **Unreachable**; ticking it sets **Contacted**; neither can be undone, even by editing the audit trail. **Won** needs a sold estimate at or above the threshold; one below it counts as dismissed. [D]

Worked example (roofing): a salesperson builds Good, Better and Best estimates and the customer wants to think. All three sit in one opportunity. Two days later the CSR calls, the customer picks Better, and the opportunity converts to Won. [D]

### How to book sold estimates
1. **Follow Up > Sold Estimates**; filter by business unit and date. [D]
2. Open the opportunity, select estimate items (or **Select all**), click **Initiate Booking**, select tasks, click **Book Job**. [D]
3. Finish on Call Booking. If **Booking Sold Estimate** settings are on, summary and attachments copy over (not from project estimates). [D]
4. One estimate can be split into jobs for different trades, each booked separately; the opportunity leaves Sold Estimates once everything is booked. [V:gyYBOzXR5PU]
5. Clear this tab daily: it is sold-but-unscheduled money. [V:TaUq6kBEgeg]

### How technicians follow up (Field Mobile App)
1. Grant **Access follow ups** and **Edit estimates in follow up** (plus **View Forms**, and **Allow editing Sold estimates** if they edit sold work). [D]
2. When a technician completes a job with unsold estimates, an opportunity is created automatically and a prompt offers a follow-up reminder; tap **Edit** to set the date. [D]
3. Later open **Opportunities** (**Account > Opportunities**; add it with **Menu > Customize Navigation**). A blue dot shows when reminders are due. [D]
4. Filter by Sort, Date Range, Status and **Reminders**; filters persist for the session. [D]
5. Review status, next follow-up date, job link, media, PDFs, and metrics (number of estimates, highest estimate, total sold); use the Estimates, Audit trail, Forms and Notes tabs. [D]
6. Tap **Call**, **Email** (choose estimate options) or **Message**, then update the opportunity. Marking an estimate sold asks for confirmation. [D]
7. Titan Advisor scored this in 2025: permission for at least 80% of sales technicians, and over 75% of open opportunities from jobs completed in the last 30 days with a current next-follow-up date earned five points. Re-check current scoring in Titan Advisor. [V:BQS3h1K2sn0]

### How to time the follow-up call (estimate email, link and view alert)
1. **Settings > Invoicing > Email**, then the **Estimate** tab. [D]
2. Choose the link expiration (30 days applies to new customers if you pick none) and the resend schedule; it resends until accepted or dismissed. [D]
3. Put the online estimate link placeholder in the body, preview, **Save**. [D]
4. **Settings > Integrations > Alerts > Add**; **Type: Customer Viewed Online Estimate**; email, SMS or both; recipients; **Save**. Also add **Customer Signed Online Estimate**. [D]
5. When the alert fires, an inside sales rep calls or texts at once instead of working a four-day-old list. [V:FZDQ-gM7Md0][V:oLeaEeqsQQQ] Alerts can also fire on a specific estimate sold in a business unit. [V:L7TWSohGdOM]
6. Put the link in every follow-up text and email. One customer said 20 to 25 percent of follow-up sales came from the accept button; the link works only inside ServiceTitan. [V:OqSXADwDxao]
7. If the technician presented but did not sell, email the estimate before leaving. Titan Advisor scored this (over 60% of eligible jobs earned four points in 2024). [V:uP_XXhI2MKo]

### How to automate unsold-estimate follow-up
1. **Email auto-resend** (above). [D]
2. **Marketing Pro SMS**: **Marketing > Pro Campaigns > Create Campaign > SMS Text Message - Transactional Campaigns**, name it (up to 60 characters), **Start Building**, goal **Unsold Estimates**, add an outbound tracking number, build the audience (Won and Dismissed are excluded automatically), write the message. Chat must be on; it launches the next day at the earliest. Marketing Pro v2 has a different article. [D] Best for older, historical estimates. [D]
3. **Virtual Agent goal** (accounts with Virtual Agents): two-way texting from the estimate details plus a secure approval link. Modes: **Notify & Handoff** (approved estimate lands in Sold Estimates), **Convert & Book** (books the install job on the Dispatch Board; needs **Agent Settings > Job Types** booking and a minimum wait) and a hold-for-parts mode. Set first-contact timing, an optional minimum estimate value and business units. [D]
4. **Do not run 2 and 3 for the same customers**: disable or edit the matching Marketing Pro campaign for any business unit you move. [D]
5. Example: an automated open-estimate SMS and email campaign let inside reps stop manual follow-up and call when the customer opened the estimate. [V:3gxffeWxIvQ]

### How to set up and use Second Chance Leads
1. Check eligibility under **Calls > Second Chance Leads**. Phones Pro includes it (Voice Intelligence must be on, or none are generated); Basic Phones buys it in the account (price depends on call volume) and needs call recordings enabled. [D]
2. On Basic Phones, a user whose position is business owner or general manager can buy it; administrators see a contact-sales option. Billing starts at purchase, so plan setup first. [V:73laj2R9i3w][V:IJPHQpfNcRU]
3. Click **Get Started**, then turn on **Enable Second Chance Leads** (off by default). [D]
4. Set **After Call Work Time**, how long agents have to classify a call (default 5 minutes; an hour or more loses the customer, under 5 may flag calls still being booked). [D][V:0ywLBqjZ8rw]
5. Set **Cold Leads** (1 to 14 days; default 7). [D]
6. Grant **View Second Chance Leads** in **Settings > People > Role Permissions > Edit** (Calls section) or per employee. Give it to two or three strong phone people. [D][V:0ywLBqjZ8rw]
7. Set alerts in **Call Booking > Preferences**. [D]
8. Daily use: **Call Booking > Second Chance Leads** (a red bubble signals a new one). **Review Call**, read the AI summary (not human-reviewed), listen if needed, then **Call Customer Back** or **Dismiss Call**. [D][V:0ywLBqjZ8rw]
9. Keep statuses honest: *Lead - Call Back Attempted*, *Lead - Not Following Up*, *Reviewed - Not a Lead*; a booked job sets *Job booked by SCL*. Use "Not a Lead" only when it truly is not one. [D]
10. After one is created for a phone number, no more are generated for it for 14 days. Keep **Leads from unbooked calls** on too: those are leads your team creates. [D]
11. In Contact Center Pro each flagged call keeps its summary, transcript and recording and can be marked "not a lead" or "booked". [V:c6jj_G9tqg0]

### How to set up Speed to Lead (Max or Virtual Agents)
1. Confirm: Max or Virtual Agent customer, US or Canada, **Adaptive Capacity** set up, and **not** using the ServiceTitan CRM feature. [D][V:Krz6VS0Y8-o]
2. Have an administrator ask the Pro account manager, product specialist or CSM to enable it. [D]
3. Grant **View Customer Chats** and **Send Message**. [D]
4. List your busiest sources (Facebook, Angi, Thumbtack, Google Local Services, web form) and plan a campaign per source in the Outbound Virtual Agents goals area. [D]
5. Set the SMS cadence and optionally a voice step: if the lead does not reply within your window (for example one hour), the AI voice agent calls and books via Adaptive Capacity. First review persona, skills, job types and dispatch fees under **Settings > Phones > Voice Agent Settings**. [D][V:r2sr0yiFqAA]
6. Behavior: a personalized text within 30 seconds, real-time availability, job type confirmation, booking to the dispatch board, human escalation. [D]
7. Expect about 30 to 45 minutes of setup if Core (shifts, business units, skills, zones) is already clean; start with your most painful gap such as after-hours, overflow or slow web-lead follow-up. [V:cx46Q2ytXLk]
8. CSR triage: **Virtual Agents > Operations > Interactions**. Work **Escalated** and **High Activity**: open the row, read the **Overview Summary**, **View Lead**, then **Takeover** (the AI stops messaging). If it escalated for no availability, call the customer and fix capacity. [D]
9. Google Local Services message leads: after campaign mapping, turn on **Lead Sync** in the Google Ads integration and write the automatic first reply. [D]
10. Abandoned online-scheduler sessions (Scheduling Pro): enable **Scheduler Drop-off**, set the session to sync and the follow-up SMS to go when the customer closes the scheduler (or choose a 5, 10, 15 or 20 minute delay). [D]
11. Unbooked callers: the **Rehash** workflow (**Virtual Agents > Workflows**) texts after a wait starting at 1 minute; needs SMS and voice agents. [D]

Evidence: an AI second text exactly one hour later booked a job after the customer ignored the first. [V:adupT73GmwI]

### How to tag replacement opportunities
1. **Settings > Tag Types > Add**: color, name, short code, importance, and tick **Conversion opportunity**; optionally show on the dispatch board. [V:I_WPQgbvV0I]
2. **Price Book > Equipment > Equipment Types**: add a type with a **replacement age** (for example 10 years) and that tag. Install business units need the installation division under **Settings > Operations > Business Units**. [V:I_WPQgbvV0I][V:_W17BsRjEbk]
3. Assign the type to equipment, by adding equipment on install invoices and on each location's **Equipment** tab. [V:_W17BsRjEbk]
4. Booking at a location with older equipment tags the job so dispatch can send a strong seller. Titan Advisor wanted tags on at least 25% of active equipment types. [V:I_WPQgbvV0I]

### Technician sales tools checklist
1. Estimate templates with options: template what technicians quote repeatedly (use the 80/20 rule), at minimum good and better with the membership on better. [V:JWyTNCK1dY8]
2. Upgrades and recommendations on price book items or categories. [V:JWyTNCK1dY8]
3. Integrated financing with second look under **Settings > Integrations > Financing**. [V:JWyTNCK1dY8]
4. Replacement tags and the online estimate link (above), plus Field Pro (below).
5. Build details are in **estimates-proposals** and **pricebook-pricing**.

### How to set sold thresholds so close rate means something
1. **Settings > Operations > Job Types > Edit** the job type. [D]
2. Set **Sold threshold** at least $1 above your dispatch fee (a $49 fee gives $50; a sales visit with no fee gives $1). Never $0: every completed job then counts as converted and conversion reads 100%. [D]
3. Tick **No Charge/Unconvertible** on recalls, warranty and complimentary visits; if their invoice reaches the threshold they still count as converted. [D]
4. Customers, locations and business units can also be no charge by default. [D]
5. Example: $79 diagnostic uses an $80 threshold, $49.95 promo uses $50, part-installed visit $0; about 55% of that shop's jobs were no charge by default. [V:52ClMI17fsg]

### How to report on leads and opportunities
1. **Reports > Opportunity and Estimate Follow Up**: pick Date Type (Sold On, Follow Up Date, Parent Completion Date, Creation Date), range, business units, **Run Report**. [D]
2. Columns include Opportunity Status, **Estimate Age (Days)**, Follow Up Date, Number of Follow Ups, Last Follow Up Date, Estimate Status, Sold By, Estimate Created By. Sort by age, exclude Won and Dismissed, to build a call list. [D]
3. Leads: **Dashboard > CSR Metrics > Abandoned Call > Leads** and **Agent Scorecard > Leads**. [D]
4. Technician close and conversion: **Dashboard > Technician Scorecard**, or the Business Unit Performance and Technician Performance templates. [D]
5. Read the funnel in order: calls, leads, booking rate, cancellations, opportunities, close rate, average ticket. Set marketing goals on opportunities, not calls. [V:52ClMI17fsg] Revenue = leads x booking rate x average ticket. [V:wW67M0sWNxg]
6. Illustration (one shop): 10,000 calls a month, about 500 leads, about 200 opportunities; 500 leads at 90% booked and 5% canceled is about 85% lead-to-job. [V:52ClMI17fsg]
7. Daily call volume, conversion, ticket size and service-to-replacement ratio show which funnel stage broke (marketing, follow-up, booking or selling). [V:P_ftjRRDKfo]

### How to run outbound follow-up campaigns
1. Pull lists from **Follow Up**: unsold estimates, sold-not-booked, recurring service events, expiring memberships, leads; use **Export** to split lists. The customers report template adds new customers and "we miss you". [V:TaUq6kBEgeg] Membership recurring services appear under **Recurring Service Events** so CSRs can call members and book from there; Titan Advisor counted booked, in-progress, completed or dismissed events in the last 90 days (over 31% earned two points, over 60% four, as of 2026). [V:2E16gnl3rR4]
2. Write a script per scenario, including voicemail. [V:TaUq6kBEgeg]
3. Cadence: day 1 call or text, about day 3 call and email, day 5 again; do not use every channel on one day. [V:TaUq6kBEgeg]
4. Track bookings with a call campaign per CSR or a job tag on the booking screen. [V:TaUq6kBEgeg]
5. On recurring service events, **Log a follow-up** (note template, tick reached only if you spoke, change the event date). [V:TaUq6kBEgeg]

### How to use Field Pro (formerly Sales Pro)
1. Request Field Pro via your CSM or Pro account manager; Sales Pro customers use a migration form. [D]
2. Technicians: **Settings > People > Technicians > Edit > Pro Products > Enable Field Pro - Standard**. For Advanced, add **View Field Pro** and **Enable job briefs** (**Settings > People > Employees > Permissions > Field Pro**); office staff need **View Field Pro** and **View Insights**. [D]
3. Recording: tap **Arrive**; if consent is required tap the blue bar, then **Consent Received**; recording stops when the job is Completed. Check local recording-consent rules. [D][V:9HVT7Emz9Kk]
4. Managers use **Field Pro > Recordings** (AI-tagged moments), **Insights** (objections, process), **Scorecards**, **Comments** and **Re-Engage**. [D]
5. **Re-Engage** (formerly Rehash) ranks open opportunities by close likelihood in five levels, with a recap, a next step and a drafted email; statuses To Do, In Progress, Completed; **Notify Technician**. It does not feed Follow Up workflows. [D]
6. **Field Pro v2** (Pro, Max): recording and coaching inside the Field Mobile App with **Mid-Call Check-In**, **Manager Console**, **Signal Watch**; admins edit signals and recording profiles in **Settings > Field Pro > Settings**; the switch is account-wide, so plan the date with your Pro product specialist. [D]
7. Rollout: talk to each salesperson one-on-one first; frame it as reviewing your own and peers' calls, not managers criticizing every call. [V:ZRkxzj8Oiis][V:Dn5bc8UURpg]

### How to run the ServiceTitan CRM (commercial, private preview)
1. An administrator asks Support or the CSM to enable CRM and prerequisites. [D]
2. Built-in stages: New, Qualify, Propose, Follow Up, Closed Won or Closed Lost. [D]
3. **Custom Staging** (Commercial The Works or Enterprise Plus; by request): **Settings > CRM > Pipelines and Stages**, choose pipeline and business unit, rename stages (up to 25 characters), add stages (up to 12 per pipeline), set win probability 0 to 100, **Save**. Reps see the names at once. [D]
4. **Site Visits play**: map your sales job types; booking one creates a linked opportunity in **New**. Existing site visits are not back-filled. [D]
5. Each owner turns on **Lead Assigned** and **Opportunity Assigned** in **Settings > Communications > My Notifications**. [D]
6. Field reps use the **CRM** entry in the Field Mobile App (saved views, tasks, activities, photos, contacts); review **Allow Follow Up Access** first. [D]
7. Outbound calls from CRM records log themselves in about five seconds (needs a tracking number; no outcome captured). [D]
8. Release 83 (November 2026): opportunities move to Follow Up after an estimate email, and leads get an age column. [V:rUTlUMUFJa8]
9. Per-opportunity contact lists (GC, project manager, permitting) and assignable tasks sit apart from the customer record. [V:TngSs1ogubs]
10. Announced in 2025: plays that create opportunities automatically, for example equipment within 90 days of warranty expiry, over $10,000, no agreement. [V:dLjnhjQ-SLo]

## Best practices and benchmarks
- **Answer first.** Only 48% of contractors respond to every lead within 15 minutes (vendor-cited, 2026); 51% of roofers take over two hours (2026 report cited by the vendor). [V:5i2IOXtq2io][V:Wj6V_Fv7OyE] ServiceTitan says leads waiting over five minutes convert significantly less. [D]
- **One queue, not sticky notes.** Spreadsheets, handwritten notes and 25 open tabs fail exactly when the phones are busy; centralize lead notifications in one system. [V:hTrovQE_grQ][V:sTRaR9K93CM]
- **Mine your own data.** Maintenance due, aging equipment, unsold estimates and expiring memberships are already in ServiceTitan; trigger email or SMS journeys from them. [V:XSWpm74N_cI]
- **Audit the gap.** Ask what unsold estimates never followed up cost you each year; the Opportunity and Estimate Follow Up report (open status, last 12 months) can total it. [V:rxUwkZsHhxg][D]
- **Work every lead type.** Marketed and technician-generated leads both close; ask what prompted the call; track close rate by lead source. [V:FdxnAlEM_hU]
- **Persistence.** Presenters cited more than four contacts as typical, 80% of sales on contacts 5 to 12, and 44% of salespeople quitting after one try (unsourced, 2025). [V:TaUq6kBEgeg][V:QgaA3IhIfhU]
- **Daily discipline.** A coach urged clearing the Follow Up tab daily and said a simple process can close about 10% more deals (2022, illustrative). [V:EvbE9l8b8rY]
- **Opportunity budget.** Set a monthly tune-up (opportunity) target to steady technician workload. [V:LioYkWhtHXE]
- **Sales method.** One trainer's flow: handle likely objections early (including the spouse), give thinking time without leaving, present options without leading with price; also "ask questions, close, then propose" with small closes along the way. Not every home suits a long visit. [V:WfRVI8CL4tU][V:1XjZR4gaEgc]
- **Coaching evidence.** A supervisor reported a 58% close rate and about $26,000 average sale (self-reported, 2024); a CEO about 30% higher average ticket (2025); a vendor keynote said Sales Pro users saw average ticket up 20% (2025). An owner reported 100% closure in the first week and a quadrupled closure rate, and a skeptical rep closed three of four jobs on day one (self-reported, 2025). Managers cannot ride along on every call, so recordings give same-day feedback. [V:WfRVI8CL4tU][V:z7o-nobnliA][V:x-cttVNIzkQ][V:8uVWAsTVV1M][V:wrpFezPxdKo][V:Xi1VV8beQcA]
- **CSR behavior.** Treat every caller as an opportunity: listen, care, reassure, ask. Even vendor and sales callers can become membership customers. [V:L1yv5sGCjUQ]
- **Commercial pull-through.** ServiceTitan cited $1 to $3 of other work per $1 of agreement, $4 to $5 for high performers (2025); treat agreements as a pipeline from prospecting on. One contractor cited a single prospect producing a $500,000 maintenance contract (anecdote). [V:dLjnhjQ-SLo][V:Ob67nzcBdR8][V:ttWPJwh-uB4]
- **Peak-season capture.** One group reported a virtual agent booking about 10% of 4,700 calls over three days. [V:Z_OoIQs7W5s]
- **Recovery rates.** About 7% of abandoned online bookings recovered by automated SMS (speaker's figure). [V:60nNkL3rds8]
- **Train sellers.** Do not move tenured technicians into sales without training; give new account managers warm leads. [V:bYWifkC-AGw]

## Troubleshooting and gotchas
- **Leads missing from Follow Up:** needs Technical Support configuration, then lead call reasons. [D]
- **A lead vanished:** no follow-up was logged, so it was created Dismissed. **Search > Lead > Restore Lead**. [D]
- **No opportunity created:** an estimate made on Call Booking without a booked job does not create one. [D]
- **Status stuck on Unreachable:** logged without "Successfully reached"; cannot be undone. [D]
- **Rates look wrong:** check each job type's sold threshold and No Charge/Unconvertible; a $0 threshold forces 100% conversion. [D]
- **Followed-up call not logged:** the Call button on Follow Up dials one set of numbers and calling elsewhere logs nothing; log manually. Automated texts are also invisible to Follow Up (2025). [V:TaUq6kBEgeg]
- **Second Chance Leads empty:** call recordings or transcription are off. [D]
- **Second Chance Leads worse over time:** CSRs marking real leads "Not a Lead" to skip them. [D]
- **Speed to Lead escalates for Availability:** Adaptive Capacity has no open time. [D]
- **Duplicate customer texts:** Virtual Agent unsold-estimate goal and Marketing Pro campaign both on. [D]
- **Re-Engage does not trigger anything:** it is not connected to Follow Up. [D]
- **Names collide:** Rehash was renamed Re-Engage (Field Pro), yet Rehash also names a Virtual Agents workflow. [D]
- **Menu label:** the mobile Opportunities entry may read CRM. [D]
- **Estimate link not working:** the online estimate link cannot be used on third-party platforms. [V:OqSXADwDxao]

## Changed over time
- **2017:** the Sales Tracking Report credited the lead-generating technician, the converter and the installer on the same $750; Sold Estimates and Follow Ups already existed, and a CSR leaderboard ranked reps by booking percentage with call recordings for coaching. [V:2-ciOlqS_Bk][V:gyYBOzXR5PU][V:fkd2lsgMj4w]
- **2021:** adding estimates after a job closed needed a blank estimate plus two permissions; technicians can now edit estimates from Opportunities. [V:UNFLxaZCEGs][D]
- **2022:** per-number default call type removed daily reclassification. [V:KnetY8kJsjQ]
- **2023:** guidance to stop mass-dismissing unsold options remains consistent with current help. [V:hTTiUspdlIs][D]
- **Winter 2025:** Second Chance Leads, once Phones Pro only, reached Basic Phones as a paid add-on. [V:IJPHQpfNcRU]
- **2025 to 2026:** Sales Pro (separate app) became Field Pro; Field Pro v2 moved it into the Field Mobile App (October 2026). [V:9HVT7Emz9Kk][V:x-cttVNIzkQ][V:BGaWU9Tg7YY][D]
- **January 2026:** Titan Advisor point criteria were updated, so 2025 thresholds here may differ. [V:M9yJ8201keI]
- **April to November 2026:** Rehash renamed Re-Engage; Rehash later reused for a Virtual Agents workflow. [D]
- **April 2026:** a speed-to-lead workflow was described as a pilot on a new automation platform (SMS or voice AI within seconds). [V:EcTh56v0_LM]
- **June to November 2026:** Speed to Lead went from pilot to AI voice escalation; unsold-estimate recovery moved from early access (September) to all Virtual Agent accounts. [V:Krz6VS0Y8-o][V:r2sr0yiFqAA][V:WkE08NQoMGw][V:rUTlUMUFJa8][D]
- **August to September 2026:** CRM Mobile and Custom Staging; before, CRM had five fixed stages. [D]
- **October 2026:** Pantheon keynotes announced lead scoring (appointment value estimates) and an estimate follow-up agent as part of Max; treat as roadmap. [V:WPv8Ob4ML0Q][V:wW67M0sWNxg]

## Variants by business type
- **Residential service and replacement:** Follow Up, Second Chance Leads, Speed to Lead, Virtual Agent unsold-estimate recovery, Field Pro and Re-Engage target this segment. [D]
- **Commercial:** CRM (private preview, Commercial Service and Replacement and Commercial Construction), Mobile CRM, plays, service-agreement opportunities (Follow Up shows an Opportunity column for CRM-linked agreements, per Release 79). [D][V:kmnc_PO3gRc] Capture equipment and site details in site surveys. [V:Ob67nzcBdR8]
- **Roofing and exteriors:** every inquiry starts as a lead; booked-estimate leads flow to **Unsold Estimates**, unbooked ones to **Leads**; customers sign through the portal; **View Follow Ups** and **Edit Estimates in Follow Ups** are required. [D] Field Pro v2 lists roofing. [D] A per-job-type setting can hide the "do the work now or later" prompt. [V:iAdQYfXi8Eo] Promotional 2026 videos describe automatic lead follow-up and rep assignment by availability, proximity and performance; unverified. [V:zty2QN5bSUo][V:uVInapKwn88] Roofing testimonials stress one system for documents, accounting, marketing and project stage visibility (time in each stage, who owns a delay) rather than a bolted-on CRM, and ServiceTitan positions insurance-ready workflows. [V:LOtYyVMATXo][V:JATvupmVSa0][V:RRKG4mbM74w][V:FHe4tR2_oQE] Detail: **roofing-exteriors**.

## Related guides
estimates-proposals, booking-scheduling, contact-center-csr, call-tracking-attribution, marketing-pro, ai-atlas-agents, pro-products, titan-advisor, reporting-kpis, memberships-agreements, field-mobile-app, roofing-exteriors, commercial-construction, customer-communication, pricebook-pricing, product-map-and-glossary

## Official docs
Read for this guide:
- Follow up on opportunities - https://help.servicetitan.com/docs/follow-up-on-opportunities-1.md
- Use the Follow Up screen - https://help.servicetitan.com/docs/use-the-follow-up-screen.md
- Use the Follow Up screen to find and view captured leads - https://help.servicetitan.com/docs/use-the-follow-up-screen-to-find-and-view-captured-leads.md
- Leads Home - https://help.servicetitan.com/docs/leads.md
- Capture a lead from an incoming call - https://help.servicetitan.com/docs/capture-a-lead-from-an-incoming-call.md
- How can I check if I have the Follow Up Leads feature enabled? - https://help.servicetitan.com/docs/check-if-i-have-the-follow-up-leads-feature-enabled.md
- Set up call reasons - https://help.servicetitan.com/docs/set-up-call-reasons.md
- Leads Integration Platform (partner-facing) - https://help.servicetitan.com/docs/leads-integration-platform.md
- Second Chance Leads Home - https://help.servicetitan.com/docs/second-chance-leads-home.md
- Set up Second Chance Leads for Basic Phones - https://help.servicetitan.com/docs/set-up-second-chance-leads-for-basic-phones.md
- Use Second Chance Leads as a CSR - https://help.servicetitan.com/docs/use-second-chance-leads-as-a-csr.md
- Convert new leads into booked jobs faster with Speed to Lead - https://help.servicetitan.com/release-hub/docs/convert-new-leads-into-booked-jobs-faster-with-speed-to-lead.md
- Reach leads faster with AI voice follow-up in Speed to Lead - https://help.servicetitan.com/release-hub/docs/reach-leads-faster-with-ai-voice-follow-up-in-speed-to-lead.md
- Utilizing Speed to Lead as a CSR in ServiceTitan Max - https://help.servicetitan.com/docs/utilizing-speed-to-lead-as-a-csr-in-servicetitan-max.md
- Capture and reply to Google Local Services Ads message leads in ServiceTitan - https://help.servicetitan.com/release-hub/docs/capture-and-reply-to-google-local-services-ads-message-leads-in-servicetitan.md
- Recover more bookings with the Abandoned Lead SMS Recovery Automation - https://help.servicetitan.com/release-hub/docs/recover-more-bookings-with-the-abandoned-lead-sms-recovery-automation.md
- Recover more jobs with Instant Lead Capture on Scheduling Pro - https://help.servicetitan.com/release-hub/docs/recover-more-jobs-with-instant-lead-capture-on-scheduling-pro.md
- Use Rehash to follow up with callers who didn't book - https://help.servicetitan.com/release-hub/docs/use-rehash-to-follow-up-with-callers-who-didn-t-book.md
- Recognize Re-engage (formerly Rehash) - https://help.servicetitan.com/release-hub/docs/recognize-re-engage-formerly-rehash-to-keep-your-follow-up-workflow-clear.md
- Recover unsold estimates automatically with your Virtual Agent - https://help.servicetitan.com/docs/recover-unsold-estimates-automatically-with-your-virtual-agent.md
- Create Unsold Estimates Campaigns using SMS - https://help.servicetitan.com/docs/create-unsold-estimates-campaigns-using-sms.md
- Use Online Estimates - https://help.servicetitan.com/docs/use-online-estimates.md
- Use alerts - https://help.servicetitan.com/docs/use-alerts.md
- Opportunity and Estimate Follow Up report - https://help.servicetitan.com/docs/opportunity-and-estimate-follow-up-report.md
- Use a sold threshold for job types - https://help.servicetitan.com/docs/whats-a-sold-threshold.md
- Mark jobs as no charge or non-opportunity by default - https://help.servicetitan.com/docs/mark-jobs-as-no-charge-or-non-opportunity-by-default.md
- Technician's Close or Conversion Rate does not look correct - https://help.servicetitan.com/docs/technicians-close-or-conversion-rate-does-not-look-correct.md
- Follow up on opportunities in the ServiceTitan Field Mobile App - https://help.servicetitan.com/docs/follow-up-on-opportunities-in-fma.md
- Set follow-up reminders for opportunities in the ServiceTitan Field Mobile App - https://help.servicetitan.com/docs/set-follow-up-reminders-for-opportunities-in-fma.md
- Manage opportunity follow-ups with an enhanced interface - https://help.servicetitan.com/release-hub/docs/manage-opportunityfollow-upswith-an-enhanced-interface.md
- Act on follow-up opportunities with fewer steps and fewer missed sales in the Field Mobile App - https://help.servicetitan.com/release-hub/docs/act-on-follow-up-opportunities-with-fewer-steps-and-fewer-missed-sales.md
- Field Pro overview - https://help.servicetitan.com/docs/field-pro-overview.md
- Record sales conversations with Field Pro in the Field Mobile App - https://help.servicetitan.com/docs/record-sales-conversations-with-field-pro-in-the-servicetitan-field-mobile-app.md
- Follow up on opportunities with Re-Engage in Field Pro - https://help.servicetitan.com/docs/re-engage-in-field-pro.md
- Record, review and coach sales calls inside ServiceTitan with Field Pro v2 - https://help.servicetitan.com/release-hub/docs/record-review-and-coach-sales-calls-inside-servicetitan-with-field-pro-v2.md
- Manage your sales leads on the go with Mobile CRM Leads - https://help.servicetitan.com/release-hub/docs/manage-your-sales-leads-on-the-go-with-mobile-crm-leads.md
- Manage your sales pipeline in the field with Mobile CRM Opportunities - https://help.servicetitan.com/release-hub/docs/manage-your-sales-pipeline-in-the-field-with-mobile-crm-opportunities.md
- Match your sales process with Custom Staging in ServiceTitan CRM - https://help.servicetitan.com/release-hub/docs/match-your-sales-process-with-custom-staging-in-servicetitan-crm.md
- Get notified in ServiceTitan CRM when a lead or opportunity is assigned to you - https://help.servicetitan.com/release-hub/docs/get-notified-in-servicetitan-crm-when-a-lead-or-opportunity-is-assigned-to-you.md
- Create CRM opportunities automatically when you book a site visit - https://help.servicetitan.com/release-hub/docs/create-crm-opportunities-automatically-when-you-book-a-site-visit.md
- Log outbound calls automatically on ServiceTitan CRM opportunities and leads - https://help.servicetitan.com/release-hub/docs/log-outbound-calls-automatically-on-servicetitan-crm-opportunities-and-leads.md
- Follow up on unsold estimates for Roofing - https://help.servicetitan.com/roofing/docs/follow-up-on-unsold-estimates-for-roofing.md
- Roofing sales lifecycle overview in ServiceTitan - https://help.servicetitan.com/roofing/docs/roofing-sales-lifecycle-overview-in-servicetitan.md

Listed but not read (titles only; owners may want them): Set up Second Chance Leads for Phones Pro; Set up Second Chance Leads for Contact Center Pro; View and manage Second Chance Leads in Contact Center Pro; Export results to Excel from the Follow Up tab; Why does a booked estimate still appear on the follow-up screen?; What should technicians do if they can't see unsold estimates in the follow-up tab?; See linked CRM opportunities directly on your service agreements; Track every deal in a project as its own opportunity in ServiceTitan CRM. Find each by title in the help center.

## Sources
- 52ClMI17fsg | 2026-05-21 | Vocabulary: call, lead, job, opportunity (podcast)
- FdxnAlEM_hU | 2025-03-11 | All leads are good leads
- 73laj2R9i3w | 2025-03-24 | Second Chance Leads purchase and setup
- BQS3h1K2sn0 | 2025-05-28 | Follow up on conversion opportunities (Titan Advisor tune-up)
- M9yJ8201keI | 2025-03-19 | Turn unbooked calls into leads
- 0ywLBqjZ8rw | 2025-04-17 | Second Chance Leads (tune-up)
- hTTiUspdlIs | 2023-03-15 | You do not need to dismiss every unsold estimate
- rxUwkZsHhxg | 2025-12-26 | CRM as commercial revenue recovery engine (promo)
- zty2QN5bSUo | 2026-12-02 | Roofing CRM first lead to finished job (promo)
- uVInapKwn88 | 2026-12-01 | Roofing CRM first call to signature (promo)
- Wj6V_Fv7OyE | 2026-05-01 | Roofing speed to lead with AI
- TaUq6kBEgeg | 2025-09-13 | Outbounding success strategies (CSR lunch and learn)
- sTRaR9K93CM | 2026-08-24 | Fast lead response decides the job
- hTrovQE_grQ | 2026-04-04 | Spreadsheets and sticky notes cost jobs
- c6jj_G9tqg0 | 2026-04-30 | Abandoned calls and Second Chance Leads in Contact Center Pro
- EcTh56v0_LM | 2026-04-07 | Automation platform and speed-to-lead workflow
- fEYl4_b31Ms | 2026-07-31 | Improve speed to lead
- 3gxffeWxIvQ | 2026-03-27 | Open-estimate follow-up automation
- 5i2IOXtq2io | 2026-09-09 | Why 15 minutes is too slow
- adupT73GmwI | 2026-08-28 | Immediate and automated engagement
- oLeaEeqsQQQ | 2026-07-16 | Follow up on estimates at the right moment
- FZDQ-gM7Md0 | 2026-07-29 | Estimate view alerts
- TngSs1ogubs | 2026-07-13 | Commercial stakeholders across opportunities
- I_WPQgbvV0I | 2025-07-16 | Replacement opportunity tags
- _W17BsRjEbk | 2026-07-03 | Equipment tracking for opportunities
- uP_XXhI2MKo | 2024-09-06 | Send online estimates
- z7o-nobnliA | 2025-10-15 | Growth with Sales Pro (CEO)
- 9HVT7Emz9Kk | 2025-02-18 | Introducing Sales Pro
- 8uVWAsTVV1M | 2025-09-08 | Sales Pro and closure rate
- wrpFezPxdKo | 2025-09-10 | Quadrupling HVAC closure rate
- Dn5bc8UURpg | 2025-09-06 | A plumbing company coaches with Sales Pro
- Xi1VV8beQcA | 2025-08-20 | AI-powered sales coaching
- ZRkxzj8Oiis | 2025-08-19 | Sales skills and Sales Pro (podcast)
- ttWPJwh-uB4 | 2026-08-15 | Cold leads into commercial maintenance deals
- OqSXADwDxao | 2026-07-22 | Online estimate link advantage
- Z_OoIQs7W5s | 2026-06-21 | Peak-season lead capture
- LioYkWhtHXE | 2025-07-14 | Opportunities budget
- XSWpm74N_cI | 2026-08-16 | Data uncovers revenue opportunities
- Ob67nzcBdR8 | 2026-05-18 | Service agreements as sales opportunities
- r2sr0yiFqAA | 2026-08-31 | Release 80
- IJPHQpfNcRU | 2025-01-14 | Release 72 (Winter 2025)
- Krz6VS0Y8-o | 2026-06-24 | Release 78
- kmnc_PO3gRc | 2026-07-27 | Release 79
- WkE08NQoMGw | 2026-09-23 | Release 81
- BGaWU9Tg7YY | 2026-10-27 | Release 82
- rUTlUMUFJa8 | 2026-11-25 | Release 83
- JWyTNCK1dY8 | 2025-07-17 | Five Titan Advisor wins
- 2-ciOlqS_Bk | 2017-03-17 | Sales tracking report
- gyYBOzXR5PU | 2017-03-17 | Converting sold estimates to jobs
- UNFLxaZCEGs | 2021-11-17 | Add estimates after a job is closed
- KnetY8kJsjQ | 2022-07-07 | Auto classify non-lead calls
- 2E16gnl3rR4 | 2026-03-20 | Recurring services and the Follow-Up screen
- dLjnhjQ-SLo | 2025-09-29 | Commercial growth keynote (CRM, plays)
- bYWifkC-AGw | 2025-05-20 | Train commercial techs for sales
- P_ftjRRDKfo | 2025-07-11 | Diagnosing operations with CRM data
- 1XjZR4gaEgc | 2025-03-07 | Objection handling to inevitable conclusions
- WfRVI8CL4tU | 2024-10-15 | Tips to improve sales performance (podcast)
- L1yv5sGCjUQ | 2024-06-18 | Buying environment for CSRs and technicians (podcast)
- cx46Q2ytXLk | 2026-06-18 | Adaptive capacity and virtual agents (podcast)
- EvbE9l8b8rY | 2022-10-22 | Daily habits of ServiceTitan champions (podcast)
- wW67M0sWNxg | 2026-10-16 | Pantheon 2026 opening keynote
- WPv8Ob4ML0Q | 2026-10-17 | Pantheon 2026 product keynote
- x-cttVNIzkQ | 2025-09-29 | Pantheon 2025 product keynote
- L7TWSohGdOM | 2025-08-30 | Automations in the call center
- QgaA3IhIfhU | 2025-08-12 | Fix sales first (commercial, podcast)
- 60nNkL3rds8 | 2025-11-27 | Repair backlog into opportunity (podcast)
- iAdQYfXi8Eo | 2026-08-31 | Roofing: do-now-or-later prompt
- RRKG4mbM74w | 2026-10-29 | Roofing CRM and insurance work
- LOtYyVMATXo | 2026-09-19 | Roofers on bolted-on CRM tools
- FHe4tR2_oQE | 2026-11-30 | Roofing CRM promo
- JATvupmVSa0 | 2026-03-10 | Roofing overhead and stage visibility
- fkd2lsgMj4w | 2017-03-16 | CSR booking leaderboard

## Unverified or conflicting items
1. **"Lead inbox."** The term appears only in a Pantheon 2025 workflow summary. No help article describes a screen by that name. Leads arrive in Call Booking > Booking, Follow Up > Leads, CRM Leads (commercial) and Virtual Agents > Interactions. Confirm on your screen which one you mean. [V:x-cttVNIzkQ]
2. **Lead age and "Follow Up after an estimate email" (Release 83).** One rapid-fire line in the November 2026 release video says CRM opportunities move to follow up after an estimate email and leads get an age column. I found no help article, so the trigger, stage name, and where the age shows are unconfirmed. The documented age measure for estimates is **Estimate Age (Days)** in the Opportunity and Estimate Follow Up report. [V:rUTlUMUFJa8][D]
3. **Mobile menu name.** An August 2026 Release Hub note says the Opportunities menu item now reads CRM for every company; October 2026 mobile articles still say Opportunities. Check your build. [D]
4. **Third mode of Virtual Agent unsold-estimate recovery (hold for parts).** The November 19 help article calls it "coming soon"; the November 25 release video says it is available. [D][V:rUTlUMUFJa8]
5. **Titan Advisor points and thresholds** (80% permission, 75% follow-up date, 60% emailed estimates, 25% replacement tags) come from 2024 to 2025 videos; points were updated in January 2026. Not re-verified.
6. **Vendor and unsourced statistics:** 48% respond within 15 minutes, 51% over two hours, 44% quit after one follow-up, 64% say no four times, 98% text open rate, 20 to 25% of sales from the accept button, 10% more deals, 4x closure, +30% and +20% average ticket.
7. **Speed to Lead pricing, packaging and regions** (Max, US and Canada, not with CRM) are as written in help; pricing is not stated. Some pages still use the former name Growth AI.
8. **Second Chance Leads on Contact Center Pro and Max:** I read the Basic Phones and CSR articles only; the Contact Center Pro setup differs and was not read. Basic Phones pricing is not published in the sources.
9. **CRM details:** Site Visits play location ("Settings screen"), plays, Convex AI leads and Pro CRM are from release notes or a 2025 keynote. CRM is private preview and not available on all accounts.
10. **Roofing promo claims** (automatic follow-up, rep assignment by availability, proximity and performance, measurement ordering) come only from promotional videos.
11. **Interface age:** the 2017, 2021, 2022 and 2023 video steps are older interfaces and were used for background only where current help confirms them.
12. **Not found:** a Sales Pro or Field Pro price list; a dedicated help article for estimate follow-up scripts; a leaderboard of CRM stage benchmarks.
