# Release #81 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=WkE08NQoMGw
- **Uploaded:** 2026-09-23 · **Length:** 20:20 · **Views:** 2,568
- **Category:** Release notes walkthrough (core product, Voice Agent, Dispatch Pro, Scheduling Pro, private preview Automations, many early access items) · **Rank:** #87 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd"), presenting the written release notes with slides
- **How I watched it:** whole transcript (auto-captions, English) plus one contact sheet. The sheet captured only one slide (the Voice Agent escalation settings); the rest is talking head with slides, so field names and paths come from narration.
- **Age warning:** September 2026. Many items are **private preview or early access** and may have changed or shipped since; use the written notes (https://help.servicetitan.com/release-hub/docs/st-release-notes) as the source of truth.

## Summary

A fast tour of Release #81. **Core:** project **transaction locking** is generally available with two separate toggles and clearer blocking messages; four new **service agreement permissions**. **Voice Agent:** per-trigger **escalate or take a message** actions (with new emergency triggers and custom triggers), **task types and routing**, **can book / can reschedule / can cancel** toggles per job type, and a custom opening message for inbound SMS. **Pro products:** **Dispatch Pro work stream enforcement** and **Google Local Services Ads message leads** syncing into Scheduling Pro. **Private preview:** a native **Automations** screen. **Early access:** virtual agent recovering unsold estimates, appointment move-up without Dispatch Pro, prescreen financing, contract builder updates, an Atlas mobile app, Contact Center Pro texting, voice intelligence scorecards, Marketing Pro demand orchestration and listing suggestions, reporting analytics and a roofing sales manager dashboard.

## What to take from it

- **Intro (0:00 to 1:13):** Pantheon is October 5 to 7; he will wear a red-and-white striped shirt, give away a cheat sheet and pins (promotion, not product content).
- **Transaction locking on projects (1:13 to 3:25), generally available:**
  - Only relevant if you use **project tracking** (mostly construction). No need to ask ServiceTitan to enable it any more.
  - Now **two independent toggles** under **Settings, Project settings, Project setup, "Lock closed projects"**: lock transactions of **completed** projects and of **canceled** projects (useful if your office uses "canceled" as a working status).
  - A blocked status change now **names the specific job, invoice or purchase order** holding it open.
  - When locked, new and editable jobs, invoices, POs, requisitions, returns, bills, timesheets, estimates and applications for payment are blocked (viewing still works). A new permission, **"edit non-financials when project is complete or canceled,"** lets someone fix the project manager or description. The way out is a status change controlled by the existing **set project to and from locked status** permissions.
  - Existing accounts keep their previous behavior; new users start with both toggles off.
- **Service agreement permissions (3:28 to 4:16):** mainly for **commercial** customers (service agreements are not residential memberships). Four new permissions in role or individual permissions: **create/edit service agreement templates, create/edit service agreements, edit service agreement status, edit visit status.** Previously access was all or nothing.
- **Voice Agent escalation (4:16 to 5:32):** each trigger now has an explicit action, **escalate call** or **take a message** (previously a checkbox whose unchecked meaning was hidden). New built-in triggers include **gas leak, fire, smoke and carbon monoxide emergency**; you can add **custom triggers** (for example a past-job complaint or a complaint about a driver). Path: **Settings, Phones, Voice agent settings, Edit next to escalation and rules.** Existing checkboxes carry over as equivalent actions. The frame shows rows such as "Calling back about a previous job: Escalate call," "Leaving a message: Take a message," and a custom rule field ("Customer mentions a warranty claim") with an action drop-down and "Add custom trigger."
- **Voice Agent tasks (5:32 to 7:07):** three layers of control. (1) Under **Skills and capabilities** choose which **call outcomes** create a task (booked, unbooked, excused, escalated). (2) On the **task types** screen, turn on types and write a description so the agent knows when to use each. (3) **Assign each task type to a person** (for example refunds to billing). **Only default task types (usually three) are on out of the box**, and calls outside enabled types create **no task and no notification**; he recommends adding a **general catch-all task type**. Tasks are created in **ServiceTitan task management**, not Task Hub or CRM tasks.
- **Reschedule and cancel toggles (7:07 to 8:04):** under **Voice agent settings, Job types and dispatch fees**, each job type has **can book, can reschedule and can cancel**. Defaults mirror prior behavior. The reschedule toggle also governs **confirming an existing appointment**; both the agent's overall capacity and the job type toggle must be on.
- **Inbound SMS opening message (8:04 to 8:39):** **AI Concierge, Agent Studio, pick the agent, Inbound SMS, opening message field**; every new conversation starts with exactly your wording.
- **Dispatch Pro work stream enforcement (8:39 to 10:18):** an administrator turns it on at **Settings, Dispatch Pro, Console settings, Work streams**. Then the work stream a dispatcher picks at the start of a shift becomes a firm boundary: the **dispatch board, jobs tray and activity center** show only business units, zones and teams in that work stream, and filter drop-downs only offer in-scope values. The prompt appears **once per shift** and stays synced across browser tabs; the separate work stream control in the Dispatch Pro console is gone. It applies to the **whole organization at once** and appears to depend on another dispatch board setting being enabled (captions garble this; check the written notes). A dispatcher with **no work stream assigned will see nothing**, so review assignments first.
- **Scheduling Pro and Google Local Services Ads (10:18 to 11:04):** in the **Google Ads integration**, after campaign mapping, open **lead sync** and turn on **local service leads for messages**. ServiceTitan creates the record and sends an **automatic first reply that you write**; with Virtual Agent or ServiceTitan MAX, **speed to lead** can continue to booking.
- **Private preview, Automations (11:04 to 12:38):** a new **Automation** entry in the main navigation with a **catalog of templates** that explain the trigger, conditions and action in plain language; installing copies a template **switched off**; fields tied to your data (roles, business units) can auto-fill; **run history** shows each run, trigger, success or failure and drill-in for failures. Access is by invitation through your CSM; he compares it with Zapier-style automations.
- **Early access (12:38 onward, anyone can opt in):**
  - **Virtual Agent unsold estimates** (12:56): follows up by text in a two-way conversation, answers from the estimate on file and sends a secure approval link; it runs separately from Marketing Pro's unsold estimate campaign, so do not run both.
  - **Appointment move up without Dispatch Pro** (13:22): job tags mapped to windows (earlier, same day, no sooner than N days); tag a job from the board and ServiceTitan texts the customer about earlier openings and books on a yes; the tag stays on the job.
  - **Prescreen financing** (14:01): a background prescreen of existing homeowners (first name, last name, address) through GreenSky or Synchrony; a banner appears in the mobile app and customer portal for a firm pre-approved offer; offers **expire after 30 days**; a pre-approval is a firm offer of credit, **not a completed application**; **US only**.
  - **Contract Builder** (14:35, for roofing and exteriors, itself early access): one-tap **price book discounts** across estimates in a contract; **resend for signature** from the mobile app (preselects unsigned signers); email the signed contract and download the PDF.
  - **Atlas mobile app** (15:11): a dedicated app for ServiceTitan's AI assistant; today focused on business performance questions (for example which business unit is behind on revenue).
  - **Contact Center Pro messages** (15:48): a texting tab beside call with customer info (recent jobs, balance, membership status), booking from the same screen, shared read state, conversation auto-reopens when the customer replies.
  - **Voice intelligence custom scorecards** (16:15): grade calls against your own definition of a good call.
  - **Marketing Pro demand orchestration** (16:30): forecasts each business unit's next **2 weeks** of booking against its goal; when short, a ready-to-launch campaign appears in **Command Center** with the shortfall in job hours, audience, channels and reason. **Adaptive capacity** is required.
  - **Listing suggestions** (17:08): an **improvements** column on the location screen shows publisher-suggested changes (hours, address, category) beside current values with one-click approve or reject; there is **no notification** of new suggestions, so add it to a weekly checklist.
  - **Voice intelligence in ServiceTitan Calls** (17:33, early access for **MAX**): reviews every recorded call about **15 minutes after it ends** with a graded scorecard backed by transcript quotes and an insights screen; booking numbers no longer depend on what a CSR logs. Recording and transcript permissions **move into ServiceTitan Core**, and on MAX the voice intelligence booking rate **replaces the legacy booking rate in dashboards**, so numbers may look drastically better or worse.
  - **Reporting analytics** (18:28): unifies reports and dashboards, metric watch lists, Atlas questions and alerts.
  - **Roofing and exteriors sales manager dashboard** (19:07): the funnel from first appointment to sold revenue on one screen, with click-through to the jobs and estimates.
  - **CRM updates** (private preview) were skipped; see the written notes.

## Timestamped walkthrough

- **0:00 Intro and Pantheon.**
- **1:13 Lock transactions on completed and canceled projects.**
- **3:28 Service agreement permissions.**
- **4:16 Voice Agent: escalation, tasks, reschedule and cancel toggles, SMS opening message.**
- **8:39 Dispatch Pro: work stream enforcement.**
- **10:18 Scheduling Pro: Google Local Services Ads message leads.**
- **11:04 Private preview: Automations.**
- **12:38 Early access items (virtual agent, move up, financing, contracts, Atlas, Contact Center Pro, Marketing Pro, voice intelligence, reporting, roofing dashboard).**
- **19:23 CRM updates and wrap-up.**

## Numbers (speaker's)

- Four new service agreement permissions; three per-job-type voice agent toggles (book, reschedule, cancel).
- Voice intelligence review about 15 minutes after a call; prescreen offers expire after 30 days; demand orchestration forecasts the next 2 weeks.
- Pantheon: October 5 to 7.

## Tools and features mentioned

Project transaction locking, project permissions, service agreement permissions, Voice Agent (escalation actions, emergency triggers, task types, per job type toggles, inbound SMS opening message, AI Concierge Agent Studio), Dispatch Pro work streams, activity center, Scheduling Pro and Google Local Services Ads lead sync, Automations (private preview), unsold estimate recovery, appointment move up, prescreen financing (GreenSky, Synchrony), Contract Builder, Atlas mobile, Contact Center Pro messages, voice intelligence, Marketing Pro demand orchestration and Command Center, publisher listing suggestions, reporting analytics, roofing sales manager dashboard, ServiceTitan MAX.

## Action checklist

1. If you use projects, decide which lock toggles (completed, canceled) to enable and who gets the new non-financial edit permission.
2. If you use voice agent: review every escalation trigger (add custom ones), create task types plus a catch-all, assign owners, and set per job type book, reschedule and cancel toggles.
3. Before enabling Dispatch Pro work stream enforcement, make sure every dispatcher has a work stream.
4. Turn on local service leads for messages and write the automatic first reply.
5. Decide whether to opt in to early access items (and avoid double-running unsold estimate follow-up with Marketing Pro).
6. Add the listing "improvements" column to a weekly checklist if you enable it.
7. If on MAX, warn managers that booking rate will change when voice intelligence replaces the legacy rate.

## Caveats

- Many items are preview or early access and subject to change; the CRM items were not covered.
- Captions garble the presenter's name and one sentence about work stream enforcement prerequisites.
- Only one slide was captured in frames; the rest is narration.
- Cross-feature numbers are the presenter's description of release notes, not independently verified.

## Topic tags

release-notes, release-81, project-locking, service-agreements, permissions, voice-agent, escalation, task-types, ai-concierge, inbound-sms, dispatch-pro, work-streams, scheduling-pro, google-local-services-ads, automations, early-access, prescreen-financing, contract-builder, atlas, contact-center-pro, voice-intelligence, marketing-pro, demand-orchestration, reporting-analytics, roofing, 2026

## Value rating

**4 / 5.** Dense, well-organized rundown with settings paths and caveats for a large release; valuable for staying current but time-sensitive and partly preview-only.
