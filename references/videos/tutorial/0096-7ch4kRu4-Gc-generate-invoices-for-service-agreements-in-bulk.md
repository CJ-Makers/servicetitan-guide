# Generate Invoices for Service Agreements in Bulk | TAD Tune-Up Series

- **Link:** https://www.youtube.com/watch?v=7ch4kRu4-Gc
- **Uploaded:** 2026-05-01 (recorded 2026-03-31 per on-screen timestamps and his remark) · **Length:** 16:35 · **Views:** 386
- **Category:** Tutorial (TitanAdvisor "TAD Tune-Up": recurring billing runs and automatic billing rules for service agreements) · **Rank:** #96 · **Tier:** P1
- **Speakers (as stated):** "Joel," senior program facilitator at ServiceTitan (last name not stated)
- **How I watched it:** whole transcript (auto-captions, English) plus one contact sheet of two screen frames (480p): the TitanAdvisor popup for this feature and the **Automatic Billing Rules** form. Some labels are too small to read, so details come from narration where they differ.
- **Age warning:** Recorded March 31, 2026; he says "as of now" there is no way to choose specific service agreements in a rule. TitanAdvisor points may have changed.

## Summary

How to use **recurring billing** to invoice **service agreements in bulk** (for **commercial service and replacement** companies): activate an agreement with a recurring schedule, then run **Accounting, Batch/export transactions, Recurring billing** manually (search by date range, select all, **Generate and charge invoices**) or create **automatic billing rules** that generate and charge invoices on set days. TitanAdvisor gives **two points** for at least one billing run in the last 30 days, manual or automatic. Key traps: the billing date is the agreement's **start day of the month**, a rule's date window must include it, one rule applies to **all** service agreement invoices, and wide date ranges can **double bill** customers.

## What to take from it

- **Why and who (0:04 to 3:31):** generates invoices for monthly, every other month, quarterly, every six months or annual billing cycles in bulk. TitanAdvisor path: rocket icon (top right), **Accounting** section, **Acceleration** tab. It is shown only to companies tagged **commercial service and replacement**; check **Settings, Accounts, Company profile** and tick that customer type, then refresh. Primary goal **drive revenue**, secondary goal **efficiency**.
- **What it does (3:31 to 4:22):** recurring billing **calculates invoice amounts from each agreement's total price and billing schedule** and lets you automate it with rules each month.
- **Setup item: activate a service agreement (4:22 to 6:04):** create it from the customer page (three-dot menu, **Create agreement**); it must be **active** (not draft or on hold) and have a **recurring billing schedule**. Success criteria: at least one active service agreement with a recurring billing schedule: monthly, every other month, quarterly, every six months, or **annual**. He distinguishes **annual** (multi-year agreement charged each year) from **upfront** (a single lump sum), which does not count.
- **How to use and scoring (6:04 to 7:23):** create a recurring billing run by clicking **Generate and charge invoices** and review the invoices. TitanAdvisor measures **recurring billing runs in the last 30 days**, manual or via an automatic billing rule; **at least one earns the full two points**.
- **Manual run (7:23 to 11:17):**
  - Go to **Accounting, Batch/export transactions**, then the **Recurring billing** button.
  - **Search customers to bill by date range.** The billing day is the **day of the month the agreement started** (his example: start 3/1, monthly, billed on the 1st). A range of 3/2 to 3/31 would not find it, so use a range that includes the billing day.
  - The list shows service agreement type, billing cadence, business unit, payment type, customer balance and billing template total (his example: **$1,400 plus tax**).
  - Click the top checkbox to select all, then **Generate and charge invoices**. In his demo it reported **zero customers charged** because the demo customer had no card on file.
  - Manual is fine if you want to review each month first.
- **Automatic billing rules (11:17 to 15:31):** under **Recurring billing, Automatic billing rules**, create a rule with: the **next billing date range** (for example the 3rd to the 3rd of the month), the day to **automatically generate invoices**, the day to **automatically bill invoices**, which **membership types** it applies to, and a checkbox **"apply this rule to service agreement invoices."** The frame shows exactly these fields and a preview of the first run's dates (next billing date range, invoice creation date, billing date).
  - **As of March 31, 2026 you cannot choose specific service agreements**; the rule applies to **every service agreement invoice** (you can choose which membership types).
  - A rule for "the 3rd to the 3rd" only catches agreements whose start day is the 3rd; for precision he builds **a rule for every day of the month**.
  - **Buckets** (for example the 4th to the 15th, generate and bill on the 15th) capture more customers with fewer rules, but a membership **sold on the 4th may be billed later** than expected.
  - A single **1st to 31st** rule can charge something sold on the 31st immediately and again the next day for the following month. "Sometimes more billing rules are better"; double-check before relying on rules.
- **Recap (15:31 to 16:21):** only **active** agreements are billed; runs can be manual or automatic; TitanAdvisor just needs billing runs to occur.

## Timestamped walkthrough

- **0:04 Intro and feature overview.**
- **0:56 TitanAdvisor, Accounting, Acceleration; commercial service tag.**
- **3:31 Business goals; what recurring billing does.**
- **4:22 Setup: activate an agreement (annual versus upfront).**
- **6:04 How to use and points.**
- **6:55 Manual billing run in Accounting.**
- **11:17 Automatic billing rules and pitfalls.**
- **15:31 Recap.**

## Numbers (speaker's)

- TitanAdvisor: at least one recurring billing run in the last **30 days** earns **2 points**.
- Demo agreement: monthly, started 3/1, **$1,400 plus tax**, 24 visits (about every two weeks).
- Rule examples: 3rd to 3rd; 4th to 15th; 1st to 31st.

## Tools and features mentioned

TitanAdvisor (Acceleration tab), Accounting, Batch/export transactions, Recurring billing, manual run, automatic billing rules, service agreements, memberships, billing schedules (monthly through annual), company profile customer type (commercial service and replacement), customer page create agreement.

## Action checklist

1. Make sure your account is tagged commercial service and replacement if the feature is not visible.
2. Activate at least one service agreement with a recurring (not upfront) billing schedule.
3. Run Accounting, Batch/export transactions, Recurring billing with a date range that includes the agreement's billing day; review and generate and charge invoices.
4. Create automatic billing rules; consider one per day of month (or buckets) and verify they do not double bill at month-end.
5. Remember rules apply to all service agreement invoices and cannot select individual agreements (as of March 2026).
6. Make sure customers have a payment method on file before charging.

## Caveats

- Demo account: payment failed by design (no card), so the charge step was not shown succeeding.
- The popup in the frame appears to list "Upfront" in parentheses among billing schedules, which looks inconsistent with his statement; the text is too small to be sure.
- Limitations "as of now" may have been fixed; check release notes.
- Captions garble the series name ("Tat Tool Note").

## Topic tags

service-agreements, recurring-billing, bulk-invoicing, automatic-billing-rules, accounting, commercial-service, titanadvisor, tad-tune-up, memberships, billing-schedules, 2026

## Value rating

**4 / 5.** A practical walkthrough of manual and automatic recurring billing with useful pitfalls (start-day billing, one rule for all agreements, double billing); limited to commercial customers and a failed charge in the demo.
