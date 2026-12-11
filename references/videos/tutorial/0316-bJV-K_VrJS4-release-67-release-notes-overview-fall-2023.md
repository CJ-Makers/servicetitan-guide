# Release # 67 | Release Notes Overview Fall 2023

- **Link:** https://www.youtube.com/watch?v=bJV-K_VrJS4
- **Uploaded:** 2023-11-02 · **Length:** 25:47 · **Views:** 2,926
- **Category:** Tutorial (release notes overview, Fall 2023; this is a re-upload) · **Rank:** #316 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd". Chapters from the uploader.
- **How I watched it:** full transcript only. Triage said VISUAL-LED (screen demos) and I could not pull frames, so screen layouts were not seen; he narrates each click and setting aloud.
- **Age warning:** November 2023. Many of these features have probably evolved since.
- **Caption quality:** machine-generated and mostly clean; the intro and outro are a silly release-notes song.

## Summary

A feature-by-feature tour of **ServiceTitan Release 67 (Fall 2023).** The standout items are **AI-generated invoice emails and invoice summary cleanup,** a **self-serve feature configuration screen,** a batch of **call-booking guardrails** (blank start date, call-link confirmation on by default, required job summary that works with pre-populated text, past-date warning), **business units on projects,** **Reserve with Google,** **GPS timecard verification with Fleet Pro,** **proposal template categories** and **commercial service agreements.**

## What to take from it

- **Accounting.**
  - **Automatic recurring bills (1:24):** in settings, search "recurring bills." Repeat daily, weekly, monthly or annually and choose how many days in advance to create the bill. Recurring bills show a circle-arrow icon on the bills screen with a link to the template.
  - **Burden cost (8:24):** previously calculated from departure minus arrival time (which overstated cost when a technician took an unpaid break); now it uses **paid working time from payroll.**
- **AI-powered email and invoice summaries (2:05 to 8:10).**
  - **Setup:** Settings, invoicing, **generative content rules,** with two tabs: **invoice email** and **invoice summary.** Enter a **prompt** (ServiceTitan offers examples; his asks for a friendly reminder for invoices not yet due and a firm overdue reminder at 30+ days), check the **summary of your prompt,** choose which **fields to include** (all are on by default, which gives a wordy email, so he unchecks several), **generate a test** against a specific invoice, then **"save as current prompt"** and **toggle the feature on** (both steps are easy to miss).
  - **Using it:** on an invoice, **email invoice** now has **"generate email body"** (you can still edit the text). On an invoice summary, **"enhance with TI"** opens a panel where you can tweak the prompt, then **generate** and **save generated invoice summary.** His demo turns a terse technician note into a clean bulleted summary he'd send as is.
- **Email and estimate fields.** A **business unit email address** dynamic field for email templates (8:10) and a **customer name** dynamic field for the acknowledgement and authorization paragraphs in business unit settings (10:36).
- **Customer and location records (8:55 to 9:46).** "Add new customer" on call booking now opens a **flyout** instead of a separate page, labeled with the **phone number of the call** (useful with multiple calls on hold). Editing contacts uses the same flyout.
- **Dispatch (9:46).** Recurring technician shifts can repeat **every up to 31 days (daily) or every up to 52 weeks (weekly)** instead of 6 days or 4 weeks.
- **Enterprise Hub (10:10, 13:35).** Only relevant if you use it: a user-management section to **add, assign permissions to, duplicate and edit roles;** employee settings now label **ServiceTitan vs Enterprise Hub role types,** and Hub-created roles and users can only be edited in the Hub (employees, not technicians).
- **Feature configuration screen (10:51 to 13:13).** Settings, account, **feature configuration:** a self-serve list of what used to be backend "feature gates." It's behind a permission (on for admins by default). Low-risk items are **toggles;** higher-risk ones show **"request change"** to send to ServiceTitan. Worth browsing for settings you didn't know existed.
- **Financing (13:13).** **Finance It** is available through **online estimates:** customers click **"get pre-qualified"** themselves.
- **Job booking improvements (14:21 to 17:37), aimed at fewer booking mistakes.**
  - Custom arrival window arrows move in **15-minute** steps (not one).
  - **Custom fields on the call booking screen** are now on by default.
  - **Job start date defaults to blank** instead of today.
  - **Call-linking confirmation is on by default,** so a CSR switching tabs gets warned before the call links to a different job.
  - The **job summary can be required even if you pre-populate questions,** since the system now tells pre-filled text from new text.
  - A **warning banner** appears if you pick a **start date in the past.**
- **Projects (17:37 to 19:30).** **Business units on projects** (a header field; an optional setting under operations project settings to auto-assign from the first sold estimate, off by default). When assigned, **invoices, POs, requisitions, returns, payments, applications and jobs in the project must match** the project's business unit. Project search by business unit, a project business unit column in the **WIP percent-of-completion and job costing reports,** and history logging were added. Also: a clearer **task section** (open, overdue, closed indicators) on job, customer and project screens, **PO table filters,** and a **quick-copy** button for project name, location and link.
- **Reserve with Google (19:30).** A **book online button on your Google Business Profile** that creates a **job booking request** on your call booking screen. Easier with **Scheduling Pro** (reuse a widget); others have more setup. Settings, integrations, marketing integrations, **Reserve with Google tile, configure.**
- **Memberships and deferred revenue (20:18).** If you deactivate one of a membership's recurring services, the **revenue split auto-corrects** (for example from four 25% splits to three).
- **GPS timecard verification with Fleet Pro (20:53).** The payroll dashboard **highlights differences between recorded time and GPS data,** and lets you **auto-correct some or all.** On by default; set a **discrepancy threshold** (for example 5 or 15 minutes) or turn it off in payroll settings.
- **Proposal template categories (21:48).** Assign categories in the price book (view and edit details on a template), then **filter by category on both office and technician sides.** He says too few customers use proposal templates and links his build video (already summarized earlier in this project).
- **Commercial service agreements (23:06).** For commercial users (distinct from residential memberships): **templates,** **covered locations and specific equipment,** **planned maintenance visits and visits remaining,** **billing schedule and payment terms,** and **profitability** (budget versus actual, expenses). He asks if viewers want a full tutorial.
- **Titan Advisor customizable plans (23:58).** The "current plan" section replaces "top recommendation." **Drag to reorder** and add or remove features (searchable). Filter by **primary goal** (for example drive revenue, increase efficiency), **quick wins** and **business section** (lead generation, booking and dispatching, communications).

## Timestamped walkthrough

- **0:02 Intro song** · **1:24 Recurring bills** · **2:05 AI emails and summaries** · **8:10 BU email field** · **8:24 Burden cost** · **8:55 Customer and location flyouts** · **9:46 Longer shift intervals** · **10:10 Enterprise Hub roles** · **10:36 Customer name field** · **10:51 Feature configuration screen** · **13:13 Finance It via estimates** · **13:35 Hub role types** · **14:21 Job booking improvements** · **17:37 BUs on projects** · **18:48 Task section** · **19:05 PO filters** · **19:20 Quick copy** · **19:30 Reserve with Google** · **20:18 Revenue allocation** · **20:53 GPS timecards with Fleet Pro** · **21:48 Proposal template categories** · **23:06 Commercial service agreements** · **23:58 Titan Advisor plans** · **25:02 Outro**

## Numbers (speaker's)

- Shift repeats up to **31 days / 52 weeks;** arrival window step **15 minutes;** GPS threshold examples **5 or 15 minutes;** revenue split example **25% per visit across four services.**

## Tools and features mentioned

Service Payables recurring bills, generative content rules and Titan Intelligence (TI) buttons, email templates, burden cost and payroll, call booking flyouts, technician shifts, **Enterprise Hub,** feature configuration, **Finance It,** job booking settings, **Projects** and business units, tasks, purchase orders, **Reserve with Google,** **Scheduling Pro,** deferred revenue and memberships, **Fleet Pro,** price book proposal templates, **commercial service agreements,** **Titan Advisor.**

## Action checklist

1. **Set up generative content rules** for invoice emails and summaries (save as current prompt and toggle on).
2. **Browse the feature configuration screen** and request changes you need.
3. **Review the new booking defaults** (blank start date, call-link confirmation) and make the job summary required.
4. **Turn on business units for projects** if you run multiple units.
5. **Enable Reserve with Google** and set up Scheduling Pro widgets.
6. **If you have Fleet Pro,** set GPS discrepancy thresholds.
7. **Categorize proposal templates** in the price book.
8. **Use Titan Advisor's plan view** to prioritize unused features.

## Caveats

- A vendor educator's overview of a specific 2023 release; names and settings may have changed. Screens were not seen, only narrated, and the AI demo uses test data.

## Topic tags

tutorial, release-notes, release-67, fall-2023, generative-ai, service-payables, recurring-bills, feature-configuration, call-booking, projects, business-units, reserve-with-google, fleet-pro, proposal-templates, commercial-service-agreements, titan-advisor, 2023

## Value rating

**3 / 5.** Handy and well explained for its moment, with a few durable tips (AI prompt setup, booking guardrails, feature configuration), but a dated release overview.
