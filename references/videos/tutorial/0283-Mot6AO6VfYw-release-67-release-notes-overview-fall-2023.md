# Release # 67 | Release Notes Overview Fall 2023

- **Link:** https://www.youtube.com/watch?v=Mot6AO6VfYw
- **Uploaded:** 2023-10-05 (Fall 2023) · **Length:** 25:47 · **Views:** 5,571
- **Category:** Tutorial, ServiceTitan release notes overview (Release 67, Fall 2023) · **Rank:** #283 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd". Chapters from the uploader.
- **How I watched it:** full transcript only (triage said VISUAL-LED, a screen-share walkthrough; I could not pull frames, so click paths are as narrated).
- **Age warning:** **October 2023.** The description links a video on building estimate and proposal templates.

## Summary

Release 67 headlines: **automatic recurring bills** (ServiceTitan Payables), **AI-generated invoice emails and invoice summaries (Titan Intelligence "generative content rules"),** **improved burden cost calculation,** a **new self-service Feature Configuration screen** (replacing many back-end "feature gates"), **job booking guardrails** (blank default start date, call-linking confirmation on by default, job-summary required even with pre-populated text, past-date warning), **business units on projects,** **Reserve with Google integration,** **Fleet Pro GPS timecard verification,** **proposal template categories,** **commercial service agreements,** and **customizable plans in Titan Advisor.**

## What to take from it

- **Auto recurring bills (1:25 to 2:05).** **Settings, Recurring Bills:** daily, weekly, monthly or annual templates, with a choice of how many days ahead to create the bill; marked with a circle-arrow icon on the bills screen.
- **AI for invoice email and summaries (2:05 to 8:10).** **Settings, Invoicing, Generative Content Rules** (tabs: **invoice email** and **invoice summary**). Write a **prompt** (ServiceTitan gives examples; his: a friendly reminder if not past due, firm if 30+ days past due), review the generated summary of the prompt, choose **which fields the AI includes** (he unchecks invoice and job summary, keeps balance), **generate a test email on a real invoice,** then **Save as current prompt** and **toggle it on.** In daily use: **Email Invoice, "Generate email body"** (Titan Intelligence button) and **"Enhance with TI"** on invoice summaries (edit the prompt on the fly; his example turns terse technician notes into a professional bullet list), then **Save generated invoice summary.** Edits before sending are allowed.
- **Small items (8:10 to 9:46).** **Business-unit email address** dynamic field in templates; **burden cost** now uses **paid working time from payroll** (excluding unpaid breaks) instead of arrival-to-completion time; adding a new customer from call booking opens a **side flyout** (shows the call's phone number), also used to edit contacts.
- **Dispatch and Enterprise Hub (9:46 to 10:51).** **Recurring technician shifts** can repeat **daily up to every 31 days and weekly up to every 52 weeks** (was 6 days and 4 weeks). **Enterprise Hub** gets **role management** (add roles, permissions, duplicate and edit); **customer name** field for BU estimate authorization paragraphs.
- **Feature Configuration screen (10:51 to 13:13).** **Settings, Account, Feature Configuration** (permission-controlled, on for admins by default): browse back-end configurations; **some toggle on instantly, higher-risk ones show "Request change"** to ServiceTitan. A big self-service win.
- **Financing and roles (13:13 to 14:19).** **Finance It** pre-qualification link on **online estimates;** Enterprise Hub employees' role types are **locked** and edited from Enterprise Hub (not technicians).
- **Job booking guardrails (14:19 to 17:37).** Custom arrival window arrows move in **15-minute** steps; **custom fields on the call booking screen no longer need a configuration;** the **start date now defaults blank** (not today); **call-linking confirmation is on by default** (warns if a CSR switches tabs and the call would link to another job); **job summary can be required even if pre-populated** with questions (the system distinguishes pre-filled from new text, closing the "crippling 10%" gap); **warning banner for past start dates.**
- **Projects (17:37 to 19:30).** **Assign a business unit to a project** (header field; optional auto-assignment from the first sold estimate's BU in **Settings, Operations, Project Settings, Project Setup**); all child documents must match the BU; BU column in **WIP percentage of completion** and **project job costing** reports; changes logged in project history; **task section** status indicators (open, overdue, closed); **PO filters** and a **quick-copy** button on the project screen.
- **Reserve with Google (19:30 to 20:18).** A **Book Online** button on your Google Business Profile creates job booking requests on the call booking screen; easier with **Scheduling Pro** (reuse a widget); **Settings, Integrations, Marketing Integrations, Reserve with Google, Configure.**
- **Memberships and payroll (20:18 to 21:48).** **Deferred-revenue splits auto-update** when a recurring service on a membership is deactivated (for example four services at 25% each become three at 33%). **Fleet Pro GPS timekeeping:** payroll dashboard highlights **discrepancies between recorded time and GPS,** with auto-correct options; settings in **Settings, Payroll** (on by default; thresholds such as **5 or 15 minutes**).
- **Proposal template categories (21:48 to 23:06).** Assign categories in the price book so offices and technicians can **filter long lists;** he urges using proposal templates (few do).
- **Commercial service agreements (23:06 to 23:58).** Templates, **locations and specific equipment covered,** planned visits with **visits remaining,** billing schedule and payment terms, and **profitability (budget vs. actuals, expenses).** He may produce a tutorial.
- **Titan Advisor plans (23:58 to 25:02).** **Current Plan** replaces top recommendations: **drag to reorder or add features,** search, and **filter by business goal, quick wins and business section.**

## Timestamped walkthrough

- **1:25 Auto recurring bills** · **2:05 AI emails and invoice summaries** · **8:24 Burden cost** · **8:55 Customer and location flyouts** · **9:46 Technician shifts** · **10:10 Enterprise Hub roles** · **10:51 Feature Configuration** · **13:13 Finance It** · **14:21 Job booking** · **17:37 Projects** · **19:30 Reserve with Google** · **20:18 Revenue allocation** · **20:53 Fleet Pro GPS** · **21:48 Proposal template categories** · **23:06 Commercial service agreements** · **23:58 Titan Advisor plans**

## Numbers (speaker's)

- Shift repeat limits **31 days / 52 weeks;** arrival window steps **15 minutes;** GPS thresholds example **5 or 15 minutes;** four-service membership example **25%** each.

## Tools and features mentioned

Recurring Bills (Payables), **Generative Content Rules (Titan Intelligence),** burden cost, Feature Configuration screen, Enterprise Hub roles, Finance It, call booking guardrails, projects (BU assignment, tasks, POs), **Reserve with Google,** Scheduling Pro, Fleet Pro GPS timekeeping, proposal templates, commercial service agreements, Titan Advisor customizable plans.

## Action checklist

1. **Write AI prompts for invoice emails and summaries** and test on real invoices.
2. **Open the Feature Configuration screen** and review what you can self-enable.
3. **Set up recurring bills** for repeating expenses.
4. **Keep call-linking confirmation on** and train CSRs on the new booking defaults.
5. **Turn on Reserve with Google.**
6. **Use proposal template categories.**
7. **Set GPS discrepancy thresholds** if you use Fleet Pro.

## Caveats

- Fall 2023 recap; AI features have likely evolved. Intro song bit and release-notes banter omitted.

## Topic tags

tutorial, servicetitan, release-notes, release-67, generative-ai, invoice-summary, feature-configuration, call-booking, projects, reserve-with-google, fleet-pro, proposal-templates, commercial-service-agreements, titan-advisor, 2023

## Value rating

**3 / 5.** A thorough release digest that includes a few lasting controls (feature configuration screen, call-booking guardrails, AI prompt setup); dated by nature.
