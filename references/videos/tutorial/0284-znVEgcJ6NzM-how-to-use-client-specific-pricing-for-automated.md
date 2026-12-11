# How To Use Client Specific Pricing For Automated Time & Materials Pricing

- **Link:** https://www.youtube.com/watch?v=znVEgcJ6NzM
- **Uploaded:** 2022-10-05 · **Length:** 13:03 · **Views:** 5,592
- **Category:** Tutorial, ServiceTitan product how-to (Pricebook, Pricing Builder: client-specific pricing rate sheets) · **Rank:** #284 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd". Chapters from the uploader.
- **How I watched it:** full transcript only (triage said VISUAL-LED, a screen-share walkthrough; I could not pull frames, so the click path is as narrated).
- **Age warning:** **October 2022.** Menu names (Pricing Builder, Labor Types) and feature gates may have changed.
- **Links in the description:** a companion video on **Dynamic Pricing** (for flat-rate residential companies).

## Summary

Explains how to build **rate sheets ("CSP rules")** that calculate prices automatically from a formula and apply them to a **customer, location or invoice,** or as a **default for residential or commercial.** Best for **commercial, new construction and time-and-materials** companies (residential flat-rate shops should use **Dynamic Pricing**). Steps: **name the rule; set material and equipment markups or discounts (including a sliding scale); add exceptions; set labor rates; set billing increments, drive-time and service-fee options; map labor rates to technicians via labor types.** The demo's numbers are arbitrary.

## What to take from it

- **What it is (0:02 to 0:52).** Rate sheets (formulas) assigned to a **customer, location or invoice,** so prices vary by job, location or client (for example, a negotiated rate for a multi-location retail client). Setup begins at **Pricebook, Pricing Builder, Create Rule.**
- **Prerequisite (2:11 to 2:36).** **Chargeable Materials must be enabled** (a back-end configuration that lets you give materials a customer-facing price on invoices).
- **Markups and discounts (1:44 to 3:51).** Choose **percentage, dollar amount or multiplier markups,** or **discounts** off the base price. **Discounts apply to item price; markups apply to your cost.** Build a **sliding scale** by cost band (his example: **$0 to $10 at 300%,** **$10.01 to $30 at 200%,** **$30.01 to $50 at 150%** and so on), and **end the last band at a huge number (999999)** so nothing falls outside the rule. Do the same for **equipment** (he used one flat band at 100%).
- **Exceptions (3:51 to 4:41).** Per-item overrides: a separate **dollar markup, multiplier, percentage, discount or a flat price** (his example: a condensing unit pad always $50).
- **Labor rates (4:41 to 8:06).** Multiple hourly rates are possible (for example **lead installer $190/hr** and **helper $99/hr**). **First create labor-rate services in the pricebook:** Services, Add Service, **check the "labor service" box,** give code, name, description and GL account (no price needed). Then edit the rule and add each labor rate. **Minimum billing increment:** exact minutes, **15-minute** or **30-minute** (ServiceTitan always **rounds up**). Option: **charge for drive time** (dispatch to arrival).
- **Service fee with included labor (8:06 to 9:50).** **"Deduct labor time for service fees"**: pick a service fee task (his example **$89 evaluation fee**) and a time threshold (**60 minutes**) so **the first hour is included** and hourly rates start after; choose which labor rates it affects (if you leave one unchecked, that rate bills from the start).
- **Map rates to technicians (9:50 to 11:59).** **Settings, Payroll, Labor Types** (if missing, ask support to enable the feature gate): **create a labor type** (name, code), **map it to the labor service in the pricebook,** make sure it's **Active,** then set each technician's **Default Labor Type** on their **Payroll tab.** Then that technician's job time is multiplied by their mapped rate whenever the rate sheet applies.
- **Apply and defaults (11:59 to 12:24).** Apply a rate sheet at **customer, location or job** level, or use **Pricing Builder, kebab menu, Set as default** for **residential or commercial;** the screen shows how many customers or locations use each rate sheet.

## Timestamped walkthrough

- **0:50 Setup rules** · **1:48 Markups and discounts** · **2:55 Sliding scale** · **3:48 Exceptions** · **4:39 Labor rates** · **5:25 Adding services** · **6:25 Adding rates** · **8:27 Service fee** · **9:45 Review** · **9:50 Labor types and technician mapping**

## Numbers (speaker's)

- Example markups **300% / 200% / 150%** by cost band (explicitly arbitrary); labor **$190/hr lead, $99/hr helper;** service fee **$89** with **60** minutes included; billing increments **exact / 15 / 30** minutes; condensing unit pad flat **$50.**

## Tools and features mentioned

ServiceTitan **Pricebook > Pricing Builder (CSP rules), Chargeable Materials, labor services, Labor Types (Payroll settings), technician default labor type, service fee, set default for residential/commercial,** Dynamic Pricing (companion feature).

## Action checklist

1. **Confirm Chargeable Materials is enabled.**
2. **Create labor services** (flagged as labor) for each rate you bill.
3. **Build the rule:** markups or discounts, sliding scale, exceptions.
4. **Add labor rates, billing increment, drive-time and service-fee options.**
5. **Create and activate labor types,** map them to the labor services and **assign each technician a default labor type.**
6. **Apply the rate sheet** to the customer, location or job (or set a default).
7. **Test on a sample invoice** before using it widely.

## Caveats

- The example markups are explicitly "from my butt," not recommendations. Click path as narrated in 2022; some options (labor types, gates) may be handled differently now. Residential flat-rate shops should look at Dynamic Pricing instead.

## Topic tags

tutorial, servicetitan, client-specific-pricing, pricing-builder, rate-sheets, time-and-materials, commercial, new-construction, labor-rates, chargeable-materials, service-fee, labor-types, 2022

## Value rating

**4 / 5.** A thorough, step-by-step walkthrough of a complex feature that is hard to figure out alone (including the non-obvious prerequisites); strongly relevant to commercial or T&M shops, less so to residential flat-rate.
