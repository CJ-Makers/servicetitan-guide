---
topic: ai-atlas-agents
title: AI in ServiceTitan: Atlas, virtual agents, Titan Intelligence and Voice Intelligence
last_verified: 2026-12-11
newest_video_source: 2026-11-22
help_articles_checked: 31
---
# AI in ServiceTitan: Atlas, virtual agents, Titan Intelligence and Voice Intelligence

## Quick answers
1. **What is Atlas?** Atlas is ServiceTitan's conversational AI assistant. The help center calls Titan Intelligence (TI) the engine and Atlas the interface you talk to. It appears in the technician mobile apps, Field Pro, the Help Center chatbot, Adaptive Capacity Strategic Rules and Marketing Pro. See "What Atlas does and where it appears". [D]
2. **Do I have to buy Atlas?** The Atlas home article says Atlas is a Core product available to all customers, but some pieces need Field Pro, Marketing Pro v2 or Max, and several are Private Preview (select accounts only). See "Before you start". [D]
3. **A technician cannot see Ask Atlas.** Check **Settings > People > Technicians > Edit > Assist Platform > Enable Atlas in Mobile for Technician** (on by default for managed technicians). See "How to turn on Atlas for technicians". [D]
4. **What is a Virtual Agent?** The umbrella for ServiceTitan's AI voice agent (inbound calls), SMS agent (texts), web chat, and outbound goals such as Speed to Lead, Rehash, Appointment Move Up/Move Down and unsold-estimate follow-up. [D][V:DFYCOnzDyh4]
5. **Where should I start with the voice agent?** One use case only, usually daytime overflow (or after-hours if you already answer almost every daytime call). Test it hard first. See "Best practices". [V:DFYCOnzDyh4][V:q9lFQyLk5sg]
6. **What must be set up before the agent can book?** Adaptive Capacity (shifts, skills, arrival windows), clean job types, and a call-forwarding path. If no capacity exists the agent cannot book. See "Before you start". [D]
7. **How do I stop it booking work I do not want?** Turn off the per-job-type toggles (**Voice Agent Can Book / Reschedule / Cancel**). Both the capability and the job-type toggle must be on. See "How to set job types and dispatch fees". [D]
8. **What happens when a caller wants a human?** Each escalation trigger has an action: escalate, take a message, pushback then escalate, pushback then take a message, or just proceed. See "How to set escalation triggers". [D]
9. **Can the agent chase unsold estimates?** Yes, by text, in three modes (Notify and Handoff, Convert and Book, and a coming-soon hold mode for installs awaiting parts). See "How to turn on unsold-estimate follow-up". [D]
10. **Can it fill or free up my schedule?** Appointment Move Up (earlier slots) and Appointment Move Down (later slots, Private Preview) text customers when a dispatcher tags a job. See the two Move procedures. [D]
11. **What booking rates are real?** ServiceTitan staff quote about 70% of bookable calls overall and about 90% when capacity limits are relaxed; single customers report anywhere from 20% to 78%. All self-reported. See "Best practices and benchmarks". [V:q9lFQyLk5sg][V:Z5DMQFH8PVs][V:VN8QEop3xXg]
12. **What does it cost?** Sources describe per-call billing with no contract, not per minute; billing starts when you start using it and test calls are billed. Confirm current terms with your CSM. [D][V:fWb2Mj6-6lI]
13. **What does Titan Intelligence do for invoices?** It writes invoice summaries and invoice emails from a prompt you set in **Settings > Invoicing > Generative Content Rules**; Support must configure your account first. See "How to set up AI invoice summaries and emails". [D]
14. **What is Voice Intelligence?** AI that reviews every recorded call about 15 minutes after it ends, grades it on a scorecard and classifies it bookable or not. Your CSM enables it and an admin grants permissions. See "How to turn on and use Voice Intelligence". [D]
15. **Is my data used to train AI?** There are two opt-out checkboxes at **Settings > Titan Intelligence**; both are on by default. See "How to review Titan Intelligence data preferences". [D]

## Table of contents
- What this covers and who it is for
- Before you start
- Step-by-step procedures: Atlas (1 to 6); Voice Agent setup (7 to 13); outbound and schedule goals (14 to 19); Titan Intelligence (20 to 22); Voice Intelligence (23 to 25); adopting AI safely (26)
- Best practices and benchmarks; Troubleshooting and gotchas; Changed over time; Variants by business type; Related guides; Official docs; Sources; Unverified or conflicting items

## What this covers and who it is for
- **Covers:** Atlas; Virtual Agents (voice, SMS, web chat, outbound goals); Titan Intelligence generative features; Voice Intelligence and Coaching Hub; Field Assistant (the old name of Atlas in mobile); the Max package as the sources describe it; adopting AI safely.
- **Plans and packages:** Atlas is called a Core product, with Field Pro, Marketing Pro and Max features layered on top. The voice agent runs on Basic Phones, Phones Pro or Contact Center Pro; the Basic Phones and Phones Pro setup article says it is Early Access for specific accounts, while another article says Voice Agent is part of the Virtual Agents package with nothing extra to opt in to. [D]
- **Needs ServiceTitan to switch on:** Outbound Virtual Agents (Max customers, via your Pro Product Specialist), Appointment Move Up and Move Down (Support or your CSM; Move Down is Private Preview), Voice Intelligence (your CSM), custom scorecards and Coaching Hub (Private Preview), Atlas personas, the Atlas mobile app, AI invoice summaries (Technical Support). [D]
- **Roles:** administrators configure; managers and CSRs review conversations and calls; a Business Owner or General Manager position can buy the voice agent in the online purchase flow. [D]
- **Industry:** most agent features are written for Residential Service and Replacement (and for Residential Construction in outbound); US and Canada for several. See "Variants by business type". [D]

## Before you start
**Permissions (exact names)**
- Voice Agent on Basic Phones or Phones Pro: **Forwarding Number Settings** and **Phone Settings**. [D]
- Voice Agent in Contact Center Pro: **Edit Voice Agent Settings**, assigned through your Enterprise Hub network (Contact Center Pro requires Enterprise Hub). [D]
- Reviewing agent conversations in **Interactions**: **View Customer Chats**; **Send Message** (needed for Takeover); **Listen to Call Recording** (needed for call transcripts and recordings). Outbound Dashboard: **View Outbound Dashboard** (view-only). [D]
- Atlas settings and personas: **Provide Impersonation Consent**. Atlas in Adaptive Capacity rules: **Access Adaptive Capacity Rules** and **Edit Adaptive Capacity Rules**. [D]
- Atlas in mobile: **Enable Atlas in Mobile for Technician**. [D]
- Voice Intelligence: **Voice Intelligence**, **View Call Analysis**, **View Call Insights** (off by default for every role); scorecards: **View Scorecards**, **Edit Scorecards**; Coaching Hub: **View CSR Leaderboard**, **View All Individuals Performance**, **View Own Performance Only** (on by default). [D]

**Settings and data that must be right**
- **Adaptive Capacity** with current technician shifts, default capacity settings, available capacity (check **Schedule > Capacity Reporting**), and arrival windows (**Settings > Operations > Arrival Windows**). It is the single biggest readiness check for every agent. [D]
- Job types, business units and skills that match how you actually dispatch. A shop with four plumbers but only one tied to a job type looked booked out to the agent. [D][V:DFYCOnzDyh4]
- On Basic Phones or Phones Pro, turn off the **Enable Default Call Type** feature configuration (**Settings > Your Account > Feature Configurations**); it is not compatible with the voice agent. [D]
- A way to forward calls by rule (overflow, after-hours or emergency fallback). Almost any phone system that can forward works. [D][V:fWb2Mj6-6lI]
- For texting agents: SMS-enabled numbers with approved TCR registration; turn off existing auto-responders (**Settings > Communication > Chat > Auto Responder**). [D]
- Written decisions: which job types the agent may book, your dispatch fees by job type (daytime and after-hours), your FAQ, and where escalated calls and messages go. [D][V:q9lFQyLk5sg]
- Legal check: telling callers they are speaking with AI is a legal requirement in some places; call recording and consent rules also vary. You are responsible for compliance. [D]

## Step-by-step procedures

### What Atlas does and where it appears
- **In mobile:** a technician opens a job and taps **Ask Atlas** to get customer, location, job, invoice, estimate, membership, service agreement, pricebook and installed-equipment answers. [D]
- **In Field Pro:** adds Equipment Information, Troubleshooting, calculators and diagnostics, and a replacement-parts finder. Requires Field Pro Standard. [D]
- **In Adaptive Capacity Strategic Rules:** describe a rule in plain language. [D]
- **In Marketing Pro (v2):** recommends, edits and launches campaigns. [D]
- **In the Help Center:** powers the support chatbot. [D]
- **Private Preview (select accounts):** Atlas in Accounting (flags invoice anomalies), Atlas in Contact Center Pro (call-center insights), Atlas in Field Pro Sales Coach, and a separate Atlas mobile app for owners. [D]
- Atlas "may generate inaccurate, incomplete, or outdated responses"; verify before acting. Conversations may be stored to improve the service. [D]

### How to turn on Atlas for technicians (Atlas in mobile)
1. Know the default: Atlas in mobile is on for all technician roles. [D]
2. Go to **Settings > People > Technicians** and click **Edit** next to the technician. [D]
3. In the **Assist Platform** section, check **Enable Atlas in Mobile for Technician**. [D]
4. Click **Save Changes**. [D]
5. For equipment and troubleshooting modules, also turn on **Enable Field Pro - Standard** in the **Pro Products** section of the same screen (needs a Field Pro Standard subscription; ask your CSM or Pro Account Manager). [D]

What you should see: on the job page in the Field Mobile App or ServiceTitan Mobile, an **Ask Atlas** button. Atlas in Field Pro works only for managed technicians, not in the Inventory Mobile App, and not in the Next environment. [D]

### How to ask Atlas a question in the field
1. Open the job. [D][V:UEa3Vw8mWsk]
2. Tap **Ask Atlas**. [D][V:UEa3Vw8mWsk]
3. Choose **Information in ServiceTitan** (or **Equipment Information** or **Troubleshooting** with Field Pro). [D][V:xX5Uqy_iN9g]
4. Type a question or pick a sample, for example "Does this customer have any open estimates?" [V:UEa3Vw8mWsk]
5. Ask a follow-up if needed, then tap thumbs up or down to rate the answer. [V:UEa3Vw8mWsk]

Tips: say whether you mean the customer or the location; use ServiceTitan words ("estimate", not "quote"). Detail depth: summary stats plus the last 5 jobs, last 5 invoices, and next 5 scheduled jobs per customer and location; the most recent sold, open and dismissed estimates. [D][V:UEa3Vw8mWsk] For equipment lookups, a model number needs at least four characters. [V:xX5Uqy_iN9g]

### How to use Atlas for equipment and troubleshooting (Field Pro Standard)
1. Make sure steps 1 to 5 of the previous enablement procedure are done. [D]
2. From **Ask Atlas**, choose **Equipment Information**, pick installed equipment or search a model number, and ask in plain language (for example heat kit size); answers cite the page and table in the manual. [V:Cek08miiKT0][V:xX5Uqy_iN9g]
3. Choose **Troubleshooting** for step-by-step diagnostic back-and-forth, **replacement part finder** for compatible parts, and **calculators and diagnostic tests** for airflow, superheat, subcool, duct sizing and similar. [V:Cek08miiKT0][D]
4. Managers can run the **Field Pro Standard: Atlas Questions** report template to see who is using it. [D]

The technician should verify answers; equipment coverage in January 2026 was residential HVAC, commercial HVAC and water heaters. [V:Cek08miiKT0]

### How to assign Atlas personas and manage access (Private Preview)
1. Click the settings icon, then **Atlas > Access & Capabilities**. [D]
2. Find the person with **Search by User Name**, **User Type** or **Persona** filters. [D]
3. Click the pencil icon on their row. [D]
4. Turn off **Automatically assign Atlas Personas based on Company Position** only if their job does not match their position. [D]
5. Check the personas that fit what they actually do, then **Save Changes**. [D]
6. For many people at once, tick their rows, click **Assign Atlas Personas**, choose **Add to existing assignments** or **Replace existing assignments**, then **Assign Personas**. [D]

Careful: the header checkbox selects everyone matching the current filters, not just visible rows. A person still sees only data their other permissions allow. [D]

### How to build an Adaptive Capacity strategic rule with Atlas
1. Confirm you hold the two Adaptive Capacity rule permissions and that your CSM has enabled the feature. [D]
2. Go to **Settings > Adaptive Capacity > Strategic Rules** and click **Atlas**. [D]
3. On **New Rule**, type your intent, for example "After 5:00 PM, my technicians should only work on No Cool and No Heat jobs." [D]
4. Atlas fills in the rule and warns of inconsistencies; keep talking until it is right. [D]
5. Read the rule yourself before saving. For tag-based rules, tags must be on the job before **Get Adaptive Availability**. [D]

### How to run a Marketing Pro campaign with Atlas
Requires Marketing Pro v2. [D]
1. Go to **Marketing > Campaign Manager**. In the Atlas panel, click **Review Campaign** on a recommendation card (ranked by revenue signals and audience size). [D]
2. Or go to **Marketing > Autopilot Campaigns**, type what you want ("Send a follow-up to customers with unsold estimates") or click a quickstart such as **Start my first campaign**. [D]
3. Tell Atlas what to change: "Only send this to residential customers," "Exclude anyone who booked a job last week," or "Make the text more urgent." [D]
4. Click **View Campaign** to preview or **Edit with Atlas** inside the campaign editor. [D]
5. For email, click **Run Check** on the **Email Deliverability Check** card before scheduling. [D]
6. Say "Launch this campaign" or "Schedule this for next Monday." [D]

Atlas cannot change images or subject lines; use **Advanced Editor**. It sends at most one high-priority notification per day; say "Stop sending me notifications" to mute (per user). [D] Recommendation types include unsold estimates, expiring and expired memberships, past-due invoices, recurring service reminders, inactive customers, welcome, thank-you, cross-sell, seasonal and missed-call SMS. [D] A customer reported building a full campaign with audience in about 15 minutes and checking Atlas about once a week. [V:yepCMOYoPok]

### How to use the Atlas mobile app (Private Preview, requires Max)
1. Have an administrator enable it through your account team and give you the owner persona. Each person also needs Analytics 3.0 domain access and a valid email on their user record. [D]
2. Install the **Atlas** app and sign in with **Sign in with Okta** (one account) or **Sign in with Enterprise Hub** (several locations). [D]
3. Tap **Ask Atlas** and ask in plain language, for example "What is our booking rate this week compared to last week?" [D]
4. Tap **Show steps** if an answer surprises you. [D]

It is a different product from Atlas in mobile; turning one on does not turn on the other. [D]

### How to set up a Voice Agent on Basic Phones or Phones Pro (overview)
Current paths: **Settings > Phones** or **Phones Pro > Voice Agent Settings**, or **Virtual Agents > Agent Settings**. Each agent is a tab with sections: Persona, Transcript, Skills and Capabilities, Tags, Job Types and Dispatch Fees, Escalation and Rules, Inbound SMS. [D]
1. Finish Adaptive Capacity first. [D]
2. Buy: a Business Owner or General Manager can use the online purchase flow (Add to Cart, Checkout, confirm company legal name, agree terms, Place Order, **Start Setup**); otherwise ask your Pro Product Specialist or CSM. [D]
3. Complete the next procedures in order (persona, transcript, skills, job types, escalation).
4. Test, then route calls (see "How to test and route").
5. Contact Center Pro accounts configure at **Settings > Voice Agent** inside Contact Center Pro, with Global and Account Level layers. [D]

Billing starts after you start using the agent and test calls are billed. Customers must never dial the **Voice Agent Forwarding Number** directly; those calls do not appear in **Search > Calls**. [D]

### How to configure persona, voice and knowledge base
1. Click **Edit** next to **Persona**. [D]
2. Enter **Voice Agent Name** and **Customer-Facing Business Name**. [D]
3. Pick a **Persona** and click **Preview Voice**; optionally **Edit Voice Settings** (Speed, Stability, Similarity Boost, subtle keyboard typing sound). [D]
4. Turn on **Spanish** if wanted (the agent also switches to Spanish automatically when a caller speaks it, per a 2026 sales clip). [D][V:1NgeJfGfVlo]
5. Under **Knowledge Base**, click **Upload File**; add a description with **Add Description**. [D]
6. Click **Save**. [D]

Knowledge base tips from the help center: create a FAQ document (business overview and service area, dispatch fee, hours, emergency and after-hours info, services including what you do not service, top 10 questions). An AI chat tool can draft it from your website, then you fill gaps, save as PDF or text and upload. Re-upload when facts change; test by calling and asking questions. [D] Good content: membership program, promotions, what to expect on a visit. [V:q9lFQyLk5sg] One office used a two-column question and answer spreadsheet and avoided flat "no" answers ("no, but I can set up an estimate"). [V:VN8QEop3xXg]

### How to configure transcript, follow-up questions and custom messages
1. Click **Edit** next to **Transcript**. [D]
2. **Call Flow:** **Lead-First Flow** (default, collects details before availability) or **Availability-First Flow** (Early Access). [D]
3. Write **Opening** and **Closing** messages; bracketed shortcuts: [Account Name], [Voice Agent Name], [Customer-Facing Business Name]. [D]
4. **Custom Follow Up Questions:** click **+ Add Issue**, set **Issue Type** and up to three questions per issue. [D]
5. Optional branching: **Add a branching rule to Question [number]**, enter trigger phrases, then choose **Ask a follow-up question** or **Skip to** another issue type. Use **Visualize tree** to check. [D]
6. **Custom Messages:** a **Value proposition** said once before offering times (default plus up to 10 total, 1,000 characters each) and a **Post-Booking Question** (300 characters) with action **Escalate to a live agent** or **Take a message**. [D]
7. **Dispatch Fee Message:** choose wording for no specified fee, free service, or specific amount. [D]
8. Click **Save**, then place a test call. [D]

Question design: tie questions to job types, for example no AC or no heat split by equipment age (0 to 5, 6 to 10, 11 plus) or ask whether a drain problem is one drain or several. [V:DFYCOnzDyh4][D] The agent cannot read equipment age or membership directly (stated October 2026; roadmap). [V:DFYCOnzDyh4] Objection handling for pricing and fee pushback is configurable; see the Voice Agent objection handling playbook. [V:z3zdmIzWmoA]

### How to set skills, capabilities, payments and tags
1. Click **Edit** next to **Skills and Capabilities**. [D]
2. Under **Job Handling** turn on any of: **Book jobs directly**, **Confirm and reschedule appointments**, **Cancel appointments**, **Offer to reschedule before cancelling**, **Offer dispatch fee waiver during retention**, **Offer discount during retention**, **Book jobs after hours** (**Outside Business Hours** uses **Settings > Operations > Business Hours**, or **Custom Timeframe**). [D]
3. **Payment Collection:** turn on **Send payment link via SMS** (verifies caller by caller ID, confirms invoice amount and date, texts a secure link; escalates if identity fails). Requires ST Payments and SMS links. [D]
4. **Recurring Service Scheduling:** choose **Eligible From** or **Eligible Until (Due By)** and a **Grace Period**. [D]
5. **Adaptive Capacity Tags:** select **Send tags to Adaptive Capacity**, then choose tag sources (existing job, service location, customer, membership, job type) and mark **Hard Requirement** where a tag must always be used. All sources start off. [D]
6. Booking tags the agent may apply itself: **Virtual Agents > Agent Studio > Tags > + Add Booking Tag**, write **When to use** instructions, enable. The agent can never create a new tag. [D]
7. Click **Save**. [D]

Equipment note: a customer-style example is a "Replacement Opportunity" tag applied when the caller says the system is 12 or more years old. [D]

### How to set job types and dispatch fees
1. Click **Edit** next to **Job Types and Dispatch Fees** (in Contact Center Pro: **Settings > Voice Agent**, choose the tenant, then **Edit**). [D]
2. Per job type, switch on **Voice Agent Can Book**, **Voice Agent Can Reschedule** (also covers confirming) and **Voice Agent Can Cancel**; use **Bulk Actions > Enable** for many. [D]
3. Click **Add description** so the agent can match the caller's words to the job type. [D]
4. Set **Dispatch fee** and **After-Hours Dispatch Fee**: **No specified dispatch fee**, **Free service**, or **Specific amount**. [D]
5. Remember the capability from "skills" must also be on. New job types start with Reschedule and Cancel off. [D]

Worked example: a small electrical office let the agent book only fixed two-hour estimate slots, turned off installs (the agent takes a message instead), and later learned it could set longer appointment lengths for other work. [V:VN8QEop3xXg] In the Jan 2026 sales discussion, decide the dispatch fee terms in advance (always due, credited to work, quoted upfront). [V:q9lFQyLk5sg]

### How to set escalation triggers, paths and notifications
1. Click **Edit** next to **Escalation and Rules** (or **Virtual Agents > Agent Settings**). [D]
2. Tick **Escalate to a live agent** and enter the **Escalation Forwarding Number**. [D]
3. Optional **Escalation Paths:** **+ Add Path** with a **Label**, **Phone Number** and **Keywords for Routing** (for example billing). Unmatched requests go to the main line. [D]
4. For each trigger choose an action: **Escalate call**, **Take a message**, **Pushback, then escalate**, **Pushback, then take a message**, or **Just proceed**. Optionally set an **After Hours Action** (column appears once an after-hours window exists in **Skills and Capabilities**). [D]
5. Add a custom trigger with a clear name and phrases (for example a complaint about a past job, or a keyword such as commercial or property manager). [D][V:DFYCOnzDyh4]
6. Under **Email Notifications**, tick **Enable email notification for Unbooked Jobs** and list recipients. [D]
7. Set up task types before using **Take a message**; messages become tasks in ServiceTitan task management. Use either a catch-all task type or types mapped to triggers. [D]

Defaults and behavior: old checked boxes became Escalate call, unchecked became Take a message. If **Escalate to a live agent** is off, the escalate actions disappear. A caller reporting a problem back after a recent visit is booked as a recall linked to a completed job from the last 30 days (the old trigger was removed). [D] New emergency triggers (gas leak, fire, smoke, carbon monoxide) were added in 2026. [V:WkE08NQoMGw]

Small-office tip: one office did not enable transfer to a live person because a busy three-person staff would create a loop; the agent promised a callback and the office received a recap. [V:VN8QEop3xXg] Do not forward everything to the owner's phone. [V:DFYCOnzDyh4]

### How to set up the voice agent for after-hours booking (without Dispatch Pro)
All four must be true: after-hours booking enabled in **Skills**, a technician shift covers the window, a **Custom Timeframe** (or business-hours option) is defined, and **Settings > Arrival Windows** exist for after hours. [D]
1. In **Skills and Capabilities**, turn on **Book jobs after hours**. [D]
2. Choose **Custom Timeframe** (for example 5 PM to 10 PM if you do not want overnight bookings; add several windows) or **Outside Business Hours**. [D]
3. Check technician shifts and arrival windows. The agent reads any shift with capacity in the window, not only on-call shift types. [D]
4. The job is auto-assigned to the technician with capacity; the article says the technician receives an email notification if notifications are configured. [D]
5. Accounts with Dispatch Pro use **Adjust Dispatch Pro Voice Agent Settings** instead. [D]

### How to turn on the inbound SMS agent and web chat
SMS: in the agent's **Inbound SMS** section, turn on **Inbound SMS**, choose phone numbers (SMS-enabled, approved TCR), optionally write the **Opening Message**, set **Re-engagement Delay** (how long after a manual message before the agent speaks again), and tick **Enable email notification for escalated inbound SMS conversations**. Inbound SMS does not send automated follow-ups. [D]
Web chat (Early Access): 1. **Virtual Agents > Agent Settings**; complete persona, transcript, skills, job types. 2. Select **Inbound Webchat** and test in the preview panel. 3. Retrieve the embed snippet, choose auto-open or closed, and send it to your website developer. 4. Confirm the bubble appears (check any CSP header). Chats land in **Interactions**. Task types are not yet supported in web chat; Adaptive Capacity is required. [D] This is separate from ServiceTitan's human Live Services chat and replaces the legacy Scheduling Pro Chat to Book widget. [D]

### How to test and route calls
1. Do not use your published number first. Forward one unadvertised tracking number to the **Voice Agent Forwarding Number** (copy it from **Voice Agent Settings**). [D]
2. Make test calls designed to break it (odd zip codes, work you do not do, upset callers, a boiler running water). Have several people call; listen to recordings; fix answers in the knowledge base. [V:Z5DMQFH8PVs][V:nn9NYXGr9NI][D]
3. Once it behaves, add the forwarding number to your routing as overflow, after-hours or emergency fallback. [D]
4. Use an IVR choice if you prefer: for example "press 1 to book with our virtual concierge." One shop removed the words "virtual agent" from the IVR and escalations did not change. [V:fWb2Mj6-6lI][V:Z5DMQFH8PVs]
5. Watch the first weeks: some teams reviewed daily. [V:araZMYyoND8]

### How to turn on unsold-estimate follow-up
Available to every account with Virtual Agents (SMS Agent access); optional; Residential Service and Replacement; US and Canada. [D]
1. Decide which Business Units move to the Virtual Agent. Disable or edit the matching Marketing Pro Unsold Estimates campaign for those units to avoid duplicate outreach. [D]
2. Choose a mode: **Notify & Handoff** (approved estimate moves to **Sold Estimates**), **Convert & Book** (agent asks when to schedule and books the job to the Dispatch Board unassigned tray), or **Convert, Hold & Parts-Arrival Reschedule** (coming soon: creates the install job, books an on-hold placeholder, then your **Schedule Parts Follow-Up** campaign books the install after parts arrive). [D]
3. Set follow-up timing, optional minimum estimate value, and Business Unit scope. [D]
4. For the Convert modes, enable install job types under **Agent Settings > Job Types** and set a minimum wait time so installs are not booked before parts can be ordered. [D]
5. For the hold mode, set a parts-ready job tag or Dispatch Pro rule, and remember the placeholder stays on hold until your team removes it. [D]
6. Brief the team on where approved estimates appear. [D]

The agent holds a two-way text conversation, answers from the estimate on file and sends a secure approval link. Keep Marketing Pro for older historical estimates. [D] The product team calls this follow-up the most requested workflow ("the fortune is in the follow-up"). [V:DFYCOnzDyh4]

### How to start Appointment Move Up
Needs Adaptive Capacity and an enabled Appointment Move Up (contact Support or your CSM). Text only; a job never moves later. [D]
Manual mode (any account with Virtual Agent):
1. **Virtual Agents > Workflows**, open **Appointment Move Up**, click **Configure**. [D]
2. In **Campaign Details**, name it and select the Virtual Agent. [D]
3. Under **Source**, choose **Manual Trigger** and select a **Job Tag**. [D]
4. Under **Rescheduling Window**, choose **Any earlier availability** or **No sooner than** a number of days; **Add Rescheduling Window** for more tags. Save. [D]
5. To use it, open the job on **Schedule**, click **Edit** and apply the mapped tag; the customer is texted the earliest opening inside the window and the job moves on a yes. [D]
Automatic mode (Dispatch Pro): confirm **Include drive time in job duration** is on, choose **Dispatch Pro trigger**, then review **Settings > Dispatch Pro > Move Up Assist** (defaults: unassigned jobs No, 1 future day, 1 minute lock window, blocking tag Do Not Reschedule). On the board use **Hold**, **Move Up** or **Dismiss** on suggestions. [D]
Tips: keep tags to one to three; tag only jobs you can move. [D]

### How to start Appointment Move Down (Private Preview)
1. Confirm your account has it and uses Virtual Agent for outbound texts with Adaptive Capacity. [D]
2. **Virtual Agents > Workflows**, open **Appointment Move Down**, **Configure**. [D]
3. Name the campaign, pick the Virtual Agent and an **Inbound Campaign Tracking Number**; keep **respect quiet hours** on. [D]
4. Map each **Job Tag** to **Soonest available after current**, **Later in the day**, or **No sooner than** 1 to 30 days; Save. [D]
5. Apply the tag to the job on **Schedule**; the customer is texted the soonest later time. If they decline or do not reply, the appointment stays and no alert is sent; check the interaction record. [D]
Use a separate tag from Move Up; a job tagged for both can go through both. [D]

### How to follow up unbooked voice calls with Rehash
1. **Virtual Agents > Workflows**, find **Rehash**, **View**, **+ Add Campaign**. [D]
2. Enter **Name**, **Virtual Agent**, **Inbound Campaign Tracking Number**. [D]
3. Select scenarios: **Call Ended Before Booking**, **Call Ended Before Connecting to a CSR**, **Customer Details Could Not Be Confirmed**, **Unbooked Reason Unknown** (all four selected by default). [D]
4. Set **Time Before First Contact** (minimum 1 minute) and keep **Respect quiet hours** on (9 PM to 8 AM for the first text). [D]
5. Review the message sequence and click **Activate**. [D]
6. Review in **Virtual Agents > Interactions**, filter **Rehash**, open **View Call**; take over if needed. [D]
Needs TCR registration and a verified toll-free outbound number. [D]

### How to run a Speed to Lead campaign (Outbound Virtual Agents, Max)
1. Verify shifts, **Adaptive Capacity > Settings**, **Capacity Reporting** and arrival windows. [D]
2. Confirm a Voice Agent has all five sections defined. [D]
3. Check leads appear in CRM **All Leads** (Marketing Pro) or add campaign sources at **Settings > Operations > Campaigns**. [D]
4. Turn off **Auto Responder** at **Settings > Communication > Chat**. [D]
5. **Virtual Agents > Workflows > Speed to Lead > View > + Add Campaign**; set **Name**, **Virtual Agent**, **Inbound Campaign Tracking Number** and one audience filter (Marketing Campaign or Source). Filters use AND logic. [D]
6. Set priority with **Set Campaigns Priority** if audiences overlap. [D]
7. Build the sequence: SMS AI Agent, Delay, Voice Agent, Manual Task. Allow the agent to customize messages; set SMS inactivity timeout in hours; put a Delay before a voice step. [D]
8. Activate and review **Interactions** daily. Takeover stops the AI for that lead. [D]

Outbound calls are billed at your standard Voice Agent rate and only if longer than 30 seconds including ring time. [D]

### How to measure virtual agent results and ROI
1. Open **Virtual Agents > Outbound** dashboard (formerly Insights); set one **Time Period** (default 30 days). [D]
2. Read the **Conversion Funnel** (Leads, Conversations Started, Responses, Conversions, Jobs Booked, Jobs Completed) and find the largest drop. [D]
3. Use **Completed Job Revenue**, not booked revenue, as the return. [D]
4. ROI percent = (attributed revenue minus investment) divided by investment, times 100; revenue multiple = revenue divided by investment. Illustration only: $60,000 against $12,000 gives 400 percent or 5.0 times. Confirm your cost with your CSM. [D]
5. Review escalation reasons: Availability points to Adaptive Capacity, Skill/Handling to agent settings, Negative Sentiment or Customer Requested to persona and rules. [D]
6. Use the Max 90-day ROI review at day 90. [D]
For inbound calls, review each call in the report (listen, read transcript, reclassify, link to a job) and keep a running question and answer log; one customer checks at least twice a week. [V:VN8QEop3xXg][V:eBkqaGUyF0Y]

### How to set up AI invoice summaries and emails (Titan Intelligence)
Account configuration through Technical Support is required; not available in ServiceTitan Mobile (legacy). [D]
1. **Settings > Invoicing > Generative Content Rules > Invoice Summary** tab. [D]
2. Enter a prompt (tone and structure); choose test data; click **Generate Test Summary**. [D]
3. Click **Save as Current Prompt**, then switch on **Generative Invoice Summary** (both steps are easy to miss). [D][V:Mot6AO6VfYw]
4. For emails: the **Invoice Email** tab, **Enter Prompt to Begin**, review ServiceTitan's summary of your prompt, choose fields, **Generate Test Email**, **Save as Current Prompt**, switch on **Generative Invoice Email**. [D]
5. In daily use, on an invoice click **Enhance with TI**, choose Job Summary, Completed Forms and Invoice Items, click **Generate Summary**, **Save Generated Invoice Summary**. Emails are generated at send time and do not override email templates. [D]
Edit the prompt right on the invoice screen if the result is off. A prompt that includes "translate to English" lets a Spanish-writing technician produce English summaries. [D][V:f7KWEqbGGLk] Estimates: the Field Mobile App has **Enhance with Titan Intelligence** to turn terse line notes into clean sentences. [V:f7KWEqbGGLk]

### How to review Titan Intelligence data preferences
1. **Settings > Titan Intelligence**. [D]
2. Review **Products & Services** (ServiceTitan may use your data, including customer data, to develop AI and machine-learning features) and **Industry Publications** (aggregated, non-identifiable data for benchmarking). [D]
3. Untick to opt out, then **Save**. Both are on by default. [D]

### How to turn on and use Voice Intelligence
1. Ask your CSM to enable it. [D]
2. **Settings > Role Permissions**, select a role, open **Voice Intelligence**, grant **Voice Intelligence**, **View Call Analysis**, **View Call Insights**. [D]
3. Under **Calls** you will find **Call Analysis** (filterable table: booking rate, bookable calls, outcome, objection, scorecard grade), **Insights** (Overview, Opportunity vs Loss, Performance) and **Coaching Hub** where enabled. [D]
4. Review service gaps first; correct a call's classification if call review is enabled. [D]
5. Exclude technician, dispatch and other non-sales lines on the **Voice Intelligence Settings** page. [D]
6. Export with the **Voice Intelligence: Call Analysis** report in Rollup Reporting. [D]
Rules: recorded calls only; analysis about 15 minutes after the call; "bookable" comes from the conversation, so it can disagree with how a CSR logged it (outcome mismatch flag); with Contact Center Pro only its calls are analyzed. [D] A December 2026 addition, Job Creation Evaluation, flags jobs booked with the wrong job type, business unit or tags. [D]

### How to build custom scorecards (Private Preview)
1. **Calls > Voice Intelligence > Settings > Components > Create component**; choose **Call data** (tracking only) or **Scoring**; write prompt instructions and output type. [D]
2. **Scorecards > Create scorecard**: add rules (**Number Dialed**, **Users**, **Tenant**, **Direction** required, **Task Type**), call data components, sections (weights must total 100%) and scoring components. [D]
3. Click **Activate**; later edits use **Publish Changes**. [D]
Every call gets exactly one scorecard; the most specific rule wins (Number Dialed, then Task Type, Users, Tenant, Direction). Defaults: Inbound, Outbound, Speed-to-Lead. Edits are not applied to past calls. [D]

### How to use Coaching Hub (Private Preview)
1. **Calls > Coaching Hub**; filter by tenant and date range. [D]
2. **Leaderboard** ranks agents by total calls, booking rate and average score with change from the prior period. [D]
3. Open an agent's individual view for KPIs, strengths, coaching opportunities with example calls, and an on-demand AI overview. [D]
Summaries need at least 10 analyzed calls in the period and the previous period. Give CSRs **View Own Performance Only**. [D] (The article names the tab both Personal View and Individual View.)

### How to adopt AI safely (a 30-60-90 plan)
1. **Days 1 to 30, clean up:** audit price book, job types, skills, memberships; set baseline booking rate, average ticket, revenue per technician, membership conversion. [V:uo41aMA9zag]
2. **Days 31 to 60, standardize:** written booking SOPs, dispatch board rules, call scripts and an escalation plan before enabling an agent. [V:uo41aMA9zag]
3. **Days 61 to 90, launch one use case,** measure against baseline, expand. [V:uo41aMA9zag]
4. **Brief staff first:** explain the why, say plainly it is not a replacement, name the agent with the CSRs. [V:7--CEvdhuDc][V:Z5DMQFH8PVs]
5. **Coordinate marketing sends** with your phones and agent: one owner's Friday email blast flooded the phones the day the agent went live. [V:ZvQ3419bpCA]
6. **Guard access:** do not give experimental agent tools your ServiceTitan login, API keys or Google authorization. [V:1VFx1r4HhfM]

## Best practices and benchmarks
**What top performers do**
- Start with overflow (clean ROI baseline, because those calls were lost anyway); most callers hang up within 60 to 90 seconds, so shops cut queue timers from 3 to 5 minutes toward 1. [V:q9lFQyLk5sg]
- Check capacity before launch; one tester used "get adaptive availability" to find a job type assigned to only one technician. [V:DFYCOnzDyh4]
- Review unbooked calls weekly (one session analyzed 20); many "unbooked" flags just mean the job type is off. [V:fWb2Mj6-6lI]
- Remove "if you want a human, say human" from the intro; watch the live-agent-request rate. Turn off filler words ("uh, um"). [V:DFYCOnzDyh4]
- Use soft naming ("virtual concierge") and a persona-matched voice; disclose AI where required. [V:fWb2Mj6-6lI]
- Heat-wave option: raise capacity (one example overbooks 50%) for a short period, then return to normal. [V:fWb2Mj6-6lI]
- Form a launch group: owner, call center manager, dispatcher, a CSR. [V:ZvQ3419bpCA]
- Customer story: Dispatch Pro utilization rose from 20 to 30% to about 50% after leaders and dispatchers heard the why and learned to check job skills rather than override. [V:araZMYyoND8]
- Build a feedback loop: Atlas misses are reviewed by another agent, so retry hard questions. [V:GWdhpmL0O3E] (vendor claim)

**Benchmarks (all self-reported; no baselines)**
| Figure | Who said it | Year |
|---|---|---|
| About 70% of bookable calls booked; about 90% when capacity is relaxed and the slot accepted | ServiceTitan product director | 2026 [V:q9lFQyLk5sg][V:O0mg0vawV_M] |
| 500+ jobs in 30 days, 23% of that shop's jobs | ServiceTitan; one early adopter | 2026 [V:Eiq-ktNCmD4] |
| About 7,000 calls in one winter-storm weekend | ServiceTitan staff | 2026 [V:fWb2Mj6-6lI] |
| 78% booked on completed voice calls; web chat 121 chats a week, about 40% booked | HVAC service manager | 2026 [V:Z5DMQFH8PVs] |
| 65.6% booking rate (up 26 points), calls handled up 19% to over 400, booked-call revenue up 186% | ServiceTitan onboarding contact, for one customer in one month | 2026 [V:ZvQ3419bpCA] |
| 20% of 370 calls booked (many non-bookable) | Electrical office, free first month | 2026 [V:VN8QEop3xXg] |
| About 10% in the first 30 days to about 70% | Door company | 2026 [V:B4iV8s8dxGc] |
| 470 booked of about 1,200 calls in 3 days; agent books in under about 3.5 minutes versus about 4.5 for live staff | One shop | 2026 [V:2tlcmO2Ayag] |
| 9.4% of maintenance calls reached, booked and assigned automatically | One company | 2026 [V:C3nYs0EkQU4] |
| 35% of contractors have not used AI | ServiceTitan's AI in the Trades report | 2026 [V:TWj8ugaIca4] |

ServiceTitan states it does not publish universal benchmarks for response rate, conversion rate or ROI; compare against your own trend. [D]

## Troubleshooting and gotchas
- **Agent offers times you cannot honor:** Escalated (Availability) rate is high; fix shifts, capacity and arrival windows. [D]
- **Agent books the wrong work:** switch off the job type; confirm both toggles. [D]
- **Messages go nowhere:** Take a message needs task types; only a few default types are on out of the box (about three) and calls outside enabled types create no task or notification. Add a catch-all. [D][V:WkE08NQoMGw]
- **Callers can reach the agent but calls missing from Search > Calls:** someone dialed the forwarding number directly. [D]
- **Unexpected bill:** test calls are billed; outbound calls billed only over 30 seconds. [D]
- **Duplicate texts:** auto-responders still on, or Marketing Pro and agent both chasing unsold estimates. [D]
- **Move Up or Move Down repeating:** tags are not removed automatically; do not retag. [D]
- **Rehash silent:** needs TCR and verified toll-free number; later texts always follow quiet hours. [D]
- **Atlas answer looks wrong:** use Show steps, check how the metric is configured, check the person's other permissions. [D]
- **Voice Intelligence booking rate looks different:** on Max it replaces the legacy booking rate in dashboards. [D][V:WkE08NQoMGw]
- **Menu names differ:** in the new navigation, Calls was renamed Communications. [D]
- **Agent misdescribes your business:** the risk is a confused caller who calls the next contractor; fix data and knowledge base first. [V:RfbVl4uRxAU]

## Changed over time
- **2023 to 2024:** Titan Intelligence generative content rules and AI invoice emails and summaries (Release 67, Fall 2023); AI auto proposals for Pricebook Pro (Release 68, Winter 2024). [V:Mot6AO6VfYw][V:ZTVZWwrtRFw]
- **2025:** Field Assist (Spring, early access, mobile only, jobs today plus next 24 hours, one module), then Field Assistant (Summer), then renamed Atlas in mobile (Fall). The permission was "enable field assist for technician"; it is now **Enable Atlas in Mobile for Technician**. [V:wZHscwbGkrg][V:HnotRZbjP0c][V:UEa3Vw8mWsk][D]
- **2025:** the voice agent started inside Contact Center Pro (permission "edit voice agent settings"); by 2026 it is standalone and works with any phone system that can forward. [V:DteqQDeHzTA][V:fWb2Mj6-6lI]
- **2025 keynote vision:** Atlas "baby" and "teenage" stages, Max waitlist capped at 50 customers, per-technician pricing to be set. October 2026: a rebuilt Atlas "chief of staff" in closed alpha for admins; Max pilot for commercial and roofing. [V:x7r19AljD0o][V:Q_vKLt9FHv8]
- **2026 voice agent timeline:** January (dispatch fee messaging, job type descriptions, membership recognition, knowledge base); March (multi-point escalation, multiple agents, objection handling, unbooked-call emails, automatic Spanish); June (SMS agents); August (confirm and reschedule split, waitlist tag, cancel-with-save, on-call technician notification); September (per-trigger actions, task types, job type book/reschedule/cancel toggles); fall (branching, custom messages, booking tags, pushback actions, after-hours actions). [V:xsi1AAMZJVI][V:z3zdmIzWmoA][V:cx46Q2ytXLk][V:fWb2Mj6-6lI][V:WkE08NQoMGw][D]
- **Older job-type control:** one older onboarding article tells you to email a team for a manual allow or deny list; use the toggles now. [D]
- **Names:** Growth AI is now Outbound Virtual Agents; Insights is now the Outbound Dashboard; the Leads card is now Workflows. [D][V:6h6hQyaEBNw]
- **Escalation:** one checkbox per trigger became five actions. [D]

## Variants by business type
- **Residential service and replacement:** primary target for agents, outbound goals, Move Up and Move Down, unsold-estimate follow-up. The outbound goals are tuned for plumbing, HVAC, electrical and garage door. [D]
- **Commercial and construction:** the help center lists the same outbound and unsold-estimate articles in those sections; Atlas in Field Pro is for Residential and Commercial Service. At Pantheon 2026 ServiceTitan announced a limited Max pilot for commercial and roofing with agents "by next year" (cross-sell, technician development, estimate variance, claims and supplements, production, subcontractors). [D][V:Q_vKLt9FHv8]
- **Roofing:** Atlas in the field apps and Voice Intelligence apply; the roofing agents above are pilot stage. [V:Q_vKLt9FHv8]

## Related guides
contact-center-csr, booking-scheduling, dispatch, marketing-pro, field-mobile-app, invoicing-payments-financing, estimates-proposals, call-tracking-attribution, crm-leads-sales, customer-communication, pro-products, reporting-kpis, setup-admin, release-timeline, product-map-and-glossary, commercial-construction, roofing-exteriors

## Official docs
- Virtual Agents Home (setup checklist for Voice Agents on Basic Phones, Phones Pro and Contact Center Pro; added to the help center 2026-12-11) - https://help.servicetitan.com/docs/virtual-agents.md
- Atlas Home - https://help.servicetitan.com/docs/atlas.md
- Assign Atlas personas and manage access - https://help.servicetitan.com/docs/assign-atlas-access-and-personas.md
- Atlas in mobile: Overview - https://help.servicetitan.com/docs/atlas-in-mobile-overview-3.md
- Enable Atlas in Field Pro for technicians - https://help.servicetitan.com/docs/enable-atlas-in-field-pro-for-technicians-2.md
- Use Atlas in Adaptive Capacity Strategic Rules - https://help.servicetitan.com/docs/use-atlas-in-adaptive-capacity-strategic-rules-1.md
- Use Marketing Pro with Atlas - https://help.servicetitan.com/docs/use-atlas-for-marketing-pro-campaigns.md
- Check your business performance with the Atlas mobile app - https://help.servicetitan.com/docs/check-your-business-performance-with-the-atlas-mobile-app.md
- AI Voice Agent Onboarding Part 1 - https://help.servicetitan.com/docs/voice-agent-onboarding-part-1-set-up.md
- Configure your Voice Agent Settings in ServiceTitan - https://help.servicetitan.com/docs/configure-your-voice-agent-settings-in-servicetitan.md
- Set up your voice agent knowledge base - https://help.servicetitan.com/docs/set-up-your-voice-agent-knowledge-base.md
- Configure escalation triggers and actions for Voice Agent - https://help.servicetitan.com/docs/configure-escalation-triggers-and-actions-for-voice-agent.md
- Manage job types and dispatch fees for Voice Agent calls - https://help.servicetitan.com/docs/manage-job-types-and-dispatch-fees-for-voice-agent-calls.md
- Set Up Voice Agent After-Hours Booking (Without Dispatch Pro) - https://help.servicetitan.com/docs/voice-agent-after-hours-technician-booking.md
- Set up Webchat in Virtual Agent - https://help.servicetitan.com/docs/set-up-webchat-in-virtual-agent.md
- Recover unsold estimates automatically with your Virtual Agent - https://help.servicetitan.com/docs/recover-unsold-estimates-automatically-with-your-virtual-agent.md
- Fill schedule gaps with Appointment Move Up - https://help.servicetitan.com/docs/fill-schedule-gaps-with-appointment-move-up.md
- Free up overbooked days with Appointment Move Down - https://help.servicetitan.com/docs/free-up-overbooked-days-with-appointment-move-down.md
- Follow up on unbooked Voice Agent calls with Rehash - https://help.servicetitan.com/docs/follow-up-on-unbooked-voice-agent-calls-with-rehash.md
- Outbound virtual agents overview in ServiceTitan Max - https://help.servicetitan.com/docs/outbound-virtual-agents-overview-in-servicetitan-max.md
- Set up and launch outbound agent campaigns - https://help.servicetitan.com/docs/set-up-and-launch-outbound-agent-campaigns-in-growth-ai.md
- Outbound Virtual Agents Reporting and ROI Measurement Guide - https://help.servicetitan.com/docs/outbound-virtual-agents-reporting-and-roi-measurement-guide.md
- Titan Intelligence Overview - https://help.servicetitan.com/docs/titan-intelligence-overview.md
- Titan Intelligence data preferences - https://help.servicetitan.com/docs/titan-intelligence-data-preferences.md
- Automatically generate invoice summary using Titan Intelligence - https://help.servicetitan.com/docs/automatically-generate-invoice-summary-using-ti.md
- Automatically generate invoice email using Titan Intelligence - https://help.servicetitan.com/docs/automatically-generate-invoice-email-using-ti.md
- Monitor call performance with Voice Intelligence - https://help.servicetitan.com/docs/monitor-call-performance-with-voice-intelligence-in-servicetitan.md
- Set up custom scorecards, components, and rules in Voice Intelligence - https://help.servicetitan.com/docs/how-to-set-up-custom-scorecards-voice-intelligence-md.md
- Use Coaching Hub in Voice Intelligence - https://help.servicetitan.com/docs/use-coaching-hub-in-voice-intelligence.md
- An introduction to ServiceTitan Max - https://help.servicetitan.com/docs/an-introduction-to-servicetitan-max-what-it-is-and-why-it-matters.md
- ServiceTitan Max 90-Day ROI Review Template and Benchmark Guide - https://help.servicetitan.com/docs/servicetitan-max-90-day-roi-review-template-and-benchmark-guide.md
- ST-82 Residential Service and Replacement Release Notes - https://help.servicetitan.com/release-hub/docs/st-82-residential-service-and-replacement-release-notes.md
- Not read but useful: Voice Agent objection handling playbook (https://help.servicetitan.com/docs/voice-agent-objection-handling-playbook.md); Voice Agent task type setup (https://help.servicetitan.com/docs/set-up-voice-agent-task-types-and-task-creation-in-servicetitan.md); Adjust Dispatch Pro Voice Agent Settings (https://help.servicetitan.com/docs/adjust-dispatch-pro-voice-agent-settings.md)

## Sources
- Z5DMQFH8PVs | 2026-11-12 | ServiceTitan Max: scaling with AI virtual agents (Ep. 113)
- q9lFQyLk5sg | 2026-01-29 | What the AI virtual agent can deliver (Ep. 73)
- araZMYyoND8 | 2026-11-19 | AI adoption with ADCAP, virtual agent and Dispatch Pro (Ep. 114)
- DFYCOnzDyh4 | 2026-10-15 | Virtual agents: simplify before you scale (Ep. 110)
- aGWZXlm9ptk | 2026-10-15 | Virtual agents best practices clip
- 1NgeJfGfVlo | 2026-04-15 | Voice agent live in 30 minutes clip
- x7r19AljD0o | 2025-09-29 | Atlas AI keynote, Pantheon 2025
- 6h6hQyaEBNw | 2026-06-25 | Atlas and Marketing Pro (Ep. 94)
- uo41aMA9zag | 2026-04-09 | AI readiness (Ep. 83)
- fWb2Mj6-6lI | 2026-08-06 | Never miss a call, AI voice agent (Ep. 100)
- ZvQ3419bpCA | 2026-08-27 | 186% booked revenue with voice agents (Ep. 103)
- VN8QEop3xXg | 2026-05-14 | Three people handle calls with AI voice agent (Ep. 88)
- cx46Q2ytXLk | 2026-06-18 | Adaptive capacity unlocks virtual agents (Ep. 93)
- WkE08NQoMGw | 2026-09-23 | Release 81 notes overview
- z3zdmIzWmoA | 2026-03-26 | Release 77 notes overview
- xsi1AAMZJVI | 2026-01-08 | Release 76 notes overview
- DteqQDeHzTA | 2025-08-22 | 24/7 support with AI virtual agents, Summer 2025
- eBkqaGUyF0Y | 2026-11-11 | Is your AI virtual agent set and forget
- nn9NYXGr9NI | 2026-11-12 | Try to break your AI agent first
- GJSUrVosyQs | 2026-08-27 | Test a voice agent before a live call
- 0VrRqMe7eGg | 2026-11-12 | Make your AI agent sound like your team
- RfbVl4uRxAU | 2026-07-24 | Get your data ready before busy season
- EI9Ku_z9GcI | 2026-08-07 | Reschedules and waitlists
- O0mg0vawV_M | 2026-02-16 | 90% booking rates claim
- Eiq-ktNCmD4 | 2026-01-21 | 23% of jobs booked by voice agent
- MG0teCGVvj8 | 2026-01-23 | Confirm and reschedule features
- sMAZsWxGqdY | 2025-10-17 | Introducing AI virtual agent
- B4iV8s8dxGc | 2026-09-17 | Door company agent books 70%
- 2tlcmO2Ayag | 2026-06-23 | 470 appointments in 3 days
- C3nYs0EkQU4 | 2026-10-27 | Pantheon 2026 agentic AI customer story
- cbA2tQxCNkI | 2026-02-20 | AI-only branch
- HimWZAmwczo | 2026-11-06 | Dispatch automated in a week with Max
- yepCMOYoPok | 2026-09-20 | What 15 minutes with Atlas gets you
- Fg8SCDwoF6Q | 2026-05-18 | Five campaigns Atlas runs
- GWdhpmL0O3E | 2026-11-22 | Ask Atlas your hardest question
- UEa3Vw8mWsk | 2025-10-27 | Atlas in mobile, Fall 2025
- xX5Uqy_iN9g | 2025-10-31 | Field Pro Advanced mobile AI, Fall 2025
- Cek08miiKT0 | 2026-02-04 | Field Pro AI troubleshooting
- HnotRZbjP0c | 2025-08-21 | Field assistant, Summer 2025
- wZHscwbGkrg | 2025-05-27 | FieldAssist, Spring 2025
- BZg3iN_2RoM | 2026-09-19 | Voice summaries between CSRs and techs
- f7KWEqbGGLk | 2025-10-09 | The new Field Mobile App (estimate enhance, invoice summaries)
- Mot6AO6VfYw | 2023-10-05 | Release 67 overview
- ZTVZWwrtRFw | 2024-01-10 | Release 68 overview
- Q_vKLt9FHv8 | 2026-10-16 | Pantheon 2026 agentic operating system keynote
- wW67M0sWNxg | 2026-10-16 | Pantheon 2026 opening keynote
- P0N-duMqcLI | 2026-10-08 | Max is trades-native AI
- 4wlJE0z67Jk | 2026-11-21 | What Max means for your team
- K6ic9wO3TDw | 2026-03-17 | AI operating system (Ep. 268)
- 1VFx1r4HhfM | 2026-04-07 | Just Start AI (Ep. 271)
- 7--CEvdhuDc | 2026-11-20 | Getting dispatchers to trust AI
- hztGzFWGJIE | 2026-02-13 | Turning AI resistance into revenue
- TWj8ugaIca4 | 2026-04-11 | 35% of contractors have not tried AI

## Max package, as the sources describe it
(Placed here for reference; see also "Variants by business type".)
- **What it is:** a new experience with a native AI layer on ServiceTitan's foundation, not a relabelled bundle; capabilities span marketing, booking and lead recovery, contact center, scheduling, dispatching, field execution, pricing and estimates, fleet and a unified workspace (Command Center). [D]
- **Pantheon 2025 description:** the Pro products plus more success-manager time, a re-implementation and a named executive sponsor; one price per technician across products was promised, with figures not yet set. [V:x7r19AljD0o]
- **Pantheon 2026 description:** all roughly 30 agents, all Pro products and a dedicated Max specialist; about 700 locations on Max by fiscal year end was the company's expectation. [V:wW67M0sWNxg]
- **Telecom:** Contact Center Pro is the recommended path; new customers get the full capability; existing customers may keep Basic Phones or Phones Pro. [D]
- **Reported experience:** an owner said Max reduced total cost via a voice-agent discount and attribution from Marketing Pro; another had to turn on Adaptive Capacity to enable Pro products. [V:ZvQ3419bpCA][V:araZMYyoND8]
- **Follow-through:** Max customers get a 90-day ROI review with your Pro Product Specialist. [D]

## Unverified or conflicting items
1. **Atlas availability:** the Atlas home article says Atlas is Core and available to all customers, yet a 2026 podcast says to ask your CSM to turn it on, and the same home article lists Atlas in Marketing Pro as Private Preview while the Marketing Pro with Atlas article (updated December 2026) only says it needs Marketing Pro v2. Ask your CSM what your account has.
2. **"Field AI" and "Demand AI":** these exact labels do not appear in any source I read. The sources describe Max by capability, and a December 2026 release note mentions "Max and Demand companies" without defining Demand.
3. **Voice agent availability and cost:** one setup article says Early Access for specific accounts; another says no separate opt-in; videos describe self-serve activation and a free first month in early 2026. The $2.75-per-call starting price and trial dates (January 2026) are dated and not confirmed by any help article.
4. **After-hours technician notification:** the article says an email notification; a podcast says the agent calls the on-call technician and texts about 60 seconds later. Check your screen.
5. **Estimate "Enhance with TI" and Atlas persona rollout:** estimate enhance and AI auto proposals rest on video sources only; I found no help article. Atlas personas and several Atlas items are Private Preview and may differ on your account.
6. **Convert, Hold & Parts-Arrival Reschedule** is "coming soon"; Move Down, custom scorecards and Coaching Hub are Private Preview; web chat is Early Access.
7. **Coaching Hub tab name:** the article says both Personal View and Individual View.
8. **Missing from sources:** no Titan Intelligence article for estimates, no help article on Voice Agent fraud or spam handling beyond IVR advice, and no verified Max price.
9. Keynote items (rebuilt Atlas, Max agents for commercial and roofing, a marketplace for homeowners' AI agents) are roadmap and company claims.
