---
topic: pricebook-pricing
title: Price book and pricing
last_verified: 2026-12-10
newest_video_source: 2026-11-27
help_articles_checked: 30
---
# Price book and pricing

## Quick answers

1. **Where do I make flat-rate prices calculate automatically?** Build a Dynamic Pricing rule at **Pricebook > Pricing Builder > Create Rule**. It prices a service from its sold hours, linked materials and equipment, and your markups. See "How to create a Dynamic Pricing rule." [D]
2. **What does Dynamic Pricing need before it works?** Sold (billable) hours on each service, materials (and equipment) linked to the service with accurate costs, and the service sitting in a category that a rule covers. Without these you get $0 or a blank. See "How to link materials and hours." [D]
3. **What is the formula?** (billable hours x billable rate) + (material cost x markup) + (equipment cost x markup) + surcharges; membership discounts are applied afterward. [D]
4. **Can I keep some services at a fixed price?** Yes. On the service, tick **Use Static Price** and enter the amount. Static prices also still work offline in the mobile app, dynamic prices do not. [D]
5. **What do I use for commercial time-and-materials customers?** Client-specific pricing (CSP) rate sheets, assigned to a customer, location, estimate, invoice or project. See "How to set up client-specific pricing." [D]
6. **Can CSP and Dynamic Pricing coexist?** Yes in one account, but not on the same invoice. A rate sheet on an invoice or estimate overrides Dynamic Pricing. See "How to use both." [D]
7. **An item shows $0 or the wrong price on an estimate. Why?** Most often a rate sheet is attached (set it to **No Rate Sheet**, then remove and re-add the item), or the linked material has no cost, or the category is not in a rule. See Troubleshooting. [D]
8. **I changed a material cost. Do existing estimates change?** No. New estimates use the new price; estimates already presented keep theirs. To refresh one, update the cost in the price book, then remove and re-add the service. [D][V:2TWyvYhioT8]
9. **How do I raise many prices by 5 percent?** In Services, filter, switch on **Edit Mode**, select the rows, click the Price cell, choose **Increase** by percent, tick **Round to nearest dollar**. See "How to bulk edit." [D]
10. **How do I add hundreds of items?** Export the pricebook XLSX from **Pricebook > Import/Export**, fill it in, import it back. See "How to import and export." [D]
11. **Can I delete an item?** Items are not normally deleted; deactivate them. Deactivated items vanish from the mobile pricebook but history stays. [D][V:1tGB87uQTvU]
12. **How do I keep material costs current?** Turn off automatic bill creation on PO receipt, create the bill from the receipt, and switch on **Update Pricebook**; or use Weighted Average Cost, or supplier catalog updates. See "How to keep costs current." [D]
13. **Pricebook Pro versus Pricebook Connect?** Pro is a paid add-on catalog of ready-made services with generic materials, updated monthly by ServiceTitan. Connect is the channel for supplier and manufacturer catalogs and their updates. [D]
14. **How long before I tune my rates after go-live?** The Max optimization guide says wait 30 to 60 days of job data, then change one variable at a time. [D]

## Contents

- What this covers and who it is for
- Before you start
- Procedures: foundation (categories, items, links), Smart Start, Dynamic Pricing (create, modifiers, roll out, review, edit, stop), client-specific pricing (set up, assign, use both), bulk edit, import/export, activate/deactivate, costs and vendors, configurable materials, Pricebook Connect updates, Price Insights, Other Direct Costs, one-off items, sold estimate protection
- Best practices and benchmarks
- Troubleshooting and gotchas
- Changed over time
- Variants by business type
- Related guides, Official docs, Sources, Unverified items

## What this covers and who it is for

This guide covers building and maintaining the price book (services, materials, equipment, categories, vendors, inactive items), the Pricing Builder (Dynamic Pricing and client-specific pricing), configurable materials, Pricebook Pro and keeping costs current. It is for owners, office managers and whoever is the price book administrator.

Dynamic Pricing and CSP are core price book features, not Pro-only; Pricebook Pro is a separate add-on. [D][V:2TWyvYhioT8][V:O1Hi7ATJ7x8] Several pieces need ServiceTitan to switch them on (see "Before you start"); ask Technical Support or your Customer Success Manager (CSM). Help articles list Administrators and managers as the users for rules and bulk changes. [D]

## Before you start

**Permissions**
- Dynamic Pricing: in **Settings > People > Employees > Edit > Permissions**, scroll to the Pricebook section and enable **View Pricing Rates** and **Create/Edit Pricing Rates**. [D]
- The roofing article instead names the **Manage Pricebook** permission and says to enable Dynamic Pricing in Feature Configurations. [D] (See Unverified items.)
- CSP office permissions: **Create / Edit Pricing Rate**, **View Pricing Rates**, **Edit Customer & Location Rate Sheets**, **Edit Invoice/Estimate/Project Rate Sheets**, **Calculate Prices**. Technicians need **Calculate Prices**. [D]
- Sold estimate price changes need **Update Sold Estimate Price**. [D]
- Keep edit rights narrow: a price book "champion", someone in accounting, and the owner; keep view rights broad. [V:ldzdEb8WJss]

**Account configuration (ask Support or your CSM)**
- CSP needs account configuration. [D]
- Smart Start and Smart Recommendations need account configuration (Pricebook Pro). [D]
- Vendor lists with a primary vendor, bulk change of primary vendor, Pricebook Connect updates, sold estimate price protection and Other Direct Costs (early access) also need Support or your CSM. [D]
- The Review Dynamic Pricing article lists account configuration as required for that tool. [D]

**Data to have ready**
- Sold hours for every service you want priced dynamically. [D]
- Accurate costs on materials and equipment, linked to the services. [D]
- Your billable rate and target margin (a coach recommends working these out first; do not copy example numbers). [V:kf14OViDYYI][V:OnIPA6AlnLs]
- Membership discounts set per membership type by business unit or price book category. [D]
- Planned category structure; each category can have only one Dynamic Pricing rule. [D]
- Purchasing (or Inventory) module if you want costs to follow vendor bills. [V:ZV9dC1F61-M]
- A practice environment test pass first if you can: a consultant advises testing rules there before live. [V:2TWyvYhioT8]

## Step-by-step procedures

### How to set up categories
1. Click **Pricebook** in the navigation bar, then **Categories** in the side menu. [D]
2. Click **+ Add Category**, type the name, click the blue check. [D]
3. For a subcategory, click **More Actions** at the end of the category row, choose **Add Sub-Category**, type the name, click the check. [D]
4. For technician-facing details, choose **More Actions > Edit Additional Details**: a description, default media for items in the category, and default recommendations that pop up when an item from the category is added. Click **Save**. [D]
5. Assign Business Units to a category to control which technicians see its items in the mobile app. [D]
6. Click **Mobile View** to preview what technicians see. [D]

What to know:
- Services and equipment are invisible in the mobile app unless assigned to a category or subcategory. [D]
- Hide office-only categories (deferred revenue tasks, manager discounts) from mobile so techs do not pick unconfigured items. [D]
- A coach advises no more than four category levels and avoiding just two buckets like "parts" and "equipment"; techs who cannot find things use generic tasks. [V:ldzdEb8WJss]

### How to add a service, material or equipment item
1. Click **Pricebook**, then **Services**, **Materials** or **Equipment**. [D]
2. Click **+Add Service** (or **+ Add Material**). [D]
3. On the Service Details tab fill **Code** (required), **Name**, **Item Description**, **Hours** (sold/billable hours), **Categories** and the toggles you need (Taxable, Allow discount codes, Allow membership discounts). [D]
4. For a labor item used by CSP, tick **Labor service**. [D]
5. For flat prices, tick **Use Static Prices** and fill **Static Price**, **Static Member Price**, **Static Add On Price**, **Static Member Add On Price** (0.00 means the standard price applies). [D]
6. Open the **Materials** and **Equipment** tabs and link everything used on the job. [D]
7. Click **Save**, or **Save and add another**. [D]

What to know:
- Do not use a colon in item names. [D]
- Keep codes to 31 characters or fewer because QuickBooks limits item codes. [D]
- Materials have Price, Member Price, Add On Price, a **Chargeable By Default** setting, and a replenishment vendor section. [D]
- Naming tips from a coach: product first, then size and variant; put the vendor part number in the Name field; avoid using a vendor's code as yours. [V:ldzdEb8WJss]
- For one material tied to several vendors, keep a single material and add vendors, not duplicates per vendor. [V:ldzdEb8WJss]

### How to start with Smart Start (new Pricebook Pro customers)
1. Click **Pricebook**; stay on **Services**; click **Setup**, then **Let's Get Started**. [D]
2. Pick trades: HVAC Residential, HVAC Commercial, Plumbing, Electrical, Roofing. [D]
3. Choose country (United States or Canada) and state or province; click **Continue**. [D]
4. At **Catalog**, skip the review (the guide recommends it; add missing items later) and click **Continue**. [D]
5. Set the **Billable Rates**, then **Markups**, then an optional **Surcharge**, clicking **Continue** each time. [D]
6. Click **View Import** to see what was added. [D]
7. Afterward check the **Dynamic Pricing** column on **Pricebook > Services**, and unhide the categories you want technicians to sell in **Pricebook > Categories**. [D]

What to know:
- Smart Start is only for brand-new Pricebook Pro users; if you close it before finishing you cannot reopen it. [D]
- A plumbing owner who used it said it loads roughly an 80/20 starter book in minutes, and he started clean rather than merging his old book. [V:O1Hi7ATJ7x8]

### How to link materials and hours (the Dynamic Pricing prerequisites)
1. Add **sold hours** to every service you want priced dynamically (the **Hours** field, or bulk edit). [D]
2. Open the service and use the **Materials** tab to link every material used, with accurate costs. [D]
3. For equipment installs, link equipment with accurate standard costs on the **Equipment** tab. [D]
4. Set membership discounts on each membership type. [D]

What to know:
- Dynamic Pricing only works with materials linked to services as sub-items; the rules price the whole service, not each material. [D]
- Linked materials also drive automatic purchase orders and truck replenishment. [V:LQJ6CLg5oVQ]
- The hard part is picturing the average materials each task uses; start with installs and the install side items (gases, permit fees) as they are the biggest outliers. [V:2TWyvYhioT8]
- Even for a static-priced special, link the materials so you see true cost (one company found $105 of materials in a $99 tune-up). [V:2TWyvYhioT8]
- If you use an equipment record as the "task", its own cost is not counted; a consultant prefers services as the starting point. [V:2TWyvYhioT8]

### How to create a Dynamic Pricing rule
1. Click **Pricebook**, then **Pricing Builder**. [D]
2. On the Dynamic Pricing screen click **Create Rule**. If you also see a Client Specific Pricing tab, make sure you choose **Dynamic Pricing** in the Create Rule menu. [D]
3. **Step 1 Categories:** tick the categories; the rule covers all items in them and their subcategories. Click **Continue**. [D]
4. **Step 2 Billable Rate:** enter a static hourly rate, or click **Use progressive rates** and set ranges (for example $150 for the first 2 hours, then $130). Use **999** as the last upper limit. Click **Continue**. [D]
5. **Step 3 Markup:** choose **Individual** (each item marked up separately) or **Aggregate** (costs added, then marked up). [D]
6. Choose the markup type: **Gross margin**, **% Markup**, **$ Markup** or **Multiplier**, and set ranges by cost (last upper limit $99,999). [D]
7. Turn on **Use same rules as Material** for equipment, or set separate equipment markups. [D]
8. Choose the **Configurable Services Price Rule**: **Generic Cost** (price stays the same whichever variation is picked) or **Exact Cost Variation** (price follows the chosen item's cost, keeping margin). Click **Continue**. [D]
9. **Step 4 Surcharge (optional):** flat **$** or **%**. It is built into the service price and not shown to the customer. [D]
10. **Step 5 Business Units (optional):** click **Add New Business Unit Rule**, name it, pick the unit and override billable rate, markup or surcharge. [D]
11. **Step 6 Review and Add Modifiers:** hover a section and click **Edit** to change it; add modifiers (next procedure); click **Continue**. [D]
12. Enter a **Name** (and optional description) and click **Finish**. [D]
13. Click **Preview** to test: choose a service, toggle add-on, try price levels, change the start time. Click **Close**. [D]

Worked example (illustrative arithmetic with the help center's sample values, not a recommendation): a service with 1.5 sold hours at $150 per hour gives $225 labor. A $100 material at a 30% gross margin prices at $142.86 ($100 / 0.70). Together $367.86 before any surcharge, modifier or membership discount; a round-up to the nearest $1 modifier makes it $368. [D]

What to know:
- Gross margin vs markup: a 30% gross margin on $100 cost is $142.86 (profit is 30% of the selling price). [D]
- Dynamic Pricing does not use the Price, Member Price or Add-On Price fields on the item. [D]
- Each category can sit in only one rule at a time; use business unit overrides instead of two rules. [D]
- After-hours pricing shows on invoices only, not estimates. [D]
- Rule markups: consultants suggest higher markup on materials than equipment (equipment treated nearly as pass-through) and caution about where permit and labor fees sit; one company went back and re-did it. [V:3hEVJPYgJow][V:j4r-fXNEAT8]
- Granular categories help (filters and thermostats can carry more markup than capacitors); progressive markups let pricier parts carry less. [V:kf14OViDYYI]
- Prices calculate live when a service is added to an estimate or invoice, so there is nothing to re-save when costs change. [V:kf14OViDYYI][D]

### How to add modifiers (add-on, after hours, price level, rounding)
1. Open **Pricebook > Pricing Builder**, click **More > Edit** on the rule, and go to **Review & Add Modifiers**. [D]
2. **Add-on:** pick **$** or **%** to deduct from the add-on price, or reduce billable hours (enter the exact hours to match and the reduced hours; only exact matches apply). Click **Save**. [D]
3. **After Hours:** enter a rule name, the **If Scheduled Start Time** window, optional conditions (**and** / **or**) with **If Day of the week** and **If Date** (holidays), then **Then Add Charge** as **Add Charge** or **Increase Billable Rate**, in **$** or **%**. Click **Save**. [D]
4. **Price Level:** pick **$** or **%**, enter the **Level 2** adjustment, **+ Add another one** for more levels. Click **Save**. [D]
5. **Rounding:** choose **Round Up** or **Round Down**, nearest **$1, $10 or $100**, tick the box acknowledging membership pricing may alter the discount, click **Save**. [D]
6. Click **Continue**, then **Finish**. [D]

What to know:
- If you skip Save, Continue, Finish, modifiers will not show when you reopen the rule. [D]
- Only one after-hours modifier applies per service; combine holiday and weekend conditions in one rule. [D]
- No decimal values in after-hours markups; use whole numbers. [D]
- After hours is triggered by the **scheduled start time**; a late arrival does not trigger it, but dragging a job later on the dispatch board does. [V:kf14OViDYYI]
- Price levels let technicians adjust for messy jobs without free-form price edits; level 1 is the base. Sample: level 2 +10%, level 3 +15% or +25% (examples only). [V:kf14OViDYYI][V:2TWyvYhioT8]
- On a mobile invoice, tap the item, open **Edit details**, tick **Add-on item**, pick a **Price Level**, tap **Save**. [D]

### How to roll out Dynamic Pricing safely
1. Link average materials and sold hours to your services, installs first. [V:2TWyvYhioT8]
2. Set services to static pricing before you turn the rule on; a consultant says otherwise many services calculate to $0. [V:2TWyvYhioT8]
3. Build the rule and check the **Preview**. [D][V:2TWyvYhioT8]
4. Turn static pricing off one service at a time: edit the service and uncheck **Use Static Price** (the box is greyed out unless the category has a rule). [D][V:2TWyvYhioT8]
5. Keep static prices where you want them (a $99 tune-up special) but keep the cost links. [V:2TWyvYhioT8]
6. Re-check any categories added later; they are not included automatically. [V:2TWyvYhioT8]
7. Train dispatchers about after-hours triggers and techs on price levels. [V:kf14OViDYYI]

What to know:
- Switching an item from static to dynamic can change an invoice total versus the approved amount. [D]
- With 20,000 to 30,000 items you cannot inspect each one; mistakes are usually found live. [V:2TWyvYhioT8]
- Technicians only need to download the latest price book. [V:2TWyvYhioT8]

### How to review how a service price was calculated
1. Go to **Pricebook > Services** and switch **Edit Mode** on. [D]
2. Click the price of a service. The **See rule in action** window shows hours, cost and the **Price Calculation**. [D]
3. If hours are wrong, inline edit **Hours**; if materials are wrong, open **Materials Cost** to see linked materials, then fix the cost on **Pricebook > Materials**. [D]

### How to adjust an existing rule (and stop a rule from changing a price)
1. Go to **Pricebook > Pricing Builder**, find the rule, click **More > Edit**. [D]
2. Click **Edit** on **Billable Rate** or **Markup**, change values, click **Continue** through the remaining steps. [D]
3. Update the rule description with what changed and why, use **Preview**, then **Finish**. [D]
4. To stop a rule from affecting a category: open the rule, click **Edit** for *Applies to*, untick the category, save. [D]

What to know:
- All new estimates use the edited rule; estimates already presented are not changed. [D]
- Optimize one variable at a time, and wait 30 to 60 days of post go-live job data before large changes. [D]
- Hide test rules and old categories from mobile instead of deleting them. [D]
- Dynamic Pricing settings (**Pricebook > Pricing Builder > Dynamic Pricing > Settings**) include applying rules to materials and equipment added to a job as sub-items. [D][V:uhS2OYmqp5c]

### How to set up client-specific pricing (CSP)
1. Confirm CSP is enabled and permissions are set (see Before you start). [D]
2. Create a labor service for each labor rate: **Pricebook > Services > Add Service**, fill Code, Name, Description, Category, General Ledger Account, tick **Labor Service**, leave Price empty, **Save**. [D]
3. Create labor types: **Settings > People > Payroll**, click **Edit** next to Labor Types, **Create Labor Type**, enter name and code, pick the **Labor Service**, tick **Active**, click the check. [D]
4. Go to **Pricebook > Pricing Builder**, click **Create Rule > Client Specific Pricing**. [D]
5. **Details:** name (required) and internal description. [D]
6. **Markups/Discounts:** for Materials, Equipment and Other Direct Costs pick % Markup, $ Markup, Multiplier or Discount, with cost ranges (last upper limit such as $9,999,999). Every item type needs at least one markup before **Next** is enabled. [D]
7. Optional toggle: mark materials added to invoices sold by estimates as **Not chargeable**. [D]
8. **Fees (optional):** add or reuse fees (needs the Discounts and Fees feature). [D]
9. **Exceptions (optional):** per-item rules ($ Amount, $ Markup, % Markup, Multiplier, Discount %), or bulk by category or from another rule. Services allow only $ Amount and Discount %. [D]
10. **Labor Rate (optional):** **Add Labor Rate**, pick the labor item, enter the hourly rate. Turn on **Automate Labor Charges** to bill from technicians' labor types and timesheets; choose billing increment (**Actual Time, 15 Minutes, 30 Minutes**), **Charge for Drive Time**, and **Deduct labor time for service fees**. [D]
11. **Advanced Settings (optional):** limit to Business Units; show customer savings. [D]
12. **Review and Finish:** click **Create Rule**. Changes are saved only after this click. [D]
13. Give each technician a **Default Labor Type**: **Settings > People > Technicians > Edit > Payroll tab > General Pay Details**. [D]

What to know:
- Markups use the cost on the estimate, invoice or PO, not the price book cost; discounts apply to price. [D]
- Rate sheet labor costs do not affect technician payroll. [D]
- Deductions: time cannot go below zero; deductions apply per technician; several service fees add up. [D]
- Sample (2022): a lead installer at $190 per hour, a helper at $99, an evaluation fee that includes the first 60 minutes. [V:znVEgcJ6NzM]
- A sliding scale that ends at a huge number ensures nothing falls outside the rule. [V:znVEgcJ6NzM][D]
- A rate sheet can show a labor breakdown by technician on the invoice. [D]

### How to assign and apply rate sheets
1. For a new customer, in call booking click **Select custom rate sheet**; otherwise the default for the customer type is used. [D]
2. For an existing customer or location, edit the record and pick from **Rate Sheet**; the location uses the customer's sheet unless overridden. [D]
3. For an invoice: **Update invoice details**, pick **Rate Sheet** (or **No Rate Sheet**), **Save**, then click **Calculate**. [D]
4. For an estimate: click edit, scroll to **Price Details**, pick the rate sheet, **Save**. [D]
5. For a project: **Edit**, choose **Rate Sheet**, **Save**. [D]

What to know:
- Precedence: customer sets the default; location overrides it; estimate, invoice or project overrides both. [D]
- A sold estimate's rate sheet carries to the job invoice; a new rate sheet on an invoice does not change earlier estimates. [D]
- 2022 video also shows **Set as default** in the Pricing Builder kebab menu for residential or commercial. [V:znVEgcJ6NzM]
- If the invoice is already posted, unpost its batch first. [D]

### How to use Dynamic Pricing and CSP together
1. Create Dynamic Pricing rules for the categories you want; they apply to every customer without a rate sheet. [D]
2. Create labor services and CSP rate sheets for the select customers. [D]
3. Assign rate sheets only to those customers, locations or jobs. [D]
4. Keep rate sheets off invoices and estimates where you want Dynamic Pricing. [D]

What to know:
- CSP overrides Dynamic Pricing on a given invoice. [D]
- A CSP rule can be limited to certain business units, so only those units' estimates and invoices use it. [D]
- A consultant describes the usual split as residential dynamic, commercial CSP, and warns to test hybrids in the practice environment. [V:2TWyvYhioT8]

### How to bulk edit prices, hours and more
1. Click **Pricebook**, then **Services**, **Materials** or **Equipment**. [D]
2. Use search or **Filters** to narrow the list, then **Apply**. [D]
3. Switch to **Edit Mode**. [D]
4. Select rows (the top checkbox selects all displayed items). [D]
5. Click the field to bulk edit; an **Editing** pop-up opens. If the column is missing, use **Edit Columns**. [D]
6. Choose the action: **Set**, **Increase** or **Decrease** for price or sold hours (flat amount or percentage); tick **Round to nearest dollar**. [D]
7. Other bulk actions: images and videos, prepend/append/replace text, add or remove categories, upgrades and recommendations, change primary vendor, GL accounts, taxable, link or unlink materials. [D]
8. Save. [D]

What to know:
- Not every column supports bulk edit. [D]
- Filter first. In a 2022 demo, select-all covered 2,390 services. [V:lRCc9jD6_Tw]
- Rounding example: $55.48 becomes $55.00, $55.54 becomes $56.00. [D]
- If you changed the wrong prices, see Troubleshooting. [D]

### How to import and export the price book
1. Click **Pricebook > Import/Export**, then the **Export** tab. [D]
2. For **Export Type** choose **Pricebook (Settings, Materials and Part Link)**; pick a Business Unit to limit items; tick **Include inactive** if wanted; click **Export**. [D]
3. Edit the XLSX (tabs include Categories, Equipment, Services, Materials, ServiceMaterialLinks, ServiceEquipmentLinks, EquipmentMaterialLinks, Assets). [D]
4. Return to **Import/Export > Import**, keep the **Pricebook (Settings, Materials and Part Link)** file type, upload and click **Import**. [D]

What to know:
- Only items listed in the file are updated, unless you tick **Deactivate existing pricebook** (cannot be undone). [D]
- For a first-time setup, export the empty pricebook so fields are right. [D]
- No vendor-specific templates; use the same XLSX for any supplier. [D]
- Excel is for bulk add or irregular vendor changes; it can overwrite changes others made meanwhile, so minimize exports. [D][V:lRCc9jD6_Tw]
- Do not delete a column; the system ignores it. [D]

### How to deactivate or reactivate items
1. Go to **Services**, **Materials** or **Equipment**, find the item. [D]
2. Click **Actions > Deactivate**, confirm. Or open **View/Edit** and use the **Active** toggle. [D]
3. For many items, use **Edit Mode**, select, then **Deactivate** or **Activate** at the bottom. [D]

What to know:
- Items are not deleted for historical reporting; deactivated items cannot be added to invoices or POs and disappear from mobile. [D]
- Inventory-tracked items in stock or on order cannot be deactivated until cleared. [D]
- Reactivating a material re-adds it to the same services. [D]
- Ask your CSM about permanent deactivation that hides items even from the inactive filter. [V:1tGB87uQTvU]

### How to keep material costs current
**Option A: from vendor bills (Purchasing required)**
1. Turn off **Automatically Create Bill when PO is Received** in your purchasing settings (2022 video path: Settings, Purchasing, Configuration). [D][V:ZV9dC1F61-M]
2. Receive the PO (verify quantities). [V:ZV9dC1F61-M]
3. Open the receipt, click **Create Bill**. [D]
4. Turn on **Update Pricebook** (right side above line items), enter the new unit costs, confirm. [D]
5. Check the price book cost. [D]

**Option B: Weighted Average Cost** (needs Inventory and Weighted Average Cost enabled) to avoid toggling on every bill. [D]

**Option C: supplier catalogs** (see Pricebook Connect). Supplier costs flow in and Dynamic Pricing recalculates; watch margin reports instead of hand-editing. [D]

What to know:
- Automatic bill creation never shows the Update Pricebook option. [D]
- Intacct users export receipts, so costs are editable at receiving. [V:ZV9dC1F61-M]
- Pricebook Pro can notify you when a material cost has risen by a percentage (a plumbing owner). [V:O1Hi7ATJ7x8]
- Cost swings are real: a veteran contractor cited 2-inch PVC going from about $2 to $8 and wire from $45 to $137 in about a year (2023). [V:P29DGV5pvto]

### How to assign vendors to materials and equipment
1. Open **Pricebook > Materials** (or **Equipment**), find the item, **Actions > View/Edit**. [D]
2. On the Details tab, scroll to the bottom, click **Show/Hide Inactive Vendors**. [D]
3. Tick **Active** for each vendor you buy from; pick one **Primary**; enter each **Part #** and **Cost**. [D]
4. Save. For bulk, use the vendor columns of the XLSX. [D]

What to know:
- Needs account configuration; vendors are created at **Settings > Vendors**. [D]
- With it on, the main Cost field goes away and each vendor has its own cost. [D]
- A shop that negotiates uses its price book vendor data to ask suppliers to match or beat a competing price. [V:zz7Dde6Gtz8]

### How to set up configurable materials and services
1. Pick a generic material linked to a service (for example a capacitor linked to a replace-capacitor service). [D]
2. Go to **Pricebook > Materials**, turn on **Edit Mode**, click the **Configurable Material** field. Or open the material and turn on **Enable Configurable Material**. [D]
3. Click **Add Material** (or **Add Variation**) to list real variations. [D]
4. Pricebook Pro users: leave **Enable Ti continuous learning** on. [D]
5. Click **Settings** on Materials: **Allow find more** and **Display variation name**. Save. [D]
6. On the estimate click **+ Service**; a drawer asks which material. Pick one, or **Skip and Use Generic**. [D]

What to know:
- Estimates only, not invoices. [D]
- To keep one price regardless of variation, set Generic Cost in the rule. Exact Cost Variation tracks the chosen part. [D]
- Edit a variation later with **More > Edit Variation**; sold estimates may be locked. [D]
- Works with or without Pro; auto-mapping is Pro only (accuracy 85 to 90% per ServiceTitan's product lead in 2024). [D][V:1tGB87uQTvU]
- Rule: items unused for three years probably do not belong in the book. [V:LQJ6CLg5oVQ]

### How to apply Pricebook Connect updates
1. Go to **Pricebook**, then **Updates** under **Pricebook Connect**. [D]
2. Pick the **Provider**; review Services, Materials, Equipment, Categories tabs. [D]
3. Select items, click **Show** to compare **Your Pricebook** and **New Updates**; custom edits are tagged. [D]
4. Click **Update in Pricebook**, or **Dismiss Selected**. [D]
5. Click **Auto** to set each field to **Auto Dismiss**, **Auto Update** or **Manage Manually**; click **Save**. [D]
6. Use **Dismissed Updates** and **History Log** (undo with unmap). [D]

What to know:
- Default is manual; ServiceTitan's product lead said in 2024 auto may become the default. [V:1tGB87uQTvU]
- Auto-dismiss fields you maintain yourself (such as hours or descriptions). [D]
- Catalog tags: **Added**, **New** (within 60 days), **Update**. [D]
- Newly added categories start inactive; activate them in **Pricebook > Categories**. [D]

### How to check regional pricing (Price Insights)
1. Go to **Pricebook > Services**, add the **Regional Average** column via **Edit Columns**. [D]
2. Click a cell, enter your price, move the meter to see the regional minimum and maximum. [D]
3. Click **Save**. [D]

What to know:
- Pricebook Pro only, on by default. [D]
- Use it as a sanity check, not a target. [D][V:yCx1XfWyHco]

### How to add Other Direct Costs (commercial and construction)
1. Ask Support for early access. [D][V:rb-bY-THR3k]
2. Go to **Pricebook > Other Direct Costs**, click **+ Add Other Direct Cost**. [D]
3. Fill Code, Name, Price, **Cost Type** (permit, rental, subcontractor), Income and Expense accounts. [D]
4. Save. Items are active by default. [D]

What to know:
- Keeps permits, rentals and subcontractors out of material costs. [D][V:rb-bY-THR3k]
- An **Exclude Estimated Cost from Invoice** option avoids double costing. [D]

### How to price a one-off item that is not in the price book
1. Create one generic material (for example "custom material") with cost $0. [V:z8SUgFrsy3s]
2. On the estimate, pick a CSP rate sheet, add it and type the real cost and description; price calculates from the sheet. [V:z8SUgFrsy3s]
3. Check print and online views so customers see description rather than the generic name. [V:z8SUgFrsy3s]

What to know:
- Reserve for true one-offs; it hurts purchasing and inventory. [V:z8SUgFrsy3s]
- Do not select a rate sheet under flat-rate Dynamic Pricing. [V:z8SUgFrsy3s][D]
- A "template pricebook item" was a 2024 alternative (see Unverified). [V:N12-HdKa87M]

### How to protect a sold estimate's price
1. Ask Support to enable sold estimate price protection. [D]
2. Give **Update Sold Estimate Price** only to people who can approve price changes. [D]
3. To swap a variation: **More > Edit Variation > Save**. If price changes choose **Keep Previous Price**, **Update Estimate Price** or **Cancel**. [D]

What to know:
- Locks apply in the office, not the mobile app. [D]
- Taxes still recalculate. [D]
- To change several things, unsell, edit, sell again. [D]

## Best practices and benchmarks

- **Start with data, not guesses.** Update rates only after 30 to 60 days of job data; one change at a time; note the reason in the rule description (ServiceTitan help, 2026). [D]
- **Review yearly by job type.** A plumbing owner reviews a job-type report for efficiency and times each year, updates materials monthly, and always switches promotions off when they end (a one-month special was used two weeks late), 2025. [V:O1Hi7ATJ7x8]
- **Budget the time.** A certified coach (2024): about 20 hours to build a book, 15 to 20 to clean one up. [V:ldzdEb8WJss]
- **Sold hours are a blended average.** Hours feed technician efficiency, so do not use the fastest senior tech (coach, 2024). [V:ldzdEb8WJss]
- **Build supplier lists from purchases.** Pivot two years of purchases from your top suppliers (coach, 2024). [V:ldzdEb8WJss]
- **Generic tasks, controlled.** Half-hour labor and material-cost-level tasks, audited with the invoice item detail report (coach, 2024). [V:ldzdEb8WJss]
- **Technicians stop phoning for prices.** An HVAC office manager's sequence (2026): materials first, inventory on, dynamic pricing, templates with five options, financing built into price. [V:j4r-fXNEAT8]
- **Fee recovery.** ServiceTitan's payments lead (2025) suggested building card costs into prices and discounting bank payments (about 3%). Not legal advice. [V:D9G0Mwv32Mw]
- **Billable rate.** An Australian coach (2026) said owners charging $120 to $180 an hour often find their true rate near $400; recompute more often when fuel rises. His claim. [V:OnIPA6AlnLs]
- **Roofing sample margins:** 40% gross margin to $200, 45% above (help article example). [D]
- **Performance pay link.** Tick **Pays commission** on item commission tabs; temporary bonuses can push overstocked items (2025). [V:kTTaEv1ocJk]
- **Adoption reality.** A consultant guessed only 25 to 30% of companies have prerequisites in place (2025). [V:2TWyvYhioT8]

## Troubleshooting and gotchas

- **$0 or wrong price on an estimate or invoice:** a CSP rate sheet is attached. Set **No Rate Sheet**, **Save**, then remove and re-add the item. [D]
- **Dynamic Price column blank:** linked material has no cost, or service not in a rule category. [D]
- **Use Static Price greyed out:** category has no rule. [D]
- **A price inflated unexpectedly:** the category is in a rule. Untick it under *Applies to*. [D]
- **Markups not applying to individually added materials:** untick **Use Static Prices** on services; check no active or inactive rate sheet is attached. [D]
- **Modifiers missing after edit:** Save, Continue, Finish. [D]
- **Equipment edit on invoice did not change price:** update the cost in the price book, then remove and re-add the service. [D]
- **Membership savings missing:** do not hand-type the price. [D]
- **Mobile preview shows no dynamic price:** expected; it shows on a booked job. [D]
- **Offline:** dynamic prices do not show; static prices do. [D]
- **Bulk edit mistake:** export from the practice environment and import into live, before its weekly Friday sync. [D]
- **Cost not updating from bill:** see "How to keep material costs current." [D]
- **Pressing Calculate on dynamic estimates:** updates task price, not the tied material cost already on the estimate. [V:z8SUgFrsy3s]
- **CSP rate sheet hurdles:** labor item missing means **Labor Service** is unticked; Fees tab missing means contact Support; KPIs not clickable. [D]
- **Deactivation blocked:** the item is in stock or on order. [D]
- **Pro auto-mapping:** expect 10 to 15% misses; spot-check. [V:1tGB87uQTvU]

## Changed over time

- **2017:** a visual price book with pictures on tablets. [V:i5cYzHOPLmk]
- **2020 (release 45):** table with inline editing; Mobile view standard; import/export in the side menu. [V:jlrKovhMN6g]
- **2021:** Pricebook Pro smart recommendations (light bulb). Now Ti icon. [V:Sy4TebUtqSo][D]
- **January 2022:** round to nearest dollar in bulk edit; Price Insights. [V:Au1LnWJhvBw][V:yCx1XfWyHco]
- **March 2022:** Pro names and codes locked; no bulk add. By 2024 names and codes editable. [V:lRCc9jD6_Tw][V:1tGB87uQTvU]
- **October 2022:** Dynamic Pricing replaced the manual Pricing Wizard; after-hours only time-based. Now day and date conditions. [V:kf14OViDYYI][D]
- **Labor types:** 2022 video said Settings > Payroll > Labor Types; current is **Settings > People > Payroll**. [V:znVEgcJ6NzM][D]
- **2024:** configurable services for everyone, not just Pro. [V:ldzdEb8WJss][V:N12-HdKa87M]
- **2025 to 2026:** TitanAdvisor points for dynamic pricing ended (January 2026). [V:uhS2OYmqp5c]
- **2026:** Pricebook Pro and Dynamic Pricing described in Max guides. [D]

## Variants by business type

- **Residential:** Dynamic Pricing, Pro catalogs, good-better-best, templates. [D]
- **Commercial:** CSP, labor types, Other Direct Costs. [D]
- **Construction:** CSP at project level, Other Direct Costs, sold estimate protection. [D]
- **Roofing:** Dynamic Pricing needs Feature Configurations, billable rate $0.01 for piecework; Individual markup; Gross margin; Exact Cost Variation; equipment must be included. [D]

## Related guides

estimates-proposals, inventory-purchasing, job-costing-profitability, memberships-agreements, field-mobile-app, pro-products, commercial-construction, roofing-exteriors, accounting-integrations, setup-admin, titan-advisor, invoicing-payments-financing, payroll-timekeeping, reporting-kpis, product-map-and-glossary

## Official docs

- Dynamic Pricing Overview - https://help.servicetitan.com/docs/dynamic-pricing-overview.md
- Create a Dynamic Pricing rule - https://help.servicetitan.com/docs/create-a-dynamic-pricing-rule.md
- Add modifiers to dynamic pricing rule - https://help.servicetitan.com/docs/add-modifiers-to-dynamic-pricing-rule.md
- Review Dynamic Pricing calculation - https://help.servicetitan.com/docs/review-dynamic-pricing-calculation.md
- Why is the item not displaying the correct dynamic pricing... - https://help.servicetitan.com/docs/item-not-displaying-the-correct-dynamic-pricing.md
- How do I stop dynamic pricing from changing item prices - https://help.servicetitan.com/docs/stop-dynamic-pricing-from-changing-item-prices.md
- Why is the markup for services not applying... - https://help.servicetitan.com/docs/markup-for-services-not-applying-when-adding-individually.md
- Can I use client-specific pricing and still keep Dynamic Pricing? - https://help.servicetitan.com/docs/can-i-use-csp-and-dynamic-pricing.md
- Set up Dynamic Pricing for Roofing - https://help.servicetitan.com/docs/set-up-dynamic-pricing-for-roofing.md
- Client specific pricing: overview and setup - https://help.servicetitan.com/docs/client-specific-pricing-overview.md
- Create a client specific pricing rule - https://help.servicetitan.com/docs/create-a-client-specific-pricing-rule.md
- Apply client-specific pricing rate sheets on an invoice or estimate - https://help.servicetitan.com/docs/apply-rate-sheets-on-an-invoice-or-estimate.md
- Assign labor types and client-specific pricing rate - https://help.servicetitan.com/docs/assign-labor-types-and-client-specific-pricing-rate.md
- Pricebook setup guide in ServiceTitan Max - https://help.servicetitan.com/docs/pricebook-pro-setup-guide-in-servicetitan-max.md
- Pricebook optimization guide in ServiceTitan Max - https://help.servicetitan.com/docs/pricebook-pro-optimization-guide-in-servicetitan-max.md
- Edit pricebook items - https://help.servicetitan.com/docs/edit-pricebook-items.md
- Bulk edit pricebook items - https://help.servicetitan.com/docs/bulk-edit-pricebook-items.md
- How can I restore prices if I accidentally changed them using Bulk Edit? - https://help.servicetitan.com/docs/restore-prices.md
- Import and export your pricebook - https://help.servicetitan.com/docs/import-and-export-your-pricebook.md
- Add and edit items with the Pricebook Excel template - https://help.servicetitan.com/docs/pricebook-excel-template.md
- Add materials to your pricebook - https://help.servicetitan.com/docs/add-materials-to-pricebook.md
- Material cost in Pricebook doesn't update from a PO receipt bill - https://help.servicetitan.com/docs/update-cost-of-materials-when-creating-bill-from-po-receipt.md
- Set up vendor list and primary vendor for pricebook items - https://help.servicetitan.com/docs/set-up-vendor-list-and-primary-vendor-for-pricebook-items.md
- Use Configurable Services with Pricebook and Pricebook Pro - https://help.servicetitan.com/docs/configurable-services-with-pricebook-pro.md
- Pricebook Pro vs. Pricebook Connect - https://help.servicetitan.com/docs/pricebook-pro-and-pricebook-connect-differences.md
- ServiceTitan Pricebook Pro overview - https://help.servicetitan.com/docs/pricebook-pro-overview.md
- Update your pricebook with Pricebook Connect - https://help.servicetitan.com/docs/update-your-pricebook-with-pricebook-connect.md
- Manage price insights with Pricebook Pro - https://help.servicetitan.com/docs/manage-price-insights-with-pricebook-pro.md
- Use Other Direct Costs in pricebook - https://help.servicetitan.com/docs/use-other-direct-costs-in-pricebook.md
- Protect the price of a sold estimate - https://help.servicetitan.com/docs/protect-the-price-of-a-sold-estimate.md
- Not read, owner may want: Membership discount not appearing with Client Specific Pricing - https://help.servicetitan.com/docs/membership-disc-not-appearing-with-client-specific-pricing.md
- Not read, owner may want: Manage client specific pricing rules - https://help.servicetitan.com/docs/manage-client-specific-pricing-rules.md

## Sources

- 2TWyvYhioT8 | 2025-12-11 | Dynamic pricing and client-specific pricing podcast
- kf14OViDYYI | 2022-10-05 | How to set up dynamic pricing
- uhS2OYmqp5c | 2025-09-22 | Boost margins with dynamic pricing (TAD Tune-Up)
- O1Hi7ATJ7x8 | 2025-03-20 | Impact of getting your pricebook right
- znVEgcJ6NzM | 2022-10-05 | Client-specific pricing for T&M
- z8SUgFrsy3s | 2023-02-23 | Quoting non-pricebook materials
- 1tGB87uQTvU | 2024-11-07 | Build your pricebook like a pro (workshop)
- j4r-fXNEAT8 | 2026-11-26 | Dynamic pricing: eliminate field pricing calls
- ldzdEb8WJss | 2024-09-25 | Pricebook fundamentals: 10 tips
- ZV9dC1F61-M | 2022-05-26 | Auto update material costs from vendor bills
- 3hEVJPYgJow | 2026-11-27 | Setting up dynamic pricing rules (clip)
- P29DGV5pvto | 2023-11-09 | Material cost swings (podcast)
- lRCc9jD6_Tw | 2022-03-15 | How to bulk edit your pricebook
- i5cYzHOPLmk | 2017-12-13 | Mobile pricebook testimonial
- yCx1XfWyHco | 2022-01-27 | Price Insights
- zz7Dde6Gtz8 | 2025-11-14 | Pricebook data for vendor negotiation
- aFmSYF02_8s | 2022-10-05 | Release 62 overview
- Au1LnWJhvBw | 2022-01-14 | Round prices without exporting
- N12-HdKa87M | 2024-12-30 | 2024 best feature roundup
- D9G0Mwv32Mw | 2025-09-04 | Optimizing payments
- OnIPA6AlnLs | 2026-09-01 | State of the trades report (Australia)
- LQJ6CLg5oVQ | 2025-02-13 | Underrated features podcast
- kTTaEv1ocJk | 2025-12-01 | Performance pay (TAD Tune-Up)
- rb-bY-THR3k | 2025-03-23 | Other Direct Costs
- jlrKovhMN6g | 2020-07-16 | Release 45 overview
- Sy4TebUtqSo | 2021-08-19 | Field features (smart recommendations)

## Unverified or conflicting items

1. **Feature enablement and permission names for Dynamic Pricing.** Overview names View Pricing Rates and Create/Edit Pricing Rates; roofing article names Manage Pricebook and Feature Configurations; review article says account configuration is required; a 2025 video called it core with no extra fees. Check with Support whether your account needs it switched on.
2. **Setting all services to static before enabling.** A consultant says to do it; the articles only show a per-service toggle. How to bulk do this is not confirmed.
3. **CSP category exclusion and hybrid.** A 2025 video says rules can now exclude price book categories; the articles read describe business unit limits and exceptions, not category exclusion.
4. **Yellow icon on estimates and invoices** to manually refresh a price (2025 video) was not found in the articles read.
5. **Template pricebook items** (2024 video, Settings > Operations > Template pricebook items, gated) was not found in the help center.
6. **Card-fee price book capability (about 3%)** from the 2025 payments podcast was not found in the articles.
7. **Demand-based dynamic pricing** (2024 roadmap) was only a roadmap idea; shipping is not confirmed.
8. **Honor estimate vs true T&M setting** (2022 video) not verified in current docs.
9. **Settings > Purchasing > Configuration** is a 2022 video path; the article only says purchasing settings.
10. **Allow find more wording** is ambiguous in the configurable services article; the Pro vs Connect article says it must be on to allow search.
11. **Price Insights opt-out wording** is confusing ("disable the toggle to have access"); check the screen.
12. **Pro cost-rise notifications** (2025 owner) and the legacy **Price Setup Wizard** status are unconfirmed.
13. **Discount and fee behavior with configurable services** (a 2024 coach said it may not work) is unconfirmed.
14. The **Excel Categories tab** read shows two category columns; the four-level advice is guidance, not a verified limit.
15. Not covered by sources: Add equipment steps, supplier catalog mapping details, Smart Recommendations setup, Pricebook categories import, and CSP rate sheet management screens were not read in full.
