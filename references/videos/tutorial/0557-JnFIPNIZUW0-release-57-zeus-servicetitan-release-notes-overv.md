# Release #57 "Zeus" | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=JnFIPNIZUW0
- **Uploaded:** 2021-12-14 · **Length:** 10:31 · **Views:** 2,774
- **Category:** Tutorial (release notes overview) · **Rank:** #557 · **Tier:** P3
- **Speakers (as stated):** **(name omitted)** ("the Blue Collar Nerd," captioned "koberger").
- **How I watched it:** full transcript only (triage said VISUAL-LED with cue times at 1:50, 4:03, 7:56 and 9:33; frames could not be downloaded, so what the screens showed, such as the estimate redesign, follows his narration and no screens were checked).
- **Age warning:** **December 2021.** Everything here is a release note from that month; settings and screens have very likely changed.
- **Caption quality:** machine-generated, clean.

## Summary

A walkthrough of release **57** notes. The big items are **weighted average costing for inventory,** the **mobile estimates redesign with an HVAC pack in open beta,** **Price Insights in Pricebook Pro,** **project status and manager fields,** and a **closed-period guard rail for inventory transactions.** The rest are small usability changes.

## What to take from it

- **Inventory (0:06 to 0:35).** "Only replenish max" can now be turned on **without** enabling negative quantities; technicians can't order more than what is normally stocked on their truck. Found under **Settings, Inventory, Configuration, Inventory tab.**
- **Job booking (0:35 to 1:27).** A **customer PO number** field on the booking screen ties the invoice to the customer's own records. It is **the customer's PO, not a ServiceTitan PO,** meant for **commercial work.** Turn it on under **Settings, Job Booking.**
- **Projects on locations (1:27).** The projects table from customer profiles now also shows on **location records,** so you don't sort through every location's projects.
- **Pricebook (1:44).** A **"Save and add another"** button speeds entering many items.
- **Purchasing (1:57 to 2:33).** You can **change the job number on an open PO** instead of canceling and recreating, but **only while the job's invoice is pending or sent** (not posted). It now also works when the PO is attached to a **project.**
- **Pricebook Pro: Price Insights (2:46).** Shows the **average price for an item in your region,** so you can see where you sit. Pricebook Pro only, because standardized items and codes make comparison possible.
- **Accounting (3:23).** A new **permission** lets technicians on mobile **change an invoice's tax zone** when the work, not the location, sets the rate. Not available with the Avalara or Washington sales tax integration.
- **Mobile estimates redesign (3:44 to 4:14).** Each estimate shows a **picture,** **info boxes** (energy savings, rebates, membership savings), and **forward and back buttons** to move between estimates.
- **HVAC pack (4:14 to 5:21), open beta via your customer success manager.** Three pieces: an **energy savings calculator** (new versus current system), a **rebates field,** and a **load calculator.** His caution: the load calculator is **not a full Manual J;** a full one is planned for the future.
- **Weighted average costing (5:21 to 6:21).** Costs on invoices can use the **weighted average of what you actually paid** instead of the pricebook vendor price (his example: pricebook says 100 dollars, you've paid about 125, so invoices use 125). It improves job costing. It is a setting under **Settings, Inventory, Configuration,** and **enabling it hides material cost from technicians** because it changes constantly.
- **Serialized items (6:21).** The **actual price from the bill** for a specific serialized unit flows to the invoice line when that unit is added.
- **Projects (6:47 to 7:32).** New **status** (with custom sub-statuses) and **project manager** fields, and you can **filter by project manager.**
- **Marketing Pro (7:32).** Audience builder gets a **job status filter** (for example canceled or on-hold jobs).
- **Pricebook view and edit (7:49).** A **toggle** replaces a dropdown, so it takes one click instead of two.
- **Purchasing (8:20 to 8:56).** Mobile shows **return details.** A **closed-period guard rail:** with a **minimum posting date** set for a business unit (**Settings, Operations, Business Units**), you can't create returns, adjustments, POs or receipts dated before it, which prevents export errors.
- **Reporting (8:56).** Not in the notes: the **master pay file report** has a new **gross pay calculation** column showing how configurable payroll arrived at gross pay.
- **Fix (9:23).** Photos now **fit within the frame** when opened.

## Timestamped walkthrough

- **0:06 Inventory** · **0:35 Customer PO** · **1:27 Projects on locations** · **1:57 Purchasing** · **2:46 Price Insights** · **3:23 Tax zone permission** · **3:44 Estimate redesign and HVAC pack** · **5:21 Weighted average cost** · **7:00 Project status and manager** · **8:20 Closed-period guard rail** · **9:02 Pay file column** · **9:23 Photo fix**

## Numbers (speaker's)

- Example only: pricebook cost **100** versus paid **125.** Release number 57.

## Tools and features mentioned

**Inventory (only replenish max, weighted average cost, serialized costing),** **Pricebook Pro Price Insights,** **mobile estimates,** **HVAC pack (beta),** **projects,** **Marketing Pro audiences,** **purchasing and POs,** **business-unit minimum posting date,** **master pay file report.**

## Action checklist

1. **If you do commercial work,** turn on the customer PO number.
2. **Consider weighted average costing** if material prices drift, remembering it hides material cost from technicians.
3. **Set minimum posting dates** per business unit to stop transactions in closed periods.
4. **Ask your customer success manager** about the HVAC pack beta if you sell HVAC systems.
5. **Verify each setting path** in the current product.

## Caveats

- December 2021 release notes; names of community members he thanks were left out; transcript-only, so screens were not checked.

## Topic tags

servicetitan, tutorial, release-notes, release-57, inventory, weighted-average-cost, estimates, hvac-pack, pricebook-pro, projects, purchasing, 2021

## Value rating

**2 / 5.** A clear, well-organized notes walkthrough, but dated and mostly of historical interest (the weighted-average-costing and closed-period explanations are the most lasting parts).
