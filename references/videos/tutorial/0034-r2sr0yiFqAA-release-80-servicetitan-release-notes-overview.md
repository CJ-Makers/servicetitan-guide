# Release #80 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=r2sr0yiFqAA
- **Uploaded:** 2026-08-31 (covers the mid-August 2026 release) · **Length:** 31:45 · **Views:** 2,740
- **Category:** Tutorial (release notes) · **Rank:** #34 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "the blue collar nerd" (ServiceTitan)
- **How I watched it:** whole transcript (auto-captions, English); the release notes are narrated in full, so I did not review frames.
- **Source document:** the official release notes at help.servicetitan.com (release-hub, "st-release-notes"), linked in the video description.

## Summary

A narrated tour of Release #80. Biggest items: **margin enforcement can now actually block under-margin sales** (with a warning tier and rules per role, business unit and job type), **equipment systems, physical locations and service areas** (plus the field-app side with GPS pins), **Findings goes generally available**, **Wells Fargo prequalification with automatic second look** in online estimates, **multiple merchant IDs** per business unit, and a block of **virtual agent** upgrades (parts follow-up, Marketing Pro replies, SMS after automated texts, voice calls to on-call technicians, speed-to-lead voice escalation). Voice Intelligence is announced for Core in an upcoming release with a permissions warning.

## What to take from it

- **Customer portal (0:50 to 2:37), new portal only:** mark individual job attachments and completed forms as **customer-facing** (job, History, "mark items as customer-facing," checklist, accept; eyeball icon shows what is visible). Nothing is shared automatically. **Needs enabling via support or your CSM.** Useful for rebates, insurance claims and records.
- **Dispatch (new dispatch board only; 2:43 to 6:16):**
  - Hover an **activity line** to highlight its job or event (and the reverse).
  - Setting "display status" renamed **technician status details**.
  - **Appointment reminders can use the job location's time zone** (Settings, Communications, Customer Notifications, Reminder Notifications; needs the new notifications experience). Fixes wrong arrival times for branches in other time zones.
  - **Weekly board** gets the technician hover card and shortcut sidebar; the clock-in/out modal now shows **whose** time you are editing; right-click a job bubble for **Arrive technician** and **Mark as done**.
- **Estimates, margin control (6:16 to 8:35):** two global numbers: a **hard minimum** that blocks the sale and a **warning threshold** that must be higher. **Custom rules** per role, business unit, job type or any combination, each with its own minimum and warning or "no limit" (for example insurance work). Rules run in the office and in the mobile app, **saved on device so they work offline**. Path: Settings, Estimates, Estimate Revenue Protection, Estimate Margin Control, Margin Percent tab. New employee permission: **edit margin thresholds**.
- **Equipment systems, locations, areas (8:42 to 10:56):** group equipment into a **system** (parent-child), assign **physical location** (where the unit sits) and **service areas** (what it serves; up to five levels deep per service location, shared across all equipment at that location). Systems carry service areas only. Manage areas from the equipment drawer, equipment landing screen or systems screen; filter by location or area, including in the attach-equipment drawer when booking. **Tip: agree on naming conventions first** because areas are shared (avoid "mech room / mechanical room / mech room one").
- **Findings, GA (10:56 to 12:30):** a finding is its own record (name, urgency, recommended solution, notes, photos) attached to **equipment and locations, not the job**, so it survives job closure. Office sees a **findings dashboard** under Follow-Ups and Findings; from a finding you can create an estimate, book a job, add to an existing job or archive. Links to equipment, estimates and agreements show which recommendations became work. **Needs enabling; technicians need the newer Field mobile app.**
- **Field mobile app (12:30 to 13:50):** techs can create and assign physical locations and service areas, filter equipment systems, **drop a GPS pin on a satellite map** for outdoor units (example: each rooftop unit) and mark attachments (panel door label, floor plan, drawings) as **location attachments**. New permission "enable editing equipment physical locations and service areas" is **off by default** for all existing technician roles.
- **Financing (13:50 to 17:03; Wells Fargo and Synchrony):**
  - Up to **three merchant IDs per business unit** with names, a primary (the rate sheet that shows first), business unit assignments and exclusions; rate sheets show as tabs in the field app. GA and on by default.
  - **"See if you pre-qualify"** in the online estimates portal (soft pull) for Wells Fargo, plus **automatic second look** to your second-look provider if declined, reusing the entered data. Setup: Settings, Integrations, Financing, Settings tab, Presentation: allow customers to apply through online estimates; pick Wells Fargo; select a second-look provider. **Only for estimates sent by email that include the online estimate link.**
- **MFA (17:11 to 17:49):** CSV export of MFA status for admins; **15-minute countdown banner** before sign-out instead of immediate sign-out.
- **Announcement: Voice Intelligence coming to Core (17:49 to 19:27):** graded call scorecards (purpose, bookable, objections, outcome with transcript quotes), new **Call Analysis** and **Insights** screens under Calls. **Permissions warning:** download call recording, view transcript and download transcript are moving into Core settings and become the source of truth; if you use Contact Center Pro or Max today, **review role permissions before that release** or staff may lose access.
- **Virtual agent (19:27 to 26:18):**
  - **Parts follow-up (needs SMS agent, voice agent and adaptive capacity):** when a special-order part arrives (trigger: a job tag, or a Dispatch Pro console rule) the agent texts the homeowner and books the follow-up with the same job type and duration.
  - **Reply to Marketing Pro campaign texts:** recognizes registered campaign numbers, checks availability, books, tags replies by campaign category (missed calls, aging equipment, recurring services) and shows both sides in **AI Concierge, Interactions**.
  - **SMS agent after automated texts:** it now judges whether your last message was human or automated, so a customer replying to an appointment reminder gets an answer instead of silence.
  - **Voice call to on-call technician:** after-hours **standard** jobs booked by the voice agent (not emergencies, not business hours, not Spanish calls, not manual or IVR-routed calls) trigger an outbound call plus text with date, time, address and job type, retried once, informational only. Enable "notify on call technician" in Dispatch Pro (auto mode) or "assign on call technician" and "notify on call technician" in Agent Studio; off by default. Check technician mobile numbers, business units and shifts first.
  - **Speed-to-lead voice escalation:** if a lead does not answer the first text within your window, the AI voice agent calls and can book using adaptive capacity. Settings, Phones, Voice Agent Settings. Review persona transcript, skills, job types and dispatch fees first because it now talks to strangers without a text buffer.
- **Contact Center Pro network test (26:18 to 27:37):** profile icon, make a test call, start network test (about 30 seconds, status unavailable during it); returns good/fair/poor with packet loss, jitter, latency and MOS; poor keeps you unavailable. Permission **run network test** is off by default (Enterprise Hub, User Management, Roles).
- **Early Access items skipped (27:46):** mostly Pro products, CRM and Enterprise Hub; see the document.
- **Lightning round (28:19 to 31:02):** QuickBooks Online exports carry payment terms; new permission **allow job duration adjustment** (adaptive capacity availability screen); **send email from your own domain** (self-serve DNS verification); better equipment drawer with filters and select-all; equipment audit trail filters; setting to stop price book item images saving as estimate attachments; choose which office roles get the **mobile command center**; rebuilt purchase order screen and an **inventory valuation snapshot** report for past dates (non-serialized items); membership sale and renewal invoices show the real membership name.

## Timestamped walkthrough

- **0:50 Customer portal attachments.**
- **2:43 Dispatch board improvements (daily and weekly).**
- **6:16 Estimate margin rules that block sales.**
- **8:42 Equipment systems, locations, areas.**
- **10:56 Findings generally available.**
- **12:30 Field app locations and GPS pins.**
- **13:50 Financing: multiple merchant IDs; Wells Fargo prequal.**
- **17:11 MFA updates.**
- **17:49 Voice Intelligence announcement.**
- **19:27 Virtual agent features (five).**
- **26:18 Contact Center Pro network test.**
- **28:19 Lightning round.**

## Numbers (speaker's)

- Up to 3 merchant IDs per business unit; service areas up to 5 levels; MFA countdown 15 minutes; network test about 30 seconds; voice agent retries on-call call once.

## Tools and features mentioned

New customer portal, dispatch board (daily and weekly), notifications experience, estimate margin control and revenue protection, equipment systems and areas, Findings, Field mobile app, Wells Fargo and Synchrony financing, online estimates, MFA, Voice Intelligence, Contact Center Pro, virtual agents (SMS, voice, parts follow-up, speed to lead), Marketing Pro, AI Concierge, Dispatch Pro, Agent Studio, adaptive capacity, QuickBooks Online, communication hub, inventory, memberships.

## Action checklist

1. Request customer-portal attachments, Findings and any other flagged items from support or your CSM.
2. Set margin minimums and warning thresholds; add rules per role, business unit and job type (no limit for insurance).
3. Agree on equipment area naming before staff build locations; grant the field permission only to trusted roles.
4. Pre-qualification: enable online estimates for Wells Fargo, select a second-look provider, and use the email estimate template with the link.
5. Audit Contact Center Pro call recording and transcript permissions before Voice Intelligence reaches Core.
6. Before turning on voice escalation, review persona, skills, job types, fees and adaptive capacity.
7. Check technician mobile numbers and shifts before enabling on-call voice notifications.

## Caveats

- Features and menu paths are as described in August 2026; many require account enablement.
- Narrated release notes, not a demo; very little is shown beyond the document.
- Several features apply only to the new dispatch board, new customer portal, new Field mobile app, or Wells Fargo and Synchrony.
- Voice Intelligence is an announcement, not shipped in this release.

## Topic tags

release-notes, margin-control, equipment-systems, findings, financing, wells-fargo, virtual-agent, speed-to-lead, dispatch-board, mfa, voice-intelligence, field-mobile-app, customer-portal

## Value rating

**4 / 5.** A dense, accurate rundown of one release with setup paths and permission gotchas; value fades as releases age, and the official document covers the same ground.
