---
topic: inventory-purchasing
title: Inventory and purchasing
last_verified: 2026-12-10
newest_video_source: 2026-11-30
help_articles_checked: 43
---
# Inventory and purchasing

## Quick answers

1. **Do I need Purchasing, Inventory, or both?** Purchasing is the base: purchase orders (POs), vendors, receiving, bills, returns and replenishment. Inventory sits on top and adds quantities per truck and warehouse, transfers, counts, min/max stock lists and serial numbers. Start with Purchasing and add Inventory only when you have an owner for it. See "What this covers" and "Best practices". [D][V:1ELbzK7S9Dk]
2. **When should a shop start inventory?** After the price book has real materials, vendors and costs, POs are already routine, and one person owns the warehouse. Not during onboarding. A shop under about $1M with 5 to 10 people may not need the full module; one speaker called no inventory control at $20 to $50M a red flag. See "Best practices". [V:BWjk7gp4N_I][V:1ELbzK7S9Dk]
3. **In what order do I set inventory up?** Price book and vendors, turn tracking on for items, settings (with a future go-live date), warehouses and trucks, stock-list templates, beginning counts. See "How to roll out inventory in the right order". [D]
4. **How do I set min/max for truck stock?** Put the item on an inventory template with a Min (reorder point) and Max, and assign the template to the truck or warehouse. See "How to build an inventory template". [D]
5. **Why is no replenishment showing?** Records appear only when available plus on-order quantity is below Min, only after the job has started, and only for items still active on the template. See "How to replenish trucks and warehouses". [D]
6. **How does a PO move through the system?** Create, send (or "Create as Sent"), receive, then create the bill. See "How to create and send a purchase order" and the two procedures after it. [D]
7. **Why doesn't the price book cost update when I receive a PO?** ServiceTitan never pushes bill costs into the price book on its own. Turn off automatic bill creation, create the bill from the receipt and switch on **Update Pricebook**. See "How to create the vendor bill and keep price book costs current". [D]
8. **Does receiving a PO reduce stock?** No. Receiving adds stock to the PO's location. Stock is consumed when the item is on the job invoice. See "How to receive a purchase order in the office". [D]
9. **Can warehouse staff receive and count from a phone?** Yes, with the Inventory mobile app: Mark as Arrived (photo required), count, finish. See "How to receive a purchase order in the Inventory mobile app". [D]
10. **How do I set up barcode scanning?** Export, fill and import barcodes under **Settings > Inventory > Barcode Scanning**, or add them one at a time in the price book or while scanning in the app. See "How to set up barcode scanning". [D]
11. **A technician needs a part that is not on the truck.** The technician sends a request from the job in the Field Mobile App and the office fulfills it from stock or a PO. See "How technicians request parts". [D]
12. **How do I buy materials for a sold project estimate?** Use install requisitions (the Sold Estimates queue in Requisitions 2.0). See "How to procure materials for sold estimates". [D][V:kmnc_PO3gRc]
13. **The system says I have 10 but the shelf has 8.** Run a count, then create an adjustment or recount the differences. See "How to count inventory and fix differences". [D]
14. **My margins look worse than the job.** The same cost is probably counted twice (estimate cost plus PO cost). Use the **Exclude estimated cost from invoice** checkbox and the $0 copy behavior. See "Troubleshooting". [V:kmnc_PO3gRc][D]
15. **What needs Support or my CSM to turn on?** Most inventory and purchasing articles say account configuration is required; the Purchasing module, the service-job requisition workflow, barcode tracking, 3-way matching and several newer features are enabled for you. See "What this covers" and "Before you start". [D]

## Contents

Quick answers; What this covers; Before you start; Step-by-step procedures (24 how-tos); Best practices and benchmarks; Troubleshooting and gotchas; Changed over time; Variants by business type; Related guides; Official docs; Sources; Unverified or conflicting items.

## What this covers and who it is for

- Covers: inventory setup, warehouses and truck stock, purchase orders and receiving, requisitions (field and office), barcode scanning, vendors and vendor costs, min/max and replenishment, counts and adjustments, costing, 3-way matching and accounting export, and how to start small and scale.
- **Two modules.** The **Purchasing module** is the hub for POs, replenishment orders, receipts, returns and expenses. The **Inventory module** builds on it with stock levels in trucks and warehouses, transfers, minimum levels for automatic replenishment, low-stock alerts, serialized items, counts and units of measure. If Inventory is not on, the menu and settings say **Purchasing**; if it is on, they say **Inventory**. [D]
- Applies to residential, commercial, roofing and construction accounts; where they differ, see "Variants by business type". [D]
- **Support or the Customer Success Manager (CSM) enables:** the Purchasing module, the service-job requisition workflow, and most settings described here ("account configuration is required" appears on nearly every article). Some features are Early Access or closed beta (marked below). [D]
- **Roles:** administrators set up templates, configuration, vendors and PO types; managers and purchasing managers run POs, requisitions and adjustments; warehouse managers run counts; technicians use the Field Mobile App and the Inventory mobile app. [D]
- Inventory works without an accounting integration. It can also export to Intacct and QuickBooks Desktop; ask your implementation advisor to set that up before you export inventory transactions. [D]

## Before you start

**Readiness checklist (official).** Attend the Introduction to Inventory workshop; pick an implementation path (self-guided at no charge, or partner-led or ServiceTitan Advisory Services, which can cost extra); have the Purchasing module on; have every purchased and tracked item in the price book with real replenishment vendors, costs, part numbers and accounting information; have complete vendor details; assign technicians and default warehouses to trucks. [D]

**Permissions (exact names and places).**
- Office employee: **Settings > People > Employees > Edit > Permissions tab > Purchasing & Inventory**. Technicians: **Settings > People > Technicians > Edit > Permissions tab > Purchasing & Inventory**. Role-based: **Settings > People > Role Permissions > Purchasing and Inventory** (some articles say **Settings > Permissions**). [D]
- Office users need **Access Purchasing / Inventory Module** plus permission to add and edit templates, trucks, warehouses and inventory configurations. [D]
- PO work: **Create purchase order** and **Receive purchase order**. Counts: **Create Inventory Count**, **Edit Inventory Count**, **Complete Inventory Count**, **Cancel Inventory Count** (off by default for every role except Admin). Requisitions: **View Requisition**, **Edit Requisition Demand**, **Edit Requisition Fulfillment**. Field: **Allow technician to create item requests** and **Allow job completion with open requisition**. [D]
- The Inventory mobile app was gated by an **Access inventory mobile app** permission in 2023. [V:r4LJOtwWk0A]

**Data to have ready.** A clean price book (consistent material names; one vendor list per item); a list of what you actually bought (ask each supplier for the last 3, 6 or 9 months, or about two years of history); the physical warehouse organized and, if you will use bins, labeled; an owner for the warehouse. [V:1ELbzK7S9Dk][V:n4YUVxEegRE][V:BWjk7gp4N_I]

**Practice first.** Have a warehouse person spend 1 to 2 hours a day for 1 to 2 weeks in the practice or Next environment, running sold estimates through your normal ordering flow. Next is the upcoming version, refreshed roughly weekly and sometimes unstable; practice refreshes with each update. [V:BWjk7gp4N_I]

**Warnings that cannot be undone.**
- After you enable inventory tracking features (serialized inventory, bin tracking, mobile storage, consignment, warehouse sites) you cannot change them. Tracking on an individual item cannot be turned off. [D]
- Once the Inventory Tracking Start Date is the present or past, it cannot be edited. [D]
- If you turn on Inventory while Purchasing is active, all existing replenishment requests are deleted. [D]

## Step-by-step procedures

### How to roll out inventory in the right order
1. Clean the price book: real materials and equipment, vendor part numbers, a cost per vendor, accounting info. See "How to set up vendors and per-item vendor costs". [D]
2. Organize the physical warehouse into labeled bins and decide units of measure (bottle, pound, box). [V:BWjk7gp4N_I]
3. Turn on inventory tracking for the items you will track. Start with equipment, then high-value items, then small parts. [D][V:n4YUVxEegRE]
4. Set inventory configuration with a future go-live date. [D]
5. Add warehouses, then trucks. [D]
6. Build templates (stock lists with Min and Max) and assign them to locations. [D]
7. Create beginning counts or beginning-balance adjustments. [D]
8. Go live on a quiet day (evening or a closed day), not mid-week with trucks running. A weekday go-live caused export errors for one shop because jobs kept depleting stock during the count. [V:BWjk7gp4N_I]
9. Run all purchases through POs from then on. [V:BWjk7gp4N_I]

The official quick-start order is templates, configuration, locations, beginning counts. Templates can be assigned to locations either way. [D]

### How to turn on inventory tracking for materials and equipment
1. Click **Pricebook**, then **Materials** or **Equipment** in the side menu. [D]
2. Open the item: **Actions > View/Edit Material** (or Equipment). [D]
3. Open the **Inventory Settings** tab. [D]
4. Tick **I understand that once tracking is activated, I cannot deactivate tracking for this item**. [D]
5. Pick the **Asset Account** (shown only for QuickBooks Desktop; one inventory asset account for everything is recommended). [D]
6. Click **Activate Inventory Tracking**. [D]

What you will see: if the item is already on pending or completed transactions, a **Create inventory item** pop-up says ServiceTitan will create a new item and deactivate the old one. The new code is the old code with an **I-** prefix. An **Open Transactions** pop-up shows the impact if the start date has passed. Items appear in the template **Item** dropdown only after this step. [D]

**Bulk:** export the price book, import it unchanged to catch errors, then set **IsInventory** from 0 to 1 and fill **AssetAccount** with the exact name of an Asset-type GL account (create it in your accounting software and ServiceTitan first), and re-import. [D]

Mistakes: changing an existing item number triggers QuickBooks errors and duplicates; received POs dated before the start date will not affect quantity, so cancel and recreate them. [D]

### How to configure inventory settings and set the go-live date
1. Click **Settings > Inventory > Configuration**, then the **Inventory** tab. (With Purchasing only, the section is called **Purchasing**.) [D]
2. **Step 1, tracking:** enter **Inventory Tracking Start Date**. Use a far-future date (the article suggests something like 2050) until go-live is confirmed; changes on this page require a date, and past or present dates lock. Then choose **Enable Serialized Inventory**, **Enable Bin Tracking**, **Enable mobile storage**, **Consignment inventory tracking** (pick a default conversion business unit) and **Enable warehouse sites** only if you need them. [D]
3. **Step 2, quantity and replenishment:** **Enable Negative Quantity** lets stock fall below zero (exporting while a location is negative gives an error). **Only Replenish Max** caps orders at Max: at -10 with Max 100 it orders 100; without it, it orders 110. [D]
4. **Step 3, invoices:** pick **Costing Method** (standard, weighted average, or granular weighted average), and set **Option to add inventory items to invoices** (turn it off if you add items manually, to avoid duplicates), **Automatically assign truck to job transfers**, **Enable Negative on Invoice**, and **Apply Tags to Job based on Transfer Status**. [D]
5. **Step 4, accounting:** click **Setup Inventory Adjustment Account Mapping**, choose the account, **Save**. Also map GL accounts under Inventory Configuration > Purchasing so purchases, adjustments and transfers post correctly. [D]
6. To let technicians and warehouse staff use the Inventory mobile app, enable it here and set role permissions. [D]

Tip: a 2021 release let **Only replenish max** work without negative quantities and stopped technicians ordering more than the normal truck stock. [V:JnFIPNIZUW0]

### How to add warehouses and trucks
1. **Settings > Inventory** (or **Purchasing > Inventory Locations**), **Warehouses** tab, **Create Warehouse**. [D]
2. Enter name, contact manager, **Warehouse Type** (Standalone, Warehouse Site, Sub-warehouse), optional **Track granular weighted average cost**, **Template assigned**, **Default Business Unit** (one only) and address; **Save**. [D]
3. **Trucks** tab, **Create Truck**, fill in the form (a warehouse is required; assign the technician), **Save**. [D]

Rules: add at least one warehouse first; every truck must belong to a warehouse or you cannot create POs for it (and the technician cannot send item requests); one technician cannot be on two trucks, but several can share one. [D]

### How to build an inventory template (min/max stock list)
The template is the stock list and defines Min and Max per item for a truck or warehouse. One template can serve many locations; if one truck differs, give it its own template. [D]
1. **Settings > Inventory > Templates > Add**. [D]
2. **In ServiceTitan** (best for 10 items or fewer): name it, optionally pick **Template Type** (Warehouse, Truck or Mobile Storage) and **Assigned Inventory Locations**, click **+ Add Item**, choose each item, enter Min and Max, **Save**, then **Apply** on the confirmation. [D]
3. **By spreadsheet** (more than 10 items): click **Download stock list template**; fill **Item Code** (must match the price book and be tracked), **Min**, **Max**, **Memo** or **Bin Location**; enter a template name (the **Import stock list** button stays off until you do); import; **Save**. [D]
4. Later, use **Export as an Excel sheet** to clone a similar template. [D]

How it works: **Min** is the reorder point and is required (0 or above). If available plus on-order quantity is below Min, a replenishment record appears to bring the location to Max. Editing a template shows an "update in progress" banner; deactivated items drop off templates and replenishment automatically. [D]

Tip (data-driven stock lists): one small HVAC shop exported all-time **item consumption** and **item activity** reports, gave the Excel files to a general AI assistant, asked for items that move within every 30 days split by cooling and heating season, then reviewed and corrected the result. Check your data-sharing policy before uploading business data. [V:RUSXc6EZHaw][V:xzeBPL6mUe4]

### How to enter beginning balances
1. Option A, count: **Inventory > Inventory Counts > Create New > Beginning Inventory Count > Next**; set **Due Date**, optional **Assigned Employee**, pick locations, **Create Count**. It appears on the **Pending** tab. The article marks this feature closed beta. [D]
2. Option B, adjustment: **Inventory > Adjustments > Create New**, **Adjustment Type: Beginning Balance**, add items and **Change in Qty**, **Save**. A bulk adjustment spreadsheet also exists. [D]
3. Complete the count in the office or the Inventory mobile app. The result is always an inventory adjustment. [D]

### How to set up vendors and per-item vendor costs
1. **Settings > Purchasing** (or **Inventory**) **> Vendors > Add Purchasing Vendor**. [D]
2. Pick vendor type **Replenishment** and/or **Consignment**; under **Assign as Default Vendor For**, choose business units (one primary per business unit). [D]
3. Optionally tick **Restrict PO Creation in Mobile**; enter address and contact (add an email if you email POs). [D]
4. In PO details set delivery method, **Catalog**, payment terms, default tax rate (Payables only), business-unit tax rates, and email recipients. If you have Payables, associate a remittance vendor. **Save**. [D]
5. On each price book item: **Pricebook > Materials** (or **Equipment**) **> Actions > View/Edit**, **Details** tab, bottom, **Show/Hide Inactive Vendors**; tick **Active** for each supplier, tick one **Primary**, enter each vendor's **Part #** and **Cost**, **Save**. The old single Cost field is gone; each vendor has its own cost. [D]
6. Bulk: export the price book and fill the vendor columns (Active?, Part #, Memo, Price, Primary Vendor?), then re-import. [D]
7. To load a supplier's catalog items from your history: **Pricebook > Pricebook Connect > Catalogs > provider > Upload purchase history**; download the template, add the product IDs or vendor part numbers you buy, upload (.xls or .xlsx), then review Supplier Match, Equipment Mapping and Material Mapping. The supplier must already have a catalog in ServiceTitan with part numbers. [D]

Notes: vendors cannot be merged; a vendor that is primary for any item cannot be deactivated; price book vendor lists show only replenishment vendors. Live supplier pricing and Full Procurement Integration are limited to selected suppliers (some are closed beta) and need account setup. For two suppliers, **Map to provider** is not available; use **Upload purchase history**. [D]

### How to set up purchase order types
1. **Settings > Purchasing** (or **Inventory**) **> Purchase Order Types > Add**. [D]
2. Name it and set options: **Automatically Receive** (for counter pickups; creates received POs with receipts, and you can only choose Create, not Create and send), **Display to Technician**, payroll impact, email alerts, **Allow permitted technicians to send and receive POs of this type**, **Required Date** days with **Skip Weekends**, **Include Purchase Order Total in the Sales Tax Calculation**, **Copy Purchase Order items to Invoice when Received**, **Default**, **Active**. [D]
3. **Create**. [D]

Tip: make a separate type for subcontractors so their cost is tracked apart. The **Replenishment** type exists by default and cannot be picked on a manual PO. [D]

### How to create and send a purchase order
1. **Inventory** (or **Purchasing**) **> Purchase Orders > Create New**. [D]
2. Fill in **Job #**, **Business Unit**, **Vendor**, **Order Type**, **Technician** (pick the technician assigned to the job), **Inventory Location**, **Ship To** (Warehouse, Vendor counter pick, Job address, Technician's home address), **Required by** and **Memo**. **Vendor Document Number** is required for Intacct only. [D]
3. Add items (materials or equipment only). Unit cost fills from the vendor on the item; enter it if the vendor has none. Add tax. [D]
4. Shortcut: click **Copy Invoice Items** and confirm. It copies only items not already purchased on another PO, fills vendor part numbers, and sets cost to $0 so job costing is not double counted. [D]
5. Click **Create** (pending), or use the arrow for a send format, **Create as Sent** (when you ordered by phone), or **Create and Select Recipients**. [D]
6. Repeat orders: **Create New > Download Standard Purchase Order Template**; required columns are Business Unit, Vendor, Order Type, Inventory Location, Date Created, Item, Quantity, Unit Cost; then **Create New > Import Purchase Order Template**. [D]

Gotchas: you cannot create a PO from an invoice with materials or equipment unless a technician is assigned or has added the item; for consecutive PO numbering, ask Support. [D] In 2021 the copy was one-way and clicking twice duplicated items. [V:KtemZVBT0mw]

### How to require approval for purchase orders
1. A user without approval rights creates the PO and clicks **Submit for Approval** (status Pending). [D]
2. An administrator opens **Purchase Orders > Requests tab**, opens the request, and chooses **Approve**, an approve-and-send option from the arrow (XLS, PDF, Mark as Sent, Select Recipients), or **Reject** with a reason and comments. [D]
3. Approved POs go to the **Pending** tab and get a number; rejected ones can be resubmitted. [D]

### How to receive a purchase order in the office
1. **Inventory** (or **Purchasing**) **> Purchase Orders > Sent** tab, open the PO, click **Receive**. [D]
2. Enter **Vendor Document Number** (optional unless Intacct), attach a file, and **Add item** for substitutions or extras. [D]
3. Check **Qty Received** for each line (it pre-fills with the ordered quantity); **Save**. [D]
4. Partial: click **Set Qty to Zero**, enter what arrived, **Save**, then **Roll Over** (move the rest to a new PO) or **Skip** (leave it partially received). Later, **Actions > Rollover P.O.**. [D]
5. Bulk: select POs on the **Sent** or **Partially Received** tab and click **Receive**. Serialized POs must be received one at a time. [D]

What you will see: a receipt is created; receiving adds stock at the PO's location but items still must be on the invoice to be consumed. If a pop-up offers to copy PO items to the invoice, **Yes** adds them as chargeable. An error about negative **Quantity Available** means the setting that allows negatives is off. [D]

### How to receive a purchase order in the Inventory mobile app
1. Open the PO (it shows POs for that location in Sent or Partially Received status) and tap **Mark as Arrived**. [D][V:r4LJOtwWk0A]
2. Attach at least one photo of the packing slip and enter the **Vendor Document Number** (it need not be unique); **Submit**. [D]
3. Tap **Start Receiving**; enter quantities on the **Uncounted** tab (or scan), tap **Confirm**, then **Done** on the **Counted** tab. [D]
4. Review the summary and tap **Finish & Receive PO**. Short or over quantities flag the PO **Missing Qty** or **Extra Qty** and notify the office; you can continue receiving later. [D]

The count screen hides the expected quantity on purpose, to stop "pencil whipping" (2023). [V:r4LJOtwWk0A] Requirements: iOS 15 or Android 8 or newer. [D]

### How to create the vendor bill and keep price book costs current
1. Decide on the habit. **Settings > Purchasing** (or **Inventory**) **> Configuration > Purchasing tab**, box **Create Bill when PO is Received Automatically**. On gives an immediate bill (a receipt is always made). Off lets the office wait for the vendor's invoice. [D]
2. For accurate price book costs, turn it off. [D][V:ZV9dC1F61-M]
3. Receive the PO and verify quantities only. [V:ZV9dC1F61-M]
4. **Purchasing > Receipts** (or **Inventory > Receipts**), open the receipt, **Actions > Create Bill**. [D]
5. Correct unit costs, add shipping and tax, turn on **Update Pricebook**, confirm, **Save** (or **Save and Create New**). [D]
6. Confirm in the price book that the cost changed. [D]

Why: automatic bill creation never shows the **Update Pricebook** option. For high PO volume, keep automatic bills and use weighted average costing instead. [D] Example from a 2022 walkthrough: a half-inch gas regulator went from $30 to $35, caught at bill time. [V:ZV9dC1F61-M] Before you export, every bill must be marked reconciled; bills created without a PO use **create bill** directly. [V:mIxgcuMdP74]

### How to replenish trucks and warehouses
1. **Inventory > Replenishment**; choose the **Truck**, **Warehouse** or **Mobile Storage** tab. Filters: location, date range, replenishment source, item type, cost range. [D]
2. By transfer (trucks only): select records, **Create**, confirm the count in **Create Transactions**, **Create**. [D]
3. By PO: select records, **Create**; to send, use the arrow, **Create and Send**, pick a format, vendor and internal recipients, **Send**. Purchasing-only accounts use **Purchasing > Replenishment > Create Purchase Order** and can **Undo** or **View Result**. [D]
4. Change the source: click the pencil under **Replenishment Source** (or select several and click **Replenishment Source**) and choose a vendor or warehouse; "Default" choices use the item's primary vendor. [D]
5. If you use the Purchasing module, you can group replenishment POs by Vendor and Warehouse, Vendor and Location, or Vendor, Location and Job, so you send fewer POs. [D]

How it works: records come from Min/Max on the assigned template, trigger only after a job starts (canceled jobs do not over-order), and vanish if the item is deactivated. A replenishment PO takes the business unit of the truck's technician and has no job number. The vendor must be marked Replenishment and Active on the item. [D] A price book checkbox excludes a material from automatic replenishment. [V:jccivtOJjYw] **Consume on transfer** (a materials setting, 2022) consumes cheap consumables the moment they go to a truck, so you reorder instead of tracking pieces. [V:NsKCDNxa-mc]

### How to transfer stock between locations
1. **Inventory > Transfers > Create New**; fill details, add items and **Qty to Transfer**, **Save**. [D]
2. The warehouse picks it. In the Inventory app, **Transfers** (picklists) > **Start Picking**, scan or enter quantities (you cannot pick more than the transfer lists or an item not on it), then **Submit** or **Finish for Now**. [D]
3. Serialized items need the serial number selected before they can be marked Picked. Auto-receive transfer types go straight to Received and can be back- or future-dated up to 183 days. [D]

Transfers are due the day they are created in the app. [V:r4LJOtwWk0A] For multi-day commercial jobs, a **Consumption** tab in the Field Mobile App (Transfer to Jobs, July 2026) lets crews record partial usage and updates the invoice and counts immediately. [D]

### How technicians request parts
**Technician (Field Mobile App):**
1. Open the job, tap **Invoice** (commercial: **Work Order**), find **Requested Items**, tap **Request Items**, then **Add Items**. [D]
2. Tap **Select** on the **Equipment** or **Materials** tab (or scan a barcode), set **Qty to Order**, tap **Request Items**, then **Submit**. [D]
3. From a sold estimate choose **Perform work now, need items** to request its items at the same time. [D]

Rules: the technician must be on a truck that belongs to a warehouse; requests work offline (**Sync Pending**); once sent they cannot be edited or canceled; when the office completes the request, items land on the invoice. An open request from a sold estimate can block job completion unless the technician has **Allow job completion with open requisition**. [D] This is a mandatory workflow change for accounts that have it enabled; ask Support or your CSM to enable the Purchasing module and the service-job requisition workflow, and add barcodes to the price book. [D]

**Office:** open **Inventory** (or **Purchasing**) **> Requisition > Item**, select the item, click **Create**, then **Create** (pending PO) or **Create and Send POs** (choose format, vendor, recipients, **Send**). Use **Edit** to change **Inventory Location**, **Procurement Source** or **Business Unit**. [D]

### How to procure materials for sold estimates
1. Open **Inventory** (or **Purchasing**) **> Requisitions > Install**. With Requisitions 2.0 the **Sold Estimates** tab is first and lists every sold estimate still needing procurement. [D][V:kmnc_PO3gRc]
2. Start a requisition from the estimate, or **Create New** and enter **Requisition Name**, **Project #**, business unit, **Technician** and **Warehouse**. [D]
3. Add each item with **Job #** (this attaches the transactions to the job so invoice closeout can be automated), **Quantity Requested** and **Procurement Source** (Truck, Warehouses, Mobile Storages or Vendors), plus **Ship To** for vendor sources. [D]
4. Review the pre-confirmation screen showing exactly which POs and transfers will be created, then confirm. One requisition can produce several vendor POs plus a transfer to the job. [D]
5. Track on the **Demand**, **In Progress**, **Fulfilled** and **Completed** tabs. [D]

Defaults: Purchasing-only accounts pick the primary vendor; with Inventory, ServiceTitan checks the requisition warehouse first and falls back to the primary vendor. Proximity-based fulfillment checks the nearest warehouse first. [D][V:kmnc_PO3gRc]

### How to set up barcode scanning
1. **Settings > Inventory > Barcode Scanning > Export** tab, **Export Barcodes** (tick the inactive options if needed). [D]
2. In the file, set **Item Code**, **Barcode** and set **Active** to 1; save. [D]
3. On the **Import** tab, **Import Barcodes**. [D]
4. Or per item: **Pricebook > Materials/Equipment > Actions > View/Edit > Inventory Settings > Barcode Scanning** card **> Add a barcode** (ASCII). [D]
5. Or in the Inventory app: **More > Add Barcodes to Pricebook > Browse Pricebook** (filters: No Barcode, Vendor, Item Type) or **Scan Barcode**. If scanning in a PO shows **Code Not Found**, tap **Add Code** and link it. [D]

Rules: a barcode belongs to one item, but one item can have many barcodes; a barcode already used in a transaction cannot be reassigned. Scanning works for receiving, picklists and counts. The Field Mobile App also scans price book barcodes (match runs on the device, works offline) once barcodes are loaded. [D]

### How to count inventory and fix differences
1. **Inventory > Inventory Counts > Create New**; pick a type: **cycle** (selected items at a location or from a template), **item** (one item across locations), **full** (everything at a location) or **beginning**. [D]
2. Print the list or use the Inventory app; count. [D]
3. Open the count (**Pending** or **In Progress** tab), **Actions > Edit**, enter **Qty Counted**, **Save** (In Progress), then **Complete Count** (status Review, differences flagged). [D]
4. Either **Create Adjustment** to match the shelf, or **Actions > Recount All**, set **Recount Due Date**, **Recount** (a new Recount count for only the differences). [D]
5. Recurring counts are managed under Settings (Recurring Inventory Counts). [D]

Cadence from the sources: a full count about once a year, trucks before cooling season, or each truck and the warehouse about monthly; count when nothing is moving. [V:r4LJOtwWk0A][V:BWjk7gp4N_I]

### How to make an inventory adjustment
1. **Inventory > Adjustments > Create New**. [D]
2. Set **Adjustment Type**: **Inventory Quantity Adjustment** (ongoing) or **Beginning Balance** (first load). [D]
3. Pick items and enter **Change in Qty**; **Save** (confirm if dated more than 90 days ahead). [D]

Use for human error, damage, shrinkage, write-offs, consumables you do not charge for, and unit conversions. The creator is recorded. Edit or copy an adjustment from **Actions** while it is unexported or under one year old. Serialized items need serial numbers added or removed. Without POs you must rely on adjustments, which are hard to audit. [D][V:BWjk7gp4N_I]

### How to choose a costing method
1. **Settings > Inventory > Configuration > Inventory tab**, **Costing Method**. [D]
2. **Standard costing** (default) uses the primary vendor's price book cost on invoices. **Weighted average** uses the average cost on bills during the last 30 days; serialized items always use their exact unit cost. **Weighted average - granular** tracks separate averages by warehouse or mobile storage. [D]
3. To override one item: **Pricebook > Materials/Equipment > Actions > View/Edit > Inventory Settings**, **Update** beside the average cost, enter the new amount, **Confirm**. Editing a bill dated in the last 30 days recalculates it. [D]

Early Access (July 2026): **Fully landed inventory costs** rolls shipping, tax and other charges into unit cost. An administrator edits a PO type under **Settings > Purchase Order Types** and selects **Enable fully landed inventory costs** (optionally **Include tax in fully landed costs**); prerequisites are Inventory, Purchasing and weighted average costing. [D]

### How to catch vendor overcharges (3-way matching)
1. Ask for the feature (account configuration is required). [D]
2. **Settings > Accounting > 3-Way Match Settings**: for each discrepancy type choose **Show all discrepancies** or **Create custom threshold** (dollars, quantity or percent), **Save Threshold**; optionally enable **Line Item Discrepancy**. [D]
3. Review at **Accounting > Accounts Payable > Bills > Needs Review**, click the flag, fix the bill, PO or receipt, then reconcile. Reconciling with open flags asks you to confirm and keeps the flags. [D]

It checks only bills tied to POs. Always write the PO for the amount you expect to pay so the bill should look like the PO. [D][V:ZlrpULkd-v0] Comparing bill, PO and receipt exposes overcharges and payments for items never delivered. [V:Rx7LIm3sekQ]

### How to export inventory to accounting
1. Ask your implementation advisor to configure the Intacct or QuickBooks Desktop integration before exporting inventory transactions. [D]
2. Map GL accounts (Inventory Configuration > Purchasing) and the inventory adjustment account. [D]
3. QuickBooks Desktop: create a matching inventory item in QuickBooks, set the price book item as inventory, and choose how to export: with invoice posting, by manual inventory batch (**Reports > Inventory Batch Report > New Inventory Batch**, exported on the next web connector run), or automatically three times a day (advanced inventory only). [D]
4. Export POs through bills: receive the PO and create the bill. [D]

QuickBooks advanced inventory is needed for several warehouses, bins, serial numbers and FIFO. The QuickBooks article predates the current module; it says that with the newer PO feature the QuickBooks inventory integration is set up automatically once you enable the Inventory and Purchasing configuration, so confirm the export method with your implementation advisor. [D]

### How to read and report on purchasing
1. Run the **Purchasing report** (built on the inventory template) from **Reports**; columns include quantity received, item unit cost, item total, last PO cost and last bill cost. [V:svr3pkFJECs]
2. Schedule it as a flexible report: PDF and Excel, trailing seven days, filter by business unit and transaction type, weekly. Group by vendor for a vendor view. [V:svr3pkFJECs]
3. Compare last PO cost to last bill cost to spot price drift. [V:svr3pkFJECs]

## Best practices and benchmarks

- **Climb a maturity ladder.** A 2025 consultant's path: generic materials, burdened labor, linked materials with dynamic pricing, POs and receiving, then inventory last. For inventory, plan a full-time owner and weigh whether a 1 to 2 point margin gain beats the cost. Material cost for service work ran 18 to 20% of sales in his experience. [V:1ELbzK7S9Dk]
- **Start small.** Equipment first, then high-value items, later small parts; refrigerant is worth tracking because it is regulated. [V:BWjk7gp4N_I][V:n4YUVxEegRE]
- **Name an inventory manager before you start.** A 2023 coach said his own shop was told to expect about 800 hours for inventory, assumed it needed no warehouse manager, and needed one within about three weeks. Write the manager's workflows first; a full roadmap runs about 60 days. [V:n4YUVxEegRE]
- **Protect trust.** Once people stop trusting counts they recount everything; errors can sit unnoticed for a month or two without an owner. Teach correction tools. Aim for usable accuracy (one guest said 60 to 70% beats 0%). [V:n4YUVxEegRE][V:BWjk7gp4N_I]
- **Lock the warehouse.** Limit who can transfer or enter. One rural owner restocked truck bins from the warehouse, picked jobs ahead of time, and allowed only managers and warehouse staff inside. [V:BWjk7gp4N_I][V:YXv_plHJpPc]
- **Train technicians** to add materials to the invoice (paper slips keyed by the office at first, then mobile, then barcode scanning) and role-play it. [V:1ELbzK7S9Dk][V:n4YUVxEegRE]
- **Purchasing discipline.** A PO is a permission slip; receive promptly; run a morning routine to clear open POs and receiving. [V:1ELbzK7S9Dk] Write POs before ordering. [V:sqY1i91aR_k]
- **Accounts payable launch.** About four weeks, go live on the first of a month after closing the prior month, write SOPs, explain the why. [V:sqY1i91aR_k]
- **Use price book data in vendor talks.** A small shop in 2025 asked suppliers to match or beat a competitor on commonly used items and now has two or more suppliers at the same price on water heaters. [V:zz7Dde6Gtz8][V:RUSXc6EZHaw] Ask suppliers for advance notice of price changes and pre-buy if cash allows. [V:0TsQheTsYyA]
- **Cut dead stock.** A 2022 speaker: "anything with an inch of dust goes", returning 19 pallets; use supplier-filled install bins, consignment or vendor-managed stock where possible, and reset par levels raised during shortages. [V:nILxU6N1NMY] Distance matters: a plumber in a snowbound area kept vital parts; another shop built a central warehouse because its supplier was two hours away. [V:1qUKO4bAoFw][V:rBf2N_-aveY]
- **Check margins daily.** One operator keeps a spreadsheet of revenue, inventory returns, the job costing report and the timesheet summary by division. [V:aISk3pkqgtM]

## Troubleshooting and gotchas

- **Item missing from the template Item dropdown:** inventory tracking is not activated in the price book. [D]
- **"Negative Quantity Available" on receive:** the location has less than the PO implies; allow negatives in configuration or fix the count. [D]
- **Price book cost stale:** automatic bills are on; see "create the vendor bill". [D]
- **Cannot create PO for a truck:** the truck has no warehouse. **Cannot create PO from an invoice:** no technician assigned. [D]
- **Cannot deactivate a vendor:** it is primary for an item. **Vendor missing from price book:** it is not a replenishment vendor. [D]
- **Item cannot be deactivated:** in-stock or on-order items are blocked (2021). [V:nfusi-Pww9A]
- **No replenishment records:** below-Min rule, job not started, item deactivated, or template change still applying. [D]
- **Duplicate items after tracking:** ServiceTitan creates an **I-** item and deactivates the old one; QuickBooks users see errors if codes change. [D]
- **Margins look doubled:** use **Exclude estimated cost from invoice** on price book items you buy by PO or requisition (customer price carries, cost carries as zero); the price book export gained a column for it. [V:kmnc_PO3gRc] Also decide whether **Option to add inventory items to invoices** and **Copy Purchase Order items to Invoice when Received** should be on. [D]
- **Technician cannot send a request or finish a job:** missing truck warehouse, or missing **Allow technician to create item requests** or **Allow job completion with open requisition**. [D]
- **Barcode Already Assigned:** you may reassign only if it is unused in transactions. [D]
- **Export errors during a count:** jobs depleting stock mid-count; count on a quiet day. [V:BWjk7gp4N_I]
- **Closed-period guard:** a minimum posting date on a business unit (**Settings > Operations > Business Units**) stops dated-earlier returns, adjustments, POs and receipts (2021). [V:JnFIPNIZUW0]

## Changed over time

- **2020:** QuickBooks Desktop 2.0 web connector switched on the Purchasing module for those users, replaced truck replenishment, and exported bills instead of POs. [V:tweLLUBc2NQ]
- **2021:** inventory first appears in release notes (ST-53); later releases added XLS transfers, bulk template assignment, PO items copied to invoices at $0, copy-invoice-items-to-PO, bulk business-unit updates on POs, rolling short receipts into a new PO, and weighted average costing. [V:nfusi-Pww9A][V:jccivtOJjYw][V:5xOVW79hz4k][V:JnFIPNIZUW0]
- **2022:** PO document links (up to five bills and five receipts), average cost in reports, last PO and last bill cost columns, a new inventory overview (valuation, negative items, on hand, on order), return statuses (pending, returned, credit received) and return types. Manual bill creation was the recommended way to refresh costs, with auto-bill on by default. [V:bEfY020uuCE][V:B1kBdEw4VY4][V:NsKCDNxa-mc][V:ZV9dC1F61-M]
- **2023:** the Inventory mobile app launched with barcode scanning; counts were beta and the app needed full Inventory. Today it is open to Inventory and/or Purchasing accounts. [V:r4LJOtwWk0A][D]
- **2024:** a guest said the unit-of-measure field was not displayed anywhere useful. A dedicated Units of measure feature now converts between units for purchasing, transfers and adjustments (whole numbers for replenishment; not for serialized equipment). [V:BWjk7gp4N_I][D]
- **Legacy versus current:** older "line item POs and truck replenishment" pages are labeled legacy; if the steps here do not match your screens you may be on that version. [D]
- **2026:** Release 79 returned to monthly major releases and made Requisitions 2.0 mandatory for requisition users; also AP approval workflows and proximity-based fulfillment. Field Mobile App part requests and barcode scanning, Transfer to Jobs consumption, and fully landed costs (Early Access) followed. [V:kmnc_PO3gRc][D]

## Variants by business type

- **Residential and commercial service:** truck templates, replenishment and field part requests. Commercial technicians use the **Work Order** tab instead of **Invoice**. [D]
- **Commercial and residential construction:** Requisitions 2.0 Sold Estimates queue, install requisitions, Transfer to Jobs consumption, and an **Application for Payment** setting (**Settings > Application for Payment**) that prevents progress billing and requisition closeout from consuming the same inventory twice, with a per-AFP override. [D]
- **Roofing and exteriors:** field part requests and barcode scanning are listed for Roofing. A 2026 marketing clip says roofers can check prices and inventory before ordering, but it gives no steps. [D][V:FHe4tR2_oQE]
- **Multi-location:** warehouse sites, sub-warehouses and granular average cost; intracompany transfers are listed in the help center. [D]

## Related guides

pricebook-pricing, job-costing-profitability, accounting-integrations, field-mobile-app, commercial-construction, roofing-exteriors, reporting-kpis, titan-advisor, setup-admin, product-map-and-glossary, integrations-api.

## Official docs

- Inventory module Home - https://help.servicetitan.com/docs/inventory-module.md
- Inventory and Purchase Orders Home - https://help.servicetitan.com/docs/inventory-and-purchase-orders.md
- Inventory implementation path - https://help.servicetitan.com/docs/inventory-implementation-path.md
- Set up inventory configurations - https://help.servicetitan.com/docs/set-up-inventory-configurations.md
- Set up inventory locations (trucks and warehouses) - https://help.servicetitan.com/docs/set-up-inventory-locations-trucks-and-warehouses.md
- Create and edit inventory templates - https://help.servicetitan.com/docs/create-and-edit-inventory-templates.md
- Inventory permissions for office employees and technicians - https://help.servicetitan.com/docs/inventory-permissions-for-office-employees-and-technicians.md
- Enable inventory tracking for equipment and material - https://help.servicetitan.com/docs/enable-inventory-tracking-for-equipment-and-material.md
- Create beginning inventory counts - https://help.servicetitan.com/docs/create-beginning-inventory-counts.md
- Inventory counts Home - https://help.servicetitan.com/docs/inventory-counts.md
- Complete inventory counts - https://help.servicetitan.com/docs/complete-inventory-counts.md
- Create, edit, and copy inventory adjustments - https://help.servicetitan.com/docs/create-edit-and-copy-inventory-adjustments.md
- Create, edit, and copy inventory transfers - https://help.servicetitan.com/docs/create-edit-and-copy-inventory-transfers.md
- Create purchase orders - https://help.servicetitan.com/docs/create-purchase-orders.md
- Receive purchase orders - https://help.servicetitan.com/docs/receive-purchase-orders-1.md
- Set up purchase order types - https://help.servicetitan.com/docs/set-up-purchase-order-types.md
- Manage and approve purchase order requests - https://help.servicetitan.com/docs/manage-and-approve-purchase-order-requests.md
- Create bills for purchase orders - https://help.servicetitan.com/docs/create-bills-for-purchase-orders.md
- Material cost in Pricebook doesn't update from a PO receipt bill - https://help.servicetitan.com/docs/update-cost-of-materials-when-creating-bill-from-po-receipt.md
- Replenish items with purchase orders - https://help.servicetitan.com/docs/replenish-items-with-purchase-orders.md
- Replenish items using transfers - https://help.servicetitan.com/docs/replenish-items-using-transfers.md
- Set up vendors - https://help.servicetitan.com/docs/set-up-vendors.md
- Set up vendor list and primary vendor for pricebook items - https://help.servicetitan.com/docs/procure-vendor-list.md
- Upload purchasing history from vendor - https://help.servicetitan.com/docs/upload-purchasing-history-from-vendor.md
- View vendor costs from provider catalogs - https://help.servicetitan.com/docs/view-vendor-costs-from-provider-catalogs.md
- Set an inventory costing method - https://help.servicetitan.com/docs/set-an-inventory-costing-method.md
- Find vendor bill discrepancies with 3-Way Matching - https://help.servicetitan.com/docs/find-vendor-bill-discrepancies-with-3-way-matching.md
- Create and manage item requisitions - https://help.servicetitan.com/docs/create-and-manage-item-requisitions-1.md
- Create and track install requisitions - https://help.servicetitan.com/docs/create-and-track-install-requisitions-1.md
- Request items (requisitions) in the Field Mobile App - https://help.servicetitan.com/docs/request-items-requisitions-in-the-servicetitan-field-mobile-app.md
- Inventory barcode scanning - https://help.servicetitan.com/docs/inventory-barcode-scanning.md
- Itemized barcode scanning in the inventory mobile app - https://help.servicetitan.com/docs/itemized-barcode-scanning-in-the-inventory-mobile-app.md
- Barcode tracking FAQ - https://help.servicetitan.com/docs/enable-barcode-inventory-tracking-in-st.md
- Inventory Mobile App Home - https://help.servicetitan.com/docs/inventory-mobile-app-1.md
- Receive purchase orders in the inventory mobile app - https://help.servicetitan.com/docs/receive-purchase-orders-in-the-inventory-mobile-app.md
- Units of measure Home - https://help.servicetitan.com/docs/units-of-measure.md
- Set up and use bin tracking - https://help.servicetitan.com/docs/set-up-and-use-bin-tracking.md
- QuickBooks inventory integration - https://help.servicetitan.com/docs/quickbooks-inventory-integration.md
- Release Hub: Speed up project purchasing with Requisitions 2.0 - https://help.servicetitan.com/release-hub/docs/speed-up-project-purchasing-with-requisitions-2-0.md
- Release Hub: Capture true material costs with fully landed inventory costs - https://help.servicetitan.com/release-hub/docs/capture-true-material-costs-with-fully-landed-inventory-costs.md
- Release Hub: Request parts with requisitions and barcode scanning in the Field Mobile App - https://help.servicetitan.com/release-hub/docs/request-parts-with-requisitions-and-barcode-scanning-in-the-field-mobile-app.md
- Release Hub: Track inventory consumption for Transfer to Jobs - https://help.servicetitan.com/release-hub/docs/track-inventory-consumption-for-transfer-to-jobs-in-the-field-mobile-app.md
- Release Hub: Control inventory and equipment tracking with the AFP setting - https://help.servicetitan.com/release-hub/docs/control-inventory-equipment-tracking-new-application-payment-afp-setting.md
- Not read, owner will want: Include and exclude items from automatic replenishment - https://help.servicetitan.com/docs/include-and-exclude-items-from-automatic-replenishment.md
- Not read: Manage recurring inventory counts - https://help.servicetitan.com/docs/manage-recurring-inventory-counts.md
- Not read: Create non-purchase order bills - https://help.servicetitan.com/docs/create-non-purchase-order-bills.md
- Not read: Serialized inventory home - https://help.servicetitan.com/docs/serialized-inventory-home.md
- Not read: Identify vendor billing trends with the 3-Way Match Discrepancy Report - https://help.servicetitan.com/release-hub/docs/identify-vendor-billing-trends-with-the-3-way-match-discrepancy-report.md

## Sources

- r4LJOtwWk0A | 2023-10-22 | Inventory mobile app with barcode scanning
- BWjk7gp4N_I | 2024-07-25 | Getting started with inventory management (podcast)
- svr3pkFJECs | 2025-12-29 | Purchasing reports (TAD Tune-Up)
- n4YUVxEegRE | 2023-11-07 | Coaching to rebuild trust in inventory
- 1ELbzK7S9Dk | 2025-08-07 | Job costing masterclass (purchasing to inventory)
- zz7Dde6Gtz8 | 2025-11-14 | Price book data to negotiate vendor pricing
- ZV9dC1F61-M | 2022-05-26 | Auto-update price book costs from vendor bills
- xzeBPL6mUe4 | 2025-11-13 | AI to clean up inventory templates
- nILxU6N1NMY | 2022-11-01 | Advice show: inventory, training, growth
- sqY1i91aR_k | 2026-02-19 | Automate payables
- KtemZVBT0mw | 2021-09-02 | Copy invoice items to a PO
- 0TsQheTsYyA | 2025-04-29 | Construction vendor strategy
- Rx7LIm3sekQ | 2026-05-10 | Vendor overcharges and 3-way matching
- rBf2N_-aveY | 2021-12-13 | Shop tour: three-location HVAC company
- jccivtOJjYw | 2021-08-13 | Release ST-54 overview
- JnFIPNIZUW0 | 2021-12-14 | Release 57 overview
- kmnc_PO3gRc | 2026-07-27 | Release 79 overview
- 1qUKO4bAoFw | 2024-01-31 | Expanding a plumbing business in rural areas
- tweLLUBc2NQ | 2020-11-17 | QuickBooks 2.0 web connector transition
- pwvI1j3vhaY | 2020-08-08 | Shop tour: HVAC and plumbing company
- B1kBdEw4VY4 | 2022-06-14 | Release 60 overview
- bEfY020uuCE | 2022-02-14 | Release 58 overview
- mIxgcuMdP74 | 2026-03-12 | Create and reconcile bills without a PO
- aISk3pkqgtM | 2026-01-08 | Monitor gross profit margins daily
- nfusi-Pww9A | 2021-06-24 | Release ST-53 overview
- 5xOVW79hz4k | 2021-10-05 | Release ST-55 overview
- FHe4tR2_oQE | 2026-11-30 | Roofing CRM clip
- NsKCDNxa-mc | 2022-07-26 | Release 61 overview
- ZlrpULkd-v0 | 2026-03-16 | AP best practices
- YXv_plHJpPc | 2024-01-02 | Scaling a rural multi-trade company
- RUSXc6EZHaw | 2025-11-04 | AI and ServiceTitan for contractors

## Unverified or conflicting items

- **Barcode activation.** The barcode FAQ says barcode tracking is included but Support must enable it, needs the **Allow data change requests to support** permission, and calls it "serialized inventory" (which cannot be turned off). The barcode scanning article describes plain settings steps and does not mention serialized inventory as a prerequisite. Whether barcodes need serialized inventory is unclear. [D]
- **Beginning inventory counts** are labeled closed beta in the article; the 2023 video also called counts beta. If you do not see the option, use a **Beginning Balance** adjustment.
- **Receiving after an invoice is posted and exported.** The help center says yes you can; a 2025 video says the invoice cannot update and you need an adjustment invoice. What happens to job cost is unconfirmed. [V:1ELbzK7S9Dk][D]
- **Automatic bill creation.** Default (on in 2022), exact label ("Create Bill when PO is Received Automatically" versus "Automatically Create Bill when PO is Received") and path vary between sources; check **Settings > Purchasing or Inventory > Configuration > Purchasing tab** on your screen. A 2022 note says Intacct exports receipts rather than bills. [V:ZV9dC1F61-M][D]
- **Where field part requests land in the office.** The item requisitions article describes service agreement visits and membership appointments and does not name the screen for Field Mobile App requests; the field article calls the release "coming soon" in phases (Field Mobile App 26.0) and the Release Hub says mandatory for accounts with it enabled. [D]
- **Weighted average costing hiding costs from technicians** appears only in a 2021 video; current help says a 30-day average on bills. [V:JnFIPNIZUW0][D]
- **Inventory app prerequisite:** full Inventory (2023 video) versus Inventory and/or Purchasing (current help). The "Access inventory mobile app" permission name comes from the video. [V:r4LJOtwWk0A][D]
- **Implementation paths:** the page says four but lists self-guided, partner and advisory; the module page adds cohort. Costs are not stated. [D]
- **PO approval tiers:** the article describes approval and an example under $500, but I did not find where tiers and approvers are configured. [D]
- **Requisitions 2.0** is "mandatory" per the 2026 video and "available automatically" per the Release Hub. [V:kmnc_PO3gRc][D]
- **Purchasing report points and AM/PM.** TitanAdvisor point values, and whether a 6:00 schedule is a.m. or p.m., were unconfirmed. [V:svr3pkFJECs]
- **Practice versus Next** refresh timing comes from one 2024 video only. [V:BWjk7gp4N_I]
- **Not covered by sources or not read:** current return steps, serialized inventory, recurring count settings, consignment, intracompany transfers, truck-stock PO alerts, vendor-managed stock inside ServiceTitan, the 3-Way Match Discrepancy Report, and Ramp bill pay. Screens would be needed to confirm field names and defaults.
