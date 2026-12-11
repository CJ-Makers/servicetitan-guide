# Release #83 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=rUTlUMUFJa8
- **Uploaded:** 2026-11-25 · **Length:** 23:57 · **Views:** 672
- **Category:** Release notes walkthrough (estimates, commercial NTE limits, field mobile app, Field Pro, Contact Center Pro, Virtual Agents, Marketing Pro, Voice Intelligence, dispatch and accounting fixes) · **Rank:** #95 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd""; the channel's own episode title spells it (name omitted)), presenting the written release notes with slides
- **How I watched it:** whole transcript (auto-captions, English) plus one contact sheet of two slides (an NTE exceeded banner on a job, and the Meta link-account dialog). The rest is talking head with slides, so settings paths come from narration.
- **Age warning:** The newest release in this batch (November 2026). Several items are "ask support or your CSM to enable" and several Contact Center Pro items are on a separate release schedule, so your account may already have or not yet have them.

## Summary

A dense rundown of Release #83. Highlights: **lock the price on sold estimates** (closes the variation-swap loophole); **commercial Not-to-Exceed (NTE) limits** with work order status, alerts at 75, 90 and 100% and technician increase requests in the **Field Mobile App 26.0**; **gross margin on estimates** for technicians (permission-based, hidden until tapped); **requisitions and price book barcode scanning** in the new mobile app; richer **Field Pro pre-job briefs**; many **Contact Center Pro** booking-flow upgrades (**question steps**, campaign-triggered scripts, all steps editable, voicemail transcripts, Poly desk phones); **Virtual Agent** appointment move down, **rehash** text follow-ups after unbooked calls, and book or hold installs after estimate approval; **Marketing Pro** segments built with Atlas, summarized filters, and an email deliverability check; **Meta conversion controls**; and **Voice Intelligence Coaching Hub** with call analytics export.

## What to take from it

- **Lock in the price on sold estimates (0:17 to 2:14):**
  - Changing a sold estimate normally means unselling it; if it has been signed, you must **duplicate it, delete the original and sell the copy**. This note focuses on loopholes that let a customer be charged a different price than the one signed.
  - The biggest loophole: **swapping a variation** on a configurable service pulled that variation's current price from the price book and silently changed the signed estimate (for example a different shingle color).
  - With the new setting on, **nobody can add, delete or reprice line items on a sold estimate regardless of permissions**, including imports and integrations. Name, summary and business unit remain editable. A variation swap now shows a dialog with the **old and new price**; choose **keep the signed price, update, or cancel**.
- **Visit templates on service agreement templates (2:14 to 2:45, commercial):** **Settings, Operations, Service agreement templates**, open a template and pick one or more active **visit templates**; every agreement created from it starts with those visits in the scope of work.
- **Not-to-Exceed limits (2:45 to 4:25, commercial):**
  - Relevant if you receive work orders from a CMMS such as ServiceChannel or Corrigo. Previously the NTE was typed in plain text, so nothing stopped an overrun and invoices got rejected.
  - Now **NTE is a real work order field**: set the limit and **external escalation contacts** at creation, or auto-fill from defaults on the **location and customer**; set defaults by hand, in bulk on the new **Not to exceed settings** page (**Settings, Operations**), or by **CSV import**.
  - The work order shows an **NTE status card** (limit, percent used, current spend); the office is notified at **75, 90 and 100%**. When a technician requests more room, a banner appears; **review, approve a new limit or deny with a reason** (recorded). Dispatchers see the limit on the **dispatch board**.
  - A company admin must **ask support or the CSM to turn it on**. Three new permissions: **view NTE, edit NTE, view NTE settings**; edit NTE is on by default for roles that have edit job.
- **Field Mobile App notes (4:25 to 7:52):** require the latest app, **version 26.0**, rolling out shortly after the release.
  - **NTE in the app:** a limit card on the job tab, push notifications at **75, 90, 99 and 100%**, and a persistent banner. **Request increase** takes a reason, an amount or hours and materials, and a memo; the status shows **review pending**. At the limit the technician chooses **request increase, continue past the limit, or continue with job closure**, and each choice is logged.
  - **Gross margin on estimates:** new technician permission **display gross margin for estimates** (**off by default**); a **gross margin row on estimate details is hidden until tapped** (so customers do not see it); the below-margin banner shows current and target percentages; works with or without sales margin control; recalculates live; **needs an internet connection**.
  - **Requisitions and barcode scanning** (purchasing module): a **requested items card** on the job invoice lets technicians list materials and equipment with quantities (also startable from a sold estimate); the office fills it from stock or orders from a vendor. **Price book barcode scanning** now matches your assigned barcodes (before, the new app searched names and often found nothing) and **matches locally, so no internet is needed**.
- **Field Pro smarter pre-job briefs (7:52 to 8:59):** the audio brief now adds **equipment on site and history, invoice history, estimates, pinned notes (such as a gate code), specific memberships, property details and pending financing pre-approvals**; it is context-aware, skips empty sections, and uses a cleaner voice. Admins pick sources at **Settings, Field Pro, Pre-job brief** (some always on; some like lifetime spend are configurable).
- **Contact Center Pro (8:59 to 14:38):** releases on its own schedule; several items depend on the **new guided booking flow**.
  - **Create a homeowner outside a call or text:** in the inbox with nothing open, search and click **Create new** (upper right); multi-company users pick the company, and the flyout shows the **company name** (train CSRs to check it).
  - **Context panel:** each active membership's type, dates and payment cadence; **do-not-service and inactive badges**; **five recent jobs** (was three).
  - **Question steps (his favorite):** admins add questions to guided booking (for example home or business, plumbing or electrical); **up to three questions by default with up to ten answers each**; answers **fill or narrow business unit, job type and tags**; zones can have their own answers; the **location step must come before job type and business unit**.
  - **Booking order and campaign scripts:** in **Settings, Job booking**, drag job type, business unit and priority into your asking order; **custom steps can now trigger from a marketing campaign** (only when it auto-fills from the dialed tracking number; campaigns without a tracking number never trigger); the campaign field shows its source and warns before change; the guided flow preselects your default campaign.
  - **All steps editable at once** (Settings, Job booking, agent step navigation): every step stays open and **Book job** saves everything; recurring service events tied to a suspended membership show a **membership suspended** chip and banner (no block).
  - **Voicemail transcripts:** under **Urgent follow-ups, Voicemails**, the transcript sits under the recording; voicemail emails include transcripts and the recording **only if every recipient has permission to view transcripts and listen to recordings** (the view transcript permission is not on by default for any role).
  - **Poly desk phones:** ServiceTitan can set up a **Poly Edge E300, E400 or E500** per person; it rings for queue calls, direct calls and transfers alongside their other devices, and calls are logged. It is basic: the screen shows only the caller's number, you dial a 10-digit number, **no call classification, directory or speed dial**, and CSRs still need a computer to go available.
- **Virtual Agents (14:38 to 17:22):**
  - **Appointment move down** (the opposite of move up): an admin picks job tags with rules (**soonest after the current appointment, later the same day, or no sooner than N days**); the dispatcher applies a tag from the job flyout and ServiceTitan texts homeowners (following quiet hours) with the soonest later time that fits and updates the booking on a yes. **Declines and no replies send no alert**, so check the integration record.
  - **Rehash:** **Virtual agents, Workflows, create a rehash campaign** (pick the virtual agent, tracking number, which unbooked situations, and the wait time, **as short as 1 minute**); the caller gets a text that continues the conversation, skips already-booked callers, asks only for what is missing, offers open times, and your team can take over. A **respect quiet hours** toggle exists for the first text (**off by default**). Requires virtual agents with **both SMS and voice agent**; nothing sends until you turn the campaign on.
  - **Book or hold installs after estimate approval:** the virtual agent follow-up on unsold estimates (announced in Release #81) is now available to every account with virtual agents. New post-approval actions: **Convert and book** (creates the install job and books a time on or after your minimum wait) or **Convert, hold and parts arrival reschedule** (creates the job with a placeholder appointment and **no homeowner notification**; a parts arrival campaign moves the same appointment to the real time). Each option covers a whole campaign, so **use separate campaigns for installs that do and do not wait on parts**.
- **Marketing Pro (17:22 to 19:36):**
  - **Build segments with Atlas:** **Marketing, Audiences, Retention segments, Create with Atlas**; describe the audience in plain English; Atlas builds the filters beside the chat, states its assumptions and shows estimated reach. **Not on by default**: an admin asks support or the CSM.
  - **Summarize across filters:** previously a segment included anyone with any one matching record (so renewal reminders hit people who had already renewed, and some deleted old records as a workaround). On an "attributes about something" filter turn on **summarize**, choose a record type such as membership, compute **end date, latest, per membership name**, then include customers within the next 30 days.
  - **Email deliverability check:** in the campaign builder click **Run check**; Atlas checks sending domain, audience health, subject line, preheader, body and send time; issues come with previewable quick fixes; **blockers (such as an unauthenticated sending domain) must be fixed**, warnings are optional, and **Schedule campaign unlocks once the check has run**.
  - **Meta conversion controls:** when linking a Meta ad account (**Settings, Integrations, Marketing integrations, Meta ads**), choose the **pixel or data set** for conversions, review how job events map to Meta events, and pick a **data sharing option per ad account**, including **click ID only** (no contact details sent). The frame shows the link-account dialog with the pixel drop-down.
- **Voice Intelligence (20:08 to 21:54):** permissions now live only in ServiceTitan **Settings, Role permissions** (the move announced in the last two releases is complete). **Export and schedule call analytics:** **Enterprise Hub, Rollup reporting, Voice intelligence call analytics report** (one row per analyzed call with classification, outcome, full scorecard, reviewer and review date). **Coaching Hub** (ask support or the CSM): a **leaderboard** tab (rank CSRs by average score or booking rate with calls, bookable calls, booking rate and average score) and an **individual** tab (numbers versus last period, **AI-generated summary** of strengths and focus areas, scorecard results by section, coaching opportunities with example calls). New permissions are **all off by default** (including view CSR leaderboard and view own performance only); summaries need **at least 10 analyzed calls** in the date range.
- **Rapid-fire (21:54 to 23:21):** revamped **skill settings** now on for every account (**Settings, Operations, Skills**); new dispatch board preferences for **job bubble fields, status colors and centering on current time** (admins can set defaults), **clock in and out markers** on technician timelines and a filter for **technicians with a scheduled shift**; **republish statement templates** (bill-to address prints on separate lines that fit window envelopes); payment screens show **current account instead of GL account**; estimate **contract link expiration** can be removed, defaulted and limited by role; service agreement templates get a **display name and a saved benefits summary**; mobile techs see **total hours** on invoices and estimates and scheduled **project work** on home and calendar; CRM opportunities move to **follow up** after an estimate email and leads get an **age** column; the virtual agent can **book a return visit to the original job** when a caller says a problem came back (proper recalls).

## Timestamped walkthrough

- **0:17 Estimates: lock sold estimate price.**
- **2:14 Service agreement visit templates.**
- **2:45 NTE limits (work orders).**
- **4:25 Field Mobile App: NTE, gross margin, requisitions, barcode scanning.**
- **7:52 Field Pro pre-job briefs.**
- **8:59 Contact Center Pro (create homeowner, panel, question steps, booking flow, voicemail transcripts, Poly phones).**
- **14:38 Virtual Agents (move down, rehash, installs after approval).**
- **17:22 Marketing Pro (Atlas segments, summarize, deliverability, Meta).**
- **20:08 Voice Intelligence (permissions, export, Coaching Hub).**
- **21:54 Rapid-fire enhancements.**

## Numbers (speaker's)

- NTE alerts: office at 75, 90 and 100%; technician push at 75, 90, 99 and 100%.
- Question steps: three questions by default, ten answers each; context panel: five recent jobs.
- Rehash wait as short as 1 minute; Coaching Hub summaries need at least 10 analyzed calls.
- Field Mobile App version 26.0; Poly Edge E300, E400, E500.

## Tools and features mentioned

Estimates lock (sold estimate price), configurable services and variations, service agreement templates and visit templates, work order NTE (settings page, CSV import, status card, permissions), Field Mobile App 26.0 (NTE card, gross margin, requisitions, barcode scanning), Field Pro pre-job brief, Contact Center Pro (guided booking flow, question steps, marketing campaign triggers, voicemail transcripts, Poly phones), Virtual Agents (move down, rehash, convert and book, hold with parts arrival), Marketing Pro (Atlas segments, summarize filters, deliverability check, Meta conversions), Voice Intelligence (call analytics, Coaching Hub), dispatch skills, statement templates, CRM.

## Action checklist

1. Turn on the sold estimate price lock if you ever swap variations after signing.
2. Commercial shops on CMMS work orders: ask support or your CSM to enable NTE and set location and customer defaults.
3. Update the Field Mobile App to 26.0 and decide which roles get gross margin visibility.
4. Review Contact Center Pro booking: add question steps, reorder steps and campaign scripts, and check permission for voicemail transcripts.
5. Configure appointment move down and rehash campaigns; use separate campaigns for installs waiting on parts.
6. Run the email deliverability check before scheduling campaigns; use summarize in renewal segments.
7. Enable the Coaching Hub and permissions if you run Voice Intelligence.
8. Republish statement templates.

## Caveats

- Several features need support or CSM enablement; some are early or on separate schedules.
- Captions garble the presenter's name; only two slides appear in the frames, so paths come from narration.
- A few statements are "as of now" (for example Poly phones are basic).
- The Release #81 reference is to the unsold estimate follow-up feature; see that write-up.

## Topic tags

release-notes, release-83, sold-estimates, price-lock, nte, work-orders, commercial, field-mobile-app, gross-margin, requisitions, barcode-scanning, field-pro, pre-job-brief, contact-center-pro, question-steps, guided-booking, voicemail-transcripts, poly-desk-phones, virtual-agent, appointment-move-down, rehash, installs, marketing-pro, atlas, deliverability, meta-ads, voice-intelligence, coaching-hub, 2026

## Value rating

**4 / 5.** Very detailed release rundown with settings paths, defaults and caveats; time-sensitive and heavy on items needing enablement.
