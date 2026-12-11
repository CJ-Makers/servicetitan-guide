# How To Setup Configurable Payroll | So Much More Flexibility!

- **Link:** https://www.youtube.com/watch?v=hrngH2FAhHA
- **Uploaded:** 2021-08-13 · **Length:** 25:49 · **Views:** 10,063
- **Category:** Tutorial (payroll: configurable pay profiles, pay rules, commissions, bonuses) · **Rank:** #144 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd" at ServiceTitan")
- **How I watched it:** full transcript only. The triage rated it visual-led, but frames were unavailable: video download is not possible in this setup (only metadata and captions). He narrates each click and field, so the logic is clear as spoken but I did not see the screens.
- **Age warning:** **August 2021** (released with **ST54**). He says the feature is **exclusive to "The Works" package** (then Starter, Essentials, The Works). Names, packages and options may have changed since.

## Summary

A step-by-step build of **Configurable Payroll**, which lets ServiceTitan pay technicians in many structures the core payroll features can't: **percentage of ticket**, **sliding-scale sales commission**, **piecemeal and split installer pay**, **pay on sold hours**, **tech-generated-lead (TGL) bonuses**, and **per-job-type, per-business-unit rules**. Core idea: you create **pay profiles** (a technician is in **one profile at a time**), add **pay rules** with **job filters**, then a **pay calculation** (a base number **multiplied by** a percentage or range) and a **pay-on date**. He warns "with greater flexibility comes greater complexity" and shows five worked examples.

## What to take from it

- **Where it lives (1:01 to 2:52).** **Settings, Payroll, Configurable payroll** with **Profiles** and **Custom payroll fields**; global settings (timesheet codes, idle time) stay in the main payroll section. A **default profile** exists and keeps paying everyone the pre-existing way. A profile has a **name, optional description, and color**; then you **assign technicians** (one profile each); then **add pay rules**. You can **save a profile as a draft**.
- **Pay rule types (2:52 to 5:04).**
  - **Performance bonus:** paid to the technicians **assigned to and performing** the job (like a percentage of the ticket for installers); "not a sales commission."
  - **Sales commission on invoice:** paid to the person marked **sold by** on the invoice.
  - **TGL/turnover bonus paid on installation:** paid **only once the job is installed**.
  - **TGL/turnover bonus paid when the lead is set:** paid **whether or not it sells** (for example $100 per lead).
  - **Sales commission on invoice item:** a spiff or commission set on the **price book item**, paid to whoever is **sold by** on that item.
  - **Item bonus:** the item's flat or percentage bonus, paid to whoever **performs** the work (used for **piecemeal installer pay**).
- **Job filters (5:04 to 7:44).** By default a rule applies to every job; add filters on **invoice subtotal, technician split rate, invoice discount** (**needs the gated discounts and fees feature**, ask your CSM), **invoice margin, business unit** (invoice's or technician's), **job type**, **campaign**. Multiple filters are **AND**ed (his example: invoice in any of the three **service** business units **and** discount at most 5%, so a service technician sent on an install isn't paid with service rules).
- **Pay calculation (7:44 to 10:44).** First choose **what number to look at**, then **multiply**:
  - To pay **5% of the invoice subtotal**: base = **flat dollar amount: invoice subtotal**; **Apply more, multiply by, percentage "set here," 5**.
  - **Invoice subtotal vs commissionable base:** subtotal ignores whether items are commissionable, materials flagged **deduct as job cost**, or **purchase orders** flagged to impact payroll. **Commissionable base** lets you respect those (materials, POs, commissionable items, labor cost deduction).
  - **Pay on date:** **payroll date** (paid when the invoice posts) or **last payment date** (paid when the invoice balance reaches zero).
  - **Test profile:** run the profile against **past invoices** for chosen technicians and a date range (for example a pay period) to check results before saving.
- **Example 1: service technician profile (6:32 to 12:26).** Performance bonus 5% of invoice subtotal with the service-business-unit filter; **TGL bonus paid on installation: 3% of the eventual install's invoice subtotal**.
- **Example 2: sales profile with a sliding scale (12:26 to 16:06).** **Sales commission on invoice**, filtered to **discount at most 3%**; use **percent on range**: **$0 to $3,000 pays 5%, $3,000 to $5,000 pays 6%, top range 8%**. **Set the top of the last range to the maximum (all nines)**. Then **multiply by the flat dollar amount of the invoice subtotal again** so it applies the looked-up percentage to the base. Pay on last payment date to withhold until fully paid.
- **Example 3: installer pay with splits (16:06 to 18:25).** Two common models: **percentage of the ticket** (use **performance bonus**) or **piecemeal pay** (use **item bonus**). For a 10% team share split between lead and assistant: base = commissionable base (non-commissionable items out), multiply by 10%, **then multiply by the technician split rate**. A $10,000 job pays $1,000, split **60/40: $600 lead, $400 assistant** (split rates are set per job).
- **Example 4: pay on sold hours (18:25 to 21:35).** **Item bonus**, base = **sold hours**, **"invoice item sold hours"** (from your price book; or set them via a price book export), multiply by a **flat dollar rate per sold hour**. For **different rates per technician**, choose **"set on technician"** to create a **custom payroll field**; **download the CSV template, fill in each technician's rate (his example $15 and $25), upload it**. The rate then appears on the technician's **Payroll tab** (the old default hourly rate field is not used by this profile) and under **Custom payroll fields**, where you can re-import or deactivate it.
- **Example 5: flat $100 TGL bonus (21:35 to 23:32).** "A bit tricky right now": **TGL bonus paid when the lead is set**; base **flat amount: invoice subtotal**; multiply by **"dollar on range"** with **one range from $0 to the maximum (all nines)** paying **$100**, so any invoice amount returns $100.
- **Limits and things to know (23:32 to 25:19).**
  - **Pays per invoice only:** it **cannot pay bonuses on weekly or monthly revenue**.
  - Once you use configurable payroll, **the Master Pay File is the payroll report** and the **payroll detail report is no longer accessible**; a new **refresh payroll data** button pulls in changes made elsewhere; the captions cut off a sentence about **only being able to make direct payroll adjustments**.
  - He can't cover every structure; resources: **Academy videos, an onboarding guide, a user guide**, the test feature, support, and your CSM.

## Timestamped walkthrough

- **0:00 Intro** · **1:01 Things to know going in** · **1:33 Basic settings overview** · **2:52 Pay rule options** · **5:04 Job filter overview** · **6:32 Percentage-based commission for technicians** · **11:20 Percentage-based TGL bonus** · **12:26 Percentage sales commission on a sliding scale** · **16:06 Piecemeal and percentage installer pay with splits** · **18:25 Paying on sold hours** · **21:35 Flat dollar TGL bonus** · **23:32 Outro**

## Numbers (speaker's)

- Examples: 5% of subtotal; 3% TGL on install; sliding scale 5% / 6% / 8% at $0 to 3,000 / 3,000 to 5,000 / above; 10% installer pool split 60/40 (on $10,000: $600 and $400); sold-hours rates $15 and $25; $100 flat TGL.
- Discount filters: 5% (service), 3% (sales).

## Tools and features mentioned

Configurable payroll (profiles, pay rules, custom payroll fields, test profile, draft), commissionable base, deduct as job cost, purchase order payroll impact, technician split rates, price book item bonus and commission, sold hours, TGL (tech-generated leads), Master Pay File and payroll detail report, refresh payroll data, discounts and fees (gated), the Works package, Academy, CSM.

## Action checklist

1. Confirm you're on a package that includes configurable payroll.
2. Map your pay structures to rule types (performance, sales commission, TGL, item).
3. Create a **profile per group** (service, sales, installer) and assign technicians (one profile each).
4. Add **job filters** to prevent paying the wrong rules on the wrong jobs.
5. Choose **invoice subtotal vs commissionable base**; choose **payroll date vs last payment date**.
6. **Test** against a past pay period, then go live; use the **Master Pay File**.
7. For per-technician rates, use **custom payroll fields with the CSV template**.

## Caveats

- Frames unavailable; steps as narrated. **August 2021 snapshot:** options, package gating and report names may have changed.
- The captions cut off the last sentence about adjustments. He says some structures (weekly or monthly revenue bonuses) aren't supported.
- Legal and tax treatment of pay structures is not covered.

## Topic tags

payroll, configurable-payroll, pay-profiles, pay-rules, commissions, spiffs, sliding-scale, installer-pay, split-rates, sold-hours, tech-generated-leads, commissionable-base, master-pay-file, st54, the-works, 2021

## Value rating

**4 / 5.** An unusually thorough, example-driven walkthrough with five realistic structures and clear logic for the base-then-multiply model; dated (2021, package gating) and not visually verified.
