# MAJOR Accounting improvements! Introducing: The Touchless Journal Entry Integration

- **Link:** https://www.youtube.com/watch?v=kKD868xCBWE
- **Uploaded:** 2024-08-12 · **Length:** 25:27 · **Views:** 6,526
- **Category:** Tutorial (accounting integration: journal entries, accounting periods, bank deposits, audit trail) · **Rank:** #134 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd" at ServiceTitan
- **How I watched it:** full transcript only. Frames were unavailable: video download is not possible in this setup (only metadata and captions). Screens (settings pages, a QuickBooks test account) are as narrated, not seen.
- **Age warning:** August 2024, and an editor's note at the start says the features were **rolling out slowly over Summer 2024**. He also says one quirk (how "export status" updates) would change by about the **Fall 2024 release**, so that part may be out of date.

## Summary

ServiceTitan can now generate **journal entries (JEs)**, the "universal language" of accounting. For **QuickBooks Online and Sage Intacct** (and, "soon, not quite yet," **Xero**), a new **touchless journal entry integration** syncs near real time (**every 2 minutes**) with **no manual batch, post and export** for invoices and payments, lets you **keep editing transactions for a period you define**, and removes about **99% of export errors**. It is **not** touchless for **QuickBooks Desktop** (manual JE import only). It works because it sends only **what happened to the money, in which GL account and class**; the rest of the detail lives in ServiceTitan and AR collapses into **one "ServiceTitan Customer"** in the accounting software. The video covers prerequisites, switching, accounting periods, bank deposits, and the audit trail.

## What to take from it

- **Why it removes export errors (3:29 to 5:32).** The old **document-based** integration exported each invoice as an invoice, so customer names, items and more had to **match exactly** or you got an error or a **duplicate customer**. The JE integration sends only the **GL account and class** for each money movement. All AR and payments post to a single **"ServiceTitan Customer."** The document-based integration **is not going away**, but he recommends switching for most companies.
- **Before you switch (5:32 to 10:55).**
  1. **You can no longer pull AR reports from the accounting software;** use **ServiceTitan's AR reports.** Only suitable if the **whole company** runs on ServiceTitan.
  2. **GL account names must match exactly** (Settings, Accounting, **General ledger accounts**, versus your chart of accounts).
  3. **Classes must match** and map to **business units** (Settings, Business units, edit, **QuickBooks tab**). **Colons mean subclass** (Glendale:HVAC means HVAC under Glendale), so use them deliberately.
  4. **Two new transaction types** appear under Settings, Accounting, **Journal entries and auto batching**: **applied payments** and **bank deposits**.
  5. **Customer deposits:** strongly turn on the **deposits workflow** (Settings, **Invoicing and payment collections**) with deposits going to a **customer deposits liability GL account**; when applied to an invoice the revenue moves out of the liability, hits AR, and an **applied payment JE** offsets it. Previously QuickBooks Desktop only; now Online and Intacct too. **Without it, deposits can create negative AR.**
  6. **Bank deposits:** payments are **grouped into a bank deposit in ServiceTitan** and exported as **one deposit entry**, so no regrouping in the accounting software. Grouping is only needed for payments **not** through **ServiceTitan Payments** (cash, scanned checks); ServiceTitan Payments transactions export as bank deposits automatically and auto-reconcile. **Process:** **Accounting, Customer payments, Ungrouped payments tab**, check payments, **Actions, Add a deposit**, name, bank, date, **Add to deposit**; see it on the **Bank deposits** screen; set status from **open to deposited** when it clears.
- **Vendor bills and credits (10:55 to 12:10).** Exported as **categories, not line items** (for example "increased inventory by $500 and miscellaneous COGS by $100" instead of 100 lines). That avoids line item mismatches and the **negative inventory** problems in QuickBooks.
- **Enabling it (12:10 to 15:42).** **Settings, Accounting, Journal entries and auto batching**:
  - Under **export type**, click the pencil and choose **Journal entry summary** (recommended) for each transaction type; **Journal entry detail** gives customer names and descriptions but **more error risk** and isn't needed.
  - **Enable auto export** and set the **start date**; leave **"group journal entries by cadence and export type"** checked (fewer API calls).
  - Set **auto batch start date** to the same date; auto batch **daily**.
  - **Vendor bills and credits still need manual batch and export** (ServiceTitan can't know when you pay them unless you use ServiceTitan Payables, which is **paused for new signups**). Invoices and payments **no longer need batching or posting**.
  - **Accounting periods:** **Settings, Accounting, Accounting periods**: set the **fiscal year** and an **auto-close rule** (for example close on the 15th: on July 15 all of June locks). On the **Accounting, Accounting periods** tab you can **close a period, close through a date, or reopen** (permission-based). Closed periods can't be edited unless an admin reopens them.
- **Optional AR cleanup (15:42 to 18:37).** After switching, former customers' old AR balances sit on the QuickBooks AR report forever. If that bugs you: create a **manual AR journal entry dated the day before go-live**, **credit each customer's balance**, **debit the total to "ServiceTitan Customer,"** then **receive payment** to apply each customer's invoice to the credit so they drop off. He calls it **tedious and unnecessary** ("only if you're anal").
- **Using it (18:37 to 24:00).**
  - An invoice **creates a JE when the job is completed** (invoice date populates). New fields **post date** (the JE date, **not** the old batch posting) and **period status**.
  - **Sync:** within **2 minutes**; check **Accounting, Journal entries** for **in progress, synced, or error** status.
  - **Don't edit or delete the synced journal entries directly in QuickBooks** ("it's a touchless integration, so no touchy"); that causes errors. Keep GL and class names in sync.
  - Each QuickBooks JE's **memo field has a URL** back to the ServiceTitan JE record, with **Transactions** and **Details** tabs, which is why **summary** is enough.
  - **Export status** on an invoice stays **pending until the accounting period is closed**, and **payroll** needs last week's invoices marked **exported**. Use **partial close**: **Accounting, Accounting periods, click the period number, Actions menu, "Close through date"** (up to the payroll week). **In this initial release, "close through date" is the only way to get "exported"**; closing the whole period or auto-close **leaves them "pending."** He says this quirk will change.
- **Accounting audit trail (24:00).** On the **Accounting** screen: every accounting change (for example a task price edited, with **before and after**), searchable by record number and **filterable by record type, user and date**, with editable columns and **download to spreadsheet**.

## Timestamped walkthrough

- **0:00 What is this** · **3:29 How it eliminates export errors** · **5:32 Things to know and do before switching** · **10:55 Vendor bills and credits** · **12:10 Enabling the integration** · **15:42 Cleaning up AR (optional)** · **18:37 Using the integration** · **24:00 Accounting audit trail** · **24:48 Outro**

## Numbers (speaker's)

- Sync every 2 minutes; about 99% of export errors eliminated.
- Example: $500 inventory plus $100 misc COGS on a 100-line bill; AR example balances $629.10 and $81.
- Auto-close example: the 15th of the following month.

## Tools and features mentioned

Journal entry integration (summary and detail), QuickBooks Online, Sage Intacct, Xero (coming), QuickBooks Desktop (manual only), GL accounts and classes, business units (QuickBooks tab), applied payments, bank deposits, deposits workflow and liability GL, ServiceTitan Payments, ServiceTitan Payables, auto batching and auto export, batch export screen, accounting periods (close, close through date, reopen), accounting audit trail, payroll export status.

## Action checklist

1. Confirm **everything** runs in ServiceTitan; learn ServiceTitan AR reports.
2. Make **GL names and classes match** exactly; use colons only for subclasses.
3. Turn on the **deposits workflow** with a **liability GL account**.
4. Set export type to **journal entry summary**; enable **auto export** and set a start date; auto batch daily.
5. Set **accounting periods** and an auto-close rule; use **close through date** for payroll.
6. Group non-ServiceTitan-Payments deposits into **bank deposits** and mark them deposited.
7. Keep exporting **vendor bills and credits** manually; never edit synced JEs in QuickBooks.
8. Use the **accounting audit trail** for investigations.

## Caveats

- Frames unavailable; screens as narrated. **August 2024 snapshot:** rollout, Xero availability, the "close through date" quirk and Payables status can all have changed.
- Captions garble the presenter ("cob", "BL CL nerd") and "Xero" ("zero"); I used the product names.
- The video assumes accounting knowledge, as he says.

## Topic tags

accounting, journal-entries, touchless-integration, quickbooks-online, sage-intacct, xero, accounting-periods, bank-deposits, customer-deposits, applied-payments, vendor-bills, auto-batching, export-errors, audit-trail, payroll, gl-accounts, classes, 2024

## Value rating

**5 / 5.** A thorough, accurate, step-by-step how-to for a major workflow change, with prerequisites, exact settings paths, pitfalls (deposits, negative AR, don't edit JEs, export status) and an optional cleanup; dated by one known quirk, and not visually verified.
