# Auto Update PriceBook Material Costs Based On Vendor Bills!

- **Link:** https://www.youtube.com/watch?v=ZV9dC1F61-M
- **Uploaded:** 2022-05-26 · **Length:** 8:37 · **Views:** 8,873
- **Category:** Tutorial (purchasing workflow) · **Rank:** #464 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said MIXED with 16 "click here" cues at 0:32, 1:38, 3:20, 4:26 and 5:41; frames could not be downloaded, so the steps follow his narration). Uploader chapters: Intro 0:00, Purchasing 0:34, Receiving 1:38, Vendor Bill 4:20, Dynamic Pricing 6:52.
- **Age warning:** Recorded **May 2022;** he says **Dynamic Pricing** "is coming or maybe even here." Menu names may have moved.
- **Caption quality:** machine-generated, mostly clean (the accounting product Intacct is captioned "intact").

## Summary

Shows how to **update price book material costs automatically from a vendor bill** by changing one setting: turn off **"automatically create a bill when a PO is received"** so the **receipt waits** until the vendor's bill arrives. When your accounts-payable person creates the bill from the receipt, they can fix any unit cost and flip a toggle that **updates the price book.** His recommendation: it's one extra step, but it keeps **job costing** accurate and makes **Dynamic Pricing** more valuable.

## What to take from it

- **Prerequisite (0:28 to 0:54).** You need the **Purchasing** module (or full **Inventory**); he recommends asking your CSM for at least Purchasing, since "most don't need full inventory."
- **Walk through a PO (0:54 to 2:09).** Create a PO, **Create as sent** (marks it sent without emailing), then find it under **Sent.** Each ServiceTitan step mirrors a real-world milestone.
- **Receiving (2:09 to 3:01).** Click the PO number, **Receive.** The point of this step is **quantity received matches what actually arrived.** You can edit unit cost here, but don't: you don't yet have the vendor bill. **Save** creates a **receipt.**
- **The setting (3:01 to 3:54).** **Settings (cog) > Purchasing > Configuration > "Automatically create a bill when a PO is received."** It's **on by default,** which copies the receipt into an identical bill. **Uncheck it** so the receipt sits until the real bill arrives.
- **Vendor bill step (4:20 to 6:27).** **Receipts > open the receipt > Actions > Create bill.** Now the main check is **unit costs** (still verify quantities: a mismatch means the vendor over-billed or the warehouse mis-received). If a cost changed (example: **half-inch gas regulator $30 to $35**), **edit it and turn on the toggle to update the price book,** add shipping or tax, **Save.** The bill is ready to push to **QuickBooks** (bills live under **Accounting > Accounts Payable**).
- **Why it's worth the extra work (6:27 to 7:19).** Price book **material costs stay current,** giving **more accurate job costing.** With **Dynamic Pricing,** sell prices can automatically follow a formula based on material cost, so an up-to-date price book matters even more. His "official" recommendation: **uncheck the box and create bills manually.**
- **Intacct users (7:19 to 7:45).** They export **receipts** (not bills) to the accounting system, which is why unit cost is editable in the receiving step; he still recommends **creating the bill manually in ServiceTitan** to keep the price book current.

## Numbers (speaker's)

- Example cost change **$30 to $35;** five workflow stages: PO, sent, received (receipt), bill, price book update.

## Tools and features mentioned

**Purchasing / Inventory modules,** **purchase orders,** **receipts,** **vendor bills,** **price book cost update toggle,** **Dynamic Pricing,** **QuickBooks,** **Intacct,** **CSM.**

## Action checklist

1. Make sure Purchasing is enabled.
2. Uncheck "Automatically create a bill when a PO is received."
3. At receiving, verify quantities only.
4. When the vendor bill arrives, create the bill from the receipt and correct unit costs.
5. Toggle "update price book" before saving.
6. Review quantities against the warehouse receipt.

## Caveats

- 2022 screens; the added step costs office time; the toggle changes the price book cost for that vendor, so confirm the vendor cost is the one you want in the book; Dynamic Pricing status may differ today.

## Topic tags

servicetitan, purchasing, price-book, vendor-bills, job-costing, dynamic-pricing, accounts-payable, tutorial, 2022

## Value rating

**4 / 5.** A concrete, replicable workflow that fixes a common pricing and costing drift; the screen details are a few years old.
