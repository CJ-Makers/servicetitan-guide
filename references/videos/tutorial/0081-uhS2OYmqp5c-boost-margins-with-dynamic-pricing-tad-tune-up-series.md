# Boost Margins With Dynamic Pricing | TAD Tune-Up Series

- **Link:** https://www.youtube.com/watch?v=uhS2OYmqp5c
- **Uploaded:** 2025-09-22 · **Length:** 14:56 · **Views:** 471
- **Category:** Tutorial (TitanAdvisor "TAD Tune-Up": Dynamic Pricing rules in the price book) · **Rank:** #81 · **Tier:** P1
- **Speakers (as stated):** (name omitted) Jeff"; the on-screen name tag is too small to read reliably), program facilitator at ServiceTitan
- **How I watched it:** whole transcript (auto-captions, English) plus one contact sheet of frames (480p) from the screen share: the TitanAdvisor popup in the **Price book, Acceleration tab** and the **Dynamic Pricing Rule** wizard (markups and configurable service price rule steps). Field values are too small to read, so numbers come from narration (she says she typed dummy numbers).
- **Age warning:** The uploader's description carries a note added **January 2026: "TitanAdvisor points are no longer earned for this feature."** The scoring section of this video is therefore outdated; the rule-building steps may still apply. The screen also shows more settings "coming".

## Summary

A step-by-step demo of building a **Dynamic Pricing** rule in ServiceTitan. Dynamic pricing automates **flat rate calculations** from **billable hours, materials and equipment cost** instead of using the price, member price or add-on price fields in the price book. Rules are tied to **price book categories**. The wizard sets a **billable rate** (single or progressive by hours), **markups** for materials and equipment, a **service price rule** (generic cost or exact cost variation), and optional **surge charge** and **business unit** adjustments; afterwards you can add **modifications** for add-ons, after-hours work, price levels and rounding. At the time of recording, TitanAdvisor gave points when more than 30% (one point) and 85% (two points) of completed jobs in the last 30 days had dynamic pricing items; that scoring no longer applies per the January 2026 note.

## What to take from it

- **What it is and is not (0:55 to 3:09):**
  - It does **not** use the **price, member price or add-on price** fields in your price book; it uses **pricing rules and actual cost**.
  - It can treat **materials and equipment added to a job as sub-items** (same as items linked in the price book) when you enable the setting **"apply dynamic pricing to sub items added to a service"**.
  - It is **not client specific pricing** (rate sheets assigned to customers); dynamic pricing is for flat rate calculations by category.
  - The popup says it applies to residential and commercial, service and replacement, and helps "tailor your rates for after-hours jobs, add-ons and membership discounts."
- **Where to find it (1:34 to 3:22):** in TitanAdvisor (the **rocket ship icon**, top right) go to **Price book, Acceleration tab**; or directly **Price book, Pricing builder**, which has two tabs: **Client specific pricing** and **Dynamic pricing**. The first rule is created with the **Create rule** button (middle of the page if you have none). She suggests keeping TitanAdvisor in a duplicate browser tab to flip between guide and feature.
- **Setup and settings (3:22 to 6:14):** the TitanAdvisor setup step is "create one dynamic pricing rule." The only setting today is applying dynamic pricing to sub items added to a service; more settings are coming.
- **Step 1, category (6:14 to 6:39):** a rule applies to a **price book category** (she used garage door in a demo account; it could be HVAC service, install, plumbing and so on).
- **Step 2, billable rate (6:39 to 8:48):** ServiceTitan uses your **billable rate and sold hours** to calculate the service price. Choose a **single billable rate** or **progressive rates** by hour band (her example: 0 to 2 hours at $50, then 2 to 5 hours at another rate, dummy numbers).
- **Step 3, markups for materials and equipment (8:23 to 10:32):**
  - **Markup type:** **individual** (mark up each item according to the table) or **aggregate** (add all material costs first, then apply the markup to the total).
  - **Method:** by **gross margin**, **percentage markup**, **dollar markup** or **multiplier** (the "hover to discover" tips explain each). She typed "crazy numbers" and notes yours will make more sense.
  - **Equipment** can use the same rules as materials (toggle) or its own.
- **Step 4, configurable services price rule (10:32 to 11:22):**
  - **Generic cost:** the service price stays the same across all jobs.
  - **Exact cost variation:** recalculates the service price using the cost of the **selected variation**, to **protect margins**. She says they see "a lot of exact cost variation."
- **Step 5 (optional), surge charge (11:22):** add a flat amount or percent surge charge to the base rule (captions say "search charge"). Skipped in the demo.
- **Step 6 (optional), business unit adjustments (11:22 to 12:13):** override the default billable rate for specific business units with the plus button. Skipped in the demo.
- **Modifications to the rule (12:13 to 13:57), four kinds:**
  - **Add-on:** a different price when the service is an add-on.
  - **After hours:** combine if-statements so work outside regular hours or on weekends uses different pricing.
  - **Price level:** modifiers for more complicated or intensive jobs.
  - **Rounding:** round invoices and estimates to the **nearest dollar, $10 or $100**, up or down ("folks usually round up"); she likes it because estimates and invoices look clean.
- **Finish (13:30 to 13:57):** name the rule (her example "test for TAD Tune-Up") and click **Finish**; it appears in the Dynamic pricing list. Every rule is "very nuanced" and will look different for each business.
- **Scoring in the video (4:02, 14:22 to 14:50):** the measure is the **percent of completed jobs in the last 30 days that have items with services calculated using dynamic pricing**; **over 30% earns 1 point, over 85% earns 2 points** (the popup frame shows a progress meter at 0% for her demo account). **Per the January 2026 note, points are no longer earned.**
- **Resources (3:35, 4:57, 13:57):** the **Blue Collar Nerd** has a granular dynamic pricing video and a client-specific pricing video (linked in the description), plus ServiceTitan knowledge articles.

## Timestamped walkthrough

- **0:02 Intro, what TitanAdvisor is.**
- **0:55 What dynamic pricing does and does not use.**
- **1:34 Price book, Acceleration tab, popup.**
- **3:22 Setup step and how points were measured.**
- **4:30 Pricing builder, tabs, settings.**
- **6:14 Create a rule: category.**
- **6:39 Billable rate (single or progressive).**
- **8:23 Markups for materials and equipment.**
- **10:32 Configurable services price rule.**
- **11:22 Optional surge charge and business unit adjustments.**
- **11:59 Rule modifications (add-on, after hours, price level, rounding).**
- **13:30 Name the rule and finish.**
- **14:22 Scoring recap.**

## Numbers (speaker's)

- Points (as recorded): over **30%** of completed jobs in the last 30 days, **1 point**; over **85%**, **2 points** (no longer earned per the January 2026 note).
- Demo values (dummy numbers): billable rate $50 for 0 to 2 hours; rounding options $1, $10, $100.

## Tools and features mentioned

TitanAdvisor (rocket ship icon), Price book (Acceleration tab, Pricing builder), Dynamic Pricing rules (billable rate, markup tables, exact cost variation, surge charge, business unit adjustments, add-on/after-hours/price level/rounding modifications), "apply dynamic pricing to sub items" setting, client specific pricing (rate sheets), "hover to discover" tips, Blue Collar Nerd videos, ServiceTitan knowledge articles.

## Action checklist

1. Decide which price book categories get a rule (start with high-volume service categories).
2. Set the billable rate (single or progressive) from your real hourly cost and target.
3. Choose markup type (individual or aggregate) and method (gross margin, percent, dollar, multiplier) for materials and equipment.
4. Pick **exact cost variation** if you want margins protected as costs change; use generic cost for fixed pricing.
5. Add modifications you need: add-on, after hours, price level, rounding (nearest $1, $10 or $100).
6. Enable "apply dynamic pricing to sub items" if techs add materials and equipment to jobs.
7. Test on an estimate before relying on it; check the Blue Collar Nerd video for edge cases.

## Caveats

- Scoring is out of date (points ended January 2026).
- Captions garble terms ("search charge" for surge charge, "Blue color nerd," "the speaker Jeff").
- The demo uses made-up numbers; field-level values were unreadable in the low-resolution frames.
- She calls dynamic pricing "very nuanced"; this is a fast tour, not a pricing strategy guide.
- The video says additional dynamic pricing settings are coming; check what has shipped since September 2025.

## Topic tags

dynamic-pricing, pricing-builder, price-book, acceleration-tab, titanadvisor, tad-tune-up, billable-rate, markups, gross-margin, exact-cost-variation, surge-charge, rounding, after-hours, add-ons, sub-items, margins, 2025

## Value rating

**4 / 5.** A clear, complete walk through the dynamic pricing wizard and modifications; scoring portion is outdated and the demo uses dummy numbers.
