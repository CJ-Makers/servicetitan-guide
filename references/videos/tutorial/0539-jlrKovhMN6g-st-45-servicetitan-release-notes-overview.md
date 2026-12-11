# ST-45 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=jlrKovhMN6g
- **Uploaded:** 2020-07-16 · **Length:** 23:10 · **Views:** 1,909
- **Category:** Tutorial (release notes, version 45) · **Rank:** #539 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said VISUAL-LED with ten cue times, because he demos screens; frames could not be downloaded, so every menu path below follows his narration and no screens were checked). The uploader's chapters (0:11 Memberships through 20:28 Reporting) match the spoken order, and I use them.
- **Age warning:** **July 2020 (release 45).** Many items were later renamed or replaced (for example "payment actions" became the payment collections setting). Use as history, not current instructions.
- **Caption quality:** machine-generated, mostly clean (a few word errors such as "intact" for Intacct).

## Summary

A walk through **release 45:** simplified **memberships** by default, the new **payment collections** (customer credits and deposits), a **redesigned pricebook** with inline editing, **phone capture** for technician photos, plus many smaller changes to **alerts, notifications, dispatch, jobs, Marketing Pro, mobile and reporting.** He notes several features that were previously **feature-gated** became default.

## What to take from it

- **Simplified memberships (0:11 to 0:58).** Now **on by default:** offer **multiple durations and billing options inside one membership** (for example monthly and annual versions of one membership); the seller chooses at sale.
- **Payment collections (0:58 to 4:43).** Biggest feature; **requires the QuickBooks Web Connector 2.0** (version 1.0 was scheduled to be retired in October 2020; ask your customer success manager which version you have).
  - **Collect payments as customer credits** (from an estimate, project, invoice, customer record or accounts-receivable management) and **apply them later** to invoices.
  - Two use cases: **deposits** and **splitting money across invoices.**
  - **Old workaround:** put a **$0 "deposit" line** on an invoice, take payment against it and move it later by grouping jobs into a project; painful if that invoice was exported before the job finished.
  - **Office:** the invoice's old **"apply payment" button became "collect and apply payment."** Options: **apply to the customer profile** (credit floats) or **apply to invoices;** shows available credits and a **shortcut to the payment history report.**
  - **Technicians (mobile):** a **collect payment button on the estimate** (even if the work is scheduled for later).
  - **Exporting unapplied payments** to QuickBooks works only with the **2.0 connector.**
  - Turn it on in settings under **"payment actions"** (the temporary name); if missing, ask your customer success manager (a feature gate).
- **Pricebook redesign (4:53 to 7:48).** The pricebook opens on **Services** in **tables with inline-editable fields** (images, codes, descriptions, prices, hours, bonuses, recommendations). **View mode** vs **Edit mode;** **edit columns** to show what you need; **category filter** remains. He calls it a huge improvement over the old one-item-at-a-time edit-save-back cycle. The **image upload window** also changed.
- **Phone capture (7:48 to 10:00).** A technician taps **phone capture** in the mobile app, a **link goes to their cell phone** (their number must be in their profile), and they **upload or take photos** that land on the **job** and its **audit trail.** His example: photographing an evaporator coil in a hot attic is awkward with a large tablet.
- **Accounting (10:00 to 10:32).** **Map ServiceTitan tax zones to QuickBooks Desktop tax rates or groups;** **export $0 invoices** to Intacct or QuickBooks Desktop (so warranty and no-charge items are reflected).
- **Alerts (10:32 to 11:12).** **Self-dispatching no longer triggers an SMS alert** (previously feature-gated, now default).
- **Contactless e-sign (11:12 to 11:46).** **Email is no longer required;** signed copies can go **by text only.**
- **Customer notifications (11:46 to 12:41).** **Exclude business units and job types** from **booking confirmations, reminders, dispatch notifications and job-completion surveys** (for example commercial customers). Set in **customer notification settings > Settings tab.**
- **Dashboards (12:41 to 12:54).** Set a **custom dashboard as default.**
- **Dispatch (12:54 to 13:55).** **Business-unit filters now apply to the legacy dispatch map** (not the 2.0 map); the **schedule board is color-coded by technician** (formerly by zone), now default.
- **Invoicing (13:55 to 14:25).** "Chargeable materials" is shown to customers as just **"materials."**
- **Jobs page (14:25 to 15:59).** **Timesheet panel rolls up** time; **estimate links** go straight to the estimate (or sold estimate) with a separate "view opportunity;" **job summary** more prominent; **share icon copies job number, type, location and a link.**
- **Marketing Pro (15:59 to 16:12).** **More columns in audience exports** (names, addresses, phones and more).
- **Memberships improvements (16:12 to 17:23).** **Expiring memberships:** estimates open in a **new tab** and a **refresh button** keeps filters; **recurring services upcoming appointments** template adds **customer tags, location tags and recurring service event ID;** **dismissed recurring service events** now use the **current date** for **deferred revenue recognition.**
- **Mobile improvements (17:23 to 18:20).** **Quick add for upgrades;** **auto-arrive by GPS** within about **100 meters** (manual arrive if no GPS); **clock in and out of meal breaks** from mobile.
- **Pricebook extras (18:20 to 20:28).** **Mobile view from the office** (previously only in Pricebook Pro, now standard, with the duplicate button); **import and export from the pricebook side menu;** **billing task price hidden** in the pricebook because the **membership pricing table** sets it; **price setup wizard now uses equipment costs and markups.**
- **Reporting (20:28 to 23:10).** **Search from the reports home covers all reports;** **column aggregates** (totals, averages, count, unique count, max, min); **"income from sales" column** (totals income items on sold estimates) in business-unit and technician performance templates, to compare sales to invoiced revenue.
- **Fix (23:10).** A fixed-duration membership with continuous recurring service no longer **generates recurring service events after expiration.**

## Timestamped walkthrough

- **0:11 Memberships** · **0:58 Payment collections** · **4:53 Pricebook redesign** · **7:48 Phone capture** · **10:00 Accounting** · **11:46 Notifications** · **12:54 Dispatch** · **14:25 Jobs page** · **16:12 Membership improvements** · **17:23 Mobile** · **18:20 Pricebook** · **20:28 Reporting**

## Numbers (speaker's)

- Web Connector **1.0 retiring October 2020;** GPS auto-arrive radius **100 meters;** otherwise none.

## Tools and features mentioned

**Simplified memberships,** **payment collections (customer credits),** **pricebook table editor,** **phone capture,** **QuickBooks tax-zone mapping and $0 invoice export,** **notification exclusions,** **schedule board color by technician,** **jobs page updates,** **Marketing Pro audience export,** **membership report columns,** **price setup wizard,** **report aggregates and "income from sales."**

## Action checklist

1. **Confirm your QuickBooks connector version** before turning on payment collections.
2. **Move deposits to customer credits** instead of $0 invoice lines.
3. **Use the new pricebook table editor** for bulk edits.
4. **Add technicians' cell numbers** to profiles for phone capture.
5. **Set notification exclusions** by business unit and job type.
6. **Re-check membership deferred-revenue reports** after the date change.

## Caveats

- 2020 release notes; names and menu paths have changed since; screens not checked; transcript-only; several items were gated before and may already have been active in your account.

## Topic tags

servicetitan, tutorial, release-notes, release-45, memberships, payment-collections, pricebook, phone-capture, dispatch, marketing-pro, reporting, quickbooks, 2020

## Value rating

**2 / 5.** A thorough but dated changelog; useful as history of when deposits, customer credits and the table-style pricebook arrived.
