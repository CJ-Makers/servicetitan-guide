# Getting Started with ServiceTitan Inventory Management | Podcast Ep. 01 | Mastering ServiceTitan

- **Link:** https://www.youtube.com/watch?v=BWjk7gp4N_I
- **Uploaded:** 2024-07-25 · **Length:** 25:08 · **Views:** 4,514
- **Category:** Podcast, Mastering ServiceTitan (inventory setup, counts, price book prep, practice environments, the people problem) · **Rank:** #115 · **Tier:** P1
- **Speakers (as stated):** host (name omitted); guest (name omitted), head of IT at Nice Home Services (NHS) in Virginia, who moderates the inventory and purchasing chat in the ServiceTitan Masterminds Facebook group
- **How I watched it:** whole transcript (auto-captions, English). Triage said SPEECH-LED; audio interview, no frames reviewed.
- **Age warning:** July 2024 (the first episode of the series). The inventory module has evolved; the guest also exported to QuickBooks Desktop, which colors some advice.

## Summary

A practical starter guide to **inventory management** from a company that moved from a messy **QuickBooks Desktop** inventory (warehouse value looked inflated by about **$200,000**) to ServiceTitan's inventory module. The guest's advice: **clean the physical warehouse into labeled bins**, **assign materials to price book tasks with accurate costs**, **start small (track equipment first, the 80/20 approach)**, **do the first count when nothing is moving** (evening or a closed day), **run POs inside ServiceTitan**, **practice in the practice and Next environments**, expect **never 100% accuracy**, and treat the **human factor** (warehouse manager, technicians entering materials) as the hardest part.

## What to take from it

- **What inventory management is (1:52 to 2:43):** a system of modules (**purchase orders, returns, inventory counts, transfers, adjustments**) that mirrors what physically happens in the warehouse; anything done physically must be entered in the system or you create errors.
- **Tax day disaster (2:43 to 4:28):** their old QuickBooks Desktop inventory had "virtually no guard rails" (the person managing it could change anything); around the end of 2021 the warehouse looked **bloated by about $200,000 or more** compared with reality. They recounted from scratch and went **all in on ServiceTitan's (then new) inventory module**, with some repercussions but "pretty painless."
- **Who needs it (4:28 to 6:14):** some let a vendor replenish from a template or estimate by guesswork. He calls no inventory management at **$20 to $50 million a year a red flag**, while a company under **$1 million with 5 to 10 employees** may not need the full thing; ServiceTitan lets you enable it at different levels. Tracking gets you close to real material cost, which helps pricing and profit numbers.
- **The painful part (6:14 to 7:05):** "the most painful part about inventory is not tracking the actual materials, it's the human factor."
- **First step 1: price book (7:05 to 8:21):** assign materials to **tasks with average quantities and correct costs** (for example refrigerant and bolts for an AC tune-up); you then see **job costing and gross profit** from the price book even before turning inventory on.
- **First step 2: physical warehouse (8:21 to 9:11):** organize everything in **bins** (A1, A2, B1 and so on), label them, and record the locations in ServiceTitan templates so transfers show where each part lives. Doing only steps 1 and 2 already helps.
- **Counts (9:11 to 9:57):** inventory is **never 100% accurate**; count **each truck and the warehouse about monthly** and adjust, like a regular haircut.
- **Go-live mistake (9:57 to 11:42):** they started on a **weekday**; as jobs completed, inventory depleted and caused **export errors** mid-count. **Do your count when things are quiet** (evening after trucks return, or a day you are closed such as Sunday): "inventory is your backpack; you need it to stay still for a second." A warehouse count takes a couple of hours; once enabled ServiceTitan tracks all warehouses and trucks, so adjust trucks as you go.
- **80/20 approach (11:55 to 14:07):** a small shop can track **only equipment** (big items, perhaps thermostats), then add bolts, sheet metal, gases later. **Refrigerant (R-410A)** is often regulated and worth tracking to detect loss. **Decide your unit of measure** (bottle, pound, box of screws); ServiceTitan has a unit-of-measure field that is not displayed anywhere useful, so he **puts it in the item description and inventory templates**.
- **Gotcha (14:07 to 15:06):** to track an item you must buy it through **POs in ServiceTitan**; if you later switch a non-inventory item to inventory-tracked (or serial-tracked), you may need to **create a new item and deactivate the old one**, especially with a **QuickBooks Desktop** export, causing duplicates.
- **Prerequisites (15:06 to 18:14):** clean price book with materials, **use POs** (otherwise you rely on adjustments, which are hard to audit; "follow the process as much as possible"). Before going live, have a warehouse associate or two spend **one to two hours a day for one to two weeks** practicing: run sold estimates through your normal ordering process and watch inventory move.
- **Practice versus Next (16:01 to 18:08):** both are non-live copies. **Next** is the upcoming version, refreshed with live data **about weekly** (sometimes skipped) and tends to be **laggy or unstable**; **practice** is refreshed **only with each update** and is usually the more stable "best friend." Switch between them as needed.
- **Inventory mobile app (18:14 to 19:15):** a simplified interface for the warehouse; put **small tablets on shelves** with tailored users so staff can do **transfers, receiving and counts** on the spot, rather than on a laptop.
- **The human factor (19:15 to 22:00):**
  - You need a **warehouse manager who will not fudge numbers**.
  - **Lock down the warehouse** and restrict who can transfer stock ("kids in the pantry").
  - **Teach technicians to add materials to the invoice**; not every material is on the task.
  - Their ongoing struggle: technicians adding items wrong or in the wrong place.
  - Mindset: **60 to 70% accurate beats 0%**; you can spot cost anomalies (for example a $60 roll of tape) and fix them "like bugs."
- **MyHAC Tools (22:25 to 23:47):** a small service the guest built with a colleague, **myhactools.com** (captions "myhack"), whose **calendar sync** pushes ServiceTitan appointments with job details to **Google Calendar or Outlook** (useful for salespeople); a free API version was discontinued.
- **Host's action items (24:10):** (1) clean the warehouse into labeled bins; (2) clean the price book with materials assigned to tasks; (3) start with equipment in inventory; (4) aim for 60 to 70% accuracy and refine; avoid all-or-nothing thinking.

## Timestamped walkthrough

- **0:07 Intro and the guest's background.**
- **0:35 What inventory management is (chapter).**
- **2:53 The tax day disaster.**
- **4:24 Risks of poor management.**
- **5:31 Overcoming inventory fear.**
- **7:08 First steps to organization.**
- **9:09 Importance of inventory counts.**
- **9:57 Lessons from going live.**
- **11:55 The 80/20 approach.**
- **14:07 Prerequisites for success.**
- **16:01 Using practice environments.**
- **18:14 The mobile app.**
- **19:15 Managing the human factor.**
- **21:04 Continuous improvement.**
- **22:25 MyHAC Tools.**
- **23:47 Final summary.**

## Numbers (speaker's)

- Warehouse value looked inflated by about $200,000 or more (2021).
- Red-flag size: $20 to $50 million without inventory management; maybe not needed under $1 million and 5 to 10 employees.
- Count trucks and warehouse about monthly; pre-launch practice 1 to 2 hours a day for 1 to 2 weeks.
- Accuracy target: 60 to 70% is far better than 0%.
- Refrigerant jug example: a 20 lb jug with about 16 lb left.

## Tools and features mentioned

Inventory module (purchase orders, returns, counts, transfers, adjustments), price book tasks with materials and costs, job costing, bins and locations, practice and Next environments, inventory mobile app, QuickBooks Desktop, ServiceTitan Masterminds Facebook group (inventory and purchasing chat), MyHAC Tools calendar sync (Google Calendar, Outlook).

## Action checklist

1. Organize the warehouse into labeled bins and record locations.
2. Assign materials with costs and average quantities to price book tasks.
3. Decide units of measure and note them in descriptions or templates.
4. Start by tracking equipment; add small parts later.
5. Practice in the practice and Next environments for one to two weeks.
6. Do the first count when no jobs are running; then count trucks and the warehouse monthly.
7. Run all purchases through POs; restrict who can transfer stock.
8. Train technicians to put materials on invoices.

## Caveats

- 2024 interview from one company; some advice is tied to QuickBooks Desktop integration and may differ for other accounting setups.
- Inventory module details have evolved since July 2024.
- The guest promotes his own paid tool.
- Captions garble the guest's surname and the tool's name.
- No frames reviewed.

## Topic tags

inventory, inventory-management, purchase-orders, price-book, job-costing, inventory-counts, warehouse, bins, unit-of-measure, practice-environment, next-environment, inventory-app, quickbooks-desktop, human-factor, mastering-servicetitan, 2024

## Value rating

**4 / 5.** A grounded, step-by-step starting plan with concrete pitfalls (count timing, unit of measure, converting items later, practice versus Next); one company's view and somewhat dated.
