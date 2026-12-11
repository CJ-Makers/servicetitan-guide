---
topic: accounting-integrations
title: Accounting and QuickBooks/Intacct integrations
last_verified: 2026-12-10
newest_video_source: 2026-10-27
help_articles_checked: 32
---
# Accounting and QuickBooks/Intacct integrations

## Quick answers
1. **Which integration style should I use?** QuickBooks Online (QBO) and Sage Intacct: Touchless Integration, where journal entries sync automatically and invoices and payments need no batch, post or export. QuickBooks Desktop (QBD): the ServiceTitan Web Connector plus batch, post, export. See "How to move to Touchless Integration" and "How to install the ServiceTitan Web Connector". [D][V:kKD868xCBWE]
2. **How fast does Touchless sync?** About every 2 minutes. An entry is created once the invoice has a date (the job is completed) and edits resync while the accounting period is open. See "How to move to Touchless Integration". [D]
3. **Does it cost extra? Who turns it on?** Account configuration by Support or your Customer Success Manager (CSM) is required. A partner said in 2025 it is a core feature, not a Pro add-on; confirm with your CSM. See "What this covers". [D][V:Cs6RwAdWRs8]
4. **What has to match between ServiceTitan and the accounting software?** GL account names (and numbers for Intacct), class names, and no special characters such as apostrophes. Mismatches cause most sync errors. See "How to set up GL accounts and map pricebook items". [D][V:Cs6RwAdWRs8]
5. **How do QuickBooks classes work?** Put the class name on each business unit's QuickBooks tab; the class must already exist in QuickBooks. Classes are optional. See "How to map business units to classes". [D]
6. **An export failed. What do I do?** Read the error in two parts (what record, then why), fix the cause, then re-export. If a batch partly exported: unpost, unbatch the failures, post, re-export. See "How to read and fix export errors". [D]
7. **Can I edit an invoice after it exported?** Touchless: yes while the period is open. QBD: with the edit-and-sync permission. Otherwise create an adjustment invoice. Closed periods must be reopened first. See "How to edit an exported invoice". [D]
8. **Payroll and AR reports want the "Exported" status but Touchless does not set it.** Close the accounting period (or use Close Through Date); the transactions are marked Exported and show as bypassed. See "How to use accounting periods". [D]
9. **When should I close the period?** The help center recommends closing by the 28th using Auto-close. See "How to use accounting periods". [D]
10. **Customer deposits create negative AR.** Turn on the deposit workflow and send deposits to a customer-deposits liability GL account. See "How to handle customer deposits and bank deposits". [D][V:kKD868xCBWE]
11. **How do I set up deferred revenue for memberships?** Five steps: liability and income GL accounts, two pricebook items, invoice templates, recurring service types, membership types. See "How to set up deferred revenue". [D]
12. **Do vendor bills and inventory adjustments export?** Bills export in batches (not as Touchless journal entries); QBD takes bills but not POs; QBO does not take inventory adjustments. See "How to export bills, POs and inventory". [D]
13. **What does my accountant need from ServiceTitan?** AR reconciliation and AR detail reports, journal entry downloads, bank deposits, tax reports, audit trail, deferred revenue reports. See "How to give your accountant what they need". [D]
14. **How do I run month-end close?** Clear unsynced items, reconcile AR and AP, close the period in ServiceTitan, then lock QuickBooks. See "How to close the month". [D]
15. **Should vendor bills live in ServiceTitan too?** Partners recommend one bill process inside ServiceTitan (Accounts Payable) so job costs are actual and fewer people touch QuickBooks. See "How to set up and run Accounts Payable". [V:jbMksLQBDZU][V:PuUc_o9svDs]

**Contents:** What this covers | Before you start | Procedures (choose a method, connect QBO, install the QBD Web Connector, GL accounts, classes and business units, Touchless, deposits, batch/post/export, bills POs inventory, export errors, edit exported invoices, accounting periods, deferred revenue, Accounts Payable, month-end, accountant handoff, refunds) | Best practices | Troubleshooting | Changed over time | Variants | Related guides | Official docs | Sources | Unverified

## What this covers and who it is for
- ServiceTitan is operational software that pushes the financial results into QuickBooks Desktop, QuickBooks Online or Sage Intacct (Xero is also mentioned in the help center). Applies to all trades and business types; Ramp card expenses are listed as available in Core, Pro and Max. [D][V:S5UXEgeHuss]
- Covers: connecting the software, GL accounts, classes and business units, Touchless journal entries, batch/post/export, export errors, accounting periods, deferred revenue, Accounts Payable (bills) essentials, month-end close, and the accountant handoff.
- Needs Support or your CSM to enable: Touchless Integration, journal entries and accounting periods, the Web Connector for QBD, Accounts Payable (Purchasing Module required), 3-way matching, bill approvals, and Ramp. [D]
- Typical roles: administrators, office employees, managers, accountants and bookkeepers. [D]
- Out of scope here: payroll (see payroll-timekeeping), pricebook design, job-costing analysis (see job-costing-profitability).

## Before you start
- **Know your accounting platform.** QBD, QBO and Intacct behave differently (see the comparison under "Connect QBO" and "Install the Web Connector"). [D]
- **Be a QuickBooks admin.** Exporting to QBD requires an admin login in QuickBooks, and only QBO admins can connect business units. [D]
- **Permissions to check (Settings > People > Employees > Permissions, or Role Permissions):**
  - Journal entries: *View journal entry landing page*; *Journal Entry Action - Remove Sync Data*; *Journal Entry Action - Exclude From Syncing* and *Include In Syncing*; *View Adjustment $ Value* (inventory adjustment costs). [D]
  - Accounting periods: *Accounting Period Management*, *View Accounting Periods*, *View Accounting Period Details*, *Open Period*, *Close Period*, *Open Transaction Type*, *Close Transaction Type*, *Accounting Period Settings* (plus view-only and edit-only variants). Keep open/close with a few people. [D][V:jvHRn053T_0]
  - Editing exported work: *Allow edit and update of previously exported transactions* (QBD). [D] An older *edit exported payments* permission also existed. [V:bY1CeTOHc8w]
  - Payables: *Payables*, *Configure Approval Workflows*, *View Bills & Statements*, *Add/edit expenses* (Ramp). [D]
  - GL-based costing views: *Access Financial Dashboard*, *View Job Financials*, *View Balance Fields*, *View Revenue Field*, *View Cost Fields*. [D]
- **Data to have ready:** your accounting chart of accounts, the list of classes, which business unit maps to which class, and a current AR reconciliation (ServiceTitan versus the accounting software). [D][V:Cs6RwAdWRs8]
- **Price book first.** Every item needs the right GL account before any export works. A price book fix is also the usual fix for repeated errors. [D][V:1ELbzK7S9Dk]

## Step-by-step procedures

### How to choose between document-based export and Touchless Integration
1. List what you use: QBD (Touchless not available), QBO or Intacct (Touchless available). [D]
2. Document-based (the older way) exports each invoice as an invoice. Customer names, items and other fields must match or you get errors and duplicates. [V:kKD868xCBWE]
3. Touchless sends only journal entries: the GL account and class for each money movement, not customer or item detail. Summary AR collapses into one "ServiceTitan Customer" in QuickBooks. [V:kKD868xCBWE]
4. Touchless means ServiceTitan becomes your AR subledger; run AR reports in ServiceTitan, not QuickBooks. The whole company must run its AR and payments through ServiceTitan. [D][V:kKD868xCBWE]
5. You can keep the document-based method; it is not going away. Most partners recommend switching when you are on QBO or Intacct. [V:kKD868xCBWE][V:Cs6RwAdWRs8]

### How to connect QuickBooks Online (and what differs from QBD)
1. Ask your CSM to enable the QBO integration (account configuration; outside the US, extra configuration; Canadian users need the QBO International Edition configuration). [D]
2. Go to **Settings > Integrations > QuickBooks Online**. [D]
3. Find the business unit and click **Connect** (or select several and click **Connect** at the top). [D]
4. Log in to QuickBooks Online as an admin in the pop-up. The screen then shows each business unit as connected. [D]
5. Alternative for non-admin staff: after your first batch is posted, use the batch menu and **Export to QuickBooks Online**; the first time you will be asked to log in, which links each business unit. [D]
6. To disconnect: same screen, select business units, **Disconnect**, confirm. [D]
7. Mac users can connect to QBO directly; no web connector is needed. [D]

Key QBD versus QBO differences from the help center: [D]
- Customers: QBD adds an export ID number to the name; QBO does not, so keep same-name customers distinguishable yourself.
- Purchase orders: QBD exports bills only, not POs; QBO can export a PO as a single item holding the whole cost.
- Inventory sites: multiple sites need the QuickBooks Advanced Inventory add-on in QBD; QBO supports one site.
- Editing exported invoices: supported in QBD (edit and sync); not in QBO.
- Export errors: QBD errors show in the Export Error Report and a pop-up; QBO errors show in the Pending Export Report.
- Sales tax: in QBO it can only come from ServiceTitan.
- Switching QBD to QBO: remove the ID numbers from customer names in QBD first, or QBO creates duplicates; then manually apply the first payments to invoices. Contact your CSM (as an admin) to activate QBO sync.

### How to install the ServiceTitan Web Connector (QuickBooks Desktop)
1. Ask your CSM to enable it. Plan about 30 minutes to install plus up to an hour to review the reconciliation files. [D] (A 2020 video said about three hours.) [V:tweLLUBc2NQ]
2. Turn off auto-run on any old web connector first; it stops working once the new one exports. [D]
3. Install it on the computer or server that holds the QuickBooks file (the remote machine if you connect remotely). Hosted QuickBooks providers must be told and may charge; QuickBooks Desktop 2022 needs 64-bit Windows. [D][V:tweLLUBc2NQ]
4. Go to **Settings > Integration > QuickBooks Desktop**, then **QuickBooks Company Files > Connect a File**. [D]
5. Click **here** to download the installer (.msi), open it, accept the Windows warning (**More info > Run anyway**), follow the wizard. [D]
6. Click **Connect a File** again, **Proceed**, then **Open QBD WebConnector** (or open **ServiceTitan QBWC** from the system tray). [D]
7. If asked: server `go.servicetitan.com`, your tenant name (no spaces, not the ID number), and the token from the pop-up. Click **Next**. [D]
8. Open the company file in QuickBooks, click **Next**, confirm the file name and a unique connection name, click **Confirm**. [D]
9. Back in **Settings > Integration > QuickBooks Desktop**, click every **Edit** button and save, even with no changes. [D]
10. Run the reconciliation tools for customers, pricebook items and vendors; matched records appear on the *Synced Pairs* tab and can be re-run. Choose *customers* or *customer:jobs* once and do not toggle it later. [D]
- If you see an "invalid token" error, clear the tenant field and re-enter your tenant name. [D]
- Which version? If your accounting screen shows a QuickBooks batch-export feed, you are on the 2.0 connector. The 2.0 connector is needed for payment collections, inventory and bills. [V:tweLLUBc2NQ]

### How to set up GL accounts and map pricebook items
1. Create an account in ServiceTitan: **Settings > Accounting > General Ledger Accounts > Add Account**; enter **Name**, optional **Number**, **Type**, **Subtype**, **Save**. [D]
2. To rename accounts so they match QuickBooks: open the same screen, turn **Edit Mode** on, edit the **Account Name**. (The Touchless QBO article lists this under **Settings > Operations > General Ledger Accounts**; see Unverified.) [D]
3. Match the QuickBooks names exactly: spelling, spacing, capitalization, no special characters (apostrophes). Sub-accounts use **Parent Account:Sub-account Name**. [D]
4. Do not use, rename or deactivate the ServiceTitan default Accounts Receivable and Undeposited Funds accounts in QBO. Optionally create "ST-Undeposited Funds" so QBO's own workflow is untouched. [D]
5. Map every pricebook item: **Pricebook > Services/Equipment/Material > Actions > View/Edit**, then the **General Ledger Account** field on the **Details** tab. [D]
6. Intacct: fill both **Income Account** and **Expense Account** for items on Touchless; items that stay on the document process use the **Intacct GL Group** field. [D]
7. QBD: map the chart of accounts during setup (**Settings > Integrations > QuickBooks Desktop**, company file, **Edit** next to *Chart of Accounts Mapped*). Do not map Sales Tax Payable, Undeposited Funds, Accounts Receivable or Accounts Payable to item accounts; switch QuickBooks to single-user mode before GL changes. [D]
8. Bills need GL mapping too: non-item charges, sales tax, shipping and vendor discounts, before your first bill export. [D]
- Revenue on the modular dashboard counts only income items mapped to income GL accounts. [D]
- Price book mapping is the biggest source of Touchless sync errors in the first weeks: a rarely used item with the wrong GL, or a payment type mapped to the wrong GL. [V:Cs6RwAdWRs8]

### How to map business units to classes (QBO, QBD) and dimensions (Intacct)
1. **QBO:** turn on *Track Classes* in QuickBooks Online company settings, then create classes by hand (**Lists > All Lists > Classes > New**). A class that does not exist causes an export error. [D]
2. In ServiceTitan: **Settings > Operations > Business Units**, edit the business unit, open the **QuickBooks** tab, enter the **QuickBooks Class** name. Use a QBO admin login. [D]
3. With Touchless, sub-classes also sync: define the sub-class on the business unit and create the same one in QBO. A colon makes a subclass, so use colons on purpose. [D][V:kKD868xCBWE]
4. **QBD:** open **Settings > Accounting Integrations > QuickBooks Desktop**, the company file, then **Business Units Assigned > Edit**, and give every business unit its class. An unmapped business unit hides its invoices from the unbatched list. [D]
5. **Intacct:** first sync entities, locations, departments and classes (Intacct Onboarding Step 2; the GL master import tool is under **Settings > Integrations > Intacct > Tools > Run**). Then **Settings > Operations > Business Units**, edit the unit, **Intacct** tab, pick **Intacct Location**, **Intacct Department**, **Intacct Class**, save. Multi-entity Intacct requires a Location on every business unit. [D]
6. Use the same business-unit design for reporting: one income account plus classes beats duplicate pricebook items per department. Example: "Plumbing Sales" income account with Residential and Commercial classes, then run Profit & Loss by Class. [D]
- Checks accountants run first: business units used correctly and mapped, and ServiceTitan revenue matching QuickBooks revenue. [V:Z_OL8CqATHY]

### How to move to Touchless Integration (QBO or Intacct)
1. Ask Support or your CSM to enable it. Journal Entries and Accounting Periods must be set up first. [D]
2. **Reconcile AR first.** Compare ServiceTitan's AR to the accounting software's AR on one date. Differences cause over- or under-collecting. A partner's challenge: nearly nobody's QuickBooks AR matches the AR reconciliation report to the penny. Typical causes: old imports, a batch someone bypassed, or edits made inside QuickBooks. [D][V:Cs6RwAdWRs8]
3. Check GL names match, pricebook items are mapped, business units map to classes (or Intacct dimensions) and are connected. See the procedures above. [D]
4. Set up payment types (QBO: **Set up payment types in ServiceTitan**; Intacct: map payment types to GL accounts). [D]
5. Optional cleanup in QBO: empty the Undeposited Funds workflow, and for Summary entries consolidate customer-level AR into one customer with a reclass journal entry. Close old periods in the accounting software if you do not want history synced. [D]
6. Optional in ServiceTitan: batch and export everything open, then put all old ungrouped payments into one bank deposit while its export frequency is Manual, leave that journal entry unsynced, then switch to Real Time. [D]
7. Go to **Settings > Accounting > Journal Entries and Auto-Batching**. Click the pencil in each column and set (recommended when you use Purchasing or Inventory): [D]

| Transaction | Export type | JE cadence | Sync | Batch cadence | Separate by BU |
|---|---|---|---|---|---|
| Invoices | Journal Entry Summary | Daily | Real Time | Daily | No |
| Payments (Invoices) | Journal Entry Summary | Daily | Real Time | Daily | No (also not by payment type) |
| Applied Payments | Journal Entry Summary | Daily | Real Time | Daily | No |
| Bank Deposits | Journal Entry Summary - 1 Bank Row | Per Transaction | Real Time | Daily | No |
| Vendor Bills and Credits | Document - General Ledger | Daily | N/A | Daily | No |
| Inventory adjustment | Journal Entry Summary | Daily | N/A | Daily | No |
| Inventory transfers | Document | N/A | N/A | Daily | No |

8. In the *Journal Entry Settings* section set the **Auto-Export Start Date** (a past date backfills history; you cannot manually sync entries older than this date), tick **Group journal entries by cadence and export type**, and set the **Auto-Batching Start Date** to match. Changes apply going forward only. [D][V:kKD868xCBWE]
9. Summary is recommended; Detail adds customer names and job numbers but adds error risk. A partner advises real-time sync, not manual. [D][V:kKD868xCBWE][V:Cs6RwAdWRs8]
10. Turn on the deposit workflow (see the deposits procedure) and set accounting periods (see that procedure). [V:kKD868xCBWE]
11. **Watch for errors daily for the first month**: **Accounting > Journal Entries**, *Sync Status* column (Not Synced, In Progress, Synced, Excluded, or an error). Fix mapping errors as they appear; after about a month most users stop seeing them. [D][V:Cs6RwAdWRs8]
12. Each QuickBooks entry carries a link back to the ServiceTitan entry (QBO memo field; Intacct URL field). [D]

What to expect: [D]
- An invoice creates its entry when the job is complete and the invoice has a date. New invoice fields *Post Date* and *Period Status* appear.
- Editing a synced transaction deletes and recreates the entry in QuickBooks (lines are not merged). Never edit or delete synced entries directly in QuickBooks; changes there are not reflected in ServiceTitan.
- You still batch and post invoices for payroll and tax reporting purposes (Setup requirements article); see the periods procedure for the Exported-status workaround.
- Journal entries are not "applied" to each other in QBO or Intacct. Sales tax goes to a Sales Tax Payable account; use the *Tax Zone* and *Tax Zone Detail* reports for jurisdiction detail.
- Manual sync, exclude from syncing, and remove sync data live under **Accounting > Journal Entries > Actions** (QBO, Intacct, Xero). Business-unit changes can force a sync even when sync is set to manual.
- Downloads are .XLSX; Summary and Detail export types contain only posting lines. [D]

### How to handle customer deposits and bank deposits
1. Turn on the **deposit workflow** (the video places it under **Settings > Invoicing and payment collections**) and point deposits at a customer-deposits liability GL account. With it on, every payment is a deposit until applied; without it, a payment made before the invoice is final goes straight to AR. [D][V:kKD868xCBWE]
2. Result: applying a deposit to an invoice moves money from the liability account to AR, and an applied-payment journal entry offsets it. This avoids negative AR. Apply customer advances in ServiceTitan only, not in QuickBooks. [D]
3. Each payment generates three entries: payment record, applied payment, and bank deposit. [D]
4. Group payments into bank deposits: **Accounting > Customer Payments > Ungrouped Payments** tab, select payments, **Actions > Add to Deposit**, enter *Deposit Name* (or pick one), *Bank Account*, *Deposit Date*, **Add to Deposit**. [D]
5. Update status: **Accounting > Bank Deposits**, select, **Actions > Update Deposit Status**, choose the status, **Apply** (open, then deposited when it clears). [D][V:kKD868xCBWE]
6. ServiceTitan Payments creates automatic bank deposits that match settlements. Cash and checks must be grouped by hand. [D]
7. In the QBO bank feed, use bank matching on the deposit entry. QuickBooks only suggests matches by amount and date; verify the entry. [D]
- Pending card payments should clear in about 1 to 3 days; check failed and long-pending payments weekly. [V:UAyxdVhglsE]
- A deposit lives in one batch only. Locking a period also locks its bank deposits (since late 2024). [V:UAyxdVhglsE][V:7wMuBo0YAjg]

### How to run the daily batch, post and export routine (document-based, QBD or QBO or Intacct)
1. Review the day's invoices first (**Accounting > Invoices**, the Transaction Hub). Use the *Needs Review*, *On Hold* and *Reviewed* buckets, click the row (not the invoice number) to open the flyout, mark **Reviewed**, click **Next**. [D][V:UAyxdVhglsE]
2. Go to **Accounting > Batch/Export Transactions**. **Select a batch > Create a new batch**; name it with date, type and business unit (batches cannot be renamed or deleted). [D]
3. Add invoices with **Batch** per row, or **Select All** / **batch selected**. Invoices appear only after the job is complete. [D]
4. **Select a batch > Post the selected batch > OK.** [D]
5. Export from the batch menu: **Export to QuickBooks** (admin login) or **Export to Intacct**. Export invoices before payments or you get an "invoices not posted" warning. [D]
6. Split duties: office or dispatch builds batches and reviews invoices; accounting posts and exports. [D][V:ayzD4ddQ91I]
7. **Auto-batching:** **Settings > Accounting > Journal Entries and Auto-Batching**, click **Edit** under *Batch Cadence*, pick Daily, Per Transaction, Weekly, Monthly or Manually, set the **Auto-Batching Start Date**. It runs about 100 transactions per 2 minutes, so a past date creates a backlog. You still review and export by hand. **Restore to Default** sets everything to Daily except Payments (Invoices) to Manually. [D]
8. Partner recommendation (2023, 2024): invoices daily, bills daily, payments manual so batches match bank deposits; leave group-by-business-unit off unless several companies share one account. [V:UAyxdVhglsE][V:DxfjY6RZybw]
9. With several QBD files, turn on **Group by Business Unit** for each transaction so you can pick the right file. [D]
10. If a batch partly exported: unpost it, unbatch what failed, post, re-export. Exported batches cannot be reversed or deleted; use adjustment invoices. [D]
11. Wrong thing in a batch? You can **Unbatch** before posting, and **Unpost** until export. If invoices jump back into a batch, the cadence is Daily; set it to Manual. [D]
- Exported-batch changes: **Bypass** marks work as handled without sending it (for example bad debt already booked in QuickBooks). [D]
- Small batches help QBO: 3 to 4 invoices at a time avoids timeouts and throttle errors. [D]

### How to export bills, POs and inventory
1. **QBD bills/POs:** only bills export. Create each material and equipment item in QuickBooks first; the pricebook Code should match the QuickBooks item name. [D]
2. **QBO bills:** choose **Settings > Accounting > Journal Entries and Auto-Batching**, Export Type for Vendor Bills: **Document - General Ledger** (recommended; GL account becomes the category, business unit becomes the class, vendor document number becomes bill number, customer reference added when the bill is on a job) or **Document - Pricebook Item** (creates items automatically as Service-type if missing). Bills always post to Accounts Payable. [D]
3. QBO needs a "PO Sales Tax" service item for sales tax on bills. Shipping must be a non-inventory item on the PO or adjusted in QuickBooks. [D]
4. **Intacct:** receipts export to the PO Receiver, returns to a Purchasing Debit Memo. Export receipts before their bills. [D]
5. **Inventory adjustments:** QBD batches them (class from the business unit); QBO does not receive them (batch, bypass, enter by hand); Touchless sends them as Summary entries. Intacct lets you choose the adjustment location (warehouse or business unit). [D][V:bY1CeTOHc8w][V:eaIs2pnX1ug]
6. **QBD inventory:** pick one of three modes: through invoice posting, manual inventory batches (picked up whenever the web connector runs), or automatic three times a day (needs QuickBooks Advanced Inventory). Mark materials *Is inventory* and match names to QuickBooks items. [D]
7. Export POs, receipts and returns often so quantity on hand stays current. Run counts when nothing is moving; jobs completing mid-count caused export errors for one shop. [D][V:BWjk7gp4N_I]
8. Pricebook cost updates: when you create a bill from a receipt you can update the pricebook cost; Intacct exports receipts rather than bills. [V:ZV9dC1F61-M]

### How to read and fix export errors
1. Open the error (QBD: **Reports > Export Error Report**, or the Batch feed on the Accounting screen; QBO: **Reports > Legacy Reports > Pending Export Report**). Click the code for a knowledge-base article. [D][V:ppgZGY1Y2Gg]
2. Read it in two parts: where (customer list, item list, class) and why. [D]
3. Try the export once more; QuickBooks sometimes rejects the first run. [D]
4. Apply the fix below. For document batches, unpost and repost so ServiceTitan records the corrected data, then re-export. [D]
5. If a batch exported but the error banner stays, unpost, repost and re-export clears it. [D]

Common QuickBooks Desktop errors: [D]
- **1000 internal error / timeout:** export again, then run the reconciliation tools.
- **3000 invalid list ID:** the item type was changed by hand. Set the QuickBooks item to Non-inventory Part (inventory export off) or Inventory Part (on). Do not rename the record or create a duplicate to work around it; Support must clear a stuck mapping.
- **3070 string too long:** invoice and PO numbers must be under 11 characters.
- **3090 colon in customer name / 3100 name already in use:** remove the colon in ServiceTitan; make the name unique across customer, vendor, item, class and other-name lists.
- **3120 / 3140 object not found:** the pricebook item has no GL, the chart-of-accounts mapping is wrong, an "Accounts Receivable" account with QuickBooks type AR is missing, a class is not mapped to the business unit, or inactive items share names.
- **3171 closing date:** the invoice is dated on or before the QuickBooks closing date; redate it after the closing date.
- **3180 negative quantity:** reconcile and export outstanding POs, bills, adjustments and transfers.
- **3180 not in balance:** QuickBooks needs sales tax turned on (Edit > Preferences > Sales tax), or a payment with the same reference ID or date already exists.
- **3250 inventory disabled:** inventory sites need Advanced Inventory.

Common QBO Touchless errors: [D]
- Permission denied: set QuickBooks permissions correctly.
- "Account period has closed" / closing date: the QBO books are closed; reopen QBO, resync from the Journal Entry screen, then close again.
- GL account not found or name exists: names differ, accounts are sub-accounts (use **Parent:Sub**) or inactive.
- Class not found for business unit: map the unit to an existing class.
- Business units on one entry must connect to the same QBO company; do not deactivate the Imported Default Business Unit.
- Duplicate document number: delete the entry in QBO and resync.
- Deposit already matched or deposited: unmatch or remove it in QBO, then resync.
- Missing reference account *othercurrentliability*: create it in QBO as Other Current Liabilities (all lowercase, no number).
- Entity "BusinessUnit, (0)" missing: assign a valid active business unit to each transaction in the batch.
- Throttle or QuickBooks server errors: wait, or lower batch size.
- Error about transactions 365 days or older: contact Support.
- Entries stuck: **Accounting > GL Administration > Bulk Sync** re-sends records.

### How to edit an exported invoice
1. **Touchless:** reopen the period if closed (and make sure the accounting software period is open), edit the invoice, and the entry updates and resyncs. [D]
2. **QBD edit and sync:** needs the new Web Connector and the permission *Allow edit and update of previously exported transactions*. [D]
3. Open the invoice. **Edit** a task (description, taxable, quantity, price, cost, business unit, inventory location) or **Update invoice details** (invoice number, date, tax zone, summary). [D]
4. Choose **Save & Sync** (updates both) or **Save & Bypass** (ServiceTitan only); pick the connection. Refresh to see *Sync Status*: N/A, Synced, Bypassed or Action Required. [D]
5. To make several edits, **Save & Bypass** each, then hover the Bypassed icon and click **Re-Sync**. Syncs take from about a second to a few minutes. [D][V:ika4EK6kReA]
6. Action Required: hover for the reason, fix it, then **Re-Sync**, or **Bypass**. [D]
7. **QBO document-based, or no sync button:** create an **adjustment invoice**; it exports and applies to the original in QuickBooks. [D]
8. With accounting periods on, editing an exported record in an open period shows a warning to update your accounting software too. [D]
- Exported invoices cannot be edited into a $0 total; "Application for Payment" invoices are excluded. [D]
- For the old document-based method, "Exported" invoices cannot change their Bill To; zero the invoice and create a new job. [D]

### How to use accounting periods
1. **Settings > Accounting > Accounting Periods.** Set **Fiscal Year** starting month, then **Save Changes**. [D]
2. Click **Enable Auto-close**, choose **Transaction Type**, **Auto-Close On** (day of month or week), the day, and add exceptions if needed. The help center recommends closing by the 28th. [D]
3. Optional: toggle **Enable Close Transaction on Export** to lock a transaction when it exports. Turn it off to keep exported items open until you close the period. [D]
4. Assign permissions (see Before you start). [D]
5. View periods at **Accounting > Accounting Periods**; click the period number to see each transaction type's status (Open, Closed, Partially Closed). [D]
6. Close or reopen: **Actions > Close Period** or **Open Period**, or per transaction type, or **Close Through Date** (for payroll weeks). [D]
7. Closing a period or closing through a date marks Touchless-type transactions **Exported** and shows them as bypassed (after a confirmation). Reopening does not undo that. [D]
8. A transaction in a closed period cannot be edited, even if never exported. Reopening a period reopens all of its invoices and payments. Reopen only when the accounting software period is open too. [D][V:jvHRn053T_0]
9. Never backdate a write-off. Date the adjustment invoice the day you decide to write it off, or the old month's profit and tax year are distorted. [V:jvHRn053T_0]
10. A *Minimum Post Date* per business unit (**Settings > Operations > Business Units**, per a 2021 video) blocks new returns, adjustments, POs and receipts dated before it, preventing export errors; the closing-the-books article still tells you to update it. [V:JnFIPNIZUW0][D]

### How to set up deferred revenue (memberships; service agreements)
1. GL accounts: create a liability account for deferred membership revenue and an income account for recognized revenue in QuickBooks (Intacct: map items to Item GL Groups). [D]
2. Pricebook: create two service items that appear on recurring-visit invoices, one debiting the liability account and one crediting income (an equal plus and minus). [D][V:D2s-cbj65sU]
3. Invoice templates: build templates that use those items; billing items must not restart the membership start date. [D][V:D2s-cbj65sU]
4. Recurring service types: configure them for deferred revenue. Do not tick *First visit already complete* on deferred-revenue memberships; it can skip recognition on the first visit. [D][V:D2s-cbj65sU]
5. Membership types: add the deferred recurring service; optionally have ServiceTitan calculate deferred revenue per recurring event (Memberships Wizard). You can edit one customer's membership without changing the type. [D]
6. Sale and renewal tasks must point to the liability account, not income. [V:D2s-cbj65sU]
7. Check it: run the *Incorrect Deferred Revenue Billing Templates* report and the *Customer Memberships* report; Reports 2.0 also has a Deferred Revenue report. [D][V:D2s-cbj65sU]
8. Under Touchless, straight-line recognition posts debit Deferred Revenue and credit Revenue. [D]
- Example: a $200 annual membership with quarterly visits parks $200 in the liability account; each visit moves $50 to income. [D]
- Service agreements (commercial) use the same idea: three tasks (billing task to the liability account, negative liability task, positive income task). Deferred or simple per template. [V:DCiGo_VPlkQ][V:gksjZyGOyGQ]
- Set the first visit about 6 months after the sale; an immediate first visit on a monthly-paid $200 plan can put you about $90 negative. [V:NAy2VJeSpK8]

### How to set up and run Accounts Payable (bills, essentials)
1. Ask your CSM to enable Accounts Payable. The Purchasing Module and the *Payables* permission are required. [D]
2. Map GL accounts for non-item costs, sales tax, shipping and vendor discounts. [D]
3. **Settings > Purchasing** (or **Inventory**) **> Payables**: optionally require vendor document numbers and auto-reconcile non-PO bills (new bills only). The overview names **Settings > Accounting > Accounts Payable Configuration**; see Unverified. [D]
4. Vendors split into purchasing vendors (where you order) and remittance vendors (who you pay). Deactivate duplicates and check mail-to addresses. Keep per-vendor costs in the price book. [V:sqY1i91aR_k]
5. Write the PO for the amount you expect to pay, receive promptly, then compare the vendor invoice to the PO and use **Create bill** from the PO or receipt. No PO? Click **Create bill** and link the bill to the job so cost still flows to job costing. [V:ZlrpULkd-v0][V:mIxgcuMdP74]
6. Review: **Accounting > Accounts Payable > Bills**, *Needs Review* tab. With 3-way matching, flags show unit cost, quantity, tax or shipping differences versus the PO and receipt. Configure in **Settings > Accounting > 3-Way Match Settings** (show all, or a custom dollar, quantity or percent threshold; optional line item check). Non-PO bills are not checked. [D][V:hhqIiLf1cN0]
7. Approvals: **Settings > Accounting > Bill Approval Workflow > Create Workflow**; conditions include bill total, business unit, vendor, has PO, has discrepancies, project. Add steps; end with a fallback (auto-approve or route to a person or role). One workflow only; it applies to new submissions. Bills then show **Submit for Approval** and a *Pending Approval* tab. Example: over $1,000 to the controller, over $10,000 also to the owner. [D][V:kmnc_PO3gRc]
8. **Reconcile** every bill: a person confirms the PO, receipt and bill agree and the expense is valid, so ServiceTitan acts as the checkpoint before the ledger. A reconciled bill cannot be edited; an unreconciled bill cannot go to accounting. [D][V:mIxgcuMdP74][V:vxn0Dtj1kZI]
9. Group bills on the vendor statement, check the statement total, create payments, mark paid. [V:sqY1i91aR_k][D]
10. Export reconciled bills (daily batch), or with Touchless mark the payment so its entry flows and you only click match in the bank feed. [V:PuUc_o9svDs][D]
11. AP Inbox: a dedicated address drafts bills from forwarded or uploaded vendor invoices. Not every account has AP Automation; ask your CSM. [D][V:hhqIiLf1cN0]
12. Ramp (late 2026): card spend arrives coded to GL and tied to the job, on **Accounts Payable > Expenses** with a *Needs Review* tab; **Settings > Accounting > Credit Card Transactions** sets vendor matching; Ramp bill pay is in **Accounting > Accounts Payable > Bills > Unpaid** by ACH or check. Needs Support or CSM, and Add/edit expenses. [D][V:BGaWU9Tg7YY]
13. Recurring bills: search **Settings** for "recurring bills" (daily to annual). [V:bJV-K_VrJS4]

### How to close the month
1. Back up QuickBooks first (QBD; a backup upload article exists). [D]
2. Make sure every completed job's invoice is reviewed and every payment is applied and grouped into a bank deposit marked deposited. [D][V:UAyxdVhglsE]
3. Touchless: confirm **Accounting > Journal Entries** has nothing Not Synced or in error; if you batch instead, confirm all invoices and payments are posted and exported. Export vendor bills and credits. [D]
4. Accounts receivable: compare the ServiceTitan *AR Detail by Date* or *AR Reconciliation* report to the QuickBooks AR detail, balance sheet and general ledger. [D]
5. Accounts payable and inventory: post bills, reconcile vendor statements to AP reports and the balance sheet, export POs, adjustments and transfers, check recurring payments (loans, insurance). [D]
6. Reconcile banks, card merchant statements, loans, lines of credit and petty cash in QuickBooks. [D]
7. Record depreciation, amortization and prepaid entries; write off bad debt in ServiceTitan (or bypass if already booked in QuickBooks). [D]
8. Review the P&L by class and balance sheet; confirm ServiceTitan revenue matches QuickBooks revenue by business unit. [D][V:Z_OL8CqATHY]
9. Check deferred revenue reports against the liability balance. [V:D2s-cbj65sU]
10. Close the period in ServiceTitan (**Close Period**; or **Close Through Date** for payroll), then set the QuickBooks closing date (with a password). Update the ServiceTitan Minimum Post Date three to five days before the actual close date so QuickBooks entries are not disrupted. [D]
11. Print and file financial statements; back up QuickBooks again. [D]
- Targets from one consultant (2021): export within 24 to 48 hours, reconcile for about 3 minutes each morning, financials within 5 business days. [V:ayzD4ddQ91I]

### How to give your accountant what they need
1. **AR proof:** AR Reconciliation report (add *Post Date* to see the accounting period), AR Detail by Date, AR Transactions and AR Transactions by Customer. [D]
2. **Revenue and cash:** Accounting Detail Report and Batch Detail Report; All Payments Report (allocated, credit remaining, refunds); Tax Zone and Tax Zone Detail reports. [D]
3. **Journal entries:** **Accounting > Journal Entries**, select, **Download** (.XLSX), choose Summary or Detail. [D]
4. **Audit trail:** **Accounting > Accounting Audit Trail**: who changed what, with before and after, filterable by record, user and date, downloadable. [V:kKD868xCBWE][D]
5. **Reconciliation reports:** transaction reconciliation for QBD and Intacct; Sync Session Report in custom reports (QBD web connector). [D][V:0UEKi-TpToE]
6. **Costing:** with GL-based costing, Job Financials, Project Financials and the Accounting Financials dashboard (over/under billing, customer balances); costs follow accounting periods. [D]
7. **Inventory:** inventory value sits in QuickBooks, SKU counts stay in ServiceTitan; a past-date inventory valuation snapshot exists for non-serialized items. [D][V:r2sr0yiFqAA]
8. Tell your accountant: ServiceTitan is the AR and AP subledger; do not edit synced entries; GL and class names must match. [D]

### How to refund customers with the right GL treatment
1. This is the 2021 automated refunds workflow and may differ today. It is optional and off by default. [V:ZdXNIHhnZOE]
2. Turn on **payment collections** first, then **Automated refunds workflow** (search **Settings** for "payment collections"). [V:ZdXNIHhnZOE]
3. Map two refund pricebook tasks (customer complaint, billing error) to a dedicated refund income GL, and map negative payment types: card to a bank GL, check to a liability GL. [V:ZdXNIHhnZOE]
4. Refund from the applied payment's refund icon or from the customer's *Available Credits*. A refund creates a negative payment (exports as a journal entry) and, for a completed job, a negative adjustment invoice (exports as a credit memo). Limit the permissions *refund transaction* and *create payment refund* to accounting-savvy staff. [V:ZdXNIHhnZOE]

## Best practices and benchmarks
- Fix AR first, then switch on Touchless so it stays matched; ServiceTitan AR should equal QuickBooks AR to the penny (2025, partner). [V:Cs6RwAdWRs8]
- Make ServiceTitan the source of truth for invoices, payments and bills; keep fewer hands in QuickBooks. (2026, bookkeeping partners.) [V:jbMksLQBDZU]
- Close accounting periods by the 28th; restrict open/close permission; needing to edit month-old work often is an operations red flag (2024). [D][V:jvHRn053T_0]
- Separate duties: the office reviews and batches; accounting posts and exports. [D]
- Put the correct GL on every price book item before go-live; most Touchless errors are a GL name mismatch or a disconnected business unit (2025). [V:Cs6RwAdWRs8]
- Separate install and service financials; define gross profit as revenue minus technician labor and materials; compare against your own history, not others' benchmarks. A fractional CFO (2025) saw a sweet spot of about $1.5M to $10M revenue and checks business-unit mapping and revenue match first. [V:Z_OL8CqATHY][V:m9FVyixcNMU]
- AP rollout (2026, partner): allow about four weeks, close the prior month, go live on the first of a month. [V:sqY1i91aR_k]
- Three-way match thresholds: show every difference, or only above a dollar amount, quantity or percentage (a 5 percent example). Without matching, overcharges, unreceived items and wrong job costs go unnoticed. [D][V:hhqIiLf1cN0][V:Rx7LIm3sekQ]
- Job costing needs both committed cost (POs) and actual cost (vendor invoices) in one place; compare them per job and investigate variances (2026). [V:8DBuA93wsW8]
- Work the accounting screen every day, alongside the job tray, purchase orders and follow-ups, so receivables and payables do not pile up (2022). [V:EvbE9l8b8rY]
- Payroll tie-in: one customer's accounting-integrated payroll with an outside provider fell from days to a couple of hours; keep "sync employee data" off until tested so recruits are not pushed into accounting (2025). [V:XH1H6CT3bvs]
- A growing multi-brand operator moved from QuickBooks to Sage Intacct at roughly $20M revenue for multi-unit reporting (2026). [V:dK3Hsg-fL3k]

## Troubleshooting and gotchas
- **Negative AR after Touchless:** the deposit workflow is off. [D][V:kKD868xCBWE]
- **Duplicates after QBD to QBO:** remove export IDs from customer names first. [D]
- **Invoices missing from the Unbatched list:** a business unit is unmapped, a filter is on, the job is not complete, or a $0 project invoice. [D]
- **Cannot see Invoices or Payments on the Batch screen:** the export type is Journal Entry Summary; batches then run through journal entries. [D]
- **Locked invoice:** its date is in a closed period; reopen the period. Reschedule or Add Appointment is greyed out for the same reason. [D]
- **Edited in QuickBooks, now mismatched:** ServiceTitan deletes and recreates entries; fix in ServiceTitan. [D]
- **Payments before invoices:** export invoices first. [D]
- **Sales tax in QBD:** sent as a line item (best practice); QBO takes tax only from ServiceTitan. [D]
- **Late receive on posted invoices:** cannot update; use an adjustment invoice. [V:1ELbzK7S9Dk]
- **Estimated cost double counts with POs (2026):** a price book checkbox excludes estimated cost from the invoice so only the PO cost counts. [V:kmnc_PO3gRc]
- **QBO payment terms:** QBO exports carry payment terms (Aug 2026). [V:r2sr0yiFqAA]
- **Sync status Action Required on QBD invoices:** fix, re-sync or bypass. [D]
- If a screen name differs from this guide, search **Settings** or ask your CSM; see Unverified.

## Changed over time
- **2020:** QBD moved from web connector 1.0 to 2.0 (payment collections, inventory, bills; about three hours, then). Today the help center calls it the ServiceTitan Web Connector (about 30 minutes plus reconciliation). The Invoice screen became the "Accounting screen". [V:tweLLUBc2NQ][V:JEhOCN_zjnw][D]
- **2020 to 2021:** QBD classes for inventory adjustments; transaction reconciliation reports; the QBD edit-exported-invoices feature (then gated). [V:bY1CeTOHc8w][V:0UEKi-TpToE][V:ika4EK6kReA]
- **2023:** Transaction Hub (Invoices, Customer Payments, Bank Deposits) and revamped auto-batching; recurring bills. [V:UAyxdVhglsE][V:bJV-K_VrJS4]
- **2024:** Touchless journal entry integration, accounting periods and audit trail roll out (summer). Nov 2024: auto-close default rolled back, a "partially closed" status, and the old "allow exporting of exported data" gate replaced by periods. In 2024 only Close Through Date marked items Exported; the 2026 help center says closing the period also does. [V:YlETxEkDN2s][V:PRk6Fzy8XiQ][V:jvHRn053T_0][D]
- **2025:** Intacct additions (restocking fees, transaction-definition mapping); Touchless widely recommended. [V:oOFBpi-OoTQ][V:Cs6RwAdWRs8]
- **2026:** Accounts Payable automation: 3-way matching (early 2026), AP Inbox, approval workflows (July), Ramp expenses and bill pay (October); GL-based costing; QBO payment terms. [V:hjZmypNHzJ0][V:kmnc_PO3gRc][V:BGaWU9Tg7YY][V:r2sr0yiFqAA][D]
- **Older Payables (2024):** a video said ServiceTitan Payables was paused for new sign-ups; by 2026 it is again described as available. [V:kKD868xCBWE][V:sqY1i91aR_k]

## Variants by business type
- **Residential:** memberships and deferred revenue (the help center says it primarily benefits residential service and replacement). [D]
- **Commercial:** service agreements use deferred or simple billing templates; Sage Intacct is common, with locations required for multi-entity; 3-way matching was described as default for Commercial Plus customers. [V:DCiGo_VPlkQ][D][V:hjZmypNHzJ0]
- **Construction:** project financials, the Accounting Financials dashboard (over/under billing) and retainage GL accounts; locked completed projects block financial edits. [D][V:WkE08NQoMGw]
- **Roofing and exteriors:** no accounting-specific differences found; Ramp job-number purchasing applies. [D]
- **Enterprise/multi-entity:** multi-entity in the Enterprise module, and centralized GL management in the centralized price book. [V:dK3Hsg-fL3k][V:oOFBpi-OoTQ]

## Related guides
invoicing-payments-financing, job-costing-profitability, inventory-purchasing, memberships-agreements, payroll-timekeeping, pricebook-pricing, integrations-api, reporting-kpis, setup-admin, commercial-construction

## Official docs
- Touchless Integration overview - https://help.servicetitan.com/docs/touchless-integration-overview.md
- Touchless Integration setup requirements - https://help.servicetitan.com/docs/touchless-integration-setup-requirements.md
- Set up Touchless Integration for QuickBooks Online - https://help.servicetitan.com/docs/set-up-touchless-integration-for-quickbooks-online.md
- Set up Touchless Integration for Intacct - https://help.servicetitan.com/docs/set-up-touchless-integration-for-intacct.md
- Touchless Integration - FAQ - https://help.servicetitan.com/docs/touchless-integration-faq.md
- Resolve Touchless Integration export errors (QBO) - https://help.servicetitan.com/docs/resolve-touchless-integration-export-errors-qbo.md
- Configure journal entries - https://help.servicetitan.com/docs/configure-journal-entries.md
- Manage journal entries - https://help.servicetitan.com/docs/manage-journal-entries.md
- Best practice playbook: Journal entries - https://help.servicetitan.com/docs/best-practice-playbook-journal-entries.md
- Use Accounting Periods - https://help.servicetitan.com/docs/use-accounting-periods.md
- Set up general ledger accounts - https://help.servicetitan.com/docs/set-up-general-ledger-accounts.md
- QBO Onboarding Step 1: Set up QuickBooks Online integration - https://help.servicetitan.com/docs/qbo-onboarding-step-1-set-up-quickbooks-online-integration.md
- QBO Onboarding Step 7: Create classes in QuickBooks Online - https://help.servicetitan.com/docs/qbo-onboarding-step-7-create-classes-in-quickbooks-online.md
- Using QuickBooks Desktop vs. QuickBooks Online - https://help.servicetitan.com/docs/using-quickbooks-desktop-vs-quickbooks-online.md
- Web Connector Setup Step 1: Download and install ServiceTitan Web Connector - https://help.servicetitan.com/docs/web-connector-setup-step-1-download-and-install-connector.md
- ServiceTitan Web Connector to QuickBooks Desktop - FAQ - https://help.servicetitan.com/docs/servicetitan-web-connector-to-quickbooks-desktop-faq.md
- Resolve QuickBooks Desktop integration export error messages - https://help.servicetitan.com/docs/resolve-quickbooks-desktop-integration-export-error-messages.md
- Edit invoices exported to QuickBooks Desktop - https://help.servicetitan.com/docs/edit-invoices-exported-to-quickbooks-desktop.md
- QuickBooks inventory integration - https://help.servicetitan.com/docs/quickbooks-inventory-integration.md
- Export bills to QuickBooks Online - https://help.servicetitan.com/docs/export-bills-to-quickbooks-online.md
- Batch, post, and export transactions - https://help.servicetitan.com/docs/batch-post-and-export-transactions.md
- Guide to auto-batching - https://help.servicetitan.com/docs/guide-to-auto-batching.md
- Best practice on closing the books with QuickBooks - https://help.servicetitan.com/docs/best-practice-on-closing-the-books-with-quickbooks.md
- Intacct - FAQ - https://help.servicetitan.com/docs/intacct-faq.md
- Intacct Onboarding Step 3: Map business units to Intacct reporting dimensions - https://help.servicetitan.com/docs/intacct-onboarding-step-3-map-bu-in-servicetitan-to-intacct.md
- Set up deferred revenue - https://help.servicetitan.com/docs/set-up-deferred-revenue.md
- Understand GL-Based Costing for journal entry integration - https://help.servicetitan.com/docs/understand-gl-based-costing-for-journal-entry-integration.md
- Understand Accounts Payable - https://help.servicetitan.com/docs/understand-accounts-payable.md
- Set up Accounts Payable - https://help.servicetitan.com/docs/set-up-accounts-payable.md
- Find vendor bill discrepancies with 3-Way Matching - https://help.servicetitan.com/docs/find-vendor-bill-discrepancies-with-3-way-matching.md
- Automate bill reviews with AP Approval Workflows - https://help.servicetitan.com/docs/automate-bill-reviews-with-ap-approval-workflows.md
- Bring card spend into job costing with Ramp Expense Management (Release Hub) - https://help.servicetitan.com/release-hub/docs/bring-card-spend-into-job-costing-with-ramp-expense-management.md
- Not read, but useful: Fix common QuickBooks errors - QBO - https://help.servicetitan.com/docs/fix-common-quickbooks-errors-qbo.md; Pending Export Report Guide - https://help.servicetitan.com/docs/pending-export-report-guide.md; Reconciliation Tools - https://help.servicetitan.com/docs/reconciliation-tools-customers-pricebook-vendors.md; QuickBooks export permissions - https://help.servicetitan.com/docs/quickbooks-export-permissions.md; Intacct integration error messages - https://help.servicetitan.com/docs/intacct-integration-error-messages.md; Xero integration guide - https://help.servicetitan.com/docs/xero-integration-guide.md; Deferred Revenue report in Reports 2.0 - https://help.servicetitan.com/docs/deferred-revenue-report-in-reports-2-0-1.md; Understand Accounting Audit Trail - https://help.servicetitan.com/docs/understand-accounting-audit-trail.md

## Sources
- kKD868xCBWE | 2024-08-12 | Touchless Journal Entry Integration
- Cs6RwAdWRs8 | 2025-10-16 | Why every shop should turn on Touchless Accounting
- jvHRn053T_0 | 2024-11-21 | Accounting Periods Explained
- tweLLUBc2NQ | 2020-11-17 | QuickBooks 2.0 Web Connector transition
- XH1H6CT3bvs | 2025-10-23 | Payroll integration with accounting sync (Miter)
- vxn0Dtj1kZI | 2026-03-11 | Protecting your accounting data (AP reconciliation)
- UAyxdVhglsE | 2023-01-19 | Transaction Hub and revamped auto-batching
- sqY1i91aR_k | 2026-02-19 | Automate payables with ServiceTitan and virtual assistants
- dK3Hsg-fL3k | 2026-05-19 | Acquisition strategy (Intacct move)
- jbMksLQBDZU | 2026-05-07 | Keep QuickBooks clean with Touchless
- YlETxEkDN2s | 2024-04-05 | Release 69 notes
- m9FVyixcNMU | 2023-12-19 | Messy side of accounting in the trades
- ika4EK6kReA | 2021-06-25 | Editing exported invoices
- PRk6Fzy8XiQ | 2024-07-10 | Release 70 notes
- ayzD4ddQ91I | 2021-02-24 | Hiring podcast (QuickBooks batching advice)
- 8DBuA93wsW8 | 2026-03-09 | Improve job costing accuracy with Accounts Payable
- Rx7LIm3sekQ | 2026-05-10 | Vendor overcharges and three-way matching
- EvbE9l8b8rY | 2022-10-22 | Four daily habits of ServiceTitan champions
- mIxgcuMdP74 | 2026-03-12 | Create and reconcile bills without a PO
- ZlrpULkd-v0 | 2026-03-16 | AP best practices and implementation advice
- Z_OL8CqATHY | 2025-12-30 | Fractional CFO's blueprint for trades profit
- PuUc_o9svDs | 2026-03-13 | One AP workflow for all departments
- 0UEKi-TpToE | 2020-09-22 | Release ST-47 notes
- ZdXNIHhnZOE | 2021-03-15 | Automated refunds
- S5UXEgeHuss | 2020-06-24 | Switching from another field service software (QuickBooks note)
- hhqIiLf1cN0 | 2026-03-18 | AP automated inbox and 3-way matching
- bY1CeTOHc8w | 2020-11-18 | Release ST-49 notes
- JnFIPNIZUW0 | 2021-12-14 | Release 57 notes
- ppgZGY1Y2Gg | 2021-05-25 | Release ST-52 notes
- JEhOCN_zjnw | 2020-10-14 | Release ST-48 notes
- eaIs2pnX1ug | 2023-07-12 | Release 66 notes
- oOFBpi-OoTQ | 2025-04-15 | Release 73 notes
- 7wMuBo0YAjg | 2024-10-21 | Release 71 notes
- r2sr0yiFqAA | 2026-08-31 | Release 80 notes
- BGaWU9Tg7YY | 2026-10-27 | Release 82 notes (Ramp)
- kmnc_PO3gRc | 2026-07-27 | Release 79 notes (AP approvals)
- hjZmypNHzJ0 | 2026-02-12 | Winter 2026 release highlights (3-way matching)
- bJV-K_VrJS4 | 2023-11-02 | Release 67 notes (recurring bills)
- D2s-cbj65sU | 2026-04-03 | Boost membership sales checklist (deferred revenue)
- DCiGo_VPlkQ | 2023-10-26 | Commercial service agreements (deferred revenue tasks)
- gksjZyGOyGQ | 2026-04-23 | Service agreements 101
- NAy2VJeSpK8 | 2024-10-17 | Memberships vs service agreements
- DxfjY6RZybw | 2024-05-14 | Automation features (auto-batching settings)
- BWjk7gp4N_I | 2024-07-25 | Getting started with inventory management
- ZV9dC1F61-M | 2022-05-26 | Update price book costs from vendor bills
- 1ELbzK7S9Dk | 2025-08-07 | Job costing masterclass
- WkE08NQoMGw | 2026-09-23 | Release 81 notes (locked projects)

## Unverified or conflicting items
1. **Menu path for GL accounts:** the Touchless QBO article says **Settings > Operations > General Ledger Accounts**; the general GL setup and GL-based costing articles say **Settings > Accounting > General Ledger Accounts**. Check which your account shows.
2. **Accounts Payable settings location:** Understand Accounts Payable says **Settings > Accounting > Accounts Payable Configuration**; Set up Accounts Payable says **Settings > Purchasing/Inventory > Payables**.
3. **Xero:** the Configure and Manage journal entries articles say Touchless supports QuickBooks Online, Sage Intacct and Xero in places, but the overview and setup articles say only QBO and Intacct; a 2024 video called Xero "coming." Ask your CSM; a Xero integration guide exists.
4. **Bills and Touchless:** the playbook says vendor bills and credits are not in journal entries (batch workflow), the overview lists bills and vendor credits among generated entries; the batch article says QBO cannot take vendor bills while the dedicated bills article says it can. This guide follows the dedicated bills article and the recommended-settings table (bills as documents in batches).
5. **Packaging and who enables:** Touchless was called core by a partner (2025); help articles say only that Support configures it. 3-way matching was described as default for Commercial Plus and otherwise an add-on (early 2026), while another partner called AP a core module; confirm cost and eligibility.
6. **Deposit workflow path:** **Settings > Invoicing and payment collections** comes from a 2024 video; the help center confirms the feature but not that path.
7. **Close Through Date versus Close Period:** a 2024 video said only close-through-date marked Exported; the 2026 help center says either action does. The article wins.
8. **QBD export click path:** the exact batch-menu click versus web connector run for QBD was not seen on screen; the help center describes both. Test with one batch.
9. **Automated refunds workflow:** based only on a 2021 video; the current refunds article was not read.
10. **Class handling in document-based QBO:** the classes article says business units do not appear as classes on exported QBO invoices, while the bills article maps business unit to class for GL-level bills. Check a test export.
11. **Not covered by sources:** Xero setup, Intacct onboarding steps 1 to 2 and 4 to 6, QBD onboarding steps 1 to 6 detail, sales tax setup, and the Intacct error list were not read beyond titles.
