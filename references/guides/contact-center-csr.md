---
topic: contact-center-csr
title: Contact Center Pro and CSR workflows
last_verified: 2026-12-10
newest_video_source: 2026-11-12
help_articles_checked: 32
---
# Contact Center Pro and CSR workflows

## Quick answers
1. **What is Contact Center Pro (CCP)?** ServiceTitan's own phone and call-center product (a Pro product; the successor to the Dialpad-based Phones Pro) that lets one pool of CSRs answer calls and book jobs across one or many ServiceTitan accounts (tenants) from a single Inbox. It needs an Enterprise Hub network. See "What this covers". [D][V:fnld_UcUAlg]
2. **How does a CSR book a job in CCP?** Accept the call in the Inbox, check the customer panel, click **Book Job**, and work through the six-step guided booking flow. See "How to answer a call and book a job". [D]
3. **Do we have to set up the booking flow?** No. Every account starts on ServiceTitan's recommended flow and it works as-is; setup is only for reordering, scripts and question steps. See "How to change the guided booking flow". [D]
4. **Can I show a seasonal offer or script only for one ad or job type?** Yes: add a custom script step and filter it by job type, business unit, zone or marketing campaign. See "How to add a custom script step". [D]
5. **Can questions to the caller fill in job type and business unit for me?** Yes, with a question step (up to 3 questions by default, up to 10 answers each). See "How to add a question step". [D]
6. **Can staff book a homeowner who emailed us, with no call open?** Yes: Inbox, search, **Create New**, pick the tenant, create the customer, click **Book Job**. See "How to create a customer outside a call". [D]
7. **What shows up when a call connects?** The context panel: Do Not Service and Inactive badges, active memberships with dates and payment cadence, up to five recent jobs, estimates, equipment. See "How to read the context panel". [D]
8. **Can we use desk phones?** Yes, Poly Edge E300, E400 and E500 only, set up by ServiceTitan onboarding, in addition to the browser webphone (US and Canada). See "How to set up Poly desk phones". [D]
9. **Where do voicemails and transcripts live?** Urgent Follow Ups > Voicemails (follow-up status, recording, transcript) and Conversation History for calls. See "How to handle voicemail and transcripts". [D]
10. **How do I cover after-hours and overflow calls?** Build a routing workflow with a Date/Time Rule and a queue rollover to Live Services, a voice agent, call forwarding or group voicemail. See "How to build a routing workflow for after-hours and overflow". [D]
11. **What booking rate should a CSR hit?** Sources give single-company targets (80 percent or more, about 85 percent, about 90 percent at a centralized group), not a ServiceTitan standard. See "Best practices and benchmarks". [V:3xLTA7OOsHk][V:L1yv5sGCjUQ][V:O-ftNznn1Cc]
12. **What counts as a "lead" call in the CSR numbers?** An inbound call of at least 60 seconds that is not excused; percent booked is booked jobs divided by lead calls. See "How to review calls and coach CSRs". [D]
13. **How do we recover missed calls fast?** Work Urgent Follow Ups: Abandoned Calls, Second Chance Leads, Voicemails, freshest first. See "How to work the Urgent Follow Ups queues". [D]
14. **Who can change what?** Contact Center Pro permissions live on Enterprise Hub roles; recording, transcript and Voice Intelligence permissions live in ServiceTitan **Settings > Role Permissions**. See "How to give CSRs and managers the right permissions". [D]
15. **Where are AI voice agents and Voice Intelligence covered?** In the ai-atlas-agents guide. This guide only notes where they plug into routing and follow-ups.

Contents: What this covers; Before you start; Procedures (CSR daily workflow, booking, customer creation, booking-flow configuration, context panel, follow-ups, voicemail, desk phones, routing and queues, permissions, outbound, call review and coaching); Best practices and benchmarks; Troubleshooting; Changed over time; Variants; Related guides; Official docs; Sources; Unverified items.

## What this covers and who it is for
- Covers the Contact Center Pro Inbox and the CSR daily workflow, plus the admin and manager settings behind it: booking flow, call scripts, routing, queues, voicemail, desk phones, permissions, call classification and coaching.
- Audience: owners, office managers, call-center managers, CSRs and ServiceTitan administrators in home-service companies, single-brand or multi-brand.
- Contact Center Pro is a Pro product and needs an active Enterprise Hub network with at least one Admin user; if you have only one ServiceTitan account, Enterprise Hub is free. Ask your Customer Success Manager (CSM) or Pro Account Manager (PAM) to request the network and to onboard you. [D]
- ServiceTitan Max: new Max customers get the full Contact Center Pro (hub and seats) with voice agent allotments; existing customers who upgrade to Max get the CCP hub (which gives access to Second Chance Leads) but not CCP seats or voice agent allotments. [D]
- If you are still on Basic Phones or Phones Pro, the CSR works from the ServiceTitan call bubble and Job Booking screen instead; see "Changed over time".

## Before you start
- **Enterprise Hub** is the sign-in layer: every CCP user needs an Enterprise Hub account, ideally with the same email as their ServiceTitan employee profile (mismatched emails create duplicate accounts and break agent metrics). [D]
- **Roles and permissions** are set on Enterprise Hub roles (see the permissions procedure). To change routing you need **Edit Routing Workflows**; to manage users, **View & Edit User Management**. [D]
- **Numbers**: add or port every advertised number and direct line so each becomes a tracking number; porting is carrier-level and can cause long delays, so start early and have the account details. [D][V:yGYu_RQqROI]
- **Call reasons** must exist before CSRs take calls, because they drive scorecards, metrics and marketing attribution (**Settings > Operations > Call Reasons** in ServiceTitan). [D]
- **Job booking basics**: job types, business units, arrival windows, tags, job summary default text and required fields. The guided flow uses your existing settings. [D]
- **Network and hardware**: stable wired connection, wired headsets recommended (no Bluetooth pairing or battery issues), and browser microphone permission on every computer. Microphone permission is the most common go-live failure. [D][V:yGYu_RQqROI]
- **Greetings**: have recorded greeting files or text-to-speech scripts ready for the workflow, and confirm recording-disclosure rules for your area. [D][V:yGYu_RQqROI]
- **Decide who maintains the system** (call flows, queues, ring groups). Onboarding runs in phases: discovery, admin setup, then agent training. [V:yGYu_RQqROI]

## Step-by-step procedures

### How to start a CSR workday in Contact Center Pro
1. Sign in through your company's Enterprise Hub network and open **Contact Center Pro** from the modules. [D]
2. Keep only one Contact Center Pro tab open; multiple tabs trigger a yellow warning banner. [D]
3. If you need ServiceTitan itself (for example the dispatch board), keep it in a separate browser window, not in the same window as Contact Center Pro. [D]
4. Allow microphone and speaker access when the browser asks; if **Give Permissions** does nothing you may have denied it earlier and must fix it in the browser's site settings. [D]
5. Set your status to **Available**; you only receive queue calls while Available (internal and direct-line calls arrive regardless). [D]
6. Check the Inbox: **Calls**, **Texts** (only on accounts in the preview) and the customer search. [D]
7. Check **Urgent Follow Ups** for Second Chance Leads, Abandoned Calls, Voicemails and Voice Agent follow-ups before the phones get busy. [D][V:3xLTA7OOsHk]

What you should see: your name on each call you accept, and the tenant account the caller dialed. You can only receive one queue call at a time; direct-line and internal calls can still ring through. [D]

### How to answer a call and book a job
1. A call appears under **Assigned to you** on the Inbox, or as a pop-up on other screens showing the caller's name or number and the tenant dialed. Click **Accept Call**. [D]
2. Greet by tenant (brand) using the account name on the card. [D]
3. Unknown number: click into **Search for Customer**, search by name, pick the right account, or create a new customer. [D]
4. Read the context panel (see its procedure) before you start booking. [D]
5. If the customer has more than one location, pick it from the dropdown; with one location there is no dropdown. [D]
6. Click **Book Job**. The booking opens over the customer profile in six steps: Job Type & Business Unit, Location, Schedule Appointment, Job Details, Summary, Additional Details. [D]
7. **Step 1:** pick a **Job Type** from the list (you cannot type one), confirm the **Business Unit** that resolves from it, and check **Priority** (Low, Normal, High, Urgent). If no business unit is set for that job type you get an error and must ask an administrator to fix it. [D]
8. **Step 2:** confirm or choose the location; **+ Add new** adds one. A member with an unused recurring service event can have it attached here (some job types require it); a yellow "Membership suspended" chip warns you but does not block booking. [D]
9. **Step 3:** choose **Start Date** and **Arrival Window**, or click **Get Adaptive Availability** and pick a slot; optionally pick a technician (it defaults to the location's preferred technician). A past date asks you to confirm. [D]
10. **Step 4:** fill every required job-detail field for that job type and business unit. [D]
11. **Step 5:** edit the summary, which fills from the job type's default text and is what the technician reads first. [D]
12. **Step 6:** add tags, check the required **Marketing Campaign**, select equipment, pick communication options, and review the marketing text opt-in numbers. [D]
13. Click **Book Job**. A "Job Booked" message with a **View Job** link appears and the job shows at the top of recent jobs. [D]

Tips and defaults:
- You can complete steps in any order unless your administrator set a fixed order; in the "All steps editable at once" mode every step is open and you save once with **Book Job**. [D]
- Confirm the job type first: business unit, custom fields and summary follow from it, and changing it later clears dependent work. [D]
- If the address is uncertain, use the optional **Service Area** step (full ZIP or full city name) to see early whether you serve them; you can continue either way. [D]
- The campaign fills in from the number the customer dialed. Do not change it; if you do, a warning appears and **Reset to original** restores it. If the caller says they found you elsewhere, leave it, because marketing needs the number actually dialed. [D][V:3xLTA7OOsHk]
- Clicking **Book Job** twice does not create two jobs, and a failed save keeps your answers. [D]
- If the call ends mid-booking, the booking stays. On outbound and direct-line calls the call card stays open with a **Close** button; finish and click **Book Job**, then **Close**. The job links to the call if booked within an hour of the call starting. [D]
- Fallback: click the more-options icon next to **Book Job** and choose **Book Job in ServiceTitan**. Not yet in the guided flow: booking from an open lead, linking a job to a project, and formatting in custom script steps. [D]
- Capacity: Adaptive Capacity is recommended; Adjustable Capacity is not supported in this flow, and without Adaptive Capacity you pick a date and window manually. [D]
- Worked example (a contractor's own call script, not a ServiceTitan rule): state the diagnostic charge up front (for example "$95") and that repairs come as estimates after the diagnostic, verify gate codes and pets, and for an away homeowner get a recorded yes to a repair limit (for example "$500") plus a card on file. [V:ga-wSdcVRRk]

### How to close and classify a call
1. On the call bar, click **End Call**. [D]
2. Click **Close**; the **Close and Classify Call** screen shows remaining wrap-up time. [D]
3. Choose the **Call Reason** from the dropdown (use the search box). [D]
4. Add **Notes** if useful, then click **Close and classify**. [D]
5. Booked and excused calls do not need a reason; calls where the caller hung up are not classified. [D]

Rules that matter:
- Classify only in Contact Center Pro, not on the ServiceTitan Call Booking screen. [D]
- Outbound and direct-line calls are not classified; their card stays with a **Close** button. [D]
- If you transferred the call by typing a direct line, you cannot classify until the call ends. [D]
- Admins can give agents post-call time with **Enable Wrap Up Time** in queue settings; use the **Extended Wrap Up** status when you need longer. [D]
- Reclassify later: **Conversation History**, choose the **Closed** or **Open** tab, open the conversation, **Type & Reason > Edit**, pick a type (Excused - Not service request, Excused - Existing job, Unbooked, or Booked with the job number), pick a reason, add notes, **Confirm**. [D]

### How to read the context panel
1. After you accept a call, the matched account loads in the context panel in the Inbox. [D]
2. Look first for **Do Not Service** or **Inactive** badges before starting a booking. [D]
3. Pick a location from the dropdown (it shows how many locations exist; hidden for one location). [D]
4. Read **Active Memberships**: type, start date, end date, duration ("Ongoing" with no end date) and payment cadence. The panel shows up to 10, oldest start first, with the real total count. [D]
5. Read **Recent Jobs** (up to five, newest first), plus estimates and equipment; addresses show the street only. [D]
6. Open the full record in ServiceTitan only if you need older jobs or full membership detail. [D]

This was a mandatory workflow change in the late-2026 release: before it, the panel showed only whether a membership existed and three recent jobs. [D]

### How to create a customer outside a call
1. In Contact Center Pro, click **Inbox** with no call or text open, and search for the customer. [D]
2. If nothing matches, click **Create New** (upper right) or the link under the no-results message. [D]
3. Select the **Tenant** and click **Continue** (skipped if you can access only one tenant). [D]
4. Check the tenant name beside the **Create Customer** flyout title; **Back** changes the tenant but clears what you typed. [D]
5. Choose **Customer Type**, then enter the service location (try the address search first), at least one contact method, and who pays. Required fields follow the tenant's rules. [D]
6. Review the marketing text opt-in checkboxes (checked by default for mobile numbers that have not opted in or out; uncheck a spouse's or property manager's number). The customer opts in only by replying YES. [D]
7. Click **Create Customer**. The record opens in the customer panel with its only location selected; click **Book Job**. [D]

Good to know:
- A customer belongs to one tenant. When you create from an open call or text, the customer is created in the tenant that owns the number that was called or texted, and you cannot pick another. [D]
- A call placed from a personal direct line is tied to that line's tenant. The help center recommends keeping "call from personal direct line" off and calling from each tenant's outbound number so call, customer and job stay together. [D]
- Bookings with no call attach sit as cards under **Manual bookings**, with a notice that no call is linked; that is expected. [D]
- This turns on automatically for accounts using the guided booking flow. [D]

### How to change the guided booking flow
Requires the permission that edits booking flows (see Unverified items for its exact name). [D]
1. In Contact Center Pro, go to **Settings > Job Booking**; the page is blank until you select an account (each is labeled Default flow or Custom flow). [D]
2. Drag steps into the order you want, then click **Save**. [D]
3. To reorder **Job Type**, **Business Unit** and **Priority**, drag them under the *Job Type & Business Unit* step and **Save**. [D]
4. Choose how CSRs move through steps: **Any order**, **Fixed order**, or **All steps editable at once** (not on by default). Click **Save** in *Agent step navigation*, then **Save Changes** to apply it live. [D]

Default order (ServiceTitan's research-based recommendation): job type and business unit, location, scheduling, then job details, summary and remaining details. Keep scheduling near the top; the FAQ says booking rates are better when the date is set before extra details. [D]

Cautions:
- There is no draft: **Save** goes live for CSRs on their next booking, and leaving the page discards unsaved work. Change it outside busy hours and tell CSRs first. [D]
- Configuration is per account (tenant); a multi-tenant company configures each separately. [D]
- Fixed order or Any order: many teams use Any order while testing, then Fixed order for consistency. [D]
- Keep required custom steps few; every one adds time to a live call. [D]

### How to add a custom script step
1. Go to **Settings > Job Booking** and select the account. [D]
2. Add a new custom step and give it a **Name** (the heading CSRs see). [D]
3. Choose **Always shown**, or **Specify** and filter by job type, business unit, zone or marketing campaign, then pick the values. [D]
4. Enter the **agent script** (what the CSR says or follows). [D]
5. Add the step to the flow, place it where you want it, and click **Save**. [D]

Campaign trigger rules:
- A campaign-filtered step appears only when the campaign fills in automatically from the number the customer called or texted; a hand-picked campaign or the company default campaign does not show it. Once shown it stays even if the CSR changes the campaign. [D]
- Pick at least one campaign, and make sure each campaign has a tracking number; one without a number shows a warning and never triggers. The step may sit anywhere, even first. [D]
- An incomplete step in the flow blocks saving (name, Always/Specify choice, filter values if Specify, and script are all required); an incomplete step only in the library does not. [D]
- To pre-select a default campaign when nothing else sets one, turn on the default campaign setting and mark one campaign as default in **Settings > Campaigns**. [D]
- Worked examples from ServiceTitan: a fall tune-up postcard number that shows the tune-up price and questions; a storm-damage door-hanger number that shows the free inspection offer and insurance questions. [D]

Script versus field versus summary: a custom step is a prompt to the CSR only and feeds no report; a custom field is data you report on (shown in Job Details for mapped job types); the job summary is what the technician reads. Move CSR reminders out of job type summaries and into custom steps. [D]

Older script options: the core ServiceTitan **Call Scripts** feature cannot be self-enabled; ask your CSM to turn it on and ask the price first. [D] Job type summary prompts also script CSR questions in the classic booking screen. [V:3xLTA7OOsHk][V:ga-wSdcVRRk]

### How to add a question step
1. Make sure *Location* comes before *Job Type & Business Unit* and that any order change is saved; otherwise the button is disabled. [D]
2. In **Settings > Job Booking**, open the *Question Steps* panel and click **Create Custom Question Step**. [D]
3. Enter a name and the question text; add up to 10 answers per question. [D]
4. For each answer set what it does to **Business Unit**, **Job Type** and **Tags**: **Fill in** (sets a value), **Narrow** (shorter pick list) or **Lock** (CSR cannot change a filled-in value). [D]
5. Click **+ Add question** for more (3 per step by default), then **Save**. [D]
6. Turn the step on in the panel and **Save**; only one question step can be active at a time. [D]

Rules and examples:
- Questions do not branch: an earlier answer never hides a later question; it can only make some later answers unavailable. Every answer must fill or narrow at least one field. [D]
- If your account filters business units by zone, give each zone its own answers in the *Zones* sidebar. [D]
- Examples: "Home or business?" sets the business unit; "Is this an emergency?" fills an Emergency tag; "Plumbing or electrical?" narrows job types. [D]
- At the CSR side the step is its own card after *Location*; if all answers fill in, the *Job Type & Business Unit* step completes by itself; an unanswered question step does not block booking. [D]
- Branching by job type and follow-up questions are listed as "coming soon". [D]

### How to work the Urgent Follow Ups queues
Urgent Follow Ups holds four queues: Abandoned Calls, Second Chance Leads, Voice Agents and Voicemails. [D]

One-time admin setup for Second Chance Leads:
1. Click the gear (**Admin Settings**), then **Feature Management > Call Analysis**. [D]
2. Turn on **Enable Second Chance Leads**. [D]
3. Set **After Call Work Time** (minutes agents have to classify before the system checks the call) and **Cold Leads** (days before a lead moves to the Cold tab); **Save**. [D]
4. Give agents **Edit Second Chance Leads** and **Edit Abandoned Calls**; admins need **Edit TI, Follow Up, & Reporting Settings**. [D]

Daily CSR routine:
1. Open **Urgent Follow Ups > Second Chance Leads**. Tabs: **Open**, **Cold**, **Done**. Work Open before Cold. [D]
2. Filter to a single account first (some filters require it), then click **View** for summary, notes, recording and transcript. [D]
3. Click the phone number to call back; status becomes **Lead - call back attempted**. [D]
4. Set the final status: **Lead - not able to save**, **Lead - not following up**, or **Reviewed - not a lead**. "Job booked by SCL" and "Job booked elsewhere" are set automatically. Use "not a lead" only when true, or detection accuracy suffers. [D]
5. Open **Urgent Follow Ups > Abandoned Calls** (callers who hung up before an agent answered). Repeat calls from one customer show as one entry; voicemails and forwarded calls are not abandoned calls; the entry auto-resolves if the customer later speaks to an agent for more than 30 seconds. [D]
6. Filter very short abandons by duration (an article suggests calls under 30 seconds rarely convert), and use **Dismiss** instead of resolve when not recoverable so metrics stay honest. [D]
7. Decide in advance what caller ID and call-back number you leave on voicemails. [D]
8. Treat a growing **Cold** tab as a coaching signal that follow-ups are not happening fast enough. [D]

Second Chance Leads in Contact Center Pro are permission-based, in-app only (no text or email alerts), and also exist for Basic Phones and Phones Pro. [D] The presenter of a 2026 podcast said Second Chance Leads is included in Contact Center Pro at no extra cost; a 2024 coach said you pay only when a lead is saved on the paid version. Confirm current pricing with your PAM. [V:yGYu_RQqROI][V:L1yv5sGCjUQ]

### How to handle voicemail and transcripts
Set up (admin and agent):
1. **Group voicemail** is a module inside a routing workflow; **personal voicemail** is enabled per user in **User Management** and only covers calls to that person's direct line. [D]
2. An agent opens **My Phone Settings** and sets **Ring Duration**, a 4 to 6 digit **PIN** and the **Voicemail Message**: text-to-speech, an uploaded audio file (.mp3, .wav or .ogg) or a recording made in the page. Admins do not set personal greetings or PINs. [D]
3. Admins assign group boxes to a user (permission **Edit User Voicemail Boxes**). Email notifications alone do not grant access to a box's follow-ups. [D]

Working voicemails:
1. Go to **Urgent Follow Ups > Voicemails**; tabs are **Open**, **Cold** (unreviewed for 7 days) and **Done**. [D]
2. Filter by status, date, account, customer, voicemail name, campaign or assignee; hover and click **View**. [D]
3. Play the recording, read or search the transcript (**Search transcript**, **Expand**), then set status: **New**, **Contact Attempted**, **Follow-up Needed** or **Resolved**. [D]
4. Assign follow-ups to others with **Assign Follow Ups to Others**. [D]
5. Resolve voicemails when finished: **Resolved** deletes the message from the phone inbox (recording and transcript stay in **Done**), and a full phone inbox stops callers from leaving messages. [D]

Transcripts and recordings:
- Voicemail transcripts need the **View Transcript** permission; downloading needs **Download Transcript**; voicemail emails include transcript and recording only if every recipient has **View Transcript** and **Listen to Call Recording**, and the email can wait up to 5 minutes for the transcript. Older voicemails may show "Transcript not available" and silent ones show "No speech detected". [D]
- Call history for all calls is in **Conversation History**, with summary, searchable transcript, recording, call journey and sentiment (good, neutral, bad). [V:yGYu_RQqROI][V:Lc8HWp0w7xY]
- Recording behavior (always, automatic, manual or never record, and whether staff are prompted to announce) is set globally and per queue. [D]

### How to set up Poly desk phones
1. Confirm the account is live on Contact Center Pro and each phone is a Poly Edge E300, E400 or E500 (new, wired, not used or refurbished). Available in the United States and Canada. [D]
2. Have your network administrator confirm the desk phone network requirements. [D]
3. Contact your ServiceTitan onboarding contact; ServiceTitan registers each phone by MAC address and assigns it to one user, who needs a CCP seat and a phone number. [D]
4. Plug the phone into the network; it registers itself and may restart several times. [D]
5. The user still signs in to Contact Center Pro in a browser (with a working microphone or headset) and goes **Available**; then calls ring the desk phone and webphone together. [D]

Limits to train on: the screen shows only the caller number; status changes happen in Contact Center Pro (star codes can set Available or Unavailable); transfers are blind via a 10-digit direct line or outside number; no warm transfer, conference, directory, extensions, speed dials or call classification on the phone; calls dialed from the keypad do not appear in call history yet; an unclassified queue call is set by length (Excused under 60 seconds, Unbooked over 60). [D]

Phone voicemail: dial star-97 for the mailbox (1 new, 2 saved, 5 settings; 1 save, 2 replay, 3 forward, 7 delete while listening) and star-98 to record a greeting. [D]

### How to build a routing workflow for after-hours and overflow
1. In Contact Center Pro go to **Settings > Routing Workflows > Workflows** and click **Create Workflow**. [D]
2. Name it, choose **Inbound Call**, click **Next**. [D]
3. Click **Start** and assign **Entry Points** (tracking numbers); a number can belong to only one workflow. [D]
4. Add a **Pre-Routing Message** (for example a greeting plus a recording notice). [D]
5. Add a **Date/Time Rule**: business hours on one branch, "any other time" on another (to Live Services, a voice agent, forwarding or group voicemail). [D]
6. Add an **IVR (Automated Response Menu)** if wanted, and send each key to a **Queue**, another IVR or a voicemail box. [D]
7. Review every path for an endpoint, then click **Publish**. A Draft workflow does not route calls; once Active it cannot go back to Draft (it can still be edited). Do not delete an Active workflow that still has numbers assigned, or callers will not connect. [D]

Example from the help center: a five-CSR company answers Monday to Friday, 7 a.m. to 6 p.m.; everything else goes to Live Services. IVR key 1 (appointments) and key 3 (general) go to the call-center queue using **Longest idle** and roll over to Live Services after 4 minutes; key 2 (billing) goes to an accounting queue using **Simultaneous ring** with group voicemail after 2 minutes; no or wrong input goes to group voicemail. [D]

Multi-tenant: use one workflow per account, keep separate queues per tenant even with the same agents (so you can see callers waiting per brand), and use preset days and times when hours are shared. [D]

Coverage options:
- **Live Services** (human agents for overflow, after-hours and weekends via Live Voice and Live Chat) needs configuration by your CSM. [D]
- **Voice Agent module** in the workflow for AI answering; setup and results are in the ai-atlas-agents guide. [D]
- Overflow experience: a multi-brand company piloted on a smaller brand, started with daytime overflow, then moved overflow and after-hours to the AI and pooled CSRs across brands, reporting a booking-rate increase (the 11 percent figure comes from the video description) and fewer abandons. [V:4YQFfmrrhnI]
- Not a fit as of April 2026 (subject to change): overseas agents cannot be added as agents. [V:yGYu_RQqROI]

### How to set up and tune a queue
1. In the workflow, add a **Queue** module and choose **Create new queue**, or **Select existing queue** (changes affect every workflow that uses it). [D]
2. **Hold Experience > Edit > Add Step:** **Pause**, **Play Media**, **Announce Position**, **Announce Wait**. Adding any step turns off the default hold music. [D]
3. **Assignment Rules:** task priority is oldest first; choose **Least Calls**, **Least Offers**, **Longest idle**, **Simultaneous ring** or **Round robin**; set **Assignment Timeout** (Longest idle and Round robin only); set **Force Unavailable** (missed calls that flip an agent to unavailable); keep **Enable Wrap Up Time** on for call centers. [D]
4. **Recording Settings:** Always, Automatically, Manually or Never record, plus an announcement option. [D]
5. **Rollover Settings:** **Rollover Timeout** (default and maximum 7,200 seconds) and the optional **Skip queue if all agents are unavailable or on a call**. [D]
6. Assign agents to the queue in **User Management**. [D]

Cautions:
- Use Skip queue only if every workflow using the queue has a rollover destination, or calls can drop. Do not combine it with Simultaneous ring (while one call rings everyone, the next call jumps straight to rollover). [D]
- ServiceTitan does not recommend Simultaneous ring for call centers; for queues with 4 or more agents or more than about 25 calls a day it recommends Longest idle. [D]
- Basic license users cannot be in queues; calls can be forwarded to them directly. [D]
- Managers watch live status in **Call Center Monitoring** (Summary and Queues views; a warning appears when an agent stays on a call over 15 minutes), and can edit an agent's status with the right permission. [D]

### How to give CSRs and managers the right permissions
1. Go to Enterprise Hub, **User Management > Roles**, and create or edit a role. [D]
2. Under the Enterprise Hub permissions, set CCP General permissions (CSR and manager screens) and Admin permissions (settings and admin screens); picking a parent includes its sub-permissions. [D]
3. Under the ServiceTitan permissions tab, match what the person has today in ServiceTitan; do not create Enterprise Hub roles for technicians. [D]
4. Manage recording, transcript and Voice Intelligence permissions separately in ServiceTitan under **Settings > Role Permissions**: **Listen to Call Recording**, **View Transcript**, **Download Call Recording**, **Download Transcript**. Each old Enterprise Hub recording permission became two, so check every role has both it needs. [D]
5. Assign roles to users and tenants, then click **Save**. [D]

Key CSR permissions: **Make Outbound Calls**, **Edit Call Classifications**, **Edit Second Chance Leads**, **Edit Abandoned Calls**, **Edit Voicemail Follow Ups**, **Assign Follow Ups to Others**, **Can transfer calls directly to another queue**, **Can directly call or transfer a call to technicians**. Key manager and admin permissions: **View Queue Monitoring**, **Edit Queue Monitoring Agent Activity & Tasks**, **Edit All Historical Conversations**, **View Routing Workflows**, **Edit Routing Workflows**, **Edit User Seat Levels**, **Edit Call Recording Settings**, **View Configuration Health**, **View Voice Agent Dashboard**. [D]

Seat levels (in User Management): **Advanced License** for CSRs who handle calls (queues, Titan Intelligence features, classification); **Basic License** is described as future (ring groups later); **No license** for managers and admins who do not take calls but need monitoring, history and settings. [D]

### How to run outbound and follow-up calling
1. Place outbound calls from inside Contact Center Pro so they are logged as outbound; a call started by clicking a number in ServiceTitan rings your phone first and is recorded as an inbound call to you. [D]
2. Make a call list per day type: slow days (unsold estimates, we-miss-you customers, equipment older than 10 years, canceled jobs) and busy days (expiring memberships and cards need no new capacity). [V:TaUq6kBEgeg]
3. Pull lists from the ServiceTitan Follow-up tab (unsold estimates, sold-not-booked, recurring service events, expiring memberships, leads) or the customers report template; split lists among CSRs. [V:TaUq6kBEgeg]
4. Write a script for each call type, including voicemails; do not freeze on live calls. [V:TaUq6kBEgeg]
5. Use a cadence that varies channels: day 1 call or text, a few days later call and email, day 5 call and email; do not use all channels the same day. [V:TaUq6kBEgeg]
6. Track outbound bookings with a call campaign per CSR or a job tag on the booking screen, and log a follow-up on recurring service events (the dial button alone does not write a note). [V:TaUq6kBEgeg]
7. Keep the call-from-direct-line option off so calls tie to the right tenant. [D]

### How to review calls and coach CSRs
1. Set up call reasons in ServiceTitan (**Settings > Operations > Call Reasons**) with the **Is Lead** box right for each; keep the list short, mark price shopping as a lead, and ask CSRs what is missing. [D][V:3xLTA7OOsHk][V:7KQvKVUc-xA]
2. For Titan Advisor credit, a March 2025 source says you need at least 4 active call reasons and at least one marked as a lead; point values were updated in January 2026, so check current thresholds. [V:7KQvKVUc-xA]
3. Open the CSR Metrics section of the Modular Dashboard, then **Agent Scorecards**: Calls, Leads, Booked, Percent Booked, Booked from Total, Excused Calls and Average Inbound Call Time per agent. [D]
4. Click an agent to see their calls; click **Review** (excused calls not yet reviewed by a manager) or **Manual** (jobs booked without a call). [D]
5. Play the recording in the call playback pop-up; click **Correct** or **I'd like to reclassify the call**; tag noteworthy calls for training and search them later. [D]
6. In Contact Center Pro, reclassify from **Conversation History** (see classify procedure). [D]
7. Hold a weekly review: each CSR listens to calls and writes "hearts" (what went well) and "wishes" (what to change), chooses one or two wishes for the week, then re-listens. [V:0THT35Ju4Rw]
8. In the weekly CSR meeting (30 to 60 minutes): shout-outs, announcements including live marketing campaigns, process training, communication training with one recording and role-play, then something fun. Do not skip it because phones are busy; use an answering service or cross-cover. [V:sL1SZws-uWU]
9. For new hires, a multi-brand call center runs a four-week path: week 1 service calls and basics, week 2 memberships and estimates, week 3 conversions and task management, week 4 live "nesting" with staged shadowing. [V:oENOz-ywwsM]

## Best practices and benchmarks
- **Listen to calls.** One ServiceTitan coach called it the number-one thing a company can do to improve booking rates, and suggested managers review a couple of calls every day on the calendar (2024). Address bad calls right away, not at the next one-on-one. [V:3xLTA7OOsHk]
- **Booking-rate targets are single-company numbers.** About 80 percent or more (a contractor's goal; 100 percent is a red flag, 2024); about 85 percent among coached CSRs in one training program (2024); close to 90 percent overall at a roughly 32-location group after centralizing, with marketing-lead booking rising from 40 to 50 percent to over 70 percent while cutting agents from 44 to about 29 (2026, self-reported). A 2017 vendor webinar claimed uncoached teams book only 55 to 60 percent. [V:3xLTA7OOsHk][V:L1yv5sGCjUQ][V:O-ftNznn1Cc][V:BuIokUn0HbU]
- **Only some calls are bookable.** ServiceTitan's data team (via a coach, 2024) puts about 30 percent of inbound calls as bookable leads (range 20 to 40); another practitioner said about half are not bookable and an IVR can divert 20 to 40 percent (2024). Excuse billing questions, telemarketers and technician calls properly so rates stay honest. [V:3xLTA7OOsHk][V:qIyoHJkxLW8]
- **Classify every call and trim reasons.** Unclassified calls land in abandoned-call data and skew everything; managers or leads should spot-check accuracy. [V:3xLTA7OOsHk][D]
- **Speed to lead.** Contact within minutes, ideally seconds, because shoppers contact several companies; a 2026 promo clip cites that only 48 percent of contractors respond to every lead within 15 minutes (unsourced). Work Open before Cold follow-ups and auto-text missed calls. [V:fEYl4_b31Ms][V:8nnZM04bUHc][D]
- **Overflow and after-hours.** Do not rely on voicemail or callbacks; one practitioner said summer callers give about 1 to 1.5 minutes on hold before calling the next company and recommended a backup answering service for training, sick calls, nights and weekends (2024). [V:qIyoHJkxLW8]
- **Centralize multi-brand calls.** Pooling CSRs across brands reduced abandons and raised booking rates in reported cases; reports across companies took half the time. [V:yGYu_RQqROI][V:4YQFfmrrhnI]
- **Pay and measure what you want.** Choose three to five outcomes and reward the way each person values (2023); a call-center manager's per-hour performance score with no talk-time target moved an average from about 8.8 to over 13 (2025). [V:_glZL34yp5c][V:5GYjkqcAV0E]
- **Training budget.** A 2025 trainer's rule of thumb is 3 to 5 percent of annual sales, including the office team, and monthly cadence of technical training, call coaching, communication or sales, and group coaching. [V:rx6I9Jj999E]
- **CSR onboarding.** About a 1-hour dedicated CCP session per CSR, in shifts so phones stay covered, covering headset settings, inbound and outbound calls, abandoned calls and Second Chance Leads. Give extra support, since CSRs lean on muscle memory. [V:yGYu_RQqROI]
- **Clear roles.** Write down CSR and dispatcher responsibilities, post them, and never assume someone else owns a task. [V:dbJ_k9_jkR4]
- **Tags and fields.** Auto-add tags from job types and memberships so a CSR sees a member and can change the script; add custom fields you will report on. [V:L7TWSohGdOM][V:3xLTA7OOsHk]
- **Mention financing early.** Raise payment options on intake calls so large repairs do not cause sticker shock. [V:6qq8brvReng]
- **Hand off with detail.** Summaries and notes written for technicians cut escalation time (one anecdote: about 5 minutes instead of about an hour). [V:BZg3iN_2RoM]

## Troubleshooting and gotchas
- **Customer cannot hear me, or error on first call:** check browser microphone permission and that Chrome uses the headset; wired headsets avoid pairing problems. [D][V:yGYu_RQqROI]
- **Yellow banner about multiple tabs:** close extra Contact Center Pro tabs. [D]
- **"Call Timed Out":** the queue rollover limit passed before you answered; not your fault. An admin can turn on **Call Time Out Warning** (**Settings > Feature Management > Inbox Task Card**) to warn at 5 seconds left. [D]
- **Calls skip the team on Simultaneous ring:** switch to Longest idle and do not pair with Skip queue. [D]
- **Cannot classify a transferred call:** wait until it ends. [D]
- **Job not linked to the call:** it links automatically when booked within an hour of the call starting. [D]
- **Abandoned-call count differs from what you expect:** in CCP an abandoned call is a queue call dropped before an agent answered; on Basic Phones and Phones Pro it is a call ServiceTitan cannot attribute to a CSR, often because the call bubble was not clicked. [D]
- **Booking flow change surprised CSRs:** no draft; changes are live at once. [D]
- **Question-step button disabled:** move *Location* above *Job Type & Business Unit* and save the order. [D]
- **Cannot save flow:** a custom step in the flow is incomplete. [D]
- **Voicemail callers hit a full box:** resolve finished voicemails. [D]
- **Desk phone shows a call as missed:** it does so when answered on another device; the desk phone does not forward calls and its Do Not Disturb affects only the phone. [D]
- **Duplicate user accounts or reset metrics:** emails in Enterprise Hub and ServiceTitan differ. [D]
- **New customer landed in the wrong tenant:** check the tenant name beside the flyout title before saving. [D]
- **A customer is Do Not Service:** the badge shows when the account loads; do not start the booking. [D]

## Changed over time
- **2017:** phone integration popped a pre-filled customer screen, showed membership and equipment history, and prompted scripts from job type summaries; a CSR leaderboard ranked reps by booking percentage with recordings for coaching. [V:nM145-BYVD0][V:fkd2lsgMj4w][V:n1WhuRs-Hio]
- **About 2019 to 2021, Phones Pro (Dialpad-based):** queues, voicemail transcription, whisper coaching, voicemail drop; in 2021 PowerDialer auto-dialed campaign lists. A 2020 CSR said hang-ups fell from roughly 20 to 30 percent to none. [V:LF2Uyi0XUKw][V:qIyoHJkxLW8][V:TaUq6kBEgeg][V:FZHa1hI-RCg]
- **2025:** Contact Center Pro previewed as a ground-up, multi-tenant product with a universal inbox, agent assist, manager assist and voice agents; early access ran through 2025, and a Winter 2025 release brought Second Chance Leads to Basic Phones in early access. [V:fnld_UcUAlg][V:Lc8HWp0w7xY][V:73laj2R9i3w]
- **Booking in CCP:** the earlier workflow clicked **Book Job** to open ServiceTitan in a new tab with the call bubble auto-selected; the current guided booking flow books inside Contact Center Pro and attaches the call automatically. The CSR onboarding article still describes the old behavior. [D]
- **Capacity:** a 2024 coach recommended free Adjustable Capacity Planning for more than three or four technicians; Adaptive Capacity (2025) is now what the CCP booking flow supports and Adjustable is not supported there. [V:3xLTA7OOsHk][V:L7TWSohGdOM][D]
- **Desk phones:** an April 2026 source said desk phones were not supported yet; the help center now documents Poly Edge E300, E400 and E500 support. [V:yGYu_RQqROI][D]
- **Permissions:** recording and transcript permissions moved from Enterprise Hub to ServiceTitan Role Permissions, replacing two Enterprise Hub permissions with four ServiceTitan ones. [D]
- **Context panel (Nov 2026 release):** memberships detail, status badges and five recent jobs replaced a membership yes/no and three jobs. [D]
- **Titan Advisor call-review points** were revised in January 2026. [V:7KQvKVUc-xA]

## Variants by business type
- The guided booking flow, context panel, desk phones and permissions apply to all business types; the help center's examples differ by trade (work orders and rooftop-unit prompts in commercial, storm-damage or inspection prompts in roofing, project-scope prompts in construction) but the steps are the same. [D]
- Outbound Virtual Agents and Speed to Lead (in ServiceTitan Max) are described as primarily for residential service and replacement, tailored to plumbing, HVAC, electrical and garage door. [D]
- Poly desk phone support is listed for the United States and Canada. [D]

## Related guides
booking-scheduling, ai-atlas-agents, call-tracking-attribution, customer-communication, reporting-kpis, titan-advisor, memberships-agreements, crm-leads-sales, marketing-pro, pro-products, setup-admin, dispatch, product-map-and-glossary

## Official docs
- Contact Center Pro Home - https://help.servicetitan.com/docs/contact-center-pro.md
- Book a job using the guided booking flow in Contact Center Pro - https://help.servicetitan.com/docs/book-a-job-using-the-guided-booking-flow-in-contact-center-pro.md
- Configure the guided booking flow in Contact Center Pro - https://help.servicetitan.com/docs/configure-the-guided-booking-flow-in-contact-center-pro.md
- Fill in job details with question steps in Contact Center Pro - https://help.servicetitan.com/docs/fill-in-job-details-with-question-steps-in-contact-center-pro.md
- Booking flows in Contact Center Pro - FAQ - https://help.servicetitan.com/docs/booking-flows-in-contact-center-pro-faq.md
- Show campaign scripts and set booking field order in the guided booking flow (Release Hub) - https://help.servicetitan.com/release-hub/docs/show-campaign-scripts-and-set-booking-field-order-in-the-guided-booking-flow.md
- Answer calls faster with more account details in the Contact Center Pro context panel (Release Hub) - https://help.servicetitan.com/release-hub/docs/answer-calls-faster-account-details-contact-center-pro.md
- Book jobs faster by creating customers outside a call or text (Release Hub) - https://help.servicetitan.com/release-hub/docs/book-jobs-faster-by-creating-homeowners-outside-a-call-or-text.md
- Answer Contact Center Pro calls on a supported Poly desk phone (Release Hub) - https://help.servicetitan.com/release-hub/docs/answer-contact-center-pro-calls-on-a-supported-poly-desk-phone.md
- Use desk phones with Contact Center Pro - https://help.servicetitan.com/docs/use-desk-phones-with-contact-center-pro.md
- Contact Center Pro Inbox overview - https://help.servicetitan.com/docs/contact-center-pro-inbox-overview.md
- Contact Center Pro Onboarding: Use Contact Center Pro as a CSR - https://help.servicetitan.com/docs/onboarding-use-contact-center-pro-as-a-csr.md
- Answer incoming calls through Contact Center Pro - https://help.servicetitan.com/docs/answer-incoming-calls-through-contact-center-pro.md
- Close and classify calls in Contact Center Pro - https://help.servicetitan.com/docs/close-and-classify-calls-in-contact-center-pro.md
- Manage and view Customer and Location profiles using Contact Center Pro - https://help.servicetitan.com/docs/manage-customer-and-location-profiles-in-contact-center-pro.md
- View and manage Second Chance Leads in Contact Center Pro - https://help.servicetitan.com/docs/view-and-manage-second-chance-leads-in-contact-center-pro.md
- Abandoned Call Recovery with Contact Center: Setup and Workflow in ServiceTitan Max - https://help.servicetitan.com/docs/abandoned-call-recovery-contact-center-pro-setup-workflow-servicetitan-max.md
- Utilizing Speed to Lead as a CSR in ServiceTitan Max - https://help.servicetitan.com/docs/utilizing-speed-to-lead-as-a-csr-in-servicetitan-max.md
- Manage your voicemails in Contact Center Pro - https://help.servicetitan.com/docs/manage-your-voicemails-in-contact-center-pro.md
- View and manage Voicemails from Follow Ups in Contact Center Pro - https://help.servicetitan.com/docs/view-and-manage-voicemails-in-contact-center-pro.md
- Configure Contact Center in ServiceTitan Max - https://help.servicetitan.com/docs/configure-contact-center-pro-in-servicetitan-max.md
- Set up your call routing: Recommended workflow - https://help.servicetitan.com/docs/set-up-your-call-routing-recommended-workflow.md
- Set up queues in Contact Center Pro - https://help.servicetitan.com/docs/set-up-queues-in-contact-center-pro.md
- Manage queues and agents through Call Center Monitoring - https://help.servicetitan.com/docs/manage-queues-and-agents-through-call-center-monitoring.md
- Manage Contact Center Pro permissions - https://help.servicetitan.com/docs/manage-contact-center-pro-permissions.md
- Contact Center Pro seat levels overview - https://help.servicetitan.com/docs/contact-center-pro-seat-levels-overview.md
- Live Services Home - https://help.servicetitan.com/docs/live-services.md
- Dashboard CSR metrics - https://help.servicetitan.com/docs/dashboard-csr-metrics.md
- Understand call classifications - https://help.servicetitan.com/docs/understand-call-classifications.md
- Improve operational efficiency, part 2: CSR workflow - https://help.servicetitan.com/docs/improve-operational-efficiency-part-2-csr-workflow.md
- How can I enable the Call Scripts feature on my ServiceTitan account? - https://help.servicetitan.com/docs/how-can-i-enable-the-call-scripts-feature-on-my-servicetitan.md
- Automate Call Classification for Call Reasons and Call Types (Release Hub; voice agent calls) - https://help.servicetitan.com/release-hub/docs/automate-call-classification-for-call-reasons-and-call-types.md
- Not read, but worth opening: Set call routing rules in Contact Center Pro; Set up your IVR routing in Contact Center Pro; Add and assign tracking numbers in Contact Center Pro; Transfer calls directly to a queue; Contact Center Pro desk phone network requirements; Use Rollup Reporting for Contact Center Pro (all listed on the Contact Center Pro Home page).

## Sources
- yGYu_RQqROI | 2026-04-30 | How Contact Center Pro improves booking rates and reduces abandoned calls
- c6jj_G9tqg0 | 2026-04-30 | Say goodbye to abandoned calls (Second Chance Leads clip; consulted, no unique claims)
- Z5DMQFH8PVs | 2026-11-12 | ServiceTitan Max: scaling with AI virtual agents (consulted for cross-reference only)
- oENOz-ywwsM | 2026-07-09 | Four-week path for training confident CSRs
- BZg3iN_2RoM | 2026-09-19 | How voice summaries closed the gap between CSRs and techs
- sTRaR9K93CM | 2026-08-24 | How fast lead response decides whether the job books
- fEYl4_b31Ms | 2026-07-31 | How to improve speed to lead for home service calls
- O-ftNznn1Cc | 2026-06-17 | Services group hit about 90 percent booking rate
- 8nnZM04bUHc | 2026-04-02 | Slow to respond? Your competitors already booked that job
- zXUIS1P8JNY | 2026-02-19 | AI eliminated our inbound call queue (consulted; AI topics belong to ai-atlas-agents)
- sL1SZws-uWU | 2025-10-25 | CSR meetings that can motivate and elevate
- rx6I9Jj999E | 2025-10-18 | Developing a plan for ongoing training
- a2v-lhrkaSQ | 2025-10-11 | Building strong relationships with technicians (consulted)
- ga-wSdcVRRk | 2025-10-04 | Dispatcher tips
- 4YQFfmrrhnI | 2025-09-24 | The AI-powered contact center that unified 5 brands
- obpQ_gsFQc8 | 2025-09-20 | The CSR mindset (consulted)
- ZLryqNa76Qs | 2025-09-06 | 5 steps to better communication (consulted)
- TaUq6kBEgeg | 2025-09-13 | Outbounding success strategies
- L7TWSohGdOM | 2025-08-30 | Utilizing ServiceTitan automations in the call center
- 6qq8brvReng | 2025-07-22 | Financing made friendly: training CSRs to offer options
- GcGuinpA5vM | 2025-06-10 | How to stop missing calls and boost bookings (consulted)
- Lc8HWp0w7xY | 2025-05-28 | Never miss a call with Contact Center Pro (Spring Release 2025)
- fnld_UcUAlg | 2025-04-10 | Sneak peek at revolutionizing call centers for the trades
- 7KQvKVUc-xA | 2025-03-07 | Boost call booking and optimize CSR performance (TAD Tune-Up)
- dbJ_k9_jkR4 | 2025-03-02 | Defining the roles of a CSR and dispatcher
- 73laj2R9i3w | 2025-03-24 | Capture lost leads with Second Chance Leads
- 0THT35Ju4Rw | 2025-02-28 | Three steps to improving your calls
- 5GYjkqcAV0E | 2025-01-21 | Why lack of process optimization hurts growing businesses
- 3xLTA7OOsHk | 2024-08-22 | Revamp your scheduling: insights for CSRs
- qIyoHJkxLW8 | 2024-08-13 | Give your CSRs the tools to succeed
- L1yv5sGCjUQ | 2024-06-18 | How CSRs and techs create the right buying environment
- _glZL34yp5c | 2023-05-23 | How to get the most out of your call center
- FZHa1hI-RCg | 2021-06-25 | Introducing PowerDialer
- LF2Uyi0XUKw | 2020-06-18 | A small contractor on ServiceTitan Phones Pro
- n1WhuRs-Hio | 2017-12-18 | CSR leaderboard
- BuIokUn0HbU | 2017-03-17 | Webinar: how to increase call booking rates
- nM145-BYVD0 | 2017-03-16 | Product tour: phone integration
- fkd2lsgMj4w | 2017-03-16 | Product tour: help CSRs convert every lead

## Unverified or conflicting items
- **Availability labels conflict.** Several Contact Center Pro articles (Inbox, onboarding, voicemail, routing, seat levels) still say "Early Access" or "Private Preview" and "specific accounts", while the booking-flow articles say the flow is on for every CCP account. Release Hub items are labeled "Available with Pro Demand AI Max". Confirm your own access with your CSM or PAM.
- **Permission name for editing booking flows.** The booking-flow FAQ says anyone whose Enterprise Hub role has **Edit booking flows** can change the flow, but that name does not appear in the permissions article's list (which also warns some listed permissions may not be functional). Check your role screen.
- **Sign-in path.** The CSR onboarding article says not to use the legacy ServiceTitan sign-in address if you use Contact Center Pro; the Max configuration article tells admins to sign in to Enterprise Hub at that address. Use whatever your onboarding specialist gave you.
- **Immediate rollover.** The routing article (Oct 2026) says calls cannot roll over immediately when no one is available; the newer queue article (Dec 2026) documents a "Skip queue" toggle that does exactly that. This guide follows the queue article.
- **Booking-rate, speed-to-lead and bookable-share numbers** are single-company, coach or promo figures (80, 85 and about 90 percent; 30 and 50 percent bookable; 48 percent responding within 15 minutes; 55 to 60 percent uncoached). One summarizer suggested a five-minute response target that the speaker did not state; no ServiceTitan-published target was found.
- **Not confirmed in CCP:** voicemail drop and PowerDialer (mid-2025 source called them Phones Pro features or roadmap), CCP mobile app details, call-booking notes logging from the Follow-up tab's call button, and any price for CCP, voice agents or Call Scripts (the help center only says to ask your CSM/PAM). Overseas agents (April 2026) was not re-checked.
- **Seat-level feature table:** the checkmarks did not come through in the fetched text, so which features each seat includes could not be verified beyond the three license descriptions.
- **Question-step roadmap** (job-type-based questions, follow-up questions) is marked "coming soon" and may have shipped.
- **Voice agent and Voice Intelligence** details (settings, dashboards, auto-classification, scorecards) are intentionally left to the ai-atlas-agents guide.
