---
topic: integrations-api
title: Integrations, Zapier and the API
last_verified: 2026-12-10
newest_video_source: 2026-11-24
help_articles_checked: 30
---
# Integrations, Zapier and the API

## Quick answers

1. **Can any customer use Zapier with ServiceTitan?** The help center says only customers on the Works package or a legacy (pre-packaging) agreement, because the integration needs API access. The admin must also register for it, and the integration is still labeled "open beta" and is not officially supported. See "How to connect Zapier". [D]
2. **What do I need to connect Zapier?** Your Tenant ID, a Client ID and a Client Secret from **Settings > Integrations > API Application Access**, then the **ServiceTitan (3.0.X)** app inside Zapier with the production environment selected. [D]
3. **Where is my Tenant ID?** Top right of the **API Application Access** page (also in the box labeled **Your Tenant ID**). [D]
4. **Who helps when a Zap breaks?** ServiceTitan only supports the API side (errors show in Zapier as a 500 error). Building or fixing the Zap itself is Zapier support's job. See Troubleshooting. [D]
5. **What can a Zap do?** Confirmed: the **Get Jobs** trigger, and actions that create a booking, task, job note or job attachment. Zapier 3.0.X also exposes form submissions, leads, lead attribution and custom fields. [D]
6. **Will my Google Calendar event follow a rescheduled or canceled job?** No. Changes made in ServiceTitan do not update the calendar event. [D]
7. **Which permissions open the developer portal?** **Generate API Application Key** and **Manage API Application Access**. The first is also one of the 25 "sensitive" permissions that force multi-factor authentication (MFA). See "How to give someone API permissions". [D]
8. **What are the API limits?** Regular APIs: 60 calls per second per application per tenant. Reporting APIs: one request for the same report per minute per tenant. [D]
9. **I run many ServiceTitan accounts (tenants). How do I manage API credentials centrally?** Enterprise Hub **API & Integrations** module (groups of tenants share one Client ID and Secret per app). Zapier cannot be managed this way. See "How to manage API credentials for many tenants". [D]
10. **Where do I find partner apps?** Click **Shop** in the top toolbar for the App Marketplace, or **Settings > Integrations** for the integrations that are already set up in your account. Many partner integrations need Technical Support to configure your account first. [D]
11. **What is TitanExchange?** A way to pull shared best-practice templates (forms, tags, job types, reports and so on) into your account. It is not a link to outside software. See "How to use TitanExchange". [D]
12. **How do I export my customer list?** **Search** > **Customers** (no filters) > **Expand** icon > **Export to Excel (*.xlsx)**. [D]
13. **Should I use a built-in feature, Zapier or a custom API build?** Try the built-in integration first, use Zapier for small one-way automations you can own, and use the API (with a developer or a partner) when you need two-way or high-volume work. See "How to choose". [D][V:RoDG7dJngpc]
14. **Can I let a vendor or agency into my account?** Yes, through a Partner Portal toggle, after reading the permissions and the legal agreement. The partner may be able to change your data. [D]
15. **Does ServiceTitan support single sign-on?** Microsoft Entra ID only, and the article says it is in Private Preview: ask your Customer Success Manager (CSM). [D]

## Contents

- What this covers and who it is for
- Before you start
- Procedures: permissions and credentials; Zapier (connect, two example Zaps, email-lead booking); partner and lead integrations; Marketplace; Partner Portal; TitanExchange; data export; Enterprise Hub credentials; webhooks; API workarounds; choosing the right tool; SSO and MFA
- Best practices and benchmarks; Troubleshooting; Changed over time; Variants; Related guides; Official docs; Sources; Unverified items

## What this covers and who it is for

This guide covers connecting ServiceTitan to other tools: Zapier, the public API and developer portal, the App Marketplace and partner integrations (accounting, marketing and leads, financing, phones, GPS, supply and inventory, permits and property care), TitanExchange, data export, and the security rules around all of it. It is written for owners and office managers who decide what to connect, not for developers.

Package and plan: API access, and therefore Zapier, is tied to the Works or legacy package in the current help article. [D] Many partner integrations are "included with ServiceTitan" but may need a separate account or subscription with the partner. [D] Several items need your CSM or Technical Support to switch on (listed in "Before you start"). Admins and office employees normally run these tools; some setup (lead agreements) is limited to Administrator or Owner roles. [D]

## Before you start

- **Permissions.** To open the developer portal and create credentials you need **Generate API Application Key** and **Manage API Application Access**. [D] To use TitanExchange you need **View Titan Exchange**, set by company role or by office employee. [D]
- **Who must enable what.**
  - Zapier: an Administrator user fills in the ServiceTitan Zapier registration form (linked from the help article); a representative follows up, and the Tenant ID is added to an access list (up to 2 business days). [D]
  - Lead sources, phone integration, supplier (supply chain) integrations: "account configuration is required"; contact Technical Support. [D]
  - Enterprise Hub API & Integrations: needs an Enterprise Hub network; ask your CSM. [D]
  - SSO and Scheduling Pro webhooks: private preview; ask your CSM or Success Manager. [D]
  - Update feature for TitanExchange templates: ask Technical Support. [D]
- **Have ready.** Your Tenant ID; a list of the exact chores you want automated; a named owner for each automation; and, for custom API work, a developer or partner who will hold the Client ID and Secret. [V:snlmPWStnqc]
- **MFA.** Anyone who is given Generate API Application Key will be forced into MFA (see the permission procedure). [D]

## Step-by-step procedures

### How to find your Tenant ID
1. Click **Settings** in the top toolbar. [D]
2. In the side panel go to **Integrations > API Application Access** (or search for "API Application Access"). [D]
3. Read the Tenant ID in the top right corner of the page (the box labeled **Your Tenant ID**). [D]

### How to give someone API permissions
1. Go to **Settings > People > Role Permissions** to edit a role (or edit the individual office employee's permissions). [D]
2. Turn on **Generate API Application Key** and **Manage API Application Access** for only the people who need them. [D]
3. Click **Save**. Tell the person about MFA before you do this: **Generate API Application Key** is on the sensitive list, so MFA turns on automatically, cannot be disabled while they hold the permission, and they are logged out and must complete MFA (a one-time SMS code if a verified mobile number exists, otherwise an authenticator app) at next login. [D]
4. To review who is affected, open **Security > MFA** and look at the **Privileged** column. [D]

### How to create an app and get a Client ID and Secret (custom API work)
Use this when a developer, agency or software vendor needs access.
1. Open the ServiceTitan developer portal (developer.servicetitan.io) and click the sign-in button for creating apps (the articles label it **Log In & Create Apps** or **Login to My Apps**). [D]
2. Under ServiceTitan Customers choose **Login as Production Environment User** (or **Login as Integration Environment user** for testing) and sign in with your ServiceTitan credentials. You cannot sign in with Enterprise Hub or Partner Portal logins. [D]
3. In **My Apps** click **+New App**. Fill in every field, add your Tenant ID(s), and pick the **API Scope** (the endpoints the app may use). [D]
4. After the **Application created!** message, copy the key under **Keys > Application Key**. [D]
5. In ServiceTitan go to **Settings > Integrations > API Application Access** and click **Connect New App**. [D]
6. Select the app (the list comes from the apps you just created) and click **Connect**. If it is missing, contact Technical Support. [D]
7. Review the access request and click **Allow Access**. An **App connected!** message appears. [D]
8. Under **Application Details > Client ID** copy the ID. Under **Client Secret** click **Generate**, then copy the secret. [D]
9. Pass the Client ID and Secret to your developer through a private channel. Never put them in source code, web pages or app-store builds. [D]

How a call works: the app first calls the OAuth service with the Client ID and Secret and receives an access token; each later API call sends that token plus the App Key. [D] An integration environment (a clone of production used for testing) can be requested on the developer portal with **Request Access**. [D]

### How to connect Zapier
1. Confirm you are on the Works or a legacy package, then have an Administrator submit the ServiceTitan Zapier registration form and wait for the follow-up (up to 2 business days). [D]
2. In ServiceTitan go to **Settings > Integrations > API Application Access > Connect New App**. [D]
3. Select **Zapier 3.0.X** and click **Connect**. [D]
4. Review the requested scopes. In the **Booking Provider** dropdown choose **No restriction**. Click **Allow Access**. [D]
5. When your Tenant ID and Client ID appear, click **Generate** in the Client Secret section and copy the secret. [D]
6. In Zapier open zapier.com, click **Create Zap**, search for and select **ServiceTitan (3.0.X)**, choose **Trigger** or **Action**, and click **Continue**. [D]
7. Choose to create a new account connection and enter your **Tenant ID**, **Client ID** and **Client Secret**. [D]
8. In the **Environment to use** dropdown select the production environment, then click **Yes, Continue to ServiceTitan**. [D]

Notes: you do not need an integration environment for Zapier. [D] If Zapier 3.0.X is not in the **Connect New App** list, you have not been added to the access list yet. [D] If a Zapier app you made in the developer portal shows no Client ID or Secret, use **Connect New App**, find it by its App ID, connect it, return to the **API Application Access** page and generate the ID and Secret from the connected app. [D] Moving from Zapier 2.0.X to 3.0.X means registering again and generating a new Client ID and Secret; old API keys do not work with 3.0.X. [D]

### How to build a Zap that alerts Slack about an unpaid invoice balance
1. In Zapier click **Create Zap** and select **ServiceTitan (3.0.X)**. [D]
2. In **Choose Trigger Event** pick **Get Jobs**, click **Continue**, and connect your account (Tenant ID, Client ID, Client Secret, production environment). [D]
3. In **Customize Job** set **Status** to **Completed**, then **Continue**. [D]
4. Click the blue **+**, choose **Filter by Zapier**, select **Invoice Balance**, set **(Number) Greater than**, enter **0**, and continue. [D]
5. Click **+**, choose **Slack**, event **Send Direct Message**, connect Slack, and pick the recipient in **To Username**. [D]
6. In **Message Text** insert ServiceTitan fields such as **ID**, **Status**, **Invoice Total** and **Invoice Balance**. Test, then turn the Zap on. [D]

What you should see: a Slack message with job number, status, completed time, invoice total and balance. [D]

### How to build a Zap that adds scheduled jobs to Google Calendar
1. Create a Zap with trigger **ServiceTitan (3.0.X) > Get Jobs** and set **Status** to **Scheduled**. Click **Test & Continue**. [D]
2. Add the action **Google Calendar > Create Detailed Event** and connect your Google account. [D]
3. Map **Summary** to the job number and job type name; **Description** to customer name, location name and service address; **Start Date & Time** to **Start**; **End Date & Time** to **End**. [D]
4. Test, then toggle the Zap on. [D]

Warning: rescheduled or canceled jobs are not reflected; update or delete the calendar event by hand. [D]

### How to book a job automatically from an email lead
Designed for work-order emails from systems such as ServiceChannel, Maximo, Corrigo or Upkeep, mostly in Commercial Service and Commercial Construction. Account configuration by Technical Support is required. [D]
1. Pick an email parsing tool that works with Zapier and define its parsing rules (it extracts name, address, summary and an ID from each email). Define the rules before testing. [D]
2. In ServiceTitan go to **Settings > Integrations > Booking Providers**, click **Add Tag**, enter a name (and optional description), click **Add**, and note the ID. [D]
3. In Zapier build the trigger: your parsing app, event **New Email**, the mailbox, then **Test trigger**. [D]
4. Add the action: **ServiceTitan > Create Booking**. Fill **Booking Provider** (the tag ID), **Source** (type it, for example Email), **Name**, **Address**, **Summary** (required), **Is First Time Client** and **External ID** (required, must be unique; the parser's ID or a random number). [D]
5. Test the action. The booking appears in the Booking section of the **Call Booking** screen, where you review and book it. [D]
6. If you also need a marketing campaign on the booking, fill the **Campaign** field first (see Troubleshooting). [D]

### How to request and set up a partner lead source (Angi, Thumbtack, The Home Depot and others)
Available lead integrations: Angi, Building36, FlowPath, SmartAC.com, The Home Depot, Trane / American Standard, Thumbtack and Reserve with Google. [D]
1. Request it through the Marketplace partner page: search the integration, click **Get Started**, complete the contact form and agree. A specialist emails when it is ready for your account. [D]
2. An Administrator or Owner goes to **Settings > Integrations > Marketing Integrations**, clicks **Configure** next to the integration, reads the terms, ticks the box and clicks **Agree**. (**Download PDF** or **More > View Agreement** keeps a copy.) [D]
3. Click **Sign in with [lead source]**, sign in at the source, click **Continue**, then return to ServiceTitan. Assign business units to each account or profile and click **Save**. Use **Add Account** for more accounts. [D]
4. Map your job types to ServiceTitan standard job types under each trade, and apply the business units that service them. Once done, leads start arriving on the **Call Booking** screen. [D]
5. You only map job types once; if Google Local Services is already mapped you can skip step 4. [D]

### How to browse the App Marketplace
1. Click **Shop** in the top toolbar (available to office and mobile users). [D]
2. Search by product or service name, or use **Categories** (multi-select). [D]
3. Click a tile for overview, features and terms, then **Get Started** to send a form. The provider contacts you with next steps. [D]

### How to grant or remove a Partner Portal's access
Partner portals let a vendor or agency view and change your data, based on permissions the partner set. [D]
1. Go to **Settings > Partner Portals** (one article also places it under **Settings > Integrations > Partner Portal**). [D]
2. Under **Permissions** click **View** to read exactly what the partner can do. [D]
3. To grant access, switch **Access** from OFF to ON, read the legal agreement (scroll to the end if the box will not tick), tick the agreement box and click **Grant Access**. [D]
4. To see who at the partner has a login, click into the portal; use **Show inactive** / **Hide inactive**. [D]
5. To revoke, switch **Access** to OFF. [D]

### How to use TitanExchange
1. Make sure the person has **View Titan Exchange** permission. [D]
2. Go to **Settings > TitanExchange > Networks**, open a network and click **Subscribe** (public networks; private ones arrive by invitation). [D]
3. To review what you have, go to **Settings > TitanExchange > Library**, pick a category, open a template (use **Preview Report** for reports). [D]
4. Select templates and click **Pull**. The template is "synced" into the right place, for example **Settings > Operations > Job Types**; do not pull it twice or you get a duplicate. [D]
5. Rate it one to five stars on the template detail screen. [D]

Where pulled content lands: Forms **Settings > Operations > Forms**; Tags **Settings > Operations > Tag Types**; Job Types and Business Units under **Settings > Operations**; Roles **Settings > People > Role Permissions**; Payment Terms **Settings > Invoicing > Payment Terms**; Reports under **Reports**; Dashboards under **Dashboard > Modular Dashboard**; Email Templates **Marketing > Email Templates**. [D]

For multi-location owners: in Enterprise Hub, grant a role **View**, **Push**, **Apply updates**, **Change content** and **Edit Template Tenant**; users with Edit Template Tenant can add up to five Template Tenants. Reports, dashboards, job types, payment terms and forms can be locked and pushed to tenants. A locked template cannot be saved over in the receiving tenant. [D]

### How to export a customer list to Excel
1. Click **Search** in the top toolbar. [D]
2. Open the dropdown and select **Customers**; apply no filters (this returns all customer records). [D]
3. Click the **Expand** icon and select **Export to Excel (*.xlsx)**. [D]

The **Import/export data** permission is on the sensitive list that requires MFA, so limit it. [D] Payroll import/export lives under **Settings > Tools > Import / Export Data**. [D] Help center titles also cover exporting a customer's locations, inventory counts and vendor lists, and the AR Management screen to Excel; those articles were not read for this guide.

### How to manage API credentials for many tenants (Enterprise Hub)
Use only if your organization owns the data in all tenants. Enterprise Hub only centralizes keys; it does not give API access by itself. [D]
1. Have a developer create the app in the developer portal; ask your CSM for the Enterprise Hub network ID and to add all tenant IDs. [D]
2. In Enterprise Hub go to **User Management > Roles**, and on the role's **EnterpriseHub permissions** tab enable **View** for **API & Integrations**; save. [D]
3. Open the **API & Integrations** module and click **Create New Group**; name it, click **Create Group**, tick the tenants and **Save**. [D]
4. On the group click **More > Connect New App**, choose the app, accept the terms, click **Connect**, then **Allow Access**. [D]
5. Click **Generate**, confirm **Yes, Continue**, and copy the Client Secret into the app. Use the same pair for every tenant in that group. [D]

### How to set up Scheduling Pro webhooks (private preview)
Two events are available: **Session Completed** (a booking or job was created) and **Qualified Abandoned Session** (enough contact details to follow up, but the customer left). [D]
1. Ask your Success Manager and Technical Support to enable it. [D]
2. A developer signs in to the developer portal as a Production Environment User, accepts the API terms, and chooses **Create and Manage Applications > Create New App**. [D]
3. They fill in developer and app details, add the **Schedulers** API scope under Scheduling Pro, add both webhook events with a delivery URL for each, enter your Tenant ID (and Network ID), and choose who configures credentials. Click **Create App**. [D]
4. In ServiceTitan use **Settings > Integrations > API Application Access > Connect New App**, allow access, then generate the Client ID and Secret for the developer. [D]

The older Schedule Engine webhooks (legacy) send a job's data to an endpoint URL, configurable with Zapier or Tray.io; ServiceTitan encourages moving to Scheduling Pro. [D]

### How to create bills through the API (workaround)
The API does not create bills directly. Instead: (1) **Settings > Inventory > Configuration**, **Purchasing** tab, tick **Automatically create bill when PO is received**, **Save**; (2) have the developer create the purchase order with the PurchaseOrders_Create endpoint; (3) mark the PO received in ServiceTitan and the bill is created. [D]

### How to import SMS marketing opt-ins through the API
For consent you collected outside ServiceTitan (needs Marketing Pro and API access). A developer calls the **Import Opt-In** endpoint in the Marketing v2 API; check results in **Settings > Marketing Pro > Phone Numbers** (status **Opted In**). Import a small test batch first. You must keep your own proof of consent (date and time, exact wording, source, phone number); ServiceTitan does not store or validate it. Imported opt-ins carry an **imported** flag. Send opt-outs back to your other systems with the Telecom API **Get All Opt-Outs** endpoint. [D]

### How to choose: built-in, Zapier or custom API
Work through these in order. The ordering is a practical synthesis of the cited facts, not an official ServiceTitan rule.
1. **Is there a native or partner integration?** Check **Settings > Integrations**, the Marketplace and the partner list (accounting, Google Ads, Google Analytics, lead sources, GPS, supply chain, Avalara, WorkConnect for lead intake). Native wins because it is supported and "included with ServiceTitan" (partner subscriptions may apply). [D]
2. **Is it a small, one-way chore with a clear owner?** Zapier fits: alerts, calendar entries, tasks, bookings from email. It is unsupported by ServiceTitan, one-way and does not follow changes. [D][V:snlmPWStnqc]
3. **Do you need two-way sync, volume, custom screens or multi-location control?** Hire a developer or choose a partner who already integrates; budget for credentials, scopes and rate limits (60 calls per second per app per tenant). [D][V:UPD8fQojwII]
4. **Whatever you pick,** record a baseline metric first, then compare 30 and 90 days later. [V:UPD8fQojwII]

### How to turn on single sign-on (overview)
ServiceTitan supports Microsoft Entra ID only (Enterprise Hub SSO or tenant-level SSO). It is in Private Preview: contact your CSM. Users must exist in ServiceTitan before linking, and linking uses the Entra Object ID, not email. SSO does not replace MFA. [D]

## Best practices and benchmarks

- **Name an owner for every automation** so it does not silently break; start with one simple zap (a tag-triggered task) before anything complex. (Presenter, 2020.) [V:snlmPWStnqc]
- **Use a trigger word with a symbol**, for example "#return" at the end of the invoice summary, filtered together with status Completed, to send a "needs return visit" alert to Slack, and use a thumbs-up reaction as the done marker. (2020; field names have since changed.) [V:taB8skJ7y0A]
- **Use tags as the bridge** when the data you need is not sent: in 2020 form answers were not available but tag names were, so a form applied a "part needed" tag and a filter created a task with a due date five days out. Keep tag names unique so the filter does not over-match. [V:TI_yV1Z_FU4]
- **Test with a job that already has the data** you map (a completed job for date fields). [V:TI_yV1Z_FU4]
- **Other 2020 example ideas**: upload an email attachment to a job; alert Slack when a technician leaves a job in under about half an hour; alert when a job in a business unit closes above $5,000; create a permit task for certain zip codes. [V:snlmPWStnqc]
- **Call your CSM before connecting any payroll or accounting integration.** A controller reported payroll falling from several days to a few hours after connecting a trades payroll vendor (2025), kept time-tracking activity types minimal, and warned that an employee-data sync button pushed not-yet-onboarded recruits into accounting. [V:XH1H6CT3bvs]
- **Touchless accounting**: sync about every 2 minutes, no batch/post/export. Fix AR so the ServiceTitan reconciliation report matches your accounting file first, ask your CSM to enable it, match GL account names and business-unit classes, choose real-time over manual, and check sync errors daily for the first month. Presenters in 2024 and 2025 said it removes most export errors; a 2025 guest believed it is a core feature, not a paid add-on (confirm). [V:kKD868xCBWE][V:Cs6RwAdWRs8]
- **Make ServiceTitan the source of truth** and keep fewer hands in the accounting software (a bookkeeping partner, 2026). [V:jbMksLQBDZU]
- **Financing integration**: no added cost for existing lenders; the host's 2024 figures were a 16% higher average ticket and an 8% higher close rate for users (varies by market). Start with one lender. [V:v_mv9V3lraA]
- **Google Local Services** (2020): start with business-hours capacity planning, disable instant booking for on-call-only times, map job types, and make sure admins get booked/cooling-off/canceled alerts. A large contractor's 2020 testimonial: 80% conversion and 93% new customers. [V:IdRCrMtUpCM][V:mw7WhMy1qVw]
- **Partner examples that use tags or APIs**: a permit service takes a tagged job through the API and returns files and notes to the job (2024); a home-monitoring partner sends opportunities in and books via the real-time availability API (2025). [V:iFYtTjr6MOQ][V:cBkOnNZomsg]
- **Enter information once** is the lasting rule behind the Marketplace. [V:SQ8VbnwxaTc]
- **Security hygiene**: hold the two API permissions for as few people as possible, scope each app narrowly, keep secrets private, read a Partner Portal's permission list before enabling it, and switch it off when the relationship ends. [D]

## Troubleshooting and gotchas

- **Zapier 500 error.** Either the API call failed (booking or task data) or the ServiceTitan API is down. [D]
  1. In Zapier click **Zaps**, find the Zap, click the chevron, then **Task History**. [D]
  2. Open the failing step and read the log. [D]
  3. Example: an error naming a unique constraint means the Source ID (External ID) on a booking was not unique. Correct it and replay the Zap. [D]
- **Campaign not auto-populating in Zapier (Google forms, Facebook lead ads).** Delete the Zap and rebuild it with **Create Booking**; fill **Campaign** first, then Name, Address, Summary and External ID; type **Source** by hand (it never auto-populates) after creating the Booking Provider; test; clear your browser cache. [D]
- **Zap does not follow reschedules or cancellations.** Known limit. [D]
- **"I do not see Zapier 3.0.X in Connect New App."** Registration and access list first. [D]
- **Partner Portal not listed.** Check the Tenant ID you gave the partner, sign out, open an incognito window, sign in and look under **Settings > Integrations** (or search Partner Portal); otherwise contact Technical Support. [D]
- **Cannot sign in to the developer portal.** Use a normal ServiceTitan login (not Enterprise Hub or Partner Portal) with both permissions on. [D]
- **Zapier through Enterprise Hub.** Not possible; request it separately for each tenant. [D]
- **TitanExchange.** Pulling a template that was already synced creates a duplicate; "Synced" means you cannot view or download it outside ServiceTitan; a template locked in Enterprise Hub cannot be saved over. [D]
- **Phone numbers.** Do not give customers your default forwarding number or rollover lines: calls to them are not tracked. Port every advertised number. [D]
- **Accounting.** Do not edit or delete synced journal entries inside QuickBooks. [V:kKD868xCBWE]
- **Lead sources.** If one standard job type maps to several custom job types or business units, job type and business unit will not pre-fill on the lead. [D]
- **SSO users cannot be created by SSO yet** (SCIM provisioning is not available). [D]

## Changed over time

- **2017:** The Marketplace was announced as a shift from "a program to a platform" (1,000+ contractors and 100+ vendors then); GPS setup was under **Settings > Integrations > GPS**. [V:SQ8VbnwxaTc][V:F6lIWy11SgY][V:3mH_GLd8JEg][V:vDyaap_CoZs]
- **August 2020:** Zapier launched in open beta (release ST-46). You asked for an invite link and an API key; only the Get Jobs trigger and four actions existed; the speaker expected the API to be reworked "sometime in 2021". Free Zapier plans allowed single-step Zaps only, and starter tiers of 750 or 1,500 tasks per month were suggested (Zapier pricing has likely changed). [V:I28LKNdZV2w][V:RoDG7dJngpc][V:TI_yV1Z_FU4]
- **2023:** The Zapier beta was sunset (April 2023); 2.0.X still works but 3.0.X is recommended and uses Client ID and Secret instead of API keys. Angi replaced the retired HomeAdvisor lead integration (release 64, January 2023). [D][V:xmP1OLqRV8g]
- **2020 to 2024:** QuickBooks Desktop moved to the 2.0 Web Connector (2020); document-based exports gave way to touchless journal-entry sync for QuickBooks Online and Sage Intacct (2024); accounting periods replace "exported" as the lock. [V:tweLLUBc2NQ][V:kKD868xCBWE][V:jvHRn053T_0]
- **Webhooks:** Schedule Engine webhooks (legacy) are being replaced by Scheduling Pro webhooks. [D]
- **SSO:** Classic Azure Active Directory customers must migrate to the Entra self-service SSO; migrations begin November 2026. [D]
- **2026 direction:** a keynote described an Atlas automation hub for rule-based workflows (for example a job type booked in a zip code creates a task), plus an MCP on your website so outside agents can book. Both were roadmap or closed alpha, so do not plan on them yet. [V:Q_vKLt9FHv8]

## Variants by business type

- **Commercial service and construction:** email-parsed work orders from facility-management systems via Zapier; a work-order integration and a ServiceChannel integration exist (titles only); Trane / American Standard and supplier integrations. [D]
- **Residential:** Scheduling Pro webhooks and lead sources benefit residential service most. [D]
- **Roofing:** measurement providers (EagleView, Hover) connect for estimates; Release Hub title: see only your connected measurement providers when ordering reports (not read).
- **Landscaping:** Aspire is a separate landscape operations product now part of ServiceTitan; it is not a Zapier or API connection. One 2025 guest's takeoff tool synced into the Aspire estimate. [V:OEARI_LQ1KE][V:DMAJZMfPufI][V:YBD4O_aLk30]
- **Zapier article scope:** applies to all business types and trades. [D]

## Related guides

accounting-integrations, invoicing-payments-financing, inventory-purchasing, call-tracking-attribution, marketing-pro, booking-scheduling, payroll-timekeeping, setup-admin, ai-atlas-agents, crm-leads-sales, reporting-kpis, pro-products, commercial-construction, roofing-exteriors, field-mobile-app, memberships-agreements, release-timeline

## Official docs

- ServiceTitan Zapier integration - https://help.servicetitan.com/docs/servicetitan-zapier-integration-1.md (read)
- Set up Zapier zaps with ServiceTitan - https://help.servicetitan.com/docs/set-up-zapier-zaps-with-servicetitan.md (read)
- Book a job off an email lead using Zapier integration - https://help.servicetitan.com/docs/book-a-job-off-an-email-lead-using-zapier-integration.md (read)
- Marketing campaigns not auto-populating when using Zapier integration - https://help.servicetitan.com/docs/marketing-campaigns-not-auto-populating-zapier-integration.md (read)
- How do I get my client ID and secret for my Zapier app? - https://help.servicetitan.com/docs/how-do-i-get-my-client-id-and-secret-for-my-zapier-app.md (read)
- Get started with API dev portal V2 - https://help.servicetitan.com/docs/get-started-with-api-dev-portal-v2.md (read)
- How do I log into the ServiceTitan developer portal? - https://help.servicetitan.com/docs/how-do-i-log-into-the-servicetitan-developer-portal.md (read)
- Default API rate limits - https://help.servicetitan.com/docs/default-api-rate-limitsfor-regular-apis-and-reporting-apis.md (read)
- Where can I find my Tenant ID for integrations? - https://help.servicetitan.com/docs/where-can-i-find-my-tenant-id-for-integrations.md (read)
- Manage API credentials through Enterprise Hub - https://help.servicetitan.com/docs/manage-api-credentials-through-enterprise-hub.md (read)
- Can I use the ServiceTitan API to create bills? - https://help.servicetitan.com/docs/can-i-use-the-servicetitan-api-to-create-bills.md (read)
- Import SMS marketing opt-ins via API - https://help.servicetitan.com/docs/import-sms-marketing-opt-ins-via-api.md (read)
- Set up Scheduling Pro Webhooks - https://help.servicetitan.com/docs/set-up-scheduling-pro-webhooks.md (read)
- Data consumption with webhooks (Schedule Engine) - https://help.servicetitan.com/docs/data-consumption-with-webhooks-schedule-engine.md (read)
- View the ServiceTitan App Marketplace - https://help.servicetitan.com/docs/view-the-servicetitan-app-marketplace.md (read)
- Partner Integrations Home - https://help.servicetitan.com/docs/other-integrations-not-sup.md (read)
- Leads Integrations overview - https://help.servicetitan.com/docs/leads-integrations-overview.md (read)
- Available supply chain integrations - https://help.servicetitan.com/docs/available-supply-chain-integrations.md (read)
- Accounting Integrations Home - https://help.servicetitan.com/docs/accounting-integrations-overview.md (read)
- Set up phone integration - https://help.servicetitan.com/docs/set-up-phone-integration-1.md (read)
- Guide to the Partner Portal: Customers - https://help.servicetitan.com/docs/guide-to-the-partner-portal-customers.md (read)
- Why can't I see the Partner Portal under Integrations? - https://help.servicetitan.com/docs/why-cant-i-see-the-partner-portal-under-integrations.md (read)
- Browse and use content through TitanExchange - https://help.servicetitan.com/docs/browse-and-use-content-through-titanexchange.md (read)
- How to download a TitanExchange template and what does Synced mean? - https://help.servicetitan.com/docs/how-to-download-a-titanexchange-template-and-what-does-synced-mean.md (read)
- Manage TitanExchange templates in Enterprise Hub - https://help.servicetitan.com/docs/manage-titanexchange-templates-in-enterprise-hub-1.md (read)
- Single Sign-On (SSO) in ServiceTitan - https://help.servicetitan.com/docs/single-sign-on-sso-in-servicetitan-overview.md (read)
- Multi-Factor Authentication (MFA): Updated sensitive permissions - https://help.servicetitan.com/docs/enforce-multi-factor-authentication-mfa-employees-sensitive-permissions.md (read)
- Security at ServiceTitan - https://help.servicetitan.com/docs/security-at-servicetitan.md (read)
- Exporting a list of customers to Excel - https://help.servicetitan.com/docs/what-is-the-process-for-exporting-a-list-of-customers-to-exc.md (read)
- Allowing a web developer to book estimates - https://help.servicetitan.com/docs/allow-web-developers-to-book-estimates.md (read; says estimates cannot be created from an external website and must be made inside ServiceTitan)
- Not read, worth opening: Google Ads Integration, Google Analytics Integration, Avalara integration guide, Chat to Text integration, Integrate Trimble / NexTraq / GPSTrackIt / TomTom / GPS Insight with ServiceTitan, Full Procurement Integration FAQ, Touchless Integration overview, Manage SSO users in ServiceTitan.

## Sources

- RoDG7dJngpc | 2020-08-11 | Setting Up Zapier With ServiceTitan
- snlmPWStnqc | 2020-08-11 | What is Zapier?
- taB8skJ7y0A | 2020-08-11 | Automatic notifications when a job needs a return visit (Zapier)
- TI_yV1Z_FU4 | 2020-08-11 | Automated part order system using Zapier
- I28LKNdZV2w | 2020-08-19 | Release notes ST-46 overview
- xmP1OLqRV8g | 2023-01-18 | Release 64 release notes overview
- SQ8VbnwxaTc | 2017-03-16 | Introducing: ServiceTitan Marketplace
- F6lIWy11SgY | 2017-06-22 | Marketplace: Partners
- 3mH_GLd8JEg | 2017-06-22 | Marketplace: Customers
- vDyaap_CoZs | 2017-03-17 | ServiceTitan GPS Integration
- IdRCrMtUpCM | 2020-12-17 | Google Local Services integration setup
- mw7WhMy1qVw | 2020-12-07 | Google Local Services integration testimonial
- tweLLUBc2NQ | 2020-11-17 | QuickBooks 2.0 Web Connector transition
- kKD868xCBWE | 2024-08-12 | Touchless Journal Entry Integration
- jvHRn053T_0 | 2024-11-21 | Accounting periods explained
- Cs6RwAdWRs8 | 2025-10-16 | Why every shop should turn on touchless accounting
- jbMksLQBDZU | 2026-05-07 | Keep QuickBooks clean with touchless ServiceTitan
- XH1H6CT3bvs | 2025-10-23 | Miter-ServiceTitan integration
- v_mv9V3lraA | 2024-08-01 | Integrated financing
- iFYtTjr6MOQ | 2024-05-21 | Outsourcing the permit process
- cBkOnNZomsg | 2025-08-28 | Memberships with SmartAC
- UPD8fQojwII | 2026-03-21 | AI integration done right (data endpoints, baseline)
- Q_vKLt9FHv8 | 2026-10-16 | Pantheon 2026 keynote
- OEARI_LQ1KE | 2021-06-30 | ServiceTitan and Aspire Software
- DMAJZMfPufI | 2026-11-24 | The 90-day Aspire implementation
- YBD4O_aLk30 | 2025-11-18 | The two-year pause (landscaping, takeoff sync)

## Unverified or conflicting items

1. **Package requirement.** The Zapier articles say Works or Legacy package; whether this matches current package names (Core, Pro products, Max) was not checked, and the integration is still called "open beta".
2. **Full Zapier trigger and action list.** Only Get Jobs, Create Booking, task, job note and job attachment are named in sources; other 3.0.X trigger and action names were not seen. The 2020 workaround of using tags because form data was not sent may no longer be needed now that 3.0.X lists form submissions (not confirmed).
3. **Zapier pricing and task counting.** Plan sizes (750 or 1,500 tasks) and "every step counts as a task" are 2020 speaker claims about Zapier, not ServiceTitan.
4. **Credential revoke and rotate steps.** No source says how to remove an app, rotate a secret, or whether the secret is shown only once.
5. **Partner Portal path conflict.** One article says **Settings > Partner Portals**; another says **Settings > Integrations > Partner Portal**.
6. **Marketplace date.** The article says it "will be available on April 28" with no year; the **Shop** location comes from that article only.
7. **Data export to BI tools or data warehouses.** No help article was found; only the reporting API limit is documented. Customer export steps came from one article.
8. **Developer portal button names** differ between articles (**Log In & Create Apps**, **Login to My Apps**, **Sign In & Create Apps**).
9. **Touchless accounting packaging** ("core, not a Pro add-on") is one guest's statement; Xero touchless status in 2024 was "soon".
10. **Roadmap items** (Atlas automation hub, MCP for websites) were closed alpha or stretch goals in October 2026.
11. **Slack alert and Google Calendar PDFs** referenced by the Zapier article were not read; GPS 2017 path and Release Hub partner titles (ABC Supply, Ferguson, Coburn, Robertson, APR) were not opened.
12. **Permission placement.** The permission names are confirmed, but exactly where they sit in the **Role Permissions** list was not verified.
