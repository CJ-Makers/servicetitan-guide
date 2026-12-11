# Release #82 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=BGaWU9Tg7YY
- **Uploaded:** 2026-10-27 · **Length:** 25:45 · **Views:** 1,526
- **Category:** Tutorial / release notes (ServiceTitan Release #82: chat, estimates, MFA, voice agent, Field Pro v2, voice intelligence, Field Mobile app, Ramp, early-access items) · **Rank:** #64 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "Blue Collar Nerd"; solo presenter
- **How I watched it:** whole transcript (auto-captions, English) plus one contact sheet of the cue frames. The frames show only the presenter on camera (no screen captures), so every product detail is from his narration and the uploader's chapters.
- **Age warning:** Release #82 (late October 2026). Release notes are perishable; later releases change defaults, names and permissions. Some items are marked "not out yet."

## Summary

A walk through every item in ServiceTitan's Release #82: spam screening for chat alerts, **sign now, pay the deposit later** on online estimates, **MFA now required for seven more sensitive permissions**, a stack of **voice agent** upgrades (branching follow-ups, injected messages, tags, five escalation actions, after-hours actions), **Field Pro v2** inside the Field Mobile app, three **voice intelligence** changes (job mismatch flags, rebuilt filters, permissions move), a **universal search** in the Field Mobile app, two **Ramp** fintech features (expense management and bill pay), and early items (new left navigation, Fleet Pro activity timeline, service agreement minimum spacing).

## What to take from it

- **Chat alerts spam screening (0:44):** chat alerts used to forward every inbound text to a staff member from the **business number**, including verification codes and junk; carriers screen business numbers for spam, so forwarding spam made the business look like a spammer. Now suspected spam is replaced by a generic "this message may be spam, view it in ServiceTitan" alert with the number.
- **Estimates: sign now, pay deposit later (2:27):** settings, then estimates, then estimate deposit, now offers **require deposit upon signature** (default; unchanged until an admin switches it) or **allow deposit payment later**. With "later," the homeowner signs and picks pay now or pay later and can return to the same online estimate to **pay the deposit**; ServiceTitan records it **without creating an invoice**; the office can resend a sold estimate to collect.
- **MFA required for more permissions (4:13):** seven added permissions always require MFA: **manage user sessions, manage SSO configuration, manage SSO access, access command center, manage command center recommendations, view automations page, manage automations** (plus manage single sign-on on Enterprise Hub). Users without MFA get an on-screen warning (about 15 minutes) and must set it up at next sign-in. Tip: set it up beforehand (settings, security, MFA); admins can filter the **privileged** column or export the list.
- **Voice agent: branching follow-ups (5:51):** you can add **trigger words** (storm, hail, wind, insurance claim) that send the caller to different follow-up questions (the hail caller gets asked about claims and insurance; an old-roof caller skips straight to booking). Not roofing-specific: for HVAC, a 10-plus-year-old system can branch to replacement questions.
- **Voice agent: custom message injections (7:25):** under agent settings, up to **10 value messages** (one per issue type plus a default) spoken before offering times (for example "we do upfront pricing"), and **one post-booking question** (membership or financing) with the next step on yes (escalate or take a message) or no (closing).
- **Voice agent: tags (8:18):**
  - In skills and capabilities, turn on **send tags to adaptive capacity** and choose which tags (existing job, service location, membership, customer, job type); mark each a **hard requirement** or not.
  - If no times return, it retries with hard requirements only, then goes to a live agent; booked jobs get the tags used.
  - A new tag screen lets you approve which tags it may apply and write **instructions** for each (for example apply a "replacement opportunity" tag for a 12-plus-year-old system with repeated repairs); it cannot invent tags.
  - Tips: tags must be enabled in adaptive capacity; use hard requirements sparingly; write instructions "as if training a brand new CSR."
- **Voice agent: escalation and after hours (10:16 to 11:49):** escalation triggers now have **five actions**: escalate, take a message, push back then escalate, push back then take a message, and just proceed (for example book the visit even if the caller is the owner's son). An **after-hours action** column lets one agent behave differently by time of day (default: same as business hours).
- **Field Pro v2 (11:49):** the sales call recording and coaching product now runs **inside the ServiceTitan Field Mobile app** (no separate app or sign-in). Every recording is transcribed, summarized and scored; mid-call check-in shows objections raised and what to cover next (Atlas coaching). A **manager console** shows calls to praise or coach and stale follow-ups, drafts comments, jumps to the moment, and posts to the tech's app. Also signal watch, scorecards tied to close rate and average ticket, coaching playlists and reports; admins edit **signals and recording profiles** under settings, Field Pro. The switch is **account-wide**, planned with your Pro product specialist; before it, techs need the latest app, the sign-in button (not legacy login) and the **view Field Pro** permission.
- **Voice intelligence: job creation evaluation (13:40):** it predicts the **job type, business unit and tags** for bookable calls and flags a **job mismatch** when the booked job differs (for example a no-cool booked as a tune-up). Filter to job mismatch, open the call details to see the suggestion, then **apply all** or decline; the decision is logged. Insights shows mismatch flags per CSR and acceptance. A **call playbook** screen (settings, voice intelligence, call playbooks) holds descriptions of each job type, business unit and tag (500 characters each; voice agent descriptions show up there). **Three new permissions** (view call playbook, edit call playbook, accept or reject job suggestions) are **on by default for all roles**.
- **Voice intelligence: new filters (15:53):** one shared header with date range; five quick filters (channel, is bookable, outcome, scorecard, flags); outcome replaces booking status (booked or unbooked); scores show **number plus letter** (92% A+); Contact Center Pro accounts can filter by **workflow and queue** (needs enabling). Caution: **a call data component's output type cannot be changed after saving**, and deleting it removes it from filters (take it off scorecards instead).
- **Permissions reminder (17:25):** next release the Contact Center Pro copies of voice intelligence permissions go away; ServiceTitan role permissions become the only place.
- **Field Mobile app universal search (17:54):** needs **app version 25.0** and your CSM to enable it. One search (home screen or calendar) by name, address or job number; own jobs first; open customer or location history; with permission, open jobs that are not yours and add notes, photos, forms, send the invoice or complete. **Six new permissions**, only "search and view my jobs" on by default; "project-associated job actions" renamed "take action on project-associated jobs."
- **Ramp expense management (19:41 to 21:38):** a Ramp card purchase is tagged with a job, project or PO number at the counter and the receipt is captured; the transaction arrives in ServiceTitan itemized, coded to the GL and attached to the job (expenses screen under accounts payable); unmatched items land on a **needs review** tab; batch post and export to QuickBooks Online or Desktop, Xero or Sage Intacct; appears in **job costing even while the job is open**. A vendor matching section (settings, accounting, credit card transactions) chooses vendor matching or one default expense vendor. Needs support or your CSM to enable, the add/edit expenses permission, and **training techs to enter the job number every time**.
- **Ramp bill pay (21:49):** accounting, accounts payable, bills, unpaid tab: select one vendor's bills, pay by **ACH or check**; Ramp sends the money while ServiceTitan tracks scheduled to paid; scheduled payments can be cancelled; then export to accounting. **Accounts payable must be on.**
- **Not out yet (22:51 to 25:06):** a **left navigation** of favorites with a "go to" search and a restore-defaults button (residential "calls" renamed "communications," private preview, rolling out in waves); **Fleet Pro activity timeline** (blue driving, orange idling, gray stops); **service agreement minimum spacing** (early access): set a required gap and order on a pair of visit templates (new spacing tab), later visits are pushed out, and a **minimum spacing violation** is flagged on the scope of work, follow-ups and the agreement's visits tab.

## Timestamped walkthrough

- **0:44 Chat alert spam screening.**
- **2:27 Estimates: sign now, pay later.**
- **4:13 MFA requirements.**
- **5:51 Voice agent updates (branching, messages, tags, escalation, after hours).**
- **11:49 Field Pro v2.**
- **13:40 Voice intelligence (job mismatch, filters, permissions).**
- **17:54 Field Mobile app universal search.**
- **19:41 Ramp expense management and bill pay.**
- **22:51 Not yet released: left nav, Fleet Pro timeline, minimum spacing.**

## Numbers (speaker's)

- Seven new MFA permissions; about 15 minutes of warning before forced MFA setup.
- Up to 10 voice agent value messages; five escalation actions; 500 characters per playbook description; three new voice intelligence permissions and six new Field Mobile search permissions.
- Field Mobile app version 25.0 required.

## Tools and features mentioned

Chat alerts, online estimates and deposit settings, MFA and SSO permissions, Command Center and automations, voice agent (follow-up branches, custom messages, tags, escalation, after-hours), adaptive capacity, Field Pro v2 and manager console, voice intelligence (call analysis, job mismatch, call playbooks, filters), Contact Center Pro, Field Mobile app search, Ramp (expense management, bill pay), QuickBooks, Xero, Sage Intacct, accounts payable, left navigation, Fleet Pro, service agreements.

## Action checklist

1. Decide your estimate deposit setting (require at signature or allow pay later).
2. Audit users with the seven MFA permissions and have them enable MFA beforehand.
3. Review voice agent follow-up questions for branch triggers; add value messages and a post-booking offer.
4. If you use adaptive capacity tags, enable tags for the virtual agent and write careful tag instructions.
5. Review escalation and after-hours actions for each trigger.
6. Check voice intelligence default permissions and write call playbook descriptions.
7. Plan Field Pro v2 cutover with your Pro product specialist; confirm app version, sign-in and permission.
8. If adopting Ramp, enable expense management, vendor matching and the permission; train techs to enter job numbers.

## Caveats

- Narration only (no screen frames); I cannot confirm exact menu labels beyond his description.
- Captions garble some names ("Coberg", "Zero" for Xero).
- Several items were private preview or early access at the time.
- A consultant's summary of the official release notes; defer to ServiceTitan's notes for the authoritative text.

## Topic tags

release-notes, release-82, chat-alerts, spam, estimates, deposits, mfa, security, permissions, voice-agent, virtual-agent, tags, adaptive-capacity, field-pro, voice-intelligence, job-mismatch, field-mobile-app, universal-search, ramp, bill-pay, expense-management, fleet-pro, service-agreements, navigation

## Value rating

**4 / 5.** A dense, well-organized rundown with permission and setup details; perishable because it covers one release.
