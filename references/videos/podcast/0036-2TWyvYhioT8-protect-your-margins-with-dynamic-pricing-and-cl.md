# Protect Your Margins With Dynamic Pricing and Client-Specific Pricing | Podcast Ep. 66

- **Link:** https://www.youtube.com/watch?v=2TWyvYhioT8
- **Uploaded:** 2025-12-11 · **Length:** 25:17 · **Views:** 289
- **Category:** Podcast, Mastering ServiceTitan (price book: dynamic pricing and client-specific pricing) · **Rank:** #36 · **Tier:** P1
- **Speakers (as stated):** (name omitted) (host); (name omitted), ServiceTitan expert and consultant at **Titan Wizards**, nicknamed "the wizard"; returning guest and the show's first-ever guest
- **How I watched it:** whole transcript (auto-captions, English). Interview audio; no screen content, so UI details are as the guest describes them. No frames reviewed.
- **Age warning:** December 2025. The "newest update" he mentions (excluding price book categories from client-specific pricing rules) may have changed since; check the help articles linked in the description.

## Summary

How to use two core price book features to protect margins. **Dynamic pricing** (for flat-rate work) generates a task's price from its linked **materials, equipment and labor hours** using a markup rule, so updating a cost updates every price. **Client-specific pricing (CSP)** is the time-and-materials counterpart: a customer-based rule applied when an item is added to an invoice. The guest recommends a **static-price-first rollout** (set everything static, build the rule, preview the dynamic price, then flip services over gradually), explains the safety behavior (existing estimates and invoices do not change), and warns about overlapping hybrid setups.

## What to take from it

- **What dynamic pricing is (1:17 to 2:34):** a feature mainly for companies using flat-rate pricing that **generates task prices from attached materials and labor**. Prerequisites: services linked to **materials and/or equipment** and **hours on the services**. Markups can be a **gross margin, a multiplier or a percentage**; prices then update in real time when costs or hours change.
- **Equipment caution (2:09):** you can link materials to an equipment record and use equipment as the "task," but the equipment's own cost is not counted, so he prefers **services as the starting point**.
- **How ready are companies? (3:00 to 3:28):** by his guess only about **25 to 30% at most** have the prerequisites in place (a biased sample, since customers come to him for help).
- **The hardest step (3:53):** picturing the **average materials each task uses**. Add them in the desktop UI (open a service, then the materials and equipment tabs, with quantities) or load from Excel.
- **The 80/20 rollout (4:19 to 7:15):**
  - **First set every service to static pricing**; if you enable dynamic pricing straight away, many services calculate to **$0**.
  - Build the dynamic pricing rule with the right categories; you can **preview** the dynamic price on each service before it goes live.
  - Then **turn static pricing off one service at a time**, "slowly but surely."
  - Start with **install items** (AC, furnace, coils) and **install side items** (gases, permit fees); they are the biggest outliers.
  - Keep static prices where you want them (his example: a **$99 tune-up special**) but **still link materials** so you see the cost; one company found it was spending **$105 in materials on a $99 tune-up**.
- **Rule setup (7:41 to 9:22):**
  - Select **price book categories** (categories added later are **not** included automatically).
  - Choose a markup: percent, multiplier or **gross margin**.
  - Optionally round to the nearest dollar or $10, add an **after-hours fee**, and build **price levels** (for example level 1 base, level 2 +10%, level 3 +15%), which avoids duplicate weekend or tiered price book items.
  - Save: services in those categories that are not static now use the dynamic price. On a service you can see **the math** (materials times markup plus hours times labor rate) and optionally **generate member pricing**.
- **Why customers like it (9:47 to 11:54):** you only **update the cost**; technicians just **download the latest price book**. It also forces you to **attach materials to tasks**, which makes job costing possible; "all that reporting you pay for is useless if you don't feed it data" (the Ferrari to the grocery store line).
- **Safety behavior (11:54 to 14:04):** changing a cost updates the price book but **existing estimates and invoices keep their original price** (a $5,000 estimate stays $5,000 even if the price book now says $5,500). A **yellow icon** lets you update it manually; this preserves the integrity of what you presented, and many companies expire estimates after about seven days.
- **Client-specific pricing (14:04 to 19:40):**
  - It is "what dynamic pricing is for time and materials": the price is generated **when the item is added to an invoice**, from a rule based on **the customer** (for example zip code, or a commercial rate sheet agreed with a customer such as a restaurant chain), not the task.
  - Works from **chargeable materials and equipment**; services charged under CSP are a static amount.
  - Requirements are lower: **accurate costs on materials and equipment** (no cost, no price) and some labor services.
  - It is set up in a **wizard** like dynamic pricing, with markup plus **exceptions** (remove specific tasks or categories; add exceptions so rules do not clash).
  - A recent update lets you **exclude price book categories**, enabling a **hybrid** where some business units use dynamic pricing and others CSP (typically residential dynamic, commercial CSP).
  - Like dynamic pricing, **invoice prices do not change** after the cost changes, and a material can be set to a fixed static price.
- **Gotchas (19:40 to 21:49):** with a hybrid approach, **segment categories and set filters carefully** (for example CSP only for commercial customers), **test in the practice environment first**, then replicate to live. Most companies pick one; some use both. Mistakes are usually found live (technicians or the office report a wrong price) and with **20,000 to 30,000** price book tasks you cannot inspect them all.
- **Titan Wizards (21:49 to 24:49):** a certified provider with no contracts, monthly subscription, a price book department, tiered service levels; he built a go-live company's install price book in about **three to four hours** at Pantheon. Both features are described as **core** (the host says no extra fees; they sit under the price book).

## Timestamped walkthrough

- **1:17 What dynamic pricing is; prerequisites.**
- **3:53 Linking materials; static-first rollout.**
- **7:41 Rule steps: categories, markup, rounding, price levels.**
- **9:47 Benefits and the effect on job costing.**
- **11:54 Watch-outs: estimates and invoices do not auto-update.**
- **14:04 Client-specific pricing.**
- **19:40 Hybrid setups, testing, and gotchas.**
- **21:49 Titan Wizards and price book help.**

## Numbers (speaker's)

- Prerequisites in place at only about **25 to 30%** of companies (a guess).
- **$99** tune-up with **$105** of materials; **$5,000** estimate versus **$5,500** current price book price.
- Price levels example: level 2 **+10%**, level 3 **+15%**.
- Price books with **20,000 to 30,000** tasks; an install price book built in **3 to 4 hours**.
- Estimates commonly expire after **7 days**.

## Tools and features mentioned

ServiceTitan price book, dynamic pricing (rules, categories, markup types, rounding, after-hours fee, price levels, member pricing), static pricing flag, client-specific pricing wizard (filters, exceptions, category exclusion), materials and equipment on services, estimate and invoice update icon, practice (Next) environment, Excel import, Titan Wizards.

## Action checklist

1. Link average **materials** (and equipment) and **sold hours** to your services, starting with installs.
2. Mark every service **static** before enabling dynamic pricing.
3. Build the dynamic pricing rule with the right categories; check the preview and the math.
4. Flip services to dynamic gradually; re-check any categories added later.
5. Add costs even to static-priced items (such as a $99 tune-up) to see real margin.
6. Remember existing estimates and invoices keep their price; use the yellow icon deliberately.
7. For commercial or time-and-materials work, set up CSP with filters and exceptions that do not collide with dynamic categories.
8. Test in the practice environment before replicating to live.

## Caveats

- One consultant's view; the 25 to 30% adoption number is his own guess, and he says he does not set up CSP very often ("I don't know it 100% by heart").
- The episode ends with a promotion for his company.
- Names are caption-spelled ("Cosette").
- No screens were reviewed; UI details come from his verbal description.

## Topic tags

price-book, dynamic-pricing, client-specific-pricing, csp, flat-rate, time-and-materials, margins, markup, job-costing, materials, static-pricing, commercial, practice-environment, titan-wizards

## Value rating

**4 / 5.** Concrete, safe rollout advice (static first, preview, flip gradually) and a clear explanation of dynamic versus client-specific pricing; one consultant's view with some guesses.
