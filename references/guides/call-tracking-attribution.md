---
topic: call-tracking-attribution
title: Call tracking, campaigns and marketing attribution
last_verified: 2026-12-10
newest_video_source: 2026-11-11
help_articles_checked: 35
---
# Call tracking, campaigns and marketing attribution

## Quick answers
1. **What is a "campaign" in ServiceTitan?** A record in **Settings > Operations > Campaigns** that stands for one source of business (an ad, a flyer, a referral program, a website channel). Every job and call is tagged with one, and every marketing report is built from them. Steps: "How to add a marketing campaign". [D]
2. **How does a call get tied to a campaign?** Either the tracking number that was dialed is assigned to a campaign, or website call tracking (DNI) reads where the website visitor came from and picks the campaign. A CSR can also pick the campaign while booking. See "How to add a tracking number" and "How to set up website call tracking (DNI)". [D]
3. **Which numbers should be tracking numbers?** All advertised numbers, including your main company number, should be ported into ServiceTitan so they become tracking numbers. [D]
4. **What counts as a "lead" in marketing reports?** Mostly a call of 60 seconds or more that was not excused, plus booked calls, calls marked "Is Lead", forms, bookings and manual jobs. The exact list is under "How to read marketing ROI". [D]
5. **Where do I see which campaign makes money?** Dashboard > Marketing Scorecards, **Marketing > Marketing Overview** (Marketing Pro), or a Campaign Summary report. See "How to read marketing ROI". [D]
6. **Where are call recordings and who can hear them?** Search > Call, the Agent Scorecards, or the customer or job record. Needs the *Listen to call recording* permission. See "How to find and play call recordings". [D]
7. **Why do my reports say "Existing Customer", "Google" or "Schedule Engine" instead of a real source?** Usually a CSR picked a catch-all campaign, or website visits are not being tracked. See "How to find and fix unknown or wrong sources". [D][V:87NErYPh4DA]
8. **Can I stop CSRs from changing the campaign that tracking picked?** Yes: **Settings > Marketing Pro > Digital Ads**, turn off *Manual Marketing Attribution*. Warn your CSRs first. See "How to set the attribution rules". [D]
9. **How do I connect Google Ads, Meta Ads or Google Local Services Ads?** Settings > Integrations > Marketing Integrations. See the three connection procedures. Google Ads and DNI need Marketing Pro with Ads. [D]
10. **What is Ads Optimizer and what does it cost?** It sends booked-job revenue back to Google Ads so Google bids on value, not just calls. Admins, owners or general managers can turn it on; the help center lists a pay-as-you-go price per qualified lead or a subscription. See "How to turn on Ads Optimizer". [D]
11. **I changed an ad's monthly cost and my old reports changed too. Why?** Campaign cost is not stored by date; reports use whatever cost is entered now. Use the "preserve historical cost" workflow. [D]
12. **A missed call on my Local Services Ads listing may still be billed.** A 2026 webinar clip says calls over 20 seconds during business hours with no answer can be billed as leads. Verify with Google. See "Troubleshooting and gotchas". [V:l6fG6AJ1l0g]
13. **What is a good marketing cost ratio?** One 2023 presenter called about 20 percent healthy in a competitive market and 100 percent or more a loss. See "Best practices and benchmarks". [V:fkteNMEKzc8]
14. **What needs Support or my CSM?** Most campaign and integration features say "account configuration required"; multi-touch attribution, Local Services Ads lead capture and Reputation revenue reporting are Early Access or need Support or a CSM to enable. See "What this covers".

### Contents
What this covers; Before you start; Procedures (campaigns, tracking numbers, recordings, booking, Google Ads and DNI, attribution rules, UTM links, forms and Scheduling Pro, Meta, Local Services Ads, Ads Optimizer, ROI reporting, multi-touch, Google Business Profile impact, historical cost, fixing unknown sources); Best practices; Troubleshooting; Changed over time; Variants; Related guides; Official docs; Sources; Unverified items.

## What this covers and who it is for
- **Campaigns and lead sources:** setting them up, assigning phone numbers, costs, reports. Available to all business types; account configuration through Support is listed as required. [D]
- **Phone side:** tracking numbers and call recordings work on Basic Phones (Settings > Phones), Phones Pro (Dialpad-based, Settings > Phones Pro) and Contact Center Pro. Phones Pro and Contact Center Pro are paid Pro products; Contact Center Pro was listed as Early Access and needs an Enterprise Hub network. [D]
- **Marketing side:** dashboards, Marketing Overview, website call tracking (DNI), Google Ads, Meta Ads, Smart Attribution and Ads Optimizer belong to **Marketing Pro** and its **Marketing Pro Ads** feature. The articles say these primarily benefit Residential and Commercial Service and Replacement businesses. Ask your Customer Success Manager (CSM) or Pro Account Manager (PAM) whether your package includes Ads. [D]
- **Marketing Pro versus Marketing Pro v2:** open **Marketing**; if the side menu under Analytics shows *One-Time Campaigns* and *Automated Campaigns*, you are on Marketing Pro v2 and some campaign-creation articles differ. This guide covers the attribution side, which is shared. [D]
- **Roles:** administrators, marketing managers, owners and office staff. Enabling Ads Optimizer is limited to admins, owners or general managers. [D]

## Before you start
- **Phone integration** is required to automatically track the source of incoming calls. [D]
- **Permissions for tracking numbers:** *Access Settings* and *Forwarding number settings*. [D]
- **Permissions for recordings:** *Listen to call recording* and *Pause call recording*; *Reclassify Call* (off by default); *Run Search* to find calls by search; for technicians on mobile, *Listen to call recording (mobile)*. [D]
- **Toll-free numbers:** complete the **Register to Enable Text Messaging** form first, or the numbers are not verified and text delivery fails. [D]
- **Website access:** you or your web agency must paste a JavaScript snippet into the global header of every page. Have the developer's login ready. [D]
- **Ad accounts:** a Google login with real access to the Google Ads account (an agency-only login is not enough; the 2023 workshop said edit access is needed). For Meta, you must be admin of the ad account and of the Business Account that owns it. [D][V:87NErYPh4DA][V:fkteNMEKzc8]
- **Order matters:** DNI can be configured only if Google Ads is configured, and the Google Ads integration is not complete until Google Analytics and DNI are also done. [D]
- **Tell your ad agency** before enabling bid-changing features and give them access to the data; the 2022 to 2024 workshops said agencies do not need a paid seat. [V:v3S7Mbk4OiY][V:fkteNMEKzc8][V:87NErYPh4DA]
- **List every place customers can find you** (website, Yelp, Google Business Profile, Local Services Ads, Facebook page, mailers, vans, cards, brochures). You need one campaign and one tracking number for each. [V:87NErYPh4DA]

## Step-by-step procedures

### How to add a marketing campaign (lead source)
1. Click **Settings** in the top toolbar, then **Operations > Campaigns**. [D]
2. Click **Add**. [D]
3. Enter a unique, brief **Name**. [D]
4. Pick a **Category**. If you need a new one, see "How to add a campaign category". [D]
5. Select the **Business Units** the campaign applies to. Leaving this blank applies it to all business units. [D]
6. Set the **Advertised Number**: the number used to advertise this campaign, ideally a ServiceTitan tracking number so revenue can be tracked. [D]
7. Select **Source** (the platform) and **Medium** (social, organic, email and so on). You cannot customize the Source and Medium lists without Marketing Pro Ads. [D]
8. Optionally upload a logo (.jpg, .jpeg, .png, .tiff, .tff) so scorecards are easier to scan. [D]
9. Click **Save**. [D]

What to set up: advertising (radio, online, TV, billboards), marketing efforts (door drops, flyers, magnets, mailers), customer referrals, and repeat business. The help center recommends a campaign for all incoming business, and says to attach a unique tracking number to each for accurate ROI. [D]

To **edit** a campaign: Settings > Operations > Campaigns, click **Edit**, change, **Save**. To **deactivate**, select it and click **Deactivate** (a running campaign stops sending emails and is archived). To **reactivate**, filter the Active column to Inactive, select the campaign, click **Activate**. [D]

To **enter cost**: on the same list click **Edit Cost**, pick the year, then enter a daily or monthly figure for each month. Enter a monthly total and the daily cost is calculated as total divided by the days the campaign runs. Offline campaigns (mailers, home shows) have no cost unless you add it. [D]

**Worked example (documented):** direct mail brings in $10,000 a month for $500, while a lead aggregator brings $5,000 for $4,000. Comparing them side by side shows where to move the budget. [D]

### How to add a campaign category
1. **Settings > Operations > Campaign Categories**, then **Add Category**. [D]
2. Name it (for example Print or Digital) and click **Save**; it is active by default. [D]
3. Optional: turn on **Require Campaigns to have Campaign Categories** so no one can save a campaign without one. Existing campaigns are not affected until edited. [D]
4. To deactivate, open the category with **Edit** and click **Deactivate**; reactivate by filtering to Inactive. [D]

### How to add a tracking number (Basic Phones)
1. **Settings > Phones > Phone Numbers**, then **Add New Number**. [D]
2. Search for a local number by **area code** (search area code first; ZIP code searches often return nothing because of carrier limits) or click **Toll-Free Number**. Optionally enter digits under **Contains**. [D]
3. Click **Search Numbers** (use **Load More** for more), click the number, then **Choose Number**. [D]
4. Enter the **forwarding number** (an unadvertised line in your office; never give it to customers). [D]
5. Choose whether the number can receive texts. [D]
6. If it is for one campaign, select the **campaign** from the dropdown. [D]
7. Set the **default call type** to *Lead* or *Not Lead*. Calls on a *Not Lead* number are automatically excused and do not count toward CSR booking and conversion rates. [D]
8. Optional with Contact Center Pro: **Allow as Mobile Caller ID?** [D]
9. Click **Add Number**. [D]

To **edit**: Settings > Phones > Phone Numbers, click **Edit** next to the number. To **list all numbers with their campaigns**, click **Export Phone Numbers** (downloads Phone_numbers.xlsx). Numbers cannot be removed by you; an administrator must ask Support and confirm by email. ServiceTitan tracking numbers do not expire. In the list, the *Added By* column shows whether a number was created in ServiceTitan or ported in as a company-owned number. [D]

**Confirm a number is set up to track leads:** in Settings > Phones (or Phones Pro) > Phone Numbers, find the number, click **Edit**, check **Default Call Type** is *Lead*, and under *Assign Number to Target* choose **Office**. [D]

### How to add a tracking number (Phones Pro)
1. **Settings > Phones Pro > Phone Numbers > Add New Number**; search, choose the number, **Choose Number**. [D]
2. In **Set Call Continuity Number**, enter the backup forwarding number (used if the phone system has an outage). [D]
3. Choose text capability, the **campaign** (*Set Campaign*), and whether it is a *Tracking* or *Direct Dial* number. [D]
4. Pick the **Assign Number to Target** (for most accounts the Main Line under Office; choose *Reserve Pool* to assign later). [D]
5. Click **Add Number**. [D]
Assign the number either in ServiceTitan or in Dialpad, not both. [D]

**Phones Pro basics:** a cloud phone system (built on Dialpad) joined to ServiceTitan so calls log against jobs and customers. The setup checklist includes: add or port numbers, register for texting, review employee permissions, set Job Booking preferences, **add campaigns and campaign categories**, and **set up call reasons**. Under **Settings > Phones Pro > Account Setup** you set the Call Continuity Number and assign employee seats (Standard or Advanced); Phones Pro automatically clicks the call bubble and attributes the call for Advanced Seat users. [D]

### How to find and play call recordings
1. Any of these routes work: **Dashboard** Call Metrics or Agent Scorecards (open the agent, search the call); **Search > Call**; the **Calls** section of the customer record (click **Playback**); the job history or service location record; a campaign scorecard's *Calls Generated* table; the **Attributed Leads** screen (Inbound Calls tab, **Recording**). [D]
2. Click **Play**. For more on the call, click the customer or job. [D]
3. To download: Search > Call > **Play** > **Download**, then **More** > **Download** to save an mp3 (you can attach it to an email). [D]
4. To find all calls in your account, use the Search page (filter by agent) or create a report with report type **Calls**. [D]
5. To delete a recording, contact Support with the number and the exact date and time. [D]

**Who can hear them:** the *Listen to call recording* permission (on by default per the reclassify article). Someone without dashboard access can use Search if their profile has *Run Search*. For **technicians on mobile**: under **Settings > Integrations > Mobile**, tick **Customer call record** under Data Access Options, then on the technician's **Permissions** tab (Job Booking & Dispatching) select **Listen to call recording (mobile)**. [D]

**Pausing:** recordings pause automatically when a CSR opens the *Charge Credit Card* screen from Payment Collections; this cannot be turned off. [D]

**Why record:** a 2025 customer said a missing recording system meant missed callbacks and lost sales, and that technicians who hear the original call arrive knowing the customer's need. An owner said recordings also settle quote disputes and train staff. [V:dzcTJRJwd4k][V:ZRkxzj8Oiis]

### How to set call recording options
**Basic Phones:** **Settings > Phones > Call Recording** has Inbound Calls, Outbound Calls and Call Recording Exceptions. For each direction click **Edit** and choose *Automatically start recording at beginning of call*, *Do not start recording at beginning of call*, or *Do not record any calls*. Pick a greeting (three defaults, none, or a custom .wav or .mp3). Recording starts after the greeting finishes. Outbound calls are recorded only when placed with Click-to-Call. Technicians cannot pause or start recording in the mobile app, so with the "do not start" option their outbound calls are not recorded. Recording laws vary across the US and Canada; ask an attorney. [D]

**Phones Pro:** recording is managed in Dialpad (Admin Settings > Office > Office Settings, plus each Ai Contact Center or Department). A call is recorded in ServiceTitan only if recording is on at both the office level and the contact center or department; inbound calls must come through a tracking number; outbound calls need Click-to-Call and a shared outbound caller ID. Time on hold, in greetings or in menus is not recorded. Pause recordings in ServiceTitan, not Dialpad. [D]

**Contact Center Pro:** its recording settings are separate; for its recordings to sync into ServiceTitan call records, ServiceTitan recording must be set to Automatically for inbound and outbound. [D]

### How to reclassify a call
1. Open the call (Dashboard > Unbooked Calls, Search > Call, a customer or location record, or an Agent Scorecard). [D]
2. In *Call Playback* click **I'd like to reclassify the call** (or **Correct** to confirm). [D]
3. Choose: *This was not a service request. Excuse it.*, *This was a service request that was not booked.*, *This call was related to an existing job.*, or *A job was booked for this call.* (you will enter the job number). [D]
4. Fix **Who took the call?**, pick a **call reason** (set up in Settings > Call Reasons), add notes, click **Update**. [D]
5. If the call is on the wrong customer, detach and reattach it first. [D]

Reclassify when a CSR forgot the green call bubble, a wrong number was counted as a lead, or the wrong CSR was logged in. A call with no green-bubble click stays on the dashboard as abandoned until reclassified. [D]

### How campaign selection works at booking time
1. When a call comes in on a tracking number, the campaign assigned to that number (or the one DNI picked from the website visit) is set immediately and shows in the green bubble. [D]
2. On the **Call Booking** screen, **Job Details** section, the **Campaign** field lets a CSR attach or change the campaign for any call. [D]
3. If a CSR changes it, the ServiceTitan job uses the CSR's pick, but conversions sent to Google Ads or Analytics keep the original tracked attribution. [D]
4. Commercial accounts can set a **default campaign** (checkbox under Settings > Campaigns; Support configures it) that pre-fills the booking form. [D]
5. To lock the field so CSRs cannot override tracking, see "How to set the attribution rules". If the field is blank, a CSR can still choose one. [D]

Train CSRs on which campaign to choose for a manual call. A 2024 workshop said CSRs usually click the first item on the list, such as "Existing Customer", which pollutes reports. [V:87NErYPh4DA]

### How to connect Google Ads and Analytics (Marketing Pro Ads)
1. Confirm your account has Marketing Pro with Ads (ask your CSM or PAM). Use the setup checklist the help center provides; the Marketing Overview shows a **Complete Integration** message with a progress bar until everything is done. [D]
2. **Connect:** **Marketing > Marketing Overview > Connect Now**, or **Settings > Integrations > Marketing Integrations**, next to Google Ads click **Configure**. [D]
3. Click **Sign in with Google**, choose your account, click **Allow**, select the **Google Ads account**, click **Link**, then **Next**. ServiceTitan connects to all Google Ads accounts tied to that Google ID. [D]
4. **Map campaigns:** in *Map Google Ads campaigns* click **Expand**. Auto-Map is on by default, so each Google campaign gets a ServiceTitan campaign with the same name, and new Google campaigns map automatically. Only active campaigns show (an impression in the last year or created in the last 30 days). Click **Finish**, then **View Ads Performance**. [D]
5. If one Google Ads account feeds several ServiceTitan accounts, turn Auto-Map off and map manually (More > Map to existing campaign). [D]
6. Renaming a campaign in **Settings > Operations > Campaigns** is not overwritten by Google. [D]
7. Complete the **Google Analytics** integration (2024 workshop: a GA4 property is required, not the older Universal Analytics) and **Dynamic Call Tracking** below. [D][V:87NErYPh4DA]
8. Optional: **Enhanced Conversions for Leads.** In Google Ads accept the Customer Data Terms (Goals > Conversions > Settings) and connect ServiceTitan under Data manager; then in ServiceTitan open Google Ads **Configure > Data sharing options** and choose **GCLID + Enhanced Conversions for Leads**. [D]

**What happens next:** the Google click ID in a visitor's URL is stored when the visitor calls a DNI number; if the call ends as a lead (booked, or unbooked over 60 seconds and not excused), it is sent to Google Ads as a conversion. Calls excused as out-of-area are not sent. Call extension calls are not duplicated because Google tracks those itself. Events pushed include website calls, lead calls, booked jobs and integrated forms and bookings; with Ads Optimizer also completed jobs (with revenue) and predicted job values. [D]

### How to set up website call tracking (DNI)
1. **Marketing > Ads > Begin Setup** (first time) or **Settings > Integrations > Marketing Integrations**, next to Dynamic Call Tracking (DNI) click **Configure**, then **Add New**. [D]
2. Enter the **Website Domain** without http, https or a page path. (A 2022 to 2023 presenter said copy it exactly as it shows on your home page; "www" matters.) [D][V:v3S7Mbk4OiY][V:fkteNMEKzc8]
3. Enter the **Phone Number** shown on the site that DNI will replace. It must match the click-to-call link on your site, which should use the standard `tel:5555555555` format. [D]
4. **Auto-DNI (default for new setups):** enter the shop **ZIP code** (cannot be edited later); ServiceTitan assigns local numbers near that ZIP, or toll-free if none are available, and adds numbers to the pool as traffic rises. **Manual DNI** lets you use existing numbers, add or remove them yourself (up to 50 in the pool, and most websites need about 10; there is a button to add 25 toll-free at once), but nothing scales automatically. Canadian accounts must use Manual DNI. [D]
5. Click **Copy Code** and paste the snippet into the **global header of every page** (the Install guide link in the screen helps your web team; you can email the instructions to them). [D]
6. Run the **Test Dynamic Call Tracking** step and continue when it passes. [D]
7. One DNI configuration per website; two phone numbers on one site means two configurations that can share the same snippet. [D]
8. To edit or delete, go back to Marketing Integrations > Dynamic Call Tracking (DNI) > Configure. [D]
9. **Other tracking tools:** remove any other call-swapping script (the 2023 workshop warned the two fight and each gets half the data; the test can also show "fail" on sites that block test code). The help center describes a native CallRail integration (the **Click Here** link on the DNI screen) and a separate guide for other providers; without ServiceTitan's DNI, website traffic cannot be assigned to a campaign. [D][V:fkteNMEKzc8][V:87NErYPh4DA]

**Verify:** Marketing > Marketing Overview or Ads > **Attributed Leads** > Inbound Calls lists every call with its campaign, tracking number, URL and recording. [D]

### How to set the attribution rules (Smart Attribution)
Open **Settings > Marketing Pro > Digital Ads**. [D]
1. **Marketing Attribution Window:** turn on **Use Marketing Window** and set the **Lookback Window**. Every job inside the window inherits the first job's campaign and its Google click ID or UTM data. The help center recommends 30 days. [D]
2. **Manual Marketing Attribution:** on by default (CSRs can pick the campaign). Turn the toggle off to make tracking the only source of the campaign. Coordinate with your CSRs first. [D]

How the rules combine: the Attribution Window always wins first. For a **manual call or job**, the tool looks back seven days for an inbound call or lead form from that customer and, if found, overwrites the CSR's pick with that earliest event's campaign. For an **inbound call**, the number's campaign or DNI sets it at once. For a **Google Ads** click the matching Google campaign is assigned automatically, and the help center advises against changing it. This is different from "Attributed Revenue" in email dashboards. [D]

**Lead counting for manual jobs:** with no prior call, the manual job counts as a lead; with a prior unassociated non-lead call in seven days, that call becomes the lead and the manual job does not; with a prior lead event, the manual job does not count again. This keeps lead counts from inflating. [D]

### How to create tracking links (UTM)
1. Make sure DNI is active for the site. [D]
2. Open the **ServiceTitan Marketing Pro URL Builder** spreadsheet linked in the Smart Attribution article and make your own copy (File > Make a copy). [D]
3. Fill in whether you use Schedule Engine/Scheduling Pro, your website URL, **Source**, **Medium** and **Campaign**. [D]
4. Copy the **URL To Use** onto the ad, email, mailer QR code or social post. [D]
5. When a visitor from that link calls a DNI number, ServiceTitan creates or reuses a campaign named from the UTM values (for example source facebook, medium cpc, campaign spring_sale becomes "Facebook Ads - spring_sale"). With no UTM, a visit from google.com becomes "Google Organic". DNI also reads Google click IDs and supports the BRAID parameters for Safari and iOS. [D]

### How to capture web forms and Scheduling Pro bookings
**Web forms:** **Settings > Integrations > Marketing Integrations**, next to **Webform Attribution** click **Configure**. Choose **ServiceTitan Automatic Form Scraper** (import as a Lead or as a Booking; it uses the same snippet as DNI, so skip pasting if DNI is on) or **Manual Form Integration** (API or Zapier, with two setup guides). Supported providers include Gravity Forms, Contact Form 7, WordPress Forms, Elementor, Formidable, Wix, Scorpion, Duda, Wufoo and Ninja Forms. Each field needs a name, placeholder or label; the submit button needs `type="submit"`; avoid onclick handlers and iframes. Leads land under **Follow Up > Leads**. [D]

**Scheduling Pro:** with the Marketing Pro Ads integration (enabled through Scheduling Pro Technical Support) each online booking gets the campaign of the visit that produced it, using the same logic as DNI. There is no "Scheduling Pro" campaign; use the **Scheduling Pro** tag (a Jobs report filtered on the Tags column) or the *Web Booking* count in **Lead Quality Metrics** on Marketing Overview. Without the integration, a `campaign=` or `sp-campaign=` value in the link is used. Put a UTM-tagged direct link or QR code on mailers so booking is tracked. [D]

### How to connect Meta Ads (Facebook and Instagram)
1. Prerequisites: DNI is set up; you are admin of the ad account and of the owning Business Account. The rollout is listed for the USA and Canada. [D]
2. **Settings > Integrations > Marketing Integrations**, next to **Meta Ads Integration** click **Configure**, then **Sign in with Meta**. [D]
3. Select the Business Managers, then the ad accounts, wait for linking, then **Review and Accept Terms** (Meta opens in a new tab) and **Confirm**. [D]
4. Choose a **Dataset** per ad account (your existing one, or **ServiceTitan Dataset**). [D]
5. Review **event mapping** (recommended mappings are marked; examples: inbound website call to Contact, booked job to Schedule, completed job to Purchase). [D]
6. **Map campaigns** (Auto-Map is on by default; ServiceTitan pulls active campaigns from the last 60 days) and click **Confirm Mapping**. [D]
7. Fix any **Fix URL** warning: the integration adds fixed UTM parameters to each ad. Manual fix (paste the parameter into each ad's URL parameters field) avoids restarting Meta's learning phase; automatic fix is faster but restarts it. [D]
8. Choose data sharing per account: **Privacy-First Mode** (click ID only, the starting option) or **Advanced Matching** (adds email and phone, described as recommended). Facebook and Instagram lead forms and instant forms are not tracked. [D]

Campaigns arrive in ServiceTitan with Source Facebook, Medium CPC, Category Display. A customer story from 2026 used unique tracking numbers and links per source to see which ad produced which customer. [D][V:JI31gvSCiSg]

### How to connect Google Local Services Ads (message leads)
1. This feature was listed as **Early Access** for certain accounts. It requires an existing Google Ads connection with campaign mapping completed. [D]
2. **Settings > Integrations > Marketing Integrations > Google Ads tile**. In the **Lead Sync** section complete the job type to business unit mapping for each Google account. [D]
3. Turn on **Auto-Reply Message**, enter the message, **Save**. Quick replies affect your Google ranking. [D]
4. In Google, turn on message leads: classic dashboard under Profile & budget > Settings > Message Leads; or in the unified experience Campaigns > Settings > Conversion goals > Leads from messages. [D]
5. For automatic text follow-up (needs Virtual Agent or ServiceTitan Max), create a Speed to Lead campaign with source **Google Local Services Ad**. [D]
6. The number ServiceTitan receives for these leads is a Google tracking number, not the customer's real number. [D]

Local Services Ads data is not shown on the **Ads** screen, which covers only Google Search, Display and YouTube campaigns. [D]

### How to turn on Ads Optimizer
1. Ads Measurement must be fully configured first (Google Ads, Google Analytics, DNI). Only admins, owners or general managers can enable it. [D]
2. **Marketing > Ads Optimizer** (under Campaigns). Review pricing: pay as you go billed per **Qualified Lead** (a call over 60 seconds booked or unbooked, a manually classified lead call, API leads and bookings, manual jobs), or a subscription as part of the package. Check the page for the current rate. [D]
3. Click **Get Ads Optimizer**, enter your **Company Legal Name**, confirm authority to purchase and agree to terms, then **Place Order**. To disable, toggle Ads Optimizer off at the top of the screen. [D]
4. First open: set your **baseline** (monthly Google ad spend, monthly ad revenue, average cost per lead) and **average profit margin**; rough numbers are fine. [D]
5. Revenue Import and campaign enrichment start automatically (revenue from jobs goes to Google as conversion value; your customer list is sent daily). Turn on **Job Value Predictor** and **Capacity Awareness** per campaign in the Settings tab; wait at least three weeks after switching on Job Value Predictor before judging results. Capacity Awareness sends alerts only; match it to the right business units and send alerts to people who can act. [D]
6. Pair it with value-based bidding (Target ROAS or Maximize Conversion Value); the bid experiment feature tests that move. Tell your agency first. [D][V:6l0fhvf0o7w]

### How to read marketing ROI
**Marketing Overview** (Marketing > Marketing Overview): [D]
1. Set the date range and **Filter** by Source, Medium, Campaign, Category or Business Unit (this is the campaign's business unit, not the job's).
2. Use **Show Data By** (Assigned Campaign, First Touch, Last Touch) and **Campaign Override** (include or exclude manual changes).
3. Top tiles: **Marketing Revenue**, **Marketing Cost**, and either **Expense to Income Ratio** (cost divided by revenue, times 100; lower is better) or **ROI** (revenue divided by cost, times 100; higher is better). Switch with **More** next to the tile; the table column follows your choice.
4. Marketing Performance shows leads, cost per lead, booked, ran and sold jobs, cost per ran job; the Sales Funnel shows call booking rate, run rate and close rate. The Performance Table has tabs for Campaigns, Ad Groups, Categories and Keywords. Geography Analysis shows ZIP performance. Lead Quality Metrics shows lead types and call reasons.
5. **Lead definition:** booked calls, unbooked calls over 60 seconds not excused, excused calls with reason *Is Lead*, abandoned or excused calls where the customer booked within seven days, manual calls, and API or Zapier forms and bookings.

**Ads screen** (Marketing > Ads): Google Search, Display and YouTube campaigns only, with impressions, clicks and sessions to revenue, plus ad group and keyword tables. [D]

**Marketing Scorecards** (Dashboard, scroll down): per campaign phone number, leads (60 seconds or longer, not excused), inbound booked, sold, booked and sold percent, revenue. Click a campaign for cost, cost per lead, ROI and a *Calls Generated* table with recordings. [D]

**Campaign Summary report:** Reports > **Create Report** > type **Marketing** > template **Campaign Summary**; pick columns (Campaign Basics, Call Metrics, Job Totals, Revenue and Sales Performance, Technician Performance, Marketing Metrics, Ads Analytics); tick **Include Inactive** to see deactivated campaigns. Creating custom reports depends on your package. [D]

**Attributed Leads:** Marketing Analytics > Attributed Leads; pick a tab and range, then **Download** for CSV. The Manual Calls tab shows the *Original Campaign* the CSR chose and whether attribution was overwritten. [D]

**Worked examples:**
- A $56,000 revenue and $12,000 spend month is a 21 percent expense-to-income ratio. [V:fkteNMEKzc8] On the Marketing Overview formula that is an ROI of about 467 percent; the scorecard ROI formula, which subtracts cost first, gives about 367 percent. (Calculated from the documented formulas.) [D]
- An agency reported a $50 cost per lead, but average ticket was only $59, the dispatch fee. Lead quality was low and paid keywords like "cheap repair" were the cause. [D]
- A booking rate drop plus rising cost per ran job led an owner to listen to calls, find the job board booked out for two weeks, and pause paid ads until capacity opened. [D]

**What the 2026 customer clip tracks:** run rate, close rate and cancellation rate by lead source, monthly, with daily ad spend entered in Marketing Pro so cost per booked job is visible. [V:QmUsY_jTXo0]

### How to use multi-touch attribution
1. This is **Early Access**; an admin asks Support or the CSM to enable it. It only works with ServiceTitan DNI. [D]
2. **Settings > Marketing Pro > Digital Ads**: in *Multi-touch Attribution* enter the **Lead Touchpoint Window** and **Job Touchpoint Window** in days, then **Save**. Changes update assisted metrics retroactively. [D]
3. **Marketing > Marketing Overview** > **Show Data By**: First Touch (what started the journey), Last Touch (what closed it), or Assigned Campaign. [D]
4. In the Performance Table click **Edit Columns** and add **Assisted Leads**, **Assisted Jobs**, **Assisted Revenue**. Look for campaigns with high assists but weak last touch before cutting them. [D]
5. Review First and Last Touch together, avoid frequent manual overrides, and set the windows to your real sales cycle. [D]

### How to measure Google Business Profile impact
1. This Reputation feature needs an admin to ask Support or the CSM to enable ROI reporting. [D]
2. In Reputation, open **Locations**, open a location and activate **revenue tracking** (you may be asked to enable DNI for it). Each location needs an active Google Business Profile connected through Reputation listings. [D]
3. Open the **Reputation Overview** dashboard: *Reputation Business Impact* shows local search views, profile clicks and jobs booked; *Reputation Revenue* shows invoiced revenue from those jobs; *Reputation Conversion Rate* shows views that became booked jobs. Filter by date and location. [D]
4. For the Google Business Profile number outside this feature, give it its own campaign and tracking number. [V:87NErYPh4DA]

### How to preserve historical campaign cost
Cost is read from whatever is currently entered, so a cost change rewrites history. [D]
1. **Settings > Operations > Campaigns**, find the campaign, click **Edit**, remove its **Advertised Number** (do not clear the cost), then **Deactivate**. [D]
2. Click **Add**, name it so it is clearly the same campaign with the new cost, enter the same advertised number and the new cost, **Save**. [D]
3. **Settings > Phones > Phone Numbers**: filter to the number, click the edit pencil on the campaign column, pick the new campaign in **Set Campaign**, **Save**. [D]
4. To report on both, run the **Campaign Performance** report and tick **Include Inactive**. [D]

### How to find and fix unknown or wrong sources
No official article is titled "unknown source"; this is a checklist built from the sources.
1. **Check your numbers:** export **Settings > Phones > Phone Numbers**; every advertised number should have a campaign and a Lead default call type. Port in old or main numbers. If an old main number is still on vans or customers' phones, give it a "main line" or "legacy number" campaign instead of calling it "existing customers". [D][V:36qvuqqPefQ]
2. **Retire catch-all campaigns.** "Existing Customer" is a customer type, not a source; "Schedule Engine" is a booking tool; "Google" is too broad. Use the new versus existing customer figures in reports. [V:87NErYPh4DA][V:36qvuqqPefQ]
3. **Install DNI** on every website and confirm calls appear under Attributed Leads. [D]
4. **Capture forms and online bookings** (Webform Attribution, Scheduling Pro integration). A 2022 workshop estimated about 20 percent of leads can otherwise land in one bucket. [D][V:zNKobKPlzzw]
5. **Set the attribution window and, if CSRs keep overwriting, the override toggle.** Review the Manual Calls tab, which shows the original and overwritten campaigns. [D]
6. **Use UTM links** on every ad, email and mailer. [D]
7. **Coach CSRs** on picking the real source and log call reasons. [V:fkteNMEKzc8]

## Best practices and benchmarks
- **Cost ratio.** About 20 percent marketing cost to revenue was called healthy in a competitive market, 100 percent or more is losing money, and 50 percent can be acceptable when you are buying new customers you can remarket and sell memberships to (2023). [V:fkteNMEKzc8]
- **Judge ads on revenue, not cost per conversion.** A 2022 account review said 20 to 50 percent of ad spend in a typical account is wasted, and one beta customer found a campaign costing over $6,000 a month with no revenue (both speaker claims). [V:zNKobKPlzzw][V:GG3XvWJOIJQ]
- **Conversions versus leads.** If many conversions produce few leads, listen to the calls: booked-out calendars, wrong-business calls from competitor-name keywords, or a message that does not match what the office offers. Fix with negative keywords. [V:fkteNMEKzc8][V:zNKobKPlzzw]
- **Click costs (speaker figures):** 2022 about $40 to $50, up to $90; 2024 typical AC click $30 to $40, small markets $10 to $20, competitive markets $50 to $60, worst seen $850. Do not chase the top slot if the click costs more than the job pays back. About a couple thousand dollars a month was suggested for an HVAC company to get enough data. [V:Lg2jSg3nOTg][V:87NErYPh4DA]
- **Split campaigns by job type** (install versus repair) because budget is set per campaign. [V:GG3XvWJOIJQ]
- **Give each variant its own number.** A 2026 customer put a different tracking number on each brochure version and each source. [V:JI31gvSCiSg]
- **Do not use last touch alone.** A 2021 agency owner said last-touch data hides the customer journey and that branding needs a different measure; he also advised bidding on your own name defensively (an agency's view). Multi-touch now exists. [V:Y75_heeY5TA][D]
- **Test "retention" ads by pausing them.** If 80 percent of an ad's bookings are existing customers, pause it briefly; if total jobs hold steady, move the money. [V:36qvuqqPefQ]
- **Work the funnel, not the phone ring.** Rank campaigns by revenue and cost per lead, cut the bottom, fund the top, and review recorded calls for CSR coaching. A 2017 explainer said asking callers how they heard about you fails because they say vague things. [V:V64H04-rHNs]
- **Answer every ad call.** A 2026 clip said unanswered Local Services Ads calls over 20 seconds can still be billed (an example of $75 a lead and three missed calls a week is $225 a week). [V:l6fG6AJ1l0g]
- **Optimizer outcomes are vendor claims:** a 2023 test group averaged about a 300 percent ROAS gain after 42 or more days; a 2024 slide showed about 2.9x ROAS and 27 percent higher average order value. [V:6l0fhvf0o7w][V:87NErYPh4DA]
- **Measure CSRs too.** A 2017 webinar used a 50 to 55 percent booking rate as a typical level and showed one extra booked call a day at a $500 average call is about $125,000 a year (an illustration). [V:uu4glaONDAo]

## Troubleshooting and gotchas
- **A campaign is missing from the dashboard, scorecards or Campaign Summary.** It was deactivated (which archives it in Marketing), is still a Draft in the Marketing module, or was created in the wrong place. Campaigns created in Marketing are mirrored in Settings, and names must be unique. Reactivate in Settings > Operations > Campaigns, unarchive in Marketing, or launch the draft. If the campaign ran outside ServiceTitan, create it in Settings instead. [D]
- **No revenue in the Ads screen.** Usually DNI was not completed. Confirm the website number matches the `tel:` link and the snippet is in every page header. [D][V:fkteNMEKzc8]
- **Google Ads value does not match ServiceTitan.** Google dates revenue by the click; ServiceTitan by completed transaction. Also check call extension management, DNI errors, and other conversion actions in Google. [D]
- **Clicks differ from sessions; conversions differ from leads.** Different systems count them. [D]
- **A call was not recorded.** It did not come through a tracking number; outbound call was not placed with Click-to-Call; recording is off at office level or in the contact center (Phones Pro); or it was a Contact Center Pro call without ServiceTitan recording set to Automatically. Recording also pauses on the credit card screen. [D]
- **Abandoned calls piling up.** The CSR did not click the green bubble; reclassify. [D]
- **Cancelled and recreated jobs may break the chain.** A 2022 beta Q&A said a brand-new job breaks attribution unless it is linked; "job window linking" now exists in the lead logic, but check yours. [V:GG3XvWJOIJQ][D]
- **Two phone numbers on one site.** Needs two DNI configurations. A 2022 session said each needs its own pool of 25 numbers; current Auto-DNI manages the pool. [D][V:zNKobKPlzzw]
- **Meta "Fix URL" warning.** See the Meta procedure. The integration overwrites custom UTMs. [D]
- **Local Services Ads leads missing.** Check message leads are on in Google, the campaign is live, Google Ads is connected and mapped, and job type mapping is complete. There is no test environment. [D]
- **Changing a campaign mid-stream.** A CSR's change leaves Google with the original attribution, so the two can differ. [D]

## Changed over time
- **2017:** unique number per campaign, a dashboard marketing scorecard and a sales heat map by area; recordings from the CSR scorecard. Today: Marketing Scorecards, Marketing Overview with Geography Analysis, Attributed Leads. [V:V64H04-rHNs][V:uu4glaONDAo][D]
- **2022 (Marketing Pro Ads first phase and beta):** Google Ads, Analytics (Universal) and DNI all required; a pool of 25 numbers; last-touch only; Optimizer in closed beta; Local Services Ads accounts could be wiped when connected through Google Ads. Today: Auto-DNI manages the pool, Analytics is GA4, multi-touch exists (Early Access), and Local Services Ads lead capture needs the Google Ads connection. [V:v3S7Mbk4OiY][V:GG3XvWJOIJQ][D]
- **2023:** ads measurement was described as included with Marketing Pro at no extra cost; Optimizer launched with Autopilot (waited for 30 transactions, cloned the campaign, sent 20 percent of traffic to maximize conversion value, then tested Target ROAS). Today the help center names this feature "bid experiments" and Optimizer is a billed add-on. [V:fkteNMEKzc8][V:6l0fhvf0o7w][D]
- **2024:** Smart Attribution, a seven-day lookback for manual calls, a revenue attribution window and a "prevent CSR interference" toggle; job value prediction was "coming". Today these are Settings > Marketing Pro > Digital Ads and Job Value Predictor. [V:87NErYPh4DA][D]
- **2025 to 2026:** Meta Ads moved from Early Access to General Availability (Release Hub, phased from ST-76.1); Reputation revenue reporting for Google Business Profile arrived; the privacy opt-out (Global Privacy Control) handling was described as coming in release 83. [D]

## Variants by business type
- **Residential and Commercial Service and Replacement:** the articles say Marketing Pro Ads primarily benefits these. Commercial can set a default campaign for the booking form. [D]
- **Construction and roofing:** the help center has Construction and Roofing copies of the tracking number and call-tracking articles, and Roofing copies of the Smart Attribution, web form and multi-touch articles. Release Hub notes suggest First Touch for builder and developer leads and long sales cycles. Whether every Ads feature is enabled for those account types is not confirmed. [D]
- **Scheduling Pro campaign tracking** is described as benefiting residential service. [D]
- **Regions:** Meta, multi-touch and Google Business Profile reporting are listed for the USA and Canada; Canadian DNI must be manual. [D]
- **Marketing rules outside the US:** one 2026 customer in a market that bans bought lists and cold email relies on referrals, the existing database and tracking numbers on leave-behind brochures. [V:JI31gvSCiSg]

## Related guides
marketing-pro, contact-center-csr, booking-scheduling, reporting-kpis, crm-leads-sales, customer-communication, pro-products, titan-advisor, ai-atlas-agents, setup-admin, integrations-api, roofing-exteriors, commercial-construction, release-timeline, product-map-and-glossary

## Official docs
- Add marketing campaigns in ServiceTitan - https://help.servicetitan.com/docs/add-marketing-campaigns-in-servicetitan.md
- Add and use campaign categories - https://help.servicetitan.com/docs/add-and-use-campaign-categories-1.md
- Add or edit tracking numbers - https://help.servicetitan.com/docs/add-or-edit-tracking-numbers.md
- Confirming proper setup of tracking numbers for tracking leads - https://help.servicetitan.com/docs/confirming-proper-setup-of-tracking-numbers-for-tracking.md
- Add and assign tracking numbers in Phones Pro - https://help.servicetitan.com/docs/add-and-assign-tracking-numbers-in-phones-pro.md
- Phones Pro Home - https://help.servicetitan.com/docs/phones-pro-1.md
- Listen to call recordings - https://help.servicetitan.com/docs/listen-to-call-recordings.md
- Call recording settings for Basic Phone Integration - https://help.servicetitan.com/docs/call-recording-settings-for-basic-phone-integration.md
- Adjust Phones Pro call recording settings - https://help.servicetitan.com/docs/adjust-phones-pro-call-recording-settings.md
- Call tracking and recording overview in Contact Center Pro and ServiceTitan - https://help.servicetitan.com/docs/call-tracking-and-recording-overview-in-ccp-and-servicetitan.md
- Reclassify and edit calls - https://help.servicetitan.com/docs/reclassify-and-edit-calls.md
- Technician cannot listen to a call recording on mobile - https://help.servicetitan.com/docs/why-cant-technicians-play-call-recordings-on-mobile.md
- Alternative way to listen to call recordings without dashboard access - https://help.servicetitan.com/docs/alternative-way-to-listen-to-call-recordings.md
- Get started with Marketing Pro Ads - https://help.servicetitan.com/docs/get-started-with-marketing-pro-ads.md
- Google Ads Integration - https://help.servicetitan.com/docs/google-ads-integration.md
- Dynamic Call Tracking using DNI Integration - https://help.servicetitan.com/docs/dynamic-call-tracking-using-dni-integration.md
- Marketing Pro Ads Smart Attribution - https://help.servicetitan.com/docs/marketing-pro-ads-smart-attribution.md
- Manage Marketing Pro Digital Ads settings - https://help.servicetitan.com/docs/manage-marketing-pro-digital-ads-settings.md
- Understand how Marketing Pro Ads determines leads from manual jobs versus lead calls - https://help.servicetitan.com/docs/understand-how-marketing-pro-ads-determines-leads.md
- Use Marketing Pro Ads Analytics - https://help.servicetitan.com/docs/use-marketing-pro-ads-analytics.md
- Use multi-touch attribution in Marketing Pro Ads - https://help.servicetitan.com/docs/use-multi-touch-attribution-in-marketing-pro-ads-1.md
- Webform Attribution Integration - https://help.servicetitan.com/docs/webform-attribution-integration.md
- Scheduling Pro integration with Marketing Pro Ads - https://help.servicetitan.com/docs/scheduling-pro-integration-with-marketing-pro-ads.md
- Track lead attribution and Scheduling Pro jobs - https://help.servicetitan.com/docs/track-lead-attribution-and-scheduling-pro-jobs.md
- Configure the Marketing Pro Meta Ads (Facebook) integration - https://help.servicetitan.com/docs/configure-the-marketing-pro-meta-ads-facebook-integration.md
- Set up Google Local Services Ads Integration - https://help.servicetitan.com/docs/set-up-google-local-services-ads-integration.md
- Enable Marketing Pro Ads Optimizer - https://help.servicetitan.com/docs/enable-marketing-pro-ads-optimizer.md
- Ads Optimizer setup and campaign management guide in ServiceTitan Max - https://help.servicetitan.com/docs/ads-optimizer-setup-and-campaign-management-guide-in-servicetitan-max.md
- Marketing Scorecards - https://help.servicetitan.com/docs/marketing-scorecards.md
- Campaign Summary report template - https://help.servicetitan.com/docs/campaign-summary-report-template-1.md
- Preserve historical campaign cost: recommended workflow - https://help.servicetitan.com/docs/preserve-historical-campaign-cost-recommended-workflow.md
- Can't see the campaign on the Marketing dashboard, scorecards, or Campaign Summary - https://help.servicetitan.com/docs/why-is-a-campaign-missing-from-dashboards-and-reporting.md
- Release Hub: Make smarter budget decisions with Multi-touch Attribution - https://help.servicetitan.com/release-hub/docs/make-smarter-budget-decisions-with-multi-touch-attribution.md
- Release Hub: Track Meta Ads performance and boost ROAS - https://help.servicetitan.com/release-hub/docs/track-meta-ads-performance-boost-roas-automated-attribution-reporting.md
- Release Hub: Reputation revenue reporting for Google Business Profile - https://help.servicetitan.com/release-hub/docs/measure-business-impact-optimizing-google-business-profile-reputation-revenue.md
- Not read, but useful: Manage Call Extensions in Marketing Pro Ads (https://help.servicetitan.com/docs/manage-call-extensions-in-marketing-pro-ads.md); Run Bid Experiments in Ads Optimizer (https://help.servicetitan.com/docs/run-bid-experiments-in-ads-optimizer.md); Understand revenue mismatches between Google Ads and ServiceTitan (https://help.servicetitan.com/docs/understand-revenue-mismatches-between-google-ads-and-servicetitan.md); Assign tracking phone numbers to Marketing Pro campaigns (https://help.servicetitan.com/docs/assign-tracking-phone-numbers-to-campaigns.md); Set up call reasons (https://help.servicetitan.com/docs/set-up-call-reasons.md)

## Sources
- v3S7Mbk4OiY | 2022-06-06 | Connect Your PPC Ads To ServiceTitan: Introducing Marketing Pro Ads
- zNKobKPlzzw | 2022-11-13 | Diving into Google Ads Attribution with ServiceTitan
- GG3XvWJOIJQ | 2022-11-21 | Marketing Pro Ads: Demystifying Attribution in PPC
- 87NErYPh4DA | 2024-11-07 | Unlock Google Ads Like a Pro (workshop recorded July 2024)
- 6l0fhvf0o7w | 2023-11-09 | Easily Make PPC 300% Better With Ads Optimizer
- fkteNMEKzc8 | 2023-02-22 | Measure Your Marketing: Integrating DNI, Google Analytics, and AdWords
- Y75_heeY5TA | 2021-09-14 | Get More Calls with Unique Digital Marketing (podcast)
- 36qvuqqPefQ | 2022-05-23 | Should You Have an "Existing Customer" Campaign?
- rTCx-e3NdcQ | 2024-11-05 | Know Your Attribution with Marketing Pro (contractor CEO clip; attribution is the key feature)
- Lg2jSg3nOTg | 2022-11-02 | Learning the Basics of Google Ads 101
- QmUsY_jTXo0 | 2026-04-13 | How an HVAC company tracks and calculates marketing ROI
- V64H04-rHNs | 2017-03-17 | Improve Marketing (2017 explainer)
- JI31gvSCiSg | 2026-09-10 | 2,000% Growth in Six Years (customer story, podcast ep. 105)
- ZRkxzj8Oiis | 2025-08-19 | From "Nope" to Mic Drop (call recording and Sales Pro)
- l6fG6AJ1l0g | 2026-11-11 | Google Now Bills You for Calls You Never Answer
- dzcTJRJwd4k | 2025-07-30 | Why a trades business switched to ServiceTitan (call recordings)
- uu4glaONDAo | 2017-03-17 | Webinar: ServiceTitan Customer Experience on the Phone

## Unverified or conflicting items
- **Campaign Categories path.** The categories article says **Settings > Operations > Campaign Categories**, but a note in the add-campaigns article says **Settings > Options > Campaign Categories**. This guide uses Operations; confirm on screen.
- **Lead definitions differ by screen.** Scorecards and the 2022 to 2023 videos define a lead as a call of 60 seconds or more not excused; the Marketing Overview and Google Ads articles add booked calls, "Is Lead" excused calls, abandoned or excused calls booked within seven days, manual calls, forms and bookings. ROI also differs: Marketing Overview ROI is revenue divided by cost times 100, while the scorecard ROI is (revenue minus cost) divided by cost times 100.
- **Ads Optimizer details.** The Autopilot thresholds (30 transactions, 20 percent test traffic) are from a 2023 video; the current "Run Bid Experiments" article was not read. The pay-as-you-go rate and subscription terms are on the product page and can change; confirm before committing. All performance multiples are vendor claims.
- **Call extension numbers.** A 2022 workshop said not to paste DNI pool numbers into Google ad extensions; the current Google Ads article says ServiceTitan numbers must be added to both the Google campaign and the linked ServiceTitan campaign for extension conversions. Follow the "Manage Call Extensions in Marketing Pro Ads" article, which was not read.
- **Local Services Ads calls.** A 2022 beta session said LSA calls skip DNI and need a forwarding tracking number; the current article covers only message-lead capture and does not describe call attribution. The 20-second billing rule and $75 example come from a webinar clip describing a Google change dated around October 2026; verify with Google. The 2022 advice not to connect LSA through the Google Ads step conflicts with today's requirement of a Google Ads connection; trust the article.
- **Google Analytics integration.** The GA4 requirement comes from a 2024 video and passing mentions in articles; the Google Analytics integration article was not read.
- **Marketing Data Cleanup tool and Source and Medium for old data** (2022) were not found in the articles read; current status unknown. Likewise the 2017 heat map, now probably Geography Analysis.
- **Employee permission paths.** One article says employee permissions are at Settings > Employees > Permissions; another says Settings > People > Employees. Menu labels may differ by account.
- **Privacy opt-out handling** (Global Privacy Control and consent banners) is described as "coming in 83 Athens"; whether it has shipped by December 2026 is unconfirmed.
- **Package and gating.** 2022 and 2023 videos said ads measurement is included in Marketing Pro; current articles say you need Marketing Pro with Ads and Support configuration. Which package holds each piece should be confirmed with your CSM or PAM.
- **Marketing Pro v2 campaign creation** and the Max versions of these features were not read in detail.
- **No dedicated source** on SMS delivery problems to tracking numbers, the "recording stopped mid-call" article, the "Unknown names in Who took the call" article, or CallRail setup steps; they exist in the help center but were not read.
